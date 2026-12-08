#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""extract_locid_strings.py -- 用 srkit 抽 bundle 里的 `strings` 资源，导出 locid(32 位) → 文本。

社区需求：一份 `locid → 文本` 的 JSON。

`.strings` blob 布局（本工具实测解出，不是猜的）：

```
0x00  4   magic       = 3E 85 F3 AE (小端 0x3E85F3AE)
0x04  4   version     = 1
0x08  4   count       = 条目数 N
0x0C  4   language    = ThinHash(两字母代码, seed 0) 的高 32 位，例如 us=0x03F97B57
0x10  4N  locid[]     = N 个 u32，升序
0x10+4N  4N  offset[] = N 个 u32，**绝对文件偏移**，offset[0] == 0x10+8N
...       文本区      每段 UTF-8，以 NUL 结尾（相邻条目 = offset[i] .. offset[i+1]）
```

关键点：**ID 空间是全局的**，同一条 locid 在每个语言的 blob 里指向同一条文本的不同译文；
所以导出是「先按语言过滤，再把所有 blob 的 (locid, text) 合并」。

用法
    python tools/extract_locid_strings.py                      # 默认 us，写 exports/locid-strings-<build>.json
    python tools/extract_locid_strings.py --lang cn,us --out out/locid.json
    python tools/extract_locid_strings.py --data "D:/SteamLibrary/.../data"

只读：srkit 只解析归档并切片，不改任何游戏文件。
"""
from __future__ import annotations

import argparse
import collections
import json
import pathlib
import re
import struct
import sys

DEFAULT_DATA = r"D:\SteamLibrary\steamapps\common\Helldivers 2\data"
STRINGS_TYPE = 979299457696010195
MAGIC = b"\xae\xf3\x85\x3e"

LANGS = ["us", "gb", "de", "fr", "es", "it", "jp", "kr", "cn", "tc", "pl",
         "pt", "ru", "ms", "bp", "nl", "tr", "ar", "th", "vi", "ua", "cz",
         "dk", "fi", "no", "se", "hu", "ro", "gr", "il", "in"]


def thin_seed0(text: str) -> int:
    """MurmurHash64A(text, seed 0) 的高 32 位 —— `.strings` 的 language 字段。"""
    key = text.encode()
    mix = 0xC6A4A7935BD1E995
    mask = (1 << 64) - 1
    h = (len(key) * mix) & mask
    i = 0
    while i + 8 <= len(key):
        k = struct.unpack_from("<Q", key, i)[0]
        i += 8
        k = (k * mix) & mask
        k ^= k >> 47
        k = (k * mix) & mask
        h ^= k
        h = (h * mix) & mask
    tail = key[i:]
    if tail:
        h ^= int.from_bytes(tail, "little")
        h = (h * mix) & mask
    h ^= h >> 47
    h = (h * mix) & mask
    h ^= h >> 47
    return (h >> 32) & 0xFFFFFFFF


def is_timeline_text(t: str) -> bool:
    """时间轴/口型数据：形如 0.00<TAB>B 的串，不是 UI 文本。"""
    if not t or len(t) < 6:
        return False
    if not (t[0].isdigit() and t[1:2] == "." and t[2].isdigit() and t[3].isdigit()):
        return False
    if t[4:5] != chr(9):
        return False
    c = t[5:6]
    return bool(c) and c.isalpha() and c.isupper()

def parse_blob(blob) -> tuple[int, list[tuple[int, str]]]:
    """-> (language_hash, [(locid, text), ...])；布局不符则抛 ValueError。"""
    if len(blob) < 16 or bytes(blob[:4]) != MAGIC:
        raise ValueError("bad magic")
    version, count, lang = struct.unpack_from("<III", blob, 4)
    if count == 0:
        return lang, []
    need = 16 + 8 * count
    if len(blob) < need:
        raise ValueError("truncated (count=%d, size=%d)" % (count, len(blob)))
    ids = struct.unpack_from("<%dI" % count, blob, 16)
    offs = struct.unpack_from("<%dI" % count, blob, 16 + 4 * count)
    out = []
    for i in range(count):
        start, end = offs[i], (offs[i + 1] if i + 1 < count else len(blob))
        if not (need <= start <= end <= len(blob)):
            continue
        raw = bytes(blob[start:end]).split(b"\x00", 1)[0]
        try:
            text = raw.decode("utf-8")
        except UnicodeDecodeError:
            text = raw.decode("utf-8", "replace")
        out.append((ids[i], text))
    return lang, out


def main(argv=None) -> int:
    here = pathlib.Path(__file__).resolve().parent
    root = here.parent
    ap = argparse.ArgumentParser()
    ap.add_argument("--data", default=DEFAULT_DATA)
    ap.add_argument("--lang", default="us", help="逗号分隔的语言代码（us/cn/jp…），all = 全部")
    ap.add_argument("--out", default="")
    ap.add_argument("--limit", type=int, default=0)
    ap.add_argument("--include-timeline", action="store_true",
                    help="把时间轴/口型类 blob 也并进主表（默认剔除，它们不是 UI 文本）")
    a = ap.parse_args(argv)

    sys.path.insert(0, r"C:\Users\Admin\HD2SDK-CommunityEdition")
    from srkit.container.repo import Repository        # noqa: E402
    from srkit.container.package import Package        # noqa: E402

    want = ({thin_seed0(x): x for x in LANGS} if a.lang == "all"
            else {thin_seed0(x): x for x in a.lang.split(",")})
    print("目标语言:", {hex(k): v for k, v in want.items()})

    repo = Repository.open(a.data)
    names = repo.package_names()
    print("packages:", len(names))
    merged: dict[int, str] = {}
    per_lang: dict[str, int] = {}
    # 冲突与分类统计
    origin: dict[int, str] = {}        # locid -> 语言代码（谁先写进去的）
    conflicts = 0
    dup_same = 0
    timeline_ids: dict[int, str] = {}
    fails: list[str] = []
    blobs_ok = blobs_bad = 0
    resources = 0
    for pname in names:
        try:
            toc, gpu, stream = repo.raw_streams(pname, include_companions=False)
            pkg = Package.parse(toc, gpu, stream, name=pname, load_blobs=False)
        except Exception as exc:                       # noqa: BLE001
            print("  !! %s: %s" % (pname, exc))
            continue
        entries = pkg.entries_of_type(STRINGS_TYPE)
        if not entries:
            continue
        for e in entries:
            resources += 1
            off = e.toc_data_offset
            size = e.declared_toc_size or 0
            # 声明尺寸为 0 时按下一个资源起点推导，这里直接用 toc 尾部兜底
            blob = toc[off:off + size] if size else toc[off:]
            try:
                lang, pairs = parse_blob(blob)
            except Exception as exc:                   # noqa: BLE001
                blobs_bad += 1
                fails.append("%s/%016X size=%d: %s" % (pname, e.file_id, len(blob), exc))
                continue
            blobs_ok += 1
            code = want.get(lang)
            if code is None:
                continue
            # 时间轴/口型 blob：文本主体是 0.00<TAB>B 这种，不是 UI 文本
            tl = sum(1 for _, t in pairs if is_timeline_text(t))
            is_timeline = pairs and tl * 2 > len(pairs)
            target = timeline_ids if (is_timeline and not a.include_timeline) else merged
            for lid, text in pairs:
                prev = target.get(lid)
                if prev is None:
                    target[lid] = text
                    origin.setdefault(lid, code)
                else:
                    if prev == text:
                        dup_same += 1
                    else:
                        conflicts += 1
            per_lang[code] = per_lang.get(code, 0) + len(pairs)
            if a.include_timeline and is_timeline:
                merged.update({k: v for k, v in pairs})
        if a.limit and resources >= a.limit:
            break

    print("strings 资源 %d 个；解析成功 %d / 失败 %d" % (resources, blobs_ok, blobs_bad))
    for f in fails[:5]:
        print("   失败:", f)
    print("按语言条目数:", per_lang)
    print("合并后 locid 数: %d（剔除时间轴类 %d 条；同 id 同文重复 %d；**冲突 %d**）"
          % (len(merged), len(timeline_ids), dup_same, conflicts))

    out = pathlib.Path(a.out) if a.out else root / "exports" / ("locid-strings-%s.json"
                                                               % a.lang.replace(",", "-"))
    out.parent.mkdir(parents=True, exist_ok=True)
    payload = {str(k): v for k, v in sorted(merged.items())}
    with open(out, "w", encoding="utf-8") as fh:
        json.dump(payload, fh, ensure_ascii=False, indent=0)
    print("→ %s  (%.2f MB)" % (out, out.stat().st_size / 1e6))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

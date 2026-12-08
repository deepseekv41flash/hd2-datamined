#!/usr/bin/env python3
"""build_manifest.py —— 扫描一个明文目录，生成 `refs/build.json`（build 指纹清单）。

清单内容
    build         当前 build 号
    plaintext     {文件名: {size, sha256_16, groups}}   —— 全量，不抽样
    previous      上一 build 的同一份结构（用于 diff 视图）
    changed       两版之间变化的表（size 或 sha 不同）、新增、消失

为什么需要
    工具读表出错的最常见形态是**读到了过期的表**：文件在、结构对、内容旧，不报错。
    有了每表的 sha256 清单，任何一次读表都可以先核对 sha，再谈结论。

用法
    python tools/build_manifest.py                       # 用 build_paths 的当前 build
    python tools/build_manifest.py --build 26926980 --previous 26568081
    python tools/build_manifest.py --dir D:/.../plaintext-26926980 --out refs/build.json
"""
from __future__ import annotations

import argparse
import hashlib
import json
import pathlib
import struct
import sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(HERE))


def _groups(data: bytes):
    """尽量数出容器对象数：`u32 N` + N 个 24 B 头，或裸 `LDLD` 单对象。"""
    if data[:4] == b"LDLD":
        return 1
    if len(data) < 8:
        return 0
    n = struct.unpack_from("<I", data, 0)[0]
    off, seen = 4, 0
    for _ in range(n if n < 4096 else 4096):
        if data[off:off + 4] != b"LDLD":
            return seen
        size = struct.unpack_from("<I", data, off + 12)[0]
        off += 24 + size
        seen += 1
    return seen


def scan(d: pathlib.Path):
    out = {}
    for p in sorted(d.glob("*.dl_bin")):
        b = p.read_bytes()
        out[p.name] = {
            "size": len(b),
            "sha256_16": hashlib.sha256(b).hexdigest()[:16],
            "groups": _groups(b),
        }
    return out


def main(argv):
    ap = argparse.ArgumentParser()
    ap.add_argument("--build", default=None)
    ap.add_argument("--previous", default=None)
    ap.add_argument("--dir", default=None)
    ap.add_argument("--prev-dir", default=None)
    ap.add_argument("--out", default=str(ROOT / "refs" / "build.json"))
    a = ap.parse_args(argv)

    from build_paths import _DEFAULT_ROOT, manifest           # noqa: PLC0415
    cur = a.build or str(manifest().get("build", "")) or None
    if a.dir:
        cur_dir = pathlib.Path(a.dir)
        cur = cur or cur_dir.name.split("-", 1)[-1]
    else:
        if not cur:
            raise SystemExit("没有 build 号；用 --build 或 --dir")
        cur_dir = _DEFAULT_ROOT / f"plaintext-{cur}"
    if not cur_dir.is_dir():
        raise SystemExit(f"{cur_dir} 不是目录")

    prev = a.previous
    prev_dir = pathlib.Path(a.prev_dir) if a.prev_dir else (
        _DEFAULT_ROOT / f"plaintext-{prev}" if prev else None)

    cur_map = scan(cur_dir)
    obj = {
        "build": cur,
        "source": str(cur_dir),
        "table_count": len(cur_map),
        "total_bytes": sum(v["size"] for v in cur_map.values()),
        "plaintext": cur_map,
    }

    if prev and prev_dir and prev_dir.is_dir():
        prev_map = scan(prev_dir)
        changed, added, gone = [], [], []
        for k, v in cur_map.items():
            if k not in prev_map:
                added.append(k)
            elif v["size"] != prev_map[k]["size"] or v["sha256_16"] != prev_map[k]["sha256_16"]:
                changed.append({"table": k, "old_size": prev_map[k]["size"],
                                "new_size": v["size"],
                                "delta": v["size"] - prev_map[k]["size"]})
        gone = [k for k in prev_map if k not in cur_map]
        changed.sort(key=lambda r: -abs(r["delta"]))
        obj["previous"] = {
            "build": prev,
            "source": str(prev_dir),
            "table_count": len(prev_map),
            "total_bytes": sum(v["size"] for v in prev_map.values()),
            "plaintext": prev_map,
        }
        obj["diff_vs_previous"] = {
            "unchanged": len(cur_map) - len(changed) - len(added),
            "changed": len(changed),
            "added": added,
            "gone": gone,
            "changed_tables": changed,
        }

    out = pathlib.Path(a.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(obj, indent=1, ensure_ascii=False), encoding="utf-8")
    print(f"wrote {out}  build={cur}  表 {len(cur_map)} 个 / {obj['total_bytes']:,} B")
    if "diff_vs_previous" in obj:
        d = obj["diff_vs_previous"]
        print(f"  对比 {prev}: 相同 {d['unchanged']} / 变化 {d['changed']} / "
              f"新增 {len(d['added'])} / 消失 {len(d['gone'])}")
        for r in d["changed_tables"][:8]:
            print(f"    {r['table']:<48} {r['old_size']:>9,} → {r['new_size']:>9,}  "
                  f"({r['delta']:+,})")
        if d["added"]:
            print(f"    新增: {d['added']}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

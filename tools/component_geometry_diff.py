#!/usr/bin/env python3
"""component_geometry_diff.py -- `generated_entities` 里**每个组件块**的跨 build 几何差分。

为什么必须单独做
    `generated_entities` 每个 build 都 100% 「已变」（多了新实体/新组件），
    但一篇写在旧 build 的文档，它引用的那**一个**组件的 stride / 字段偏移，绝大多数时候没动。
    拿整表 sha256 去判「这篇文档还能不能信」会得出一片红，等于没判。
    判据要下沉到组件块：**块的行步长与行数**才是文档真正引用的东西。

方法
    块几何与 `entity_dump._geometry()` 完全一致（哈希图 + 行数组，成员数宽容）：
        块体 = head+28，哈希图 slot 数 = `ComponentIndexData` 成员大小 / 16，
        行步长 = 行数组成员的**元素类型**大小，行数 = 该成员大小 / 步长。
    两个 build 各算一遍，按 type hash 对齐，产出三态 + 步长/行数变化。

用法
    python tools/component_geometry_diff.py                      # 26568081 vs 当前 build
    python tools/component_geometry_diff.py --old 26568081 --new 26926980 \\
        --out refs/component-geometry-diff.json
"""
from __future__ import annotations

import argparse
import json
import pathlib
import struct
import sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(HERE))

from dl_type_names import name_map                       # noqa: E402
from pod_rack_swap import parse_blocks                   # noqa: E402
from typelib import TypeLib                              # noqa: E402

for _s in (sys.stdout, sys.stderr):
    try:
        _s.reconfigure(encoding="utf-8", errors="replace")
    except Exception:                                    # noqa: BLE001
        pass

ROOTS = pathlib.Path(r"D:\mod\refs\dlbin")
HM_TID = 0xFCDFC705


def geometry(lib: TypeLib, b: dict):
    """→ (stride, rows) 或 None。与 entity_dump._geometry 同口径，成员数宽容。"""
    try:
        ms = lib.members(b["type_id"])
    except Exception:                                    # noqa: BLE001
        return None
    if len(ms) < 2:
        return None
    hm = next((m for m in ms if m["type_id"] == HM_TID), None)
    if hm is None:
        return None
    for m in ms:
        if m is hm or not m["type_id"]:
            continue
        try:
            stride = lib.desc(m["type_id"])[3]
        except Exception:                                # noqa: BLE001
            continue
        if stride and m["size64"] % stride == 0:
            return stride, m["size64"] // stride
    return None


def scan(build: str) -> dict:
    base = ROOTS / ("plaintext-" + build)
    plain = (base / "generated_entities.dl_bin").read_bytes()
    lib = TypeLib((base / "dl_library.dl_typelib").read_bytes())
    out = {}
    for b in parse_blocks(plain):
        g = geometry(lib, b)
        if g is None:
            continue
        stride, rows = g
        out[b["type_id"]] = dict(stride=stride, rows=rows, payload=b.get("payload", 0))
    return out


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--old", default="26568081")
    ap.add_argument("--new", default=None)
    ap.add_argument("--out", default=str(ROOT / "refs" / "component-geometry-diff.json"))
    a = ap.parse_args()
    new = a.new or json.loads((ROOT / "refs" / "build.json").read_text(encoding="utf-8"))["build"]

    old, cur = scan(a.old), scan(new)
    names = name_map()
    rows = []
    for tid in sorted(set(old) | set(cur), key=lambda t: names.get(t, f"{t:08x}")):
        o, c = old.get(tid), cur.get(tid)
        if o and c:
            sw = "same" if (o["stride"], o["rows"]) == (c["stride"], c["rows"]) else "changed"
        else:
            sw = "added" if c else "gone"
        rows.append(dict(type_id="0x%08X" % tid, component=names.get(tid),
                         status=sw,
                         old_stride=o and o["stride"], old_rows=o and o["rows"],
                         new_stride=c and c["stride"], new_rows=c and c["rows"]))
    doc = dict(old=a.old, new=new, tool="tools/component_geometry_diff.py",
               counts={k: sum(1 for r in rows if r["status"] == k)
                       for k in ("same", "changed", "added", "gone")},
               components=rows)
    pathlib.Path(a.out).write_text(json.dumps(doc, ensure_ascii=False, indent=1), encoding="utf-8")
    print("%s → %s   %s" % (a.old, new, doc["counts"]))
    for r in rows:
        if r["status"] == "changed":
            print("  ◆ %-40s stride %s → %s   rows %s → %s"
                  % (r["component"] or r["type_id"], r["old_stride"], r["new_stride"],
                     r["old_rows"], r["new_rows"]))
    print("→ %s" % a.out)
    return 0


if __name__ == "__main__":
    sys.exit(main())

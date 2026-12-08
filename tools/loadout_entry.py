#!/usr/bin/env python3
"""loadout_entry.py —— `LoadoutEntryComponentData` 的行与跨 build 差分。

这个组件是**货架条目的登记表**：一件装备有没有"条目"就看这里有没有它的键。
它在 `generated_entities` 里是 **3 成员块**（哈希图 + 行数组 + 并行 u32 数组），
所以旧版 `entity_dump.find_rows`（要求恰好 2 成员）长期看不到它 —— 2026-12-08 已修。

行结构（32 B，typelib 行类型 `0x838F9D5D`）：
    +0  u32  后端目录 id（**可为 0，不唯一**）
    +4  u32  LoadoutItemType（枚举 `0x9D56B669`）
    +8  u32  dlc_pack_id
    +12 u32  equipment_tags[5]

跨 build 差分的正确键
    哈希图是 `{u64 entity_key → u32 row}`，与行一一对应；`id` 会出现 0 值重复。
    ⇒ **只能按 entity_key 差分**，并且"新增键"要再查它的 `id` 在旧 build 里存不存在：
      id 存在 = 同一件物品**改名重 key**，不是新物品（例：Solo Silo Targeting Remote）。

LoadoutItemType 值（build 26926980 起值数 8 → 10）
    0 Unknown · 1 Primary · 2 Support · 3 Sidearm · 4 Throwable
    5 PermanentGear · 6 Backpack · **7 新 · 8 新（= Utility Items，官方点名）** · 9 Count

用法
    python tools/loadout_entry.py show [--build X]
    python tools/loadout_entry.py diff --old 26568081 --new 26926980
"""
from __future__ import annotations

import argparse
import collections
import pathlib
import struct
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

from build_paths import plain, _DEFAULT_ROOT                # noqa: E402

from typelib import TypeLib                                  # noqa: E402

for _s in (sys.stdout, sys.stderr):
    try:
        _s.reconfigure(encoding="utf-8", errors="replace")
    except Exception:                                        # noqa: BLE001
        pass

BLOCK = 0x4F2CF417
TYPE_NAMES = {0: "Unknown", 1: "Primary", 2: "Support", 3: "Sidearm", 4: "Throwable",
              5: "PermanentGear", 6: "Backpack", 7: "NEW#7", 8: "Utility(新)",
              9: "Count"}


def load(build_dir: pathlib.Path | None = None):
    """→ {entity_key: decoded_row}"""
    import build_paths
    from entity_dump import _geometry
    from pod_rack_swap import parse_blocks

    if build_dir:
        p = build_dir / "generated_entities.dl_bin"
        tl = build_dir / "dl_library.dl_typelib"
    else:
        p = plain("generated_entities")
        tl = build_paths.typelib()
    data = pathlib.Path(p).read_bytes()
    lib = TypeLib(open(tl, "rb").read())
    blk = [b for b in parse_blocks(data) if b["type_id"] == BLOCK]
    if not blk:
        raise SystemExit("找不到 LoadoutEntryComponentData 块")
    b = blk[0]
    g = _geometry(lib, b)                    # 成员数宽容：本块是 3 成员
    if g is None:
        raise SystemExit("认不出 LoadoutEntryComponentData 的几何")
    hm, rows_m, stride = g
    body = b["head"] + 28
    slots = hm["size64"]
    nrows = rows_m["size64"] // stride
    out = {}
    for i in range(slots // 16):
        k, v = struct.unpack_from("<QI", data, body + 16 * i)
        if not k or v >= nrows:
            continue
        off = body + slots + v * stride
        raw = data[off:off + stride]
        out[k] = {"id": struct.unpack_from("<I", raw, 0)[0],
                  "type": struct.unpack_from("<I", raw, 4)[0],
                  "dlc": struct.unpack_from("<I", raw, 8)[0],
                  "tags": struct.unpack_from("<5I", raw, 12)}
    return out


def cmd_show(a):
    m = load()
    hist = collections.Counter(v["type"] for v in m.values())
    print(f"货架条目 {len(m)} 行  哈希图一一对应")
    print("类型分布：")
    for t in sorted(hist):
        print(f"  type {t}  {TYPE_NAMES.get(t, '?'):<14} {hist[t]:>4}")
    print()
    for k, v in sorted(m.items(), key=lambda kv: (kv[1]["type"], kv[1]["id"])):
        print(f"  0x{k:016X}  id={v['id']:<11} type={v['type']:<2} "
              f"{TYPE_NAMES.get(v['type'], '?'):<14} dlc={v['dlc']:<4} tags={v['tags']}")
    return 0


def cmd_diff(a):
    o = load(_DEFAULT_ROOT / f"plaintext-{a.old}")
    n = load(_DEFAULT_ROOT / f"plaintext-{a.new}")
    old_ids = {v["id"] for v in o.values()}
    print(f"条目数 {len(o)} → {len(n)}")
    ho = collections.Counter(v["type"] for v in o.values())
    hn = collections.Counter(v["type"] for v in n.values())
    print(f"类型分布 旧 {dict(sorted(ho.items()))}")
    print(f"         新 {dict(sorted(hn.items()))}")

    add = sorted(set(n) - set(o))
    gone = sorted(set(o) - set(n))
    print(f"\n新增键 {len(add)} / 消失键 {len(gone)}")
    print(f"{'entity_key':<20} {'id':>11} {'type':>5}  {'id在旧build存在?':<16} 判定")
    for k in add:
        v = n[k]
        existed = v["id"] in old_ids
        verdict = "改名重 key（非新物品）" if existed else "真新"
        if v["id"] == 0:
            verdict = "无目录 id（id=0）"
        print(f"0x{k:016X}  {v['id']:>11} {v['type']:>5}  {str(existed):<16} {verdict}")
    for k in gone:
        print(f"0x{k:016X}  {o[k]['id']:>11} {o[k]['type']:>5}  ——              消失")
    chg = [(k, o[k], n[k]) for k in sorted(set(o) & set(n)) if o[k] != n[k]]
    print(f"\n存活键中字段变化 {len(chg)} 条")
    for k, x, y in chg:
        d = {f: (x[f], y[f]) for f in x if x[f] != y[f]}
        print(f"  0x{k:016X}  {d}")
    return 0


def main(argv):
    ap = argparse.ArgumentParser(description="LoadoutEntry 行与跨 build 差分")
    sub = ap.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("show")
    s.set_defaults(fn=cmd_show)
    d = sub.add_parser("diff")
    d.add_argument("--old", required=True)
    d.add_argument("--new", required=True)
    d.set_defaults(fn=cmd_diff)
    a = ap.parse_args(argv)
    return a.fn(a)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

#!/usr/bin/env python3
"""damage_rows.py —— `generated_damage_settings` 的行读取与跨 build 差分。

⚠ build 26926980 起这张表有两个坑，都会让人**静默读错**：

  1) 行宽变了：76 B（≤26568081）→ **84 B**（26926980）。
     在 `+44` 处插入了新字段，状态槽从 `+44` 移到 `+52`。
     按 76 B 切新表会得到 755 行垃圾，而且**不报错**。

  2) **行 id 被重新编号**：id 不再是稳定的业务键。
     旧行 116（AR-23 家族，90/22）的内容，在新表里是 id **118**；
     全表 355 个弹丸里 351 个的 `+60` 跟着变了。
     ⇒ 不能跨 build 按 id 对；要么按内容对，要么按「谁引用它」对。

自检
    两版都满足不变量「每行 `+0` 的 id 是 1..N 的精确排列」。
    本工具用它**同时反推行宽与组内头部长度**，不写死任何一个。

用法
    python tools/damage_rows.py show [--build 26926980] [--limit 20]
    python tools/damage_rows.py diff --old 26568081 --new 26926980
"""
from __future__ import annotations

import argparse
import pathlib
import struct
import sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(HERE))

from build_paths import plain                                 # noqa: E402

for _s in (sys.stdout, sys.stderr):
    try:
        _s.reconfigure(encoding="utf-8", errors="replace")
    except Exception:                                          # noqa: BLE001
        pass

ROW_CANDIDATES = (68, 72, 76, 80, 84, 88, 92, 96)


def groups(data: bytes):
    """`u32 N` + N 个 24 B 头（`LDLD|ver|gid|size|1|0`）+ payload。"""
    if data[:4] == b"LDLD":
        n, off = 1, 0
    else:
        n = struct.unpack_from("<I", data, 0)[0]
        off = 4
    out = []
    for _ in range(n):
        if data[off:off + 4] != b"LDLD":
            raise SystemExit(f"块头不是 LDLD @0x{off:X}")
        _ver, gid, size, _t, _u = struct.unpack_from("<IIIII", data, off + 4)
        out.append({"at": off, "gid": gid, "size": size,
                    "payload": data[off + 24: off + 24 + size]})
        off += 24 + size
    return out, off


def _slice(gs, row: int, skip: int):
    rows = []
    for g in gs:
        p = g["payload"][skip:]
        if len(p) < row:
            continue                       # 头部组（payload 比一行还小）
        if len(p) % row:
            return None
        for i in range(len(p) // row):
            rows.append(p[i * row:(i + 1) * row])
    return rows or None


def rows_of(path_or_build, verbose=False):
    """→ (rows, row_width, header_skip)。用「id 必须是 1..N」不变量反推行几何。"""
    p = pathlib.Path(path_or_build)
    if not p.exists():
        p = plain("generated_damage_settings") if path_or_build in (None, "") else p
    data = pathlib.Path(p).read_bytes()
    gs, _end = groups(data)
    hits = []
    for row in ROW_CANDIDATES:
        for skip in range(0, 49, 4):
            rows = _slice(gs, row, skip)
            if not rows:
                continue
            ids = [struct.unpack_from("<I", r, 0)[0] for r in rows]
            if sorted(ids) == list(range(1, len(ids) + 1)):
                hits.append((row, skip, rows))
    if not hits:
        raise SystemExit(f"{p.name}: 没有任何 (行宽, 头部) 满足「id=1..N」不变量")
    row, skip, rows = hits[0]
    if verbose:
        print(f"  {p.name}: 行宽 {row} B, 头部 {skip} B, 行 {len(rows)}")
    return rows, row, skip


def slot_offset(row_width: int) -> int:
    """状态槽起点：76 B 行 → +44；84 B 行 → +52（`+44` 被新字段占用）。"""
    return 44 if row_width <= 76 else 52


def decode(raw: bytes, row_width: int = 76) -> dict:
    rid, dmg, dur = struct.unpack_from("<III", raw, 0)
    pen = struct.unpack_from("<4I", raw, 12)
    demo, stag, push = struct.unpack_from("<III", raw, 28)
    elem = struct.unpack_from("<I", raw, 40)[0]
    so = slot_offset(row_width)
    slots = []
    for s in range(4):
        if so + s * 8 + 8 > len(raw):
            break
        e, v = struct.unpack_from("<II", raw, so + s * 8)
        if e or v:
            slots.append((e, v))
    return {"id": rid, "dmg": dmg, "durable": dur, "pen": pen,
            "demo": demo, "stagger": stag, "push": push,
            "element": elem, "slots": slots}


def _key(d: dict):
    """内容键：不含 id，也不含随行宽位移的状态槽。"""
    return (d["dmg"], d["durable"], d["pen"], d["demo"], d["stagger"], d["push"])


def cmd_show(a):
    rows, w, skip = rows_of(plain("generated_damage_settings"), verbose=True)
    print(f"{'id':>4} {'伤害':>6} {'耐久':>6}  {'穿甲(直/稍/大/极)':<20} "
          f"{'拆解':>4} {'硬直':>6} {'推力':>5} {'元素':>4}  状态槽")
    for r in rows[: a.limit or len(rows)]:
        d = decode(r, w)
        print(f"{d['id']:>4} {d['dmg']:>6} {d['durable']:>6}  {str(d['pen']):<20} "
              f"{d['demo']:>4} {d['stagger']:>6} {d['push']:>5} {d['element']:>4}  "
              f"{d['slots']}")
    return 0


def cmd_diff(a):
    import build_paths
    old_dir = build_paths._DEFAULT_ROOT / f"plaintext-{a.old}"
    new_dir = build_paths._DEFAULT_ROOT / f"plaintext-{a.new}"
    orows, ow, _ = rows_of(old_dir / "generated_damage_settings.dl_bin", verbose=True)
    nrows, nw, _ = rows_of(new_dir / "generated_damage_settings.dl_bin", verbose=True)
    o = {decode(r, ow)["id"]: decode(r, ow) for r in orows}
    n = {decode(r, nw)["id"]: decode(r, nw) for r in nrows}
    print(f"\n行数 {len(o)} → {len(n)}；行宽 {ow} → {nw}")
    print("⚠ id 已重新编号 ⇒ 下面按内容对，不按 id 对。")

    oset, nset = {}, {}
    for d in o.values():
        oset.setdefault(_key(d), []).append(d["id"])
    for d in n.values():
        nset.setdefault(_key(d), []).append(d["id"])
    added = sorted(set(nset) - set(oset))
    gone = sorted(set(oset) - set(nset))
    print(f"\n按内容：新出现 {len(added)} 条 / 消失 {len(gone)} 条")
    print(f"{'新id':>6}  {'伤害':>6} {'耐久':>6}  {'穿甲':<20} {'拆解':>4} {'硬直':>6} {'推力':>5}")
    for k in added:
        dmg, dur, pen, demo, stag, push = k
        print(f"{nset[k][0]:>6}  {dmg:>6} {dur:>6}  {str(pen):<20} {demo:>4} {stag:>6} {push:>5}")
    if gone:
        print("\n消失内容（旧 id）:", sorted(i for k in gone for i in oset[k]))
    return 0


def main(argv):
    ap = argparse.ArgumentParser(description="damage_settings 行读取 / 跨 build 差分")
    sub = ap.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("show")
    s.add_argument("--limit", type=int, default=0)
    s.set_defaults(fn=cmd_show)
    d = sub.add_parser("diff")
    d.add_argument("--old", required=True)
    d.add_argument("--new", required=True)
    d.set_defaults(fn=cmd_diff)
    a = ap.parse_args(argv)
    return a.fn(a)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

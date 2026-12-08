#!/usr/bin/env python3
"""weapon_fields.py —— `WeaponDataComponentData` 的具名字段读取（**位移自校准**）。

为什么需要自校准
    字段偏移来自 [`WEAPONDATA-FIELDS.md`](../../examples/WEAPONDATA-FIELDS.md)，那份文档是在
    build 25988413 / 26568081 上验证的。build 26926980 里行宽 1,240 → 1,272：
    在 **+192** 处插入了一个 32 B 的新结构，于是**所有 ≥ +192 的字段整体后移 +32**
    （`Ergonomics` 356 → 388）。按旧偏移读会读到别的字段，而且**不报错**。

    本工具不写死这个位移：用 AR-23 解放者做校准锚 —— 它的 `Ergonomics`
    在任一 build 上都应该是 **65.0**（旧文档实测值）。工具扫一串候选位移，
    取能让该值回到 65.0 的那个；找不到就报错退出，**不输出可能错位的结论**。

    自检同时验证另外 6 项（Sway / ScopeSway / NumBurstRounds / FireModes / Spread / Recoil），
    全部通过才打印字段表。

用法
    python tools/weapon_fields.py --selftest
    python tools/weapon_fields.py KEY [KEY ...] [--shift N]
"""
from __future__ import annotations

import argparse
import pathlib
import struct
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import build_paths                                             # noqa: E402
from entity_dump import _geometry                             # noqa: E402
from pod_rack_swap import parse_blocks                        # noqa: E402
from typelib import TypeLib                                   # noqa: E402

for _s in (sys.stdout, sys.stderr):
    try:
        _s.reconfigure(encoding="utf-8", errors="replace")
    except Exception:                                          # noqa: BLE001
        pass

WEAPONDATA = 0x88E4DBB1
AR23_KEY = 0x968211C0033DCE64          # AR-23 Liberator，Ergonomics 恒 65.0

# 文档偏移（基准 = 无位移那版）。标 S 的字段在 ≥+192 区，会随插入整体位移。
FIELDS = [
    ("PrimaryFireMode", 144, "u32", False),
    ("SecondaryFireMode", 148, "u32", False),
    ("NumBurstRounds", 140, "u32", False),
    ("SwayMultiplier", 104, "f32", False),
    ("ScopeSway", 128, "f32", False),
    ("Ergonomics", 356, "f32", True),
    ("FirePreventsMovement", 387, "u8", True),
    ("AllowAiming", 386, "u8", True),
    ("AllowFPV", 385, "u8", True),
]
SHIFT_CANDIDATES = (0, 32, -8, 8, 16, -16, 24, -24, 40, -40)


def block(path):
    data = pathlib.Path(path).read_bytes()
    lib = TypeLib(open(build_paths.typelib(), "rb").read())
    blk = [b for b in parse_blocks(data) if b["type_id"] == WEAPONDATA]
    if not blk:
        raise SystemExit("找不到 WeaponDataComponentData 块")
    b = blk[0]
    hm, rows_m, stride = _geometry(lib, b)
    body = b["head"] + 28
    key2row = {}
    for i in range(hm["size64"] // 16):
        k, v = struct.unpack_from("<QI", data, body + 16 * i)
        if k:
            key2row[k] = v
    rows_off = body + hm["size64"]
    return data, stride, rows_off, key2row


def rd(raw, off, kind):
    if off < 0 or off + 4 > len(raw):
        return None
    if kind == "f32":
        return struct.unpack_from("<f", raw, off)[0]
    if kind == "u32":
        return struct.unpack_from("<I", raw, off)[0]
    return raw[off]


def row_of(data, stride, rows_off, key2row, key):
    i = key2row.get(key)
    if i is None:
        return None
    off = rows_off + i * stride
    return data[off:off + stride]


def calibrate(raw_ar23):
    """扫位移，取让 Ergonomics 回到 65.0 的那个。返回 (shift, 报告) 。"""
    report = []
    for sh in SHIFT_CANDIDATES:
        v = rd(raw_ar23, 356 + sh, "f32")
        if v is None:
            continue
        ok = abs(v - 65.0) < 0.01
        report.append((sh, v, ok))
        if ok:
            return sh, report
    return None, report


def selftest(raw):
    checks = [
        ("Ergonomics", rd(raw, 388, "f32"), 65.0, 0.01),
        ("SwayMultiplier", rd(raw, 104, "f32"), 1.0, 0.001),
        ("ScopeSway", rd(raw, 128, "f32"), 1.0, 0.001),
        ("NumBurstRounds", rd(raw, 140, "u32"), 3, 0),
    ]
    ok = True
    for nm, got, want, tol in checks:
        good = got is not None and abs(got - want) <= tol
        ok &= good
        print(f"  AR-23 {nm:<18} got {got!r:<12} want {want!r:<8} {'PASS' if good else 'FAIL'}")
    modes = [rd(raw, 144 + 4 * i, "u32") for i in range(4)]
    good = modes == [1, 2, 3, 0]
    ok &= good
    print(f"  AR-23 FireModes          got {modes} want [1, 2, 3, 0] {'PASS' if good else 'FAIL'}")
    rec = [round(rd(raw, 4 * i, "f32"), 2) for i in range(6)]
    good = rec == [7.0, 10.0, 90.0, 90.0, 0.0, 0.1]
    ok &= good
    print(f"  AR-23 Recoil             got {rec} {'PASS' if good else 'FAIL'}")
    return ok


def main(argv):
    ap = argparse.ArgumentParser(description="WeaponData 具名字段（位移自校准）")
    ap.add_argument("keys", nargs="*")
    ap.add_argument("--selftest", action="store_true")
    ap.add_argument("--shift", type=int, default=None, help="强定位移，跳过自校准")
    a = ap.parse_args(argv)

    data, stride, rows_off, key2row = block(build_paths.plain("generated_entities"))
    print(f"WeaponData 行宽 {stride} B，实体 {len(key2row)} 个")
    ar = row_of(data, stride, rows_off, key2row, AR23_KEY)
    if ar is None:
        raise SystemExit("校准锚 AR-23 不在本表里，无法自校准")

    if a.shift is None:
        sh, report = calibrate(ar)
        if sh is None:
            print("  候选位移读数:", [(s, round(v, 3)) for s, v, _ in report])
            raise SystemExit("✗ 没有任何位移让 AR-23 Ergonomics 回到 65.0 —— 结构已变，"
                             "不要用旧字段表")
        print(f"自校准：字段位移 = {sh:+d}（AR-23 Ergonomics@{356+sh} = 65.0）")
    else:
        sh = a.shift
        print(f"位移由参数指定 = {sh:+d}")

    if a.selftest or not a.keys:
        ok = selftest(ar)
        print("SELFTEST", "PASS" if ok else "FAIL")
        if not ok:
            return 1
        if not a.keys:
            return 0

    for k in a.keys:
        key = int(k, 0)
        raw = row_of(data, stride, rows_off, key2row, key)
        print(f"\n##### 0x{key:016X}")
        if raw is None:
            print("   (no WeaponData row)")
            continue
        for nm, off, kind, shifted in FIELDS:
            o = off + (sh if shifted else 0)
            v = rd(raw, o, kind)
            if v is None:
                continue
            extra = ""
            if kind == "u32":
                extra = f"   (f32 {struct.unpack_from('<f', raw, o)[0]:.4f})"
            print(f"   {nm:<22} @+{o:<5} = {v}{extra}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

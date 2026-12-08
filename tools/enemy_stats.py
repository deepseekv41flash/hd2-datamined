#!/usr/bin/env python3
"""enemy_stats.py —— 敌人的伤害区（部位）、生命值，以及它的武器/爆炸类组件参数。

字段来源
    [`HEALTH-COMPONENT-26088801`](../tables/HEALTH-COMPONENT-26088801.md)（GATER 自毁那条线的产物）：
        HealthComponentData 行 = 主血块 + 38 个伤害区槽（每槽 552 B）
        区启用判据 = 区 `+96` ≠ 0
        区字段：`+204` durable · `+216` armor · `+224` max_armor
                `+232` health（`-1` = 用主池）· `+248` affects_main

⚠ build 26926980 的两处变化
    1) 行宽 22,096 → **22,072**（−24）；伤害区数组起点 +520 → **+512**。
       本工具**不写死**起点：从 typelib 里找「大小 = 38×552 且元素结构 552 B」的那个成员。
    2) 主血块**头部被重排**（`+44` 的成员由 4 B 长成 8 B，吞掉旧的 `+0x30` KillScore）。
       ⇒ 主块字段**只有 `+0` health 可照用**；旧文档的 constitution / armor 主块偏移已失效。
    3) `DamageZone` 结构本身**逐成员未变** ⇒ 上面那组区内偏移仍有效（本工具会在启动时复核 552 B）。

用法
    python tools/enemy_stats.py KEY [KEY ...] [--zones]
    python tools/enemy_stats.py --new-vs 26568081        # 只列"新增且有 Health"的实体
"""
from __future__ import annotations

import argparse
import pathlib
import struct
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import build_paths                                             # noqa: E402
from dl_type_names import name_map                            # noqa: E402
from entity_dump import _geometry                             # noqa: E402
from pod_rack_swap import parse_blocks                        # noqa: E402
from typelib import TypeLib                                   # noqa: E402

for _s in (sys.stdout, sys.stderr):
    try:
        _s.reconfigure(encoding="utf-8", errors="replace")
    except Exception:                                          # noqa: BLE001
        pass

HEALTH_TID = 0xB3915DE3
BLOCK0_TID = 0x80C1CA70
ZONE_SIZE = 552
ZONE_COUNT = 38
# 区内字段（DamageZone 结构未变，见模块 docstring）
Z_ENABLED, Z_DURABLE, Z_ARMOR, Z_MAXARMOR, Z_HEALTH, Z_MAIN = 96, 204, 216, 224, 232, 248


def _load(plain_path):
    data = pathlib.Path(plain_path).read_bytes()
    lib = TypeLib(open(build_paths.typelib(), "rb").read())
    return data, lib


def health_block(data: bytes, lib: TypeLib):
    """→ (rows_off, nrows, row_tid, zone_base)。zone_base 由 typelib 结构推导。"""
    blk = [b for b in parse_blocks(data) if b["type_id"] == HEALTH_TID]
    if not blk:
        raise SystemExit("找不到 HealthComponentData 块")
    b = blk[0]
    hm, rows_m, stride = _geometry(lib, b)
    row_tid = rows_m["type_id"]
    zone_base = None
    for m in lib.members(row_tid):
        if m["size64"] and m["size64"] % ZONE_SIZE == 0 \
                and m["size64"] == ZONE_SIZE * ZONE_COUNT:
            zone_base = m["offset64"] or m["offset32"]
            break
    if zone_base is None:
        raise SystemExit("在 Health 行里找不到 38×552 的伤害区数组（结构可能又变了）")
    body = b["head"] + 28
    return body + hm["size64"], rows_m["size64"] // stride, row_tid, zone_base


def decode_health(raw: bytes, zone_base: int):
    hp = struct.unpack_from("<I", raw, 0)[0]
    zones = []
    for i in range(ZONE_COUNT):
        z = zone_base + i * ZONE_SIZE
        if z + ZONE_SIZE > len(raw):
            break
        if not struct.unpack_from("<I", raw, z + Z_ENABLED)[0]:
            continue
        zones.append({
            "i": i,
            "hp": struct.unpack_from("<i", raw, z + Z_HEALTH)[0],
            "armor": struct.unpack_from("<I", raw, z + Z_ARMOR)[0],
            "max_armor": struct.unpack_from("<I", raw, z + Z_MAXARMOR)[0],
            "durable": round(struct.unpack_from("<f", raw, z + Z_DURABLE)[0], 3),
            "affects_main": round(struct.unpack_from("<f", raw, z + Z_MAIN)[0], 3),
        })
    return hp, zones


def entity_keys(plain_path) -> dict[int, int]:
    """block 0 的实体键 → 组件数。"""
    data = pathlib.Path(plain_path).read_bytes()
    blk = [b for b in parse_blocks(data) if b["type_id"] == BLOCK0_TID]
    if not blk:
        raise SystemExit("找不到 block 0")
    body = blk[0]["head"] + 28
    out = {}
    for i in range(3072):
        key, _off, _z1, count, _z2, _h, _z3 = struct.unpack_from(
            "<QIIIIII", data, body + 32 * i)
        if key:
            out[key] = count
    return out


def main(argv):
    ap = argparse.ArgumentParser(description="敌人部位/生命值 + 武器类组件参数")
    ap.add_argument("keys", nargs="*", help="entity_key（0x…）")
    ap.add_argument("--zones", action="store_true", help="打印每个伤害区明细")
    ap.add_argument("--new-vs", default=None, help="与指定 build 比较，只列新增且有 Health 的实体")
    a = ap.parse_args(argv)

    p = build_paths.plain("generated_entities")
    data, lib = _load(p)
    rows_off, nrows, row_tid, zone_base = health_block(data, lib)
    stride = lib.desc(row_tid)[3]
    print(f"HealthComponentData 行 {nrows} × {stride} B；伤害区数组 @行+{zone_base}"
          f"（结构推导，非写死）")

    names = name_map()
    hm_rows = {}
    for i in range(nrows):
        off = rows_off + i * stride
        hm_rows[i] = data[off:off + stride]
    # 反查 key → row
    blk = [b for b in parse_blocks(data) if b["type_id"] == HEALTH_TID][0]
    hm, _rows_m, _st = _geometry(lib, blk)
    hbody = blk["head"] + 28
    key2row = {}
    for i in range(hm["size64"] // 16):
        k, v = struct.unpack_from("<QI", data, hbody + 16 * i)
        if k:
            key2row[k] = v

    keys = [int(k, 0) for k in a.keys]
    if a.new_vs:
        old = entity_keys(build_paths._DEFAULT_ROOT / f"plaintext-{a.new_vs}"
                          / "generated_entities.dl_bin")
        new = entity_keys(p)
        add = sorted(set(new) - set(old))
        roster = []
        for k in add:
            if k in key2row:
                hp, zs = decode_health(hm_rows[key2row[k]], zone_base)
                roster.append((k, hp, len(zs)))
        roster.sort(key=lambda t: -t[1])
        print(f"\n新增实体 {len(add)} 个，其中有 Health 的 {len(roster)} 个：")
        for k, hp, nz in roster:
            print(f"  0x{k:016X}  health={hp:>8,}  活跃区={nz:>2}")
        return 0

    for key in keys:
        print(f"\n##### 0x{key:016X}")
        idx = key2row.get(key)
        if idx is None:
            print("   (no HealthComponentData row)")
        else:
            hp, zs = decode_health(hm_rows[idx], zone_base)
            print(f"   主血量 health(+0) = {hp:,}   活跃伤害区 {len(zs)}")
            if a.zones:
                for z in zs:
                    h = "主池" if z["hp"] == -1 else f"{z['hp']:,}"
                    print(f"     zone[{z['i']:>2}] hp={h:<10} armor={z['armor']:<3} "
                          f"max={z['max_armor']:<3} durable={z['durable']:<6} "
                          f"affects_main={z['affects_main']}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

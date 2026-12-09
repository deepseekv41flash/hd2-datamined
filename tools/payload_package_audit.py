#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""payload_package_audit.py -- BUZZARD 8 条打击行载荷包审计（离线，只读）。

背景（fold #6 教训）：`D:/mod/index/all_entries.json` 只有 322,711 条 / 3,425 个包，
而全 build 是 30 bundle / 9,725 包 ⇒ 覆盖率约 35%，且 `.package` 清单资源本身不进条目索引。
**在索引里查不到包 id 不能证明包不存在**。权威判法是直接读 boot 包里的 3,759 份
`.package` 清单（`tools/boot_manifest.py`）。

用法：
    python tools/payload_package_audit.py            # 审查 8 行 +0xA8/+0xB0
    python tools/payload_package_audit.py 0x853468ecb8b2b3bd
⚠ 三个工具坑（都踩过）：
  1. `boot_manifest.py --package` 收**路径**，必须带 `0x` 前缀，否则 murmur64(路径) 出假 id。
  2. `srkit extract --package` 收**包名**，必须**不带** `0x`，否则报 not listed in bundles.nxa。
  3. `boot_manifest.py --verbose` **只打前 40 条**（`recs[:40]`）—— 拿它 grep 4,419 条的包会漏。
     本工具用 `parse_manifest()` 读全量，不做截断；要手工查大包请直接解析
     `D:/mod/out/boot-manifest/<id>/*.toc.bin`（u32 ver | u32 unk | u64 count | count×(u64 type, u64 file_id)）。
"""
from __future__ import annotations

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import boot_manifest as BM                                        # noqa: E402

OUT = r"D:\mod\out\boot-manifest\audit"

# +0xA8 = 该弹种专属载荷包；+0xB0 = 共用槽（语义未定）
ROWS = [
    ("NAPALM",  46,  0x07845048E3F5B64C, 0x9F066B7B5617D0C3),
    ("BOMB",    79,  0x853468ECB8B2B3BD, 0x36EDA77175D3B678),
    ("NUKE",    156, 0xA32D541A12C6AF80, 0xA1434C9EF57B6055),
    ("GUNPODS", 109, 0xCA0F147128F5889B, 0xBD3BF0AD3AF25798),
    ("SMOKE",   140, 0x7765BD5FA929AC5D, 0xBD3BF0AD3AF25798),
    ("GAS",     20,  0xD9E955849D8C500E, 0xBD3BF0AD3AF25798),
    ("WASP",    125, 0x20603956C12A6B3F, 0xDFC97B3A114D552A),
    ("500",     115, 0x106265968562BFAB, 0xDFC97B3A114D552A),
]
# 8 行 × 8 叶子去重后的 5 个视觉资源
P1, P2 = 0x55D2FD8EA3D8D263, 0xF3839A7B1AB60BB8
M1, M2, M3 = 0x2D4AE6FD3E95EB30, 0x089A1E29D5C3C7A0, 0xB2FBB680F246F355
LEAVES = [("particles", P1), ("particles", P2),
          ("material", M1), ("material", M2), ("material", M3)]
HOST = "9ba626afa44a3aa3"


def get_recs(sdk, game, pid):
    d = os.path.join(OUT, "%016x" % pid)
    os.makedirs(d, exist_ok=True)
    cached = [f for f in os.listdir(d) if f.lower().endswith(".toc.bin")]
    if cached:
        return BM.parse_manifest(os.path.join(d, cached[0]))
    mf = BM.extract_manifest(sdk, game, pid, HOST, d)
    return BM.parse_manifest(mf) if mf else None


def main():
    sdk = BM.find_sdk()
    game = BM.DEFAULT_GAME
    rows = ROWS
    if len(sys.argv) > 1:
        rows = [(("arg%d" % i), 0, int(a, 16), 0) for i, a in enumerate(sys.argv[1:])]
    print("权威判据 = boot 包里的 .package 清单（不是 all_entries.json）")
    print("%-8s %-5s %-18s %-7s %-6s  %s" % ("变种", "行id", "包 id", "清单", "粒子", "材质"))
    print("-" * 84)
    miss = {}
    for name, rid, pkg, pkg2 in rows:
        recs = get_recs(sdk, game, pkg)
        if recs is None:
            print("%-8s %-5d %#018x %-7s  清单取不到（包不存在或没有 .package）" % (name, rid, pkg, "-"))
            miss[name] = "no-manifest"
            continue
        have = {f for _t, f in recs}
        p_hit = sum(1 for x in (P1, P2) if x in have)
        m_hit = sum(1 for x in (M1, M2, M3) if x in have)
        print("%-8s %-5d %#018x %-7d  %d/2    %d/3" % (name, rid, pkg, len(recs), p_hit, m_hit))
    print("\n逐项（是否存在 / 类型直方图）")
    for name, rid, pkg, pkg2 in rows:
        recs = get_recs(sdk, game, pkg)
        if not recs:
            print("  %-8s %#018x  ✗ 清单取不到" % (name, pkg))
            continue
        h = BM.hist(recs)
        top = ", ".join("%s×%d" % kv for kv in sorted(h.items(), key=lambda kv: -kv[1])[:8])
        print("  %-8s %#018x  ✓ %d 条  [%s]" % (name, pkg, len(recs), top))
        for t, i in LEAVES:
            hit = any(f == i for _t2, f in recs)
            if hit:
                print("      ✓ 含 %-10s %016X" % (t, i))
    print("\n+0xB0 槽（共用）语义未定，不在本表下结论：")
    seen = []
    for name, rid, pkg, pkg2 in rows:
        if pkg2 not in seen:
            seen.append(pkg2)
            recs = get_recs(sdk, game, pkg2)
            print("  %#018x  %s" % (pkg2, "清单 %d 条" % len(recs) if recs else "✗ 不在 boot 清单表内"))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

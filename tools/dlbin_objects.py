#!/usr/bin/env python3
"""dlbin_objects.py — 把 .dl_bin 明文切成 LDLD 对象链，并判定外壳形态。

配套文档：docs/engine/DLBIN-CONTAINER-LAYOUT-26568081.md

用法：
    python tools/dlbin_objects.py <file.dl_bin> [...]        # 逐个文件报告
    python tools/dlbin_objects.py --dir <dir>                # 目录下全部 *.dl_bin
    python tools/dlbin_objects.py --list <file>              # 只列对象表

纯只读，不写任何文件。

模型（build 26568081 实测 55 个文件）：
    文件   = u32 N + N × LDLD_对象 [+ 可选尾部区]
    对象   = "LDLD" | u32 ver(=1) | u32 type_hash | u32 payload_len | u32 1 | u32 0 | payload
    对象总长 = 24 + payload_len，首尾相接

外壳形态：
    A   精确平铺            u32 N + N 对象，末对象恰收在文件尾
    A'  平铺 + 尾部区        同上，另有尾部区（其中 5 个文件的尾部恰是 N × 8）
    B   类型哈希前缀         u32 是类型哈希而非个数（u32@0 == 对象[0].type_hash）
    C   裸对象              文件从 offset 0 直接是 "LDLD"
    ?   未判定              链长 != N，或不符合以上任一形态
"""

from __future__ import annotations

import argparse
import struct
import sys
from pathlib import Path

MAGIC = b"LDLD"
HDR = 24  # 4 magic + 5 × u32


class Obj:
    __slots__ = ("off", "ver", "type_hash", "payload_len", "f10", "f14")

    def __init__(self, off, ver, type_hash, payload_len, f10, f14):
        self.off = off
        self.ver = ver
        self.type_hash = type_hash
        self.payload_len = payload_len
        self.f10 = f10
        self.f14 = f14

    @property
    def end(self) -> int:
        return self.off + HDR + self.payload_len

    @property
    def payload_off(self) -> int:
        return self.off + HDR


def walk(data: bytes, start: int, limit: int | None = None):
    """从 start 走 LDLD 对象链。limit=None 表示不限个数。返回 (objs, end)。"""
    objs: list[Obj] = []
    i = start
    while i + HDR <= len(data):
        if limit is not None and len(objs) >= limit:
            break
        if data[i : i + 4] != MAGIC:
            break
        ver, typ, pay, f10, f14 = struct.unpack_from("<IIIII", data, i + 4)
        obj = Obj(i, ver, typ, pay, f10, f14)
        if obj.end > len(data):
            break
        objs.append(obj)
        i = obj.end
    return objs, i


def classify(data: bytes):
    """返回 (shape, objs, end, note)。"""
    n = len(data)
    if n < HDR:
        return "?", [], 0, f"文件只有 {n} B，短于单个对象头"

    # C: 裸对象
    if data[:4] == MAGIC:
        objs, end = walk(data, 0)
        if end == n:
            return "C", objs, end, "文件从 offset 0 直接是 LDLD，无前导 u32"
        return "?", objs, end, f"裸对象但停在 0x{end:X}（文件 0x{n:X}）"

    if data[4:8] != MAGIC:
        return "?", [], 0, "offset 4 不是 LDLD，也不是裸对象"

    head = struct.unpack_from("<I", data, 0)[0]

    # B: 前导 u32 是类型哈希
    if head > 0xFFFFF:
        objs, end = walk(data, 4)
        if objs and head == objs[0].type_hash:
            if end == n:
                return "B", objs, end, "前导 u32 == 对象[0].type_hash（是类型，不是个数）"
            return "?", objs, end, f"形态 B 但对象链停在 0x{end:X}（文件 0x{n:X}）"
        return "?", [], 0, f"前导 u32=0x{head:08X} 既不像个数也不等于对象类型哈希"

    # A / A'  —— 注意：必须走**无限长**链再与 N 比，否则 limit=N 会让检查自我实现
    objs, end = walk(data, 4)
    if len(objs) != head:
        return "?", objs, end, f"声明 N={head}，实际链长 {len(objs)}（前缀≠链长）"
    tail = n - end
    if tail == 0:
        return "A", objs, end, "精确平铺到文件尾"
    if tail == head * 8:
        return "A'", objs, end, f"平铺 + 尾部键表 {tail} B（= N × 8）"
    return "A'", objs, end, f"平铺 + 尾部区 {tail} B（{tail / head:.2f} B/对象，非 N × 8）"


def report(path: Path, list_objs: bool) -> bool:
    data = path.read_bytes()
    shape, objs, end, note = classify(data)
    print("=" * 78)
    print(f"{path.name}   {len(data):,} B   {shape}   {note}")
    if not objs:
        return shape != "?"
    print(f"  对象 {len(objs)} 个，链结束于 0x{end:X}，尾部 {len(data) - end:,} B")
    if list_objs or len(objs) <= 12:
        print(f"  {'#':>4} {'off':>10} {'type':>12} {'payload':>11} {'end':>10}  ver f10 f14")
        for k, o in enumerate(objs):
            print(
                f"  {k:>4} 0x{o.off:08X} 0x{o.type_hash:08X} {o.payload_len:>11,} "
                f"0x{o.end:08X}  {o.ver:>3} {o.f10:>3} {o.f14:>3}"
            )
    # 自检：version / f10 / f14 一致性
    bad_ver = [o for o in objs if o.ver != 1]
    bad_f = [o for o in objs if o.f10 != 1 or o.f14 != 0]
    if bad_ver:
        print(f"  ! version != 1 的对象：{len(bad_ver)} 个（首个 @0x{bad_ver[0].off:X}）")
    if bad_f:
        print(f"  ! (f10,f14) != (1,0) 的对象：{len(bad_f)} 个（首个 @0x{bad_f[0].off:X}）")
    return shape != "?"


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="把 .dl_bin 明文切成 LDLD 对象链")
    ap.add_argument("files", nargs="*", type=Path, help="一个或多个 .dl_bin")
    ap.add_argument("--dir", type=Path, help="扫描该目录下全部 *.dl_bin")
    ap.add_argument("--list", action="store_true", help="强制列出全部对象（默认 ≤12 个才列）")
    args = ap.parse_args(argv)

    targets: list[Path] = list(args.files)
    if args.dir:
        targets += sorted(args.dir.glob("*.dl_bin"))
    if not targets:
        ap.error("没有输入文件（给路径或 --dir）")

    ok = bad = 0
    for p in targets:
        if not p.is_file():
            print(f"跳过（不存在）：{p}", file=sys.stderr)
            continue
        if report(p, args.list):
            ok += 1
        else:
            bad += 1

    if len(targets) > 1:
        print("=" * 78)
        print(f"合计 {ok + bad} 个：可解析 {ok}，未判定 {bad}")
    # 未判定不是错误退出码——本工具的报告用途就是把这些文件点名
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

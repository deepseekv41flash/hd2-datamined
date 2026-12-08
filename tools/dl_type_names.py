#!/usr/bin/env python3
"""dl_type_names.py —— 组件/枚举 type hash ↔ 名字（唯一实现，供本仓库各工具复用）。

来源
    `refs/dl-type-names.txt`（上游 `xypwn/filediver` 的 hashes/dl_type_names.txt，逐字转存）。
    零售 typelib 的字符串表被剥掉（`ns == 0`），所以名字只能来自这份外部名单。

公式（已验证）
    h = 5381
    for b in name.encode(): h = (h*33 + b) & 0xFFFFFFFF
    type_id = (h - 5381) & 0xFFFFFFFF

交叉验证：`LoadoutEntryComponentData` → `0x4F2CF417`，与本仓库历史实测逐位一致。

用法
    from dl_type_names import name_map, name_of
    names = name_map()                 # {0x4F2CF417: "LoadoutEntryComponentData", ...}
    names.get(tid, hex(tid))
"""
from __future__ import annotations

import json
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent
SRC = ROOT / "refs" / "dl-type-names.txt"
CACHE = ROOT / "refs" / "dl-type-hash-map.json"

_CACHE: dict[int, str] | None = None


def type_hash(name: str) -> int:
    value = 5381
    for byte in name.encode("utf-8"):
        value = (value * 33 + byte) & 0xFFFFFFFF
    return (value - 5381) & 0xFFFFFFFF


def _parse(path: pathlib.Path) -> dict[int, str]:
    out: dict[int, str] = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        s = line.strip()
        if not s or s.startswith("//"):
            continue
        out[type_hash(s)] = s
    return out


def name_map(refresh: bool = False) -> dict[int, str]:
    """{type_hash: name}。首次调用会读 txt；`refresh=True` 重建 json 缓存。"""
    global _CACHE
    if _CACHE is not None and not refresh:
        return _CACHE
    if CACHE.exists() and not refresh:
        try:
            raw = json.loads(CACHE.read_text(encoding="utf-8"))
            m = {int(k, 16): v for k, v in raw.get("map", raw).items()}
            if m:
                _CACHE = m
                return m
        except Exception:                                        # noqa: BLE001
            pass
    if not SRC.exists():
        _CACHE = {}
        return _CACHE
    m = _parse(SRC)
    _CACHE = m
    try:
        CACHE.write_text(json.dumps({
            "formula": "djb2: h=5381; h=(h*33+byte)&0xFFFFFFFF; id=(h-5381)&0xFFFFFFFF",
            "source": str(SRC.name),
            "count": len(m),
            "map": {f"{k:08x}": v for k, v in sorted(m.items())},
        }, indent=0, ensure_ascii=False), encoding="utf-8")
    except OSError:
        pass
    return m


def name_of(tid: int) -> str:
    return name_map().get(tid, f"0x{tid:08X}")


if __name__ == "__main__":
    m = name_map()
    print(f"type names: {len(m):,}  源 {SRC.name}  缓存 {CACHE.name}")
    for t in (0x4F2CF417, 0xB3915DE3, 0x88E4DBB1, 0x45171B68,
              0x4C981CD9, 0xF0721C2C, 0x66081072, 0x838F9D5D, 0x9D56B669):
        print(f"  0x{t:08X}  {name_of(t)}")

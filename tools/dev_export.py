#!/usr/bin/env python3
"""dev_export.py -- 给外部开发者的三份机器可读导出：表→块偏移、字段字典、名字清单。

为什么单独一个工具
    仓里的文档是给人读的（`docs/tables/TABLE-GEOMETRY-26926980.md` 之类），字段树散在
    `table_dictionary.py --json` 输出与各篇正文里；外部开发者要的是**可以直接吃进代码**的
    三张表，而且要能一键重跑（换 build 就重跑，不是手抄）。

三份产物（都落到 `exports/`）
    ① tables-map-<build>.json / .md
         每张 `generated_*.dl_bin`：明文字节 / sha256_16 / 每个 `LDLD` 块的
         **文件内偏移（块头 `at`、载荷 `payload_at`）** / 元素类型 / 步长 / 行数 / 尾块 / 行区起点。
         行区起点 = 组载荷 + 16（数组描述符两个 u64），可直接算第 N 条在第几字节。
    ② field-dictionary-<build>.json / .md
         每张表的**元素类型**逐成员：偏移 / 大小 / 类型名 / 该类型的字节大小。
         另外单列 `generated_entities` 的**全部组件块**（块类型名 → 块内元素类型 → 成员）。
    ③ names-<build>.json / .md
         我们手上的名字来源清单，逐份标 build 与覆盖度。**明确写出哪些名字我们不掌握**
         （locid 在 bundle 的 `strings` 资源里，不在 56 张表里）。

用法
    python tools/dev_export.py                 # 全部生成到 exports/
    python tools/dev_export.py --only map      # 只生成表→块偏移
    python tools/dev_export.py --only fields --only names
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

from build_paths import current_build, plaintext_root, typelib as typelib_path   # noqa: E402
from table_dictionary import Dictionary, analyse_table, load_names, scan_groups  # noqa: E402

for _s in (sys.stdout, sys.stderr):
    try:
        _s.reconfigure(encoding="utf-8", errors="replace")
    except Exception:                                        # noqa: BLE001
        pass

NAMES = ROOT / "refs" / "dl-type-names.txt"
OUT = ROOT / "exports"
DESCRIPTOR = 16
BLOCK_TYPES = ROOT / "refs" / "entity-block-types.json"


# --------------------------------------------------------------------------- helpers
def members_of(dic: Dictionary, tid: int) -> list[dict]:
    """→ [{offset,size64,type_id,type_name,type_size}]，偏移按 64 位口径（= 文件里的行内偏移）。"""
    out = []
    for m in dic.lib.members(tid):
        t = m["type_id"]
        name = dic.name(t) if t else None
        tsize = None
        if t:
            try:
                tsize = dic.lib.desc(t)[3]
            except Exception:                                # noqa: BLE001
                tsize = None
        out.append(dict(offset=m["offset64"], size=m["size64"], type_id="0x%08X" % t if t else None,
                        type_name=name, type_size=tsize))
    return out


def table_rows(dic: Dictionary, raw: bytes, name: str) -> dict:
    info = analyse_table(name, raw, dic)
    groups = []
    for g in info["group_detail"]:
        elem, stride = dic.element_of(g["type_id"])
        payload_at = g["at"] + 24
        head = g.get("from_header")
        rows = g.get("rows") or 0
        groups.append(dict(
            block_at=g["at"], payload_at=payload_at, payload=g["payload"],
            version=g["version"], wide=g["wide"],
            container=dic.name(g["type_id"]), element=dic.name(elem),
            element_type_id="0x%08X" % elem, stride=stride,
            rows=rows, tail=g.get("tail"),
            rows_from_descriptor=bool(head),
            row_base=payload_at + (DESCRIPTOR if head else 0),
            layout=g.get("layout"),
        ))
    return dict(file=name, plain=len(raw), sha256_16=hashlib.sha256(raw).hexdigest()[:16],
                groups=len(groups), rows=info["rows"], blocks=groups)


# --------------------------------------------------------------------------- ① map
def build_map(dic: Dictionary, base: pathlib.Path) -> dict:
    tables = []
    for f in sorted(base.glob("generated_*.dl_bin")):
        tables.append(table_rows(dic, f.read_bytes(), f.name))
    return dict(build=base.name.replace("plaintext-", ""), tool="tools/dev_export.py",
                note="block_at = LDLD 块头在明文里的绝对偏移；row_base = 第 0 条记录的绝对偏移",
                table_count=len(tables), tables=tables)


def render_map(doc: dict) -> str:
    out = [f"# build `{doc['build']}`：表 → 文件 → 块偏移", "",
           "> 由 `tools/dev_export.py` 生成，**别手改**。",
           "> `块头` = `LDLD` 在明文里的绝对偏移；`行区起点` = 第 0 条记录的绝对偏移，"
           "第 N 条 = 行区起点 + N × 步长。", "",
           "| 表（`.dl_bin`） | 明文字节 | 块 | 块头 | 载荷 | 元素类型 | 行 × 步长 | 行区起点 | 尾块 |",
           "|---|---:|---:|---:|---:|---|---|---:|---:|"]
    for t in doc["tables"]:
        base = t["file"].replace("generated_", "").replace(".dl_bin", "")
        for i, b in enumerate(t["blocks"]):
            out.append("| %s%s | %s | %d | %s | %s | %s | %s × %s | %s | %s |"
                       % (("`%s`" % base) if i == 0 else "",
                          "" if i == 0 else "(同一文件第 %d 块)" % (i + 1),
                          f'{t["plain"]:,}' if i == 0 else "",
                          i + 1, hex(b["block_at"]), f'{b["payload"]:,}',
                          b["element"], f'{b["rows"]:,}', b["stride"],
                          hex(b["row_base"]), f'{(b["tail"] or 0):,}'))
    out += ["", "## 两张备忘", "",
            "- `行数` 取**数组描述符**（载荷头两个 u64：`0x10` + 行数），不是拿文件长度除步长。",
            "  爆炸表就是这样：描述符写 445，长度除出来是 470。",
            "- `尾块` 不是 padding，是组内字符串 blob；**不要当空白覆盖写**。", ""]
    return "\n".join(out)


# --------------------------------------------------------------------------- ② fields
def build_fields(dic: Dictionary, base: pathlib.Path, mapdoc: dict) -> dict:
    tables = {}
    for t in mapdoc["tables"]:
        seen = {}
        for b in t["blocks"]:
            elem = b["element"]
            if elem in seen:
                continue
            tid = int(b["element_type_id"], 16)
            seen[elem] = dict(container=b["container"], stride=b["stride"],
                              members=members_of(dic, tid))
        tables[t["file"]] = seen

    blocks = []
    raw = (base / "generated_entities.dl_bin").read_bytes()
    for g in scan_groups(raw):
        try:
            ms = dic.lib.members(g["type_id"])
        except Exception:                                    # noqa: BLE001
            continue
        if len(ms) < 2:
            continue
        hm = next((m for m in ms if m["type_id"] == 0xFCDFC705), None)
        if hm is None:
            continue
        rows_m = next((m for m in ms if m is not hm and m["type_id"]), None)
        if rows_m is None:
            continue
        try:
            stride = dic.lib.desc(rows_m["type_id"])[3]
        except Exception:                                    # noqa: BLE001
            continue
        blocks.append(dict(block_type=dic.name(g["type_id"]),
                           block_type_id="0x%08X" % g["type_id"],
                           element=dic.name(rows_m["type_id"]),
                           stride=stride,
                           rows=(rows_m["size64"] // stride) if stride else None,
                           members=members_of(dic, rows_m["type_id"])))
    blocks.sort(key=lambda b: b["block_type"])
    return dict(build=mapdoc["build"], tool="tools/dev_export.py",
                note="offset 是行内偏移（64 位口径）；type_size 是该成员类型自身字节数，"
                     "为空表示 primitive（typelib 里 type_id=0，不区分 i32/f32）",
                tables=tables, entity_blocks=blocks)


def render_fields(doc: dict) -> str:
    out = [f"# build `{doc['build']}`：逐表字段偏移", "",
           "> 由 `tools/dev_export.py` 生成，**别手改**。偏移是**行内偏移**。",
           "> `primitive` = typelib 里 `type_id = 0`，**不区分 i32 / f32**（引擎把两种都当 4 字节裸槽）。", ""]
    for fname, types in sorted(doc["tables"].items()):
        base = fname.replace("generated_", "").replace(".dl_bin", "")
        for elem, t in types.items():
            out += [f"## `{base}` · {elem}（{t['stride']} B）", "",
                    "| 偏移 | 大小 | 类型 | 类型字节 |", "|---:|---:|---|---:|"]
            for m in t["members"]:
                out.append("| +%d | %d | %s | %s |"
                           % (m["offset"], m["size"], m["type_name"] or "primitive",
                              m["type_size"] if m["type_size"] is not None else ""))
            out.append("")
    out += ["# `generated_entities` 的组件块（%d 个）" % len(doc["entity_blocks"]), "",
            "> 块名 → 行内元素类型。**行步长变了就说明字段偏移要重取**，"
            "逐组件跨 build 的步长差分见 `refs/component-geometry-diff.json`。", ""]
    for b in doc["entity_blocks"]:
        out += [f"## {b['block_type']} → {b['element']}（{b['stride']} B）", "",
                "| 偏移 | 大小 | 类型 | 类型字节 |", "|---:|---:|---|---:|"]
        for m in b["members"]:
            out.append("| +%d | %d | %s | %s |"
                       % (m["offset"], m["size"], m["type_name"] or "primitive",
                          m["type_size"] if m["type_size"] is not None else ""))
        out.append("")
    return "\n".join(out)


# --------------------------------------------------------------------------- ③ names
NAME_SOURCES = [
    ("refs/stratagem-display-names.json", "战备显示名（内部名 / upper / 显示名 / 名字 locid / wiki 对照）",
     "战备 167 行全覆盖（named=167）", "旧 build，名字本身跨 build 稳定，locid 需重取"),
    ("refs/entity-locid-names.json", "实体 → 游戏内名字（EncyclopediaEntry locid）",
     "1,939 个实体有名字；新实体不在内", "build 26088801"),
    ("refs/explosion-rows.json", "爆炸行名字（旧版本指针恢复）", "424 行里 173 行有名",
     "build 25988413；现 build 行序已变，只能按内容对"),
    ("refs/weapon-keys.json", "武器实体键清单", "武器实体键（无显示名）", "—"),
    ("refs/table-row-names.json", "部分表行名（弹药/口径等，从 blob 抽）", "partial（工具自报 complete/partial）", "—"),
    ("refs/loadout-entry.json", "货架条目（type / itemId / 实体键）", "元数据，无名字", "—"),
]


def build_names(base: pathlib.Path) -> dict:
    src = []
    for rel, what, cover, caveat in NAME_SOURCES:
        p = ROOT / rel
        src.append(dict(file=rel, exists=p.is_file(),
                        bytes=p.stat().st_size if p.is_file() else 0,
                        what=what, coverage=cover, caveat=caveat))
    return dict(tool="tools/dev_export.py", sources=src,
                not_in_tables=[
                    "护甲 434 条的显示名", "被动 34 条（含 43）的显示名",
                    "武器 / 装备的显示名", "所有 locid 的字符串本体",
                ],
                why="显示名在 bundle 的 `strings` 资源里（locid → 文本），"
                    "56 张明文表只有 32 位 locid，没有文本；本仓不掌握 strings 资源，"
                    "所以这三类名字要靠 srkit 抽 `strings` 资源或社区 wiki 对照。",
                how_to_fill=[
                    "srkit 抽 `strings` 资源 → id→text，再按表里的 locid 字段 join",
                    "或按 refs/stratagem-display-names.json 的做法，用 wiki 标题做锚",
                ])


def render_names(doc: dict) -> str:
    out = ["# 名字来源清单", "", "> 由 `tools/dev_export.py` 生成。", "",
           "| 文件 | 内容 | 覆盖 | 备注 |", "|---|---|---|---|"]
    for s in doc["sources"]:
        out.append("| `%s` | %s | %s | %s |" % (s["file"], s["what"], s["coverage"], s["caveat"]))
    out += ["", "## 我们**不**掌握的名字", ""]
    out += ["- " + x for x in doc["not_in_tables"]]
    out += ["", "**为什么**：" + doc["why"], "", "**怎么补**：", ""]
    out += ["1. " + x for x in doc["how_to_fill"]]
    out.append("")
    return "\n".join(out)


# --------------------------------------------------------------------------- main
def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--only", action="append", default=[])
    ap.add_argument("--out", default=str(OUT))
    a = ap.parse_args()
    only = set(a.only) or {"map", "fields", "names"}

    build = current_build()
    base = plaintext_root()
    dic = Dictionary(pathlib.Path(typelib_path()).read_bytes(), load_names(NAMES))
    outdir = pathlib.Path(a.out)
    outdir.mkdir(parents=True, exist_ok=True)

    mapdoc = None
    if "map" in only or "fields" in only:
        mapdoc = build_map(dic, base)
    if "map" in only:
        (outdir / f"tables-map-{build}.json").write_text(
            json.dumps(mapdoc, ensure_ascii=False, indent=1), encoding="utf-8")
        (outdir / f"tables-map-{build}.md").write_text(render_map(mapdoc), encoding="utf-8")
        print("① tables-map-%s.{json,md}  %d 张表" % (build, mapdoc["table_count"]))
    if "fields" in only:
        fdoc = build_fields(dic, base, mapdoc)
        (outdir / f"field-dictionary-{build}.json").write_text(
            json.dumps(fdoc, ensure_ascii=False, indent=1), encoding="utf-8")
        (outdir / f"field-dictionary-{build}.md").write_text(render_fields(fdoc), encoding="utf-8")
        print("② field-dictionary-%s.{json,md}  %d 张表 / %d 个组件块"
              % (build, len(fdoc["tables"]), len(fdoc["entity_blocks"])))
    if "names" in only:
        ndoc = build_names(base)
        (outdir / f"names-{build}.json").write_text(
            json.dumps(ndoc, ensure_ascii=False, indent=1), encoding="utf-8")
        (outdir / f"names-{build}.md").write_text(render_names(ndoc), encoding="utf-8")
        print("③ names-%s.{json,md}  %d 份来源" % (build, len(ndoc["sources"])))
    return 0


if __name__ == "__main__":
    sys.exit(main())

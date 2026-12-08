#!/usr/bin/env python3
"""doc_refresh.py -- 给 `docs/tables/*.md` 批量打「build 复核块」，并生成本次刷新的台账。

问题
    `docs/tables/` 的文档名带 build 后缀（`-26088801.md` 等），名里的数字是**写这份文档时**的 build。
    换 build 后没人知道哪一篇还能信：有的表根本没变（24/56 张 sha256 未变），有的表连行宽都变了
    （damage 76 → 84 B 且 +44 插了一个新字段）。靠人肉记是记不住的。

做法（全部机械可复核）
    ① 每篇文档依赖哪些表：扫 `generated_*_settings.dl_bin` 之类文件名；
       再补一条——凡是提到 `*ComponentData` / 实体库的，一律加 `generated_entities`
       （所有组件都住在那张 47 MB 的实体库里，文档很少把文件名写出来）。
    ② 每张表在**当前 build** 的几何：复用 `table_geometry_now.py` 的产出（`analyse_table` 口径）。
    ③ 与上一 build 比：`refs/build.json` 的 `changed_tables` / `added` 给「已变 / 未变 / 新增」。
    ④ 把结论写成一段 5–8 行的块插在文档第一个标题之后；块用 HTML 注释定界，**重复跑只替换不叠加**。

标记口径（三态，别含糊）
    ✓ 未变     该表 sha256 与上一 build 相同 ⇒ 文档里关于这张表的**几何与行号仍然成立**
    ◆ 已变     表被动过 ⇒ 几何/行号/行 id 必须重取；文档里引用它的具体数值视为「待重验」
    ＋ 新增     本 build 才有的表

用法
    python tools/doc_refresh.py                 # 只打印台账，不写文件
    python tools/doc_refresh.py --apply         # 写回 47 篇文档 + docs/tables/BUILD-26926980-REFRESH.md
"""
from __future__ import annotations

import argparse
import datetime
import json
import pathlib
import re
import subprocess
import sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(HERE))

from build_paths import current_build, manifest                 # noqa: E402

for _s in (sys.stdout, sys.stderr):
    try:
        _s.reconfigure(encoding="utf-8", errors="replace")
    except Exception:                                           # noqa: BLE001
        pass

DOCS = ROOT / "docs" / "tables"
GEOM = ROOT / "refs" / "table-geometry-26926980.json"
COMPDIFF = ROOT / "refs" / "component-geometry-diff.json"
BEGIN = "<!-- BUILD-REFRESH:%s -->"
END = "<!-- /BUILD-REFRESH -->"

FILE_RE = re.compile(r"`?(generated_[a-z0-9_]+\.dl_bin)`?")
COMP_RE = re.compile(r"\b[A-Z][A-Za-z0-9]*(?:ComponentData|Component)\b")
ENT_HINTS = ("实体库", "generated_entities", "ENTITY-TABLE", "ComponentData")

# 文档正文里常见的"表几何"引用，抽出来做机械对照：(正则, 表, 记录哪个数字)
CLAIMS = [
    (re.compile(r"(\d[\d,]*)\s*(?:B|字节)\s*/\s*行"), None, "stride"),
    (re.compile(r"(\d[\d,]*)\s*行"), None, "rows"),
]


def human(n: int) -> str:
    return f"{n:,}"


def load_geom() -> dict:
    return {t["table"]: t for t in json.loads(GEOM.read_text(encoding="utf-8"))["tables"]}


def load_compdiff() -> dict:
    """组件名 -> {old_stride, new_stride, status}；只保留 stride 真变了的。"""
    if not COMPDIFF.is_file():
        return {}
    d = json.loads(COMPDIFF.read_text(encoding="utf-8"))
    return {r["component"]: r for r in d["components"]
            if r["component"] and r["status"] == "changed"
            and r["old_stride"] != r["new_stride"]}


def components_moved(text: str, moved: dict) -> list[str]:
    """文档里点名的组件中，stride 真的变了的那些（按出现顺序去重）。"""
    seen, out = set(), []
    for m in COMP_RE.findall(text):
        name = m[:-4] if m.endswith("Data") else m      # XxxComponentData -> XxxComponent
        key = m if m in moved else (name if name in moved else None)
        if key and key not in seen:
            seen.add(key)
            out.append(key)
    return out


def tables_of(text: str, known: set[str] | None = None) -> list[str]:
    out = {m if m.endswith(".dl_bin") else m + ".dl_bin" for m in FILE_RE.findall(text)}
    # 文档里常常只写裸表名（`projectile_settings`），按 stem 再认一遍
    if known:
        for name in known:
            stem = name.replace("generated_", "").replace(".dl_bin", "")
            if len(stem) >= 6 and stem in text:
                out.add(name)
    if any(h in text for h in ENT_HINTS) or COMP_RE.search(text):
        out.add("generated_entities.dl_bin")
    # 文档里常写 `generated_xxx_settings`（无后缀），补一次
    for m in re.findall(r"generated_[a-z0-9_]+\b", text):
        if not m.endswith(".dl_bin"):
            out.add(m + ".dl_bin")
    return sorted(out)


def geometry_line(geo: dict, changed: bool) -> str:
    if geo["table"] == "generated_entities.dl_bin":
        # 实体库不是"一行一个实体"，是 279 个组件块拼起来的，报行数会误导
        return "%d 个组件块" % geo["groups"]
    # 多组的表（damage 的 ArmorAngles + DamageSettings）要报"行最多"那组，否则报出 32 B 的小组
    types = geo.get("types") or []
    t = max(types, key=lambda x: x.get("rows") or 0) if types else {}
    shape = "%d 组" % geo["groups"]
    if t.get("rows"):
        shape += " · %s 行 × %s B" % (human(t["rows"]), t.get("stride", "?"))
        if len(types) > 1:
            shape += "（主组 %s）" % t.get("container", "")
    if geo.get("leftover_bytes"):
        shape += " · 尾块 %s B" % human(geo["leftover_bytes"])
    return shape


def build_block(doc_build: str, tabs: list[str], geom: dict, status: dict,
                prev: dict, cur: str, moved: list[str] | None = None,
                compdiff: dict | None = None) -> str:
    rows = []
    for name in tabs:
        if name not in geom:
            rows.append("| `%s` | — | — | 不在本 build 明文里 |" % name.replace(".dl_bin", ""))
            continue
        g = geom[name]
        st, extra = status.get(name, ("？", ""))
        rows.append("| `%s` | %s | %s | %s %s |"
                    % (name.replace(".dl_bin", ""), human(g["plain_size"]),
                       geometry_line(g, st == "◆"), st, extra))
    table = ("| 表 | 明文字节 | 当前几何 | 与上一 build |\n|---|---:|---|---|\n"
             + "\n".join(rows)) if rows else "（本文没有直接引用任何 `generated_*.dl_bin`）"
    n_chg = sum(1 for x in tabs if status.get(x, ("",))[0] == "◆")
    if tabs and n_chg == 0:
        verdict = ("**依赖表逐张未变** ⇒ 本文的几何、行号与字段偏移在新 build 上仍然成立，可以直接用"
                   if "generated_entities.dl_bin" not in tabs else
                   "**依赖表未变 / 实体库里本文提到的组件 stride 未变** ⇒ 本文的几何、行号与字段偏移在新 build 上仍然成立")
    else:
        verdict = ("**有 %d 张依赖表已变** ⇒ 引用这些表的几何 / 行号 / 行 id 必须按新 build 重取；"
                   "其余结论不受影响" % n_chg)
    comp_note = ""
    if moved and compdiff:
        items = ["`%s` %s → %s" % (m, compdiff[m]["old_stride"], compdiff[m]["new_stride"])
                 for m in moved]
        comp_note = ("> ★ **组件步长变了**：本文里这几个组件的字段偏移图**已失效**，要按新 stride 重取\n>\n"
                     + "\n".join("> - " + x for x in items) + "\n>\n")
    return (
        BEGIN % cur + "\n"
        f"> **build `{cur}` 复核块** · 自动生成（`tools/doc_refresh.py`），改数值请改正文不要改这里\n"
        f">\n"
        f"> 本文数值取自 **{doc_build}**。下面这些是它依赖的表，在当前 build 上的实测状态：\n"
        f">\n"
        + "\n".join("> " + line for line in table.splitlines()) + "\n"
        f">\n"
        + comp_note
        + f"> {verdict}。\n"
        f">\n"
        f"> 全库几何口径见 [`TABLE-GEOMETRY-26926980`](TABLE-GEOMETRY-26926980.md)；"
        f"逐篇状态见 [`BUILD-26926980-REFRESH`](BUILD-26926980-REFRESH.md)\n"
        + END + "\n\n")


def strip_old(text: str, cur: str) -> str:
    pat = re.compile(re.escape(BEGIN % cur) + r".*?" + re.escape(END) + r"\n*", re.S)
    return pat.sub("", text)


def insert_after_first_heading(text: str, block: str) -> str:
    lines = text.splitlines(keepends=True)
    for i, ln in enumerate(lines):
        if ln.startswith("#"):
            j = i + 1
            # 跳过紧跟的空行
            while j < len(lines) and not lines[j].strip():
                j += 1
            return "".join(lines[:j]) + block + "".join(lines[j:])
    return block + text


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--apply", action="store_true")
    ap.add_argument("--only", action="append", default=[])
    a = ap.parse_args()

    cur = current_build()
    man = manifest()
    dv = man["diff_vs_previous"]
    changed = {x["table"]: x for x in dv["changed_tables"]}
    added = set(dv["added"])
    prev = man["plaintext"]
    geom = load_geom()

    compdiff = load_compdiff()
    moved_by_doc = {}

    def status_of(name, moved):
        if name == "generated_entities.dl_bin" and not moved:
            return ("✓", "整表变了，但本文提到的组件 stride 未变")
        if name in added:
            return ("＋", "新增")
        if name in changed:
            c = changed[name]
            return ("◆", "(%s → %s)" % (human(c["old_size"]), human(c["new_size"])))
        if name in prev:
            return ("✓", "sha256 未变")
        return ("？", "")

    ledger, done = [], 0
    for f in sorted(DOCS.glob("*.md")):
        if a.only and f.name not in a.only:
            continue
        txt = f.read_text(encoding="utf-8", errors="replace")
        m = re.search(r"-(\d{8})\.md$", f.name)
        doc_build = m.group(1) if m else re.search(r"build[^\d]*(\d{8})", txt[:400]).group(1) \
            if re.search(r"build[^\d]*(\d{8})", txt[:400]) else "未知"
        if doc_build == cur:
            continue
        tabs = tables_of(txt, set(geom) | set(prev) | added)
        moved = components_moved(txt, compdiff)
        moved_by_doc[f.name] = moved
        status = {t: status_of(t, moved) for t in tabs}
        block = build_block(doc_build, tabs, geom, status, prev, cur, moved, compdiff)
        n_chg = sum(1 for t in tabs if status[t][0] == "◆")
        n_unk = sum(1 for t in tabs if status[t][0] == "？")
        ledger.append(dict(doc=f.name, doc_build=doc_build, tables=tabs,
                           changed=[t for t in tabs if status[t][0] == "◆"],
                           added=[t for t in tabs if status[t][0] == "＋"],
                           unchanged=[t for t in tabs if status[t][0] == "✓"],
                           unknown=n_unk, moved=moved))
        if a.apply:
            new = insert_after_first_heading(strip_old(txt, cur), block)
            if new != txt:
                f.write_text(new, encoding="utf-8")
                done += 1

    print("%-56s %-9s %3s %3s %3s  %s" % ("doc", "旧build", "表", "变", "未", "已变的表 / 失效组件"))
    for r in ledger:
        print("%-56s %-9s %3d %3d %3d  %s"
              % (r["doc"], r["doc_build"], len(r["tables"]), len(r["changed"]),
                 len(r["unchanged"]),
                 (", ".join(x.replace("generated_", "").replace(".dl_bin", "") for x in r["changed"])
                  + (("  ★组件:" + ",".join(r["moved"])) if r["moved"] else ""))[:78]))
    print("\n共 %d 篇旧文档；其中 %d 篇涉及已变表、%d 篇全部依赖表未变"
          % (len(ledger), sum(1 for r in ledger if r["changed"]),
             sum(1 for r in ledger if not r["changed"])))
    if a.apply:
        print("已写回 %d 篇" % done)
        write_ledger(ledger, cur)
    return 0


def write_ledger(ledger, cur):
    out = [f"# build `{cur}` 文档复核台账", "",
           "> 由 `tools/doc_refresh.py` 生成，**别手改**。",
           "> 每篇旧 build 文档的「它是从哪张表来的 / 那张表这次动没动」都在这里。", "",
           "标记：**✓ 未变**（sha256 相同，结构行号仍成立）· **◆ 已变**（几何/行号/行 id 必须重取）"
           "· **＋ 新增**", "",
           "| 文档 | 数值取自 | 依赖表 | ✓ 未变 | ◆ 已变 | 已变的表 |",
           "|---|---|---:|---:|---:|---|"]
    for r in sorted(ledger, key=lambda x: (-len(x["changed"]), x["doc"])):
        out.append("| [%s](%s) | `%s` | %d | %d | %d | %s |"
                   % (r["doc"].replace(".md", ""), r["doc"], r["doc_build"], len(r["tables"]),
                      len(r["unchanged"]), len(r["changed"]),
                      ", ".join("`%s`" % x.replace(".dl_bin", "") for x in r["changed"]) or "—"))
    out += ["", "## 怎么用这张表", "",
            "1. 只想信一份数值 ⇒ 先看它那一行的 **◆ 已变** 有没有它依赖的表；没有就可以直接用。",
            "2. **◆ 已变** 的表 ⇒ 回到正文，把行号/几何按 [`TABLE-GEOMETRY-26926980`](TABLE-GEOMETRY-26926980.md) 重取；",
            "   只改了值没改结构的表（如 `entities`），旧行号仍可用，但**行 id 可能被重排**（damage/explosion 都已发生）。",
            "3. 全库几何口径与 56 张表清单见 [`TABLE-GEOMETRY-26926980`](TABLE-GEOMETRY-26926980.md)。", ""]
    (DOCS / f"BUILD-{cur}-REFRESH.md").write_text("\n".join(out), encoding="utf-8")
    print("→ docs/tables/BUILD-%s-REFRESH.md" % cur)


if __name__ == "__main__":
    sys.exit(main())

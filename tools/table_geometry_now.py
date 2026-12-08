#!/usr/bin/env python3
"""table_geometry_now.py -- 当前 build 每张明文表的容器几何（组 / 元素类型 / 步长 / 行数 / 尾块）。

为什么不复用 table_dictionary.py 的 CLI
    `table_dictionary.py` 的入口要 `--sk` + 游戏目录：它负责**解密**再解析。
    我们的工作流里明文早就在 `refs/dlbin/plaintext-<build>/` 缓存好了（`build_paths.py` 是单一事实源），
    刷新文档时只需要"当前 build 的几何"这一件事，不该为它再挂一把密钥。
    ⇒ 本工具**复用它的 `analyse_table`**（几何口径零漂移），只补一个 sha256 和批量遍历。

与 `refs/table-geometry.json` 的分工
    table-geometry.json          build 25988413 的旧基线，`build_geometry_diff.py` 拿它做旧→新对照，**不要动**
    table-geometry-<build>.json  本工具产出，当前 build 自身几何，给文档刷新与门禁用

几何口径（全部来自 table_dictionary，已验证）
    明文 = u32 组数 + N × `LDLD` 组头(24) + 各组载荷
    组载荷 = 数组描述符(16) + rows × stride + 尾块；描述符 = u64 0x10 + u64 行数
    stride 取**元素类型**大小（不是容器类型大小）：ExplosionSettings 容器只有 16 B，
    真正一行是 ExplosionInfo 的 152 B —— 直接拿容器大小当步长会算出 "445 行 / tail 64384" 这种假象。
    **行数以描述符为准**，不拿总长除步长（爆炸表：文件长除出 470 行，描述符写 445）。
    尾块不是 padding：它是组内字符串 blob（行首 u64 指进去），所以 `rows_exact` 只表示"零尾块"。

用法
    python tools/table_geometry_now.py --out refs/table-geometry-26926980.json
    python tools/table_geometry_now.py --table generated_explosion_settings --verbose
"""
from __future__ import annotations

import argparse
import hashlib
import json
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(HERE))

from build_paths import plaintext_root, typelib as typelib_path   # noqa: E402
from table_dictionary import Dictionary, analyse_table, load_names  # noqa: E402

for _s in (sys.stdout, sys.stderr):
    try:
        _s.reconfigure(encoding="utf-8", errors="replace")
    except Exception:                                             # noqa: BLE001
        pass

NAMES = ROOT / "refs" / "dl-type-names.txt"


def render_md(doc: dict) -> str:
    tot = sum(t["plain_size"] for t in doc["tables"])
    rows = sum(t["rows"] for t in doc["tables"])
    out = [f"# build `{doc['build']}` 明文表几何（56 张）", "",
           "> 由 `tools/table_geometry_now.py --md` 生成，**别手改**。"
           f"明文总量 {tot:,} B，元素行合计约 {rows:,}。", "",
           "> 几何口径：明文 = u32 组数 + N × `LDLD` 组头(24) + 各组载荷；"
           "组载荷 = 数组描述符(16) + rows × stride + 尾块。",
           "> **stride 取元素类型大小**（容器类型不是一行）；**行数以描述符为准**；"
           "尾块是组内字符串 blob，不是 padding。", "",
           "| 表 | 明文字节 | 组 | 主类型 | 元素 | 行 × 步长 | 尾块 | 行数来源 |",
           "|---|---:|---:|---|---|---|---:|---|"]
    for t in sorted(doc["tables"], key=lambda x: x["table"]):
        ty = t["types"][0] if t["types"] else {}
        shape = ("%s × %s" % (f'{ty["rows"]:,}', f'{ty["stride"]} B')) if ty.get("stride") else "—"
        out.append("| `%s` | %s | %d | %s | %s | %s | %s | %s |"
                   % (t["table"].replace("generated_", "").replace(".dl_bin", ""),
                      f'{t["plain_size"]:,}', t["groups"], ty.get("container", "—"),
                      ty.get("element", "—"), shape,
                      f'{t.get("leftover_bytes", 0):,}', "描述符" if t["rows_exact"] else "按载荷除"))
    out += ["", "## 怎么用", "",
            "1. 要一张表的行/N 行第几条 ⇒ 用这张表的 `组` 与 `行 × 步长`；行偏移 = 组载荷起点 + 16 + i×stride。",
            "2. `行数来源 = 描述符` 的行数才是文件自己声明的（爆炸表就是 445，不是拿长度除出来的 470）；"
            "   带尾块的表，尾块是组内字符串 blob，**别当 padding 覆盖写**。",
            "3. 逐条 doc 的依赖与失效判定见 [`BUILD-%s-REFRESH`](BUILD-%s-REFRESH.md)。"
            % (doc["build"], doc["build"]), ""]
    return "\n".join(out)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--plaintext", default=None)
    ap.add_argument("--out", default=None)
    ap.add_argument("--table", action="append", default=[])
    ap.add_argument("--verbose", action="store_true")
    ap.add_argument("--md", default=None, help="同时产出给人看的 Markdown")
    a = ap.parse_args()

    base = pathlib.Path(a.plaintext) if a.plaintext else plaintext_root()
    dic = Dictionary(pathlib.Path(typelib_path()).read_bytes(), load_names(NAMES))
    wanted = {t if t.endswith(".dl_bin") else t + ".dl_bin" for t in a.table}

    tables = []
    for f in sorted(base.glob("generated_*.dl_bin")):
        if wanted and f.name not in wanted:
            continue
        raw = f.read_bytes()
        info = analyse_table(f.name, raw, dic)
        info["sha256_16"] = hashlib.sha256(raw).hexdigest()[:16]
        tables.append(info)
        if a.verbose:
            t = info["types"][0] if info["types"] else {}
            print("%-52s %9d B  %2d 组  %6d 行  %-14s %s"
                  % (f.name, info["plain_size"], info["groups"], info["rows"],
                     t.get("container", "?"), t.get("stride", "?")))

    doc = dict(build=base.name.replace("plaintext-", ""), source=str(base),
               tool="tools/table_geometry_now.py",
               note="geometry only; field trees via table_dictionary.py --json",
               table_count=len(tables), tables=tables)
    if a.md:
        pathlib.Path(a.md).write_text(render_md(doc), encoding="utf-8")
        print("→ %s" % a.md)
    if a.out:
        pathlib.Path(a.out).write_text(json.dumps(doc, ensure_ascii=False, indent=1),
                                       encoding="utf-8")
        print("→ %s  (%d 张)" % (a.out, len(tables)))
    else:
        print(json.dumps(doc, ensure_ascii=False, indent=1)[:1500])
    return 0


if __name__ == "__main__":
    sys.exit(main())

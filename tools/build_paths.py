#!/usr/bin/env python3
"""build_paths.py —— 明文 `generated_*.dl_bin` 目录的**单一事实源**。

为什么需要
    本仓库有 38 个工具把 `plaintext-26251122` 写死在文件顶部。每换一次 build 就要全库改一遍，
    而且漏改的工具会**静默读到旧表**（文件存在、结构也对，只是内容过期）—— 这种错误不会报错。

约定
    * `refs/build.json` 记录当前 build 与各表 sha256（由 `tools/build_manifest.py` 生成）；
    * 工具用 `from build_paths import plain, typelib` 取路径，**不再写死**；
    * 想跑历史 build：设环境变量 `HD2_PLAINTEXT=D:\\mod\\refs\\dlbin\\plaintext-26568081`；
    * 想临时指定：`HD2_PLAINTEXT=/path/to/dir`。

用法
    from build_paths import plain, typelib, CURRENT_BUILD
    data = plain("generated_damage_settings").read_bytes()
    lib  = open(typelib(), "rb").read()
"""
from __future__ import annotations

import json
import os
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent
MANIFEST = ROOT / "refs" / "build.json"

# 解密产物默认位置（本机私有；仓库里只放各表的副本在 tables/）
_DEFAULT_ROOT = pathlib.Path(r"D:\mod\refs\dlbin")


def manifest() -> dict:
    if MANIFEST.exists():
        try:
            return json.loads(MANIFEST.read_text(encoding="utf-8"))
        except Exception:                                          # noqa: BLE001
            return {}
    return {}


def current_build() -> str:
    env = os.environ.get("HD2_BUILD")
    if env:
        return env
    return str(manifest().get("build", "unknown"))


CURRENT_BUILD = current_build()


def plaintext_root() -> pathlib.Path:
    """明文目录。优先环境变量，其次 refs/build.json 的 build 号。"""
    env = os.environ.get("HD2_PLAINTEXT")
    if env:
        return pathlib.Path(env)
    b = CURRENT_BUILD
    if b and b != "unknown":
        cand = _DEFAULT_ROOT / f"plaintext-{b}"
        if cand.is_dir():
            return cand
    # 退一步：挑 plaintext-* 里 build 号最大的那个，并在 stderr 说明
    cands = sorted(_DEFAULT_ROOT.glob("plaintext-*"))
    cands = [c for c in cands if c.name.split("-", 1)[-1].isdigit()]
    if cands:
        import sys
        print(f"[build_paths] refs/build.json 未就绪，回退到 {cands[-1].name}",
              file=sys.stderr)
        return cands[-1]
    raise RuntimeError("找不到任何 plaintext-* 目录；设 HD2_PLAINTEXT 指定")


def plain(name: str) -> pathlib.Path:
    """`plain("generated_damage_settings")` → 明文 .dl_bin 路径（也接受带后缀）。"""
    if not name.endswith(".dl_bin"):
        name = name + ".dl_bin"
    return plaintext_file(name)


def plaintext_file(relpath: str) -> pathlib.Path:
    """明文目录下的任意文件（不改扩展名）。`plaintext_file("dl_library.dl_typelib")`。"""
    p = plaintext_root() / relpath
    if not p.exists():
        raise FileNotFoundError(f"{p} 不存在（当前 build = {CURRENT_BUILD}）")
    return p


def typelib() -> pathlib.Path:
    p = plaintext_root() / "dl_library.dl_typelib"
    if not p.exists():
        raise FileNotFoundError(f"{p} 不存在（当前 build = {CURRENT_BUILD}）")
    return p


def repo_table(name: str) -> pathlib.Path:
    """仓库内 `tables/` 的副本（体积小、随仓库分发，供不开本机明文的人用）。"""
    if not name.endswith(".dl_bin"):
        name = name + ".dl_bin"
    return ROOT / "tables" / name


if __name__ == "__main__":                                        # 自检
    print(f"CURRENT_BUILD = {CURRENT_BUILD}")
    print(f"plaintext_root = {plaintext_root()}")
    print(f"typelib        = {typelib()}  ({typelib().stat().st_size:,} B)")
    for t in ("generated_damage_settings", "generated_projectile_settings",
              "generated_stratagem_settings", "generated_beam_settings"):
        try:
            p = plain(t)
            print(f"  {t:<40} {p.stat().st_size:>10,} B")
        except FileNotFoundError as e:
            print(f"  {t:<40} 缺: {e}")

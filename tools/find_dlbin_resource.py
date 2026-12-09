#!/usr/bin/env python3
"""find_dlbin_resource.py — locate a `generated_*.dl_bin` resource inside a game package.

Why
    To ship an edited table as a `.patch_N` overlay we need the resource's
    (type_id, file_id) pair, i.e. exactly what the toc entry carries.  The
    package carries no path names, so we identify the entry empirically:
    a sealed dl_bin is `epk(32) || tag(16) || cipher`, so its size is
    `len(plaintext) + 48`, and the keystream is fixed — we can decrypt and
    compare byte for byte.

Usage
    python tools/find_dlbin_resource.py generated_stratagem_settings
    python tools/find_dlbin_resource.py --package 9ba626afa44a3aa3 generated_damage_settings
"""
from __future__ import annotations

import argparse
import os
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))

SDK_CANDIDATES = [os.environ.get("HD2SDK", ""), r"C:\Users\Admin\HD2SDK-CommunityEdition"]
for _r in SDK_CANDIDATES:
    if _r and os.path.isfile(os.path.join(_r, "srkit", "__init__.py")):
        sys.path.insert(0, _r)
        break
else:
    raise SystemExit("find_dlbin_resource: cannot find the HD2SDK checkout (set HD2SDK=<path>)")

from srkit.container.repo import Repository                      # noqa: E402

GAME = r"D:/SteamLibrary/steamapps/common/Helldivers 2/data"
PLAIN = pathlib.Path(r"D:\mod\refs\dlbin\plaintext-26926980")
MATERIAL = pathlib.Path(r"D:\mod\refs\dlbin\material")
BASE = "9ba626afa44a3aa3"


def xor(a: bytes, b: bytes) -> bytes:
    return bytes(x ^ y for x, y in zip(a, b))


def main(argv):
    ap = argparse.ArgumentParser()
    ap.add_argument("table", help="table stem, e.g. generated_stratagem_settings")
    ap.add_argument("--package", default=BASE)
    ap.add_argument("--game", default=GAME)
    a = ap.parse_args(argv)

    plain = (PLAIN / f"{a.table}.dl_bin").read_bytes()
    ks = (MATERIAL / "keystream.bin").read_bytes()[32:]
    print(f"plaintext {len(plain):,} B  -> expecting a sealed entry of {len(plain) + 48:,} B")

    repo = Repository.open(a.game)
    pkg = repo.load_package(a.package)
    print(f"package {a.package}: {len(pkg.entries):,} entries")

    found = []
    for e in pkg.entries:
        blob = bytes(e.toc_data)
        if len(blob) != len(plain) + 48:
            continue
        if blob[:32] != (MATERIAL / "epk.bin").read_bytes():
            continue
        if xor(blob[48:], ks[:len(plain)]) == plain:
            found.append(e)

    if not found:
        print("✗ no entry decrypts to that plaintext (size+epk filtered first)")
        return 1
    for e in found:
        print(f"\n✓ MATCH  file_id = 0x{e.file_id:016x}   type_id = 0x{e.type_id:016x}")
    if len(found) > 1:
        print(f"\n⚠ {len(found)} matches — need a tie-breaker")
        return 2
    e = found[0]
    print(f"""
# spec to ship this resource as an overlay
[{{"type": "{e.type_id:016x}", "id": "0x{e.file_id:016x}", "file": "<sealed.dl_bin>"}}]""")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

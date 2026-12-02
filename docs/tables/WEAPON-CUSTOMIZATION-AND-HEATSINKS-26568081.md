# Weapon Customization Catalogue & Laser Heatsinks — build 26568081

**Status**: heat parameters for all three laser heatsinks ✅ **resolved** (this supersedes the
2026-12-02 correction that called them unverified).
**Displayed FIRE LIMIT resolved**: Standard 4 / **Extended 7** / Rapid 2, from
`ceil(capacity / heat_per_second)`. `+0x54` is a per-weapon authored value, **not** the display —
see §6 for the counterexamples and the ordering argument that settles it.
**Tables**: `generated_weapon_customization_settings.dl_bin`, `generated_entity_deltas.dl_bin`
**Subject weapon**: `LAS-22 SHEAR`, `mixId32 = 2112173638` (`0x7DE53646`)

---

## 1. What this adds

Two things were previously impossible:

1. **Naming a part id.** `slots[i]` in `/api/Progression/Items/Customize/v2` is a 32-bit hash.
   Without the catalogue you cannot tell what a player is wearing, and you cannot design an
   experiment that varies one part. §2–§3 fix that.
2. **Reading a heatsink's real parameters.** The heat values live in `entity_deltas`, whose
   container is not a normal multi-group table and whose records are a field-write list.
   §4–§5 decode it.

---

## 2. Catalogue layout

| item | value |
|---|---|
| file | `generated_weapon_customization_settings.dl_bin` (30,824 B) |
| root type | `0x1E604234` = `WeaponCustomizationSettings` (`djb2(name, seed=5381)`) |
| wrapper | one member, off 0, size 16, type `0xE56D4F6B` = `Array<record>` |
| record | `0xE56D4F6B`, **stride 88**, 11 members |
| groups | 9, **252 records**, 233 named |

```
container : N groups, 24-byte header + payload   (parse as LDLD groups)
payload   : +0x00 u64 = 0x10        record-array offset inside payload
            +0x08 u64 = count
record[i] : payload + 0x10 + i*88
  +0x08 u32   **option id**   <- the value used in slots[i]
  +0x0C u32   } three sibling hashes (family grouping; many records share them)
  +0x10 u32   }
  +0x14 u32   }
  +0x30 u64   name offset, relative to payload start
  +0x38 u64   name count (always 1 so far)
name entry: u32 tag, then NUL-terminated ASCII
```

### 2.1 Two traps

- **The option id is at record `+8`, not `+0`.** Treating the id position as the row start
  shifts every read by 8 bytes and the whole table looks like noise.
  Self-check: `(slot_id_offset − data_start) % 88 == 8`.
- **The name entry's leading u32 is NOT constant.** Group 3 uses `05 00 00 00`, other groups
  use `04 00 00 00`. Requiring `== 5` silently resolves only 57 of 252 records and leaves the
  other 195 blank — which is exactly the kind of "no names here" false negative that makes a
  decoded table look undecodable. Skip 4 bytes; only assert "printable ASCII, NUL-terminated".

### 2.2 Group semantics (inferred from names)

| group | count | meaning | example |
|---|---|---|---|
| 0 | 97 | ammo / bullet type | `PISTOL-SMG 9x20mm. FULL METAL JACKET` |
| 3 | 57 | magazine / heatsink | `Rifle 5,5x50mm. Drum`, `Laser Heatsink (Blaster). Standard` |
| 4 | 36 | laser core (beam type) | `Laser. Blaster Standard`, `Laser. Blaster Focus` |
| 5 | 21 | optic | `TUBE REDDOT 2x LEGACY` |
| 8 | 19 | flashlight / misc | `Flashlight` |
| 6 | 12 | paint | `Helldiver Classic Solid` |

**Cross-check that the decode is right**: `slots[4]` resolves to a magazine/heatsink name on
all 54 equipped weapons in a real capture. Slot index → catalogue group is consistent.

---

## 3. LAS-22's loadout

Real capture (`items` = 74):

| `slots[i]` | id | name |
|---|---|---|
| 0 | 3651359518 | `Flashlight` |
| 1 | 841650739 | `TUBE REDDOT 2x LEGACY` |
| 2 | 2163992125 | `Helldiver Classic Solid` |
| 3 | 3596468569 | **`Laser. Blaster Standard`** |
| 4 | 1393691251 | **`Laser Heatsink (Blaster). Standard`** |
| 5–7 | 0 | empty |

`modes = [0,2,2,0]`, `activeIndex = 0`.

### 3.1 Laser heatsink families

| family | Standard | Improved Heatcapacity / **Extended** | Improved Cooldown / **Rapid** |
|---|---|---|---|
| `Laser Heatsink. Medium` | 1329537565 | 4090552121 | 4191776064 |
| `Laser Heatsink (Charge)` | 2272725875 | **1450370231 (Extended)** | **1023838150 (Rapid)** |
| `Laser Heatsink (Blaster)` | **1393691251** | **968619308** | 2276900410 |

> Duplicate ids exist for the same display name (`Medium` has a second set;
> `(Charge).Extended` also appears as `292456975`). **Do not test equality by name.**

### 3.2 Heat-sink family is NOT locked to the laser core
`generated_entities` stores default loadouts as `(1-based slot, option id)` pairs:

```
@0x1B2B224   slot4 = Laser. Blaster Focus      slot5 = HS(Blaster). ImpHeat
@0x1B2660C   slot4 = Laser. Blaster Standard   slot5 = HS(Charge).  Extended
```

The `@0x1B2660C` preset carries flashlight `3651359518` + optic `841650739` + paint `2163992125`
— a triple that matches **exactly one of the 74 weapons: `mixId 2112173638` (LAS-22)**.
⇒ `Laser. Blaster Standard` + `(Charge). Extended Heatsink` is a real, table-authored
combination for LAS-22. `(Blaster)` / `(Charge)` / `(Medium)` is a naming convention,
not a hard constraint.

---

## 4. `entity_deltas` container

`generated_entity_deltas.dl_bin` (352,345 B) is **not** a normal multi-group container:

```
+0x00  u32   0x683E604F       4-byte prelude (same value as the root type id)
+0x04  "LDLD"
+0x08  u32   1                version
+0x0C  u32   0x683E604F       root type
+0x10  u32   0x5603D          payload size
+0x1C                         payload starts
```

`parse_ldld()` on this file **fails** (it reads the prelude as a group count). Skip 4 bytes first.

Root type `0x683E604F` = 4 arrays + 1:

| member | off | element type | elem size | count | data | stride check |
|---|---|---|---|---|---|---|
| arr0 | 0x00 | `0x4AEE4D43` | 16 | 1024 | 0x6C | 16384/1024 = 16 ✓ |
| arr1 | 0x10 | `0x65984B18` = `EntityDeltaSettings` | 8 | 1144 | 0x406C | 9152/1144 = 8 ✓ |
| arr2 | 0x20 | `0x9A66FB2E` | 12 | 1038 | 0x642C | 12456/1038 = 12 ✓ |
| arr3 | 0x30 | `0x5D407DF3` | 12 | 6119 | 0x94D4 | ≈12 ✓ |
| arr4 | 0x40 | raw byte stream | 1 | 240817 | 0x1B3A8 | reaches EOF exactly |

### 4.1 `arr3` is a field-write list — the key

```
arr3[i] = { u32 field_offset, u32 size (=4), u32 blob_offset }
value   = dword at arr4_start + blob_offset
```

⇒ `field_offset` is the **true offset inside the target component**. No more guessing field
order from a flat float dump — which is how the wrong `{A1, A2, f1..f6}` ordering got into
earlier notes.

⚠️ `arr3` does **not** record which component a write targets. A single delta may write
several components, so a given `field_offset` is only meaningful together with the delta it
belongs to.

---

## 5. The three laser heatsink parameter sets

| offset | field | Standard | Extended | Rapid |
|---|---|---|---|---|
| `+0x54` | *tracks spare count* (see §6) | 4 | 3 | 7 |
| `+0x58` | spare A | 6 | 5 | 9 |
| `+0x5C` | spare B | 6 | 5 | 9 |
| `+0x78` | **`heat.heat_per_second`** | **25.0** | **14.5** | **50.0** |
| `+0x80` | **`heat.cool_per_second`** | 15.0 | **7.5** | 15.0 |
| `+0x8C` | constant 2.0 | 2.0 | 2.0 | 2.0 |
| `+0x94` | constant 100.0 | 100.0 | 100.0 | 100.0 |
| `+0x98` | unknown | 300.0 | 300.0 | 200.0 |
| `+0x9C` | unknown | 100.0 | 500.0 | 50.0 |
| `+0x248` | `OverheatAbility` | 2877 | not written | 2878 |

**Assignment is anchored, not assumed.** A read-only dump of the live component with the
Standard heatsink installed gave `+0x54=4`, `+0x58/+0x5C=6/6`, `+0x78=25.0`, `+0x80=15.0`,
`+0x248=2877` — the Standard column matches on **five** fields.

### 5.1 Runtime has two copies of the row
The `WeaponHeatComponent` table is 592 B/row inside a ~45 MiB `MEM_PRIVATE` region; the *same*
weapon also has a single-row heap copy. They differ in exactly one field:

| copy | `+0x78` |
|---|---|
| 45 MiB read-only table | **30.0** |
| 64 KiB heap copy (RW) | **25.0** = the delta value |

⇒ **the table copy holds the un-applied base value; the heap copy holds the applied value.**
Note `ceil(100/30) = 4` and `ceil(100/25) = 4` — identical, so this never shows up on the
stats panel. That is why the duplicate went unnoticed for a long time.

---

## 6. `+0x54` is a per-weapon authored value — NOT the displayed fire limit

### 6.1 The recompute model is refuted
31 contiguous rows (stride 592, ability 2860..2901 sweep, `row_score >= 6`) were enumerated from
the live table. Of the rows where the test is even defined (non-empty slot, `+0x78 > 0`), only
**1 of 5** satisfies `+0x54 == ceil(+0x7C / +0x78)` — and that one row is LAS-22 itself. The rest
are flat counterexamples:

| ability | `+0x54` | `+0x78` | `ceil(0x7C/0x78)` | delta |
|---|---|---|---|---|
| 2872 | 3 | 12.5 | 8 | −5 |
| 2876 | 3 | 15.0 | 7 | −4 |
| 2879 | 2 | 8.0 | 13 | −11 |
| 2884 | 0 | 8.0 | 13 | −13 |

Two rows with the *same* `+0x78 = 8.0` carry `+0x54` = 2 and 0, so `+0x54` is not a function of
`+0x78` at all. `+0x7C` is 100.0 on every row but the empty slot, so it is not the discriminator
either. 12 rows have `+0x78 == 0` (test undefined).

### 6.2 Why it still cannot be the display: the ordering argument
This needs no knowledge of engine internals, only the meaning of the part names.

| heatsink | `heat/s` | `+0x54` | `ceil(100/heat/s)` |
|---|---|---|---|
| Extended | 14.5 | 3 | **7** |
| Standard | 25.0 | 4 | **4** |
| Rapid | 50.0 | 7 | **2** |

`+0x54` rises with `heat/s` (3 → 4 → 7). A "fire limit" must fall as the weapon heats faster.
Reading the panel off `+0x54` would say Rapid (7) out-lasts Extended (3) — the exact opposite of
what the two heatsinks are named for, and of the fact that Rapid carries **more** spares (9 vs 6)
because it burns through them faster.

⇒ the displayed value is `ceil(capacity / heat_per_second)`.

### 6.3 The coincidence that hid this, three times over
LAS-22's row has `+0x54 = 4`, `ceil(100/30) = 4`, and `ceil(100/25) = 4` — all three agree.
Every "verification" against the panel's `004` therefore passes whichever model you already hold.
A second coincidence, `+0x54 == spares − 2` on exactly the three laser heatsinks, was tempting but
dies on the same 31-row sweep: it fails on 2872 (3 vs 4−2), 2876 (3 vs 3−2) and 2879 (2 vs 2−2).

---

## 7. FIRE LIMIT

```
FIRE LIMIT = ceil(heat.capacity / heat.heat_per_second)
```

| heatsink | capacity | heat/s | **FIRE LIMIT** |
|---|---|---|---|
| Standard | 100 | 25.0 | **4** |
| **Extended** | 100 | **14.5** | **7** |
| Rapid | 100 | 50.0 | **2** |

**Extended is a high-sustain, low-cooling, fewer-spares trade**: overheats 1.7× slower,
cools at half rate, and carries one fewer spare. Rapid goes the other way on every axis.

---

## 8. Corrections to the earlier public doc

### 8.1 The option table was off by one record
`docs/cases/LAS22-SHEAR-DATA-26568081.md` listed heatsink options at byte positions
`0x4100 / 0x4158 / 0x41B0` labelled Standard / Extended / Rapid. Those positions are where the
**ids** sit (`record_start + 8`), and the table started one record late. What is actually at each
position:

| doc said | id at that position | actual name |
|---|---|---|
| Standard `0x4100` | 1450370231 | `Laser Heatsink (Charge). Extended Heatsink` |
| Extended `0x4158` | 1023838150 | `Laser Heatsink (Charge). Rapid Heatsink` |
| Rapid `0x41B0` | 1393691251 | `Laser Heatsink (Blaster). Standard` |

⇒ every label in that table is one option off, and **`0x5672E4B7 = Standard Heatsink` is wrong —
it is `Extended`.**

### 8.2 What stands and what falls

| claim in the earlier doc | verdict |
|---|---|
| three heat blocks with (5, 14.5, 7.5, 2, 100, 300, 500) / (9, 50, …) / (6, 25, …) | ✅ correct |
| `@0x2AD45` (5 / 14.5) does not match Standard | ✅ correct — it is the third configuration |
| ability 2877 / 2878 are generic overheat abilities, not LAS-22-specific | ✅ plausible, not refuted |
| option ids ↔ names (§8.1 table) | ❌ shifted by one record |
| `0x5672E4B7 = Standard Heatsink` | ❌ it is Extended |
| "Extended also shows 004" | ⚠️ unreliable, see §7.1 |

---

## 8. Method note: delivery ≠ effect

A response-side injection into `/api/Progression/Items/Customize/v2` was used to try to install
the Extended heatsink on a live client. It was **delivered** and **not applied**. Accepting an
experiment as successful requires three checks, and the third is the one usually skipped:

1. server/proxy log shows the plan applied to the mixId;
2. the **actual response body sent to the client** contains a complete, non-empty `slots`
   array with `customizations[i].index == activeIndex`;
3. **the runtime component actually changed** — read it back from process memory.

In this case 1 and 2 passed while 3 failed: the row was byte-identical before and after.
Root cause: LAS-22 is not shop-listed and shows `CANNOT EDIT`; the client ignores the account's
`customize` record for weapons that have no customization entry and uses the weapon-definition
default instead.

⇒ A stats panel reading is faithful to the runtime. When the panel does not move, check the
runtime first — "the UI ignores customization" is a weaker hypothesis and was the wrong one here.

---

## 9. Reproduction

```python
import struct, sys
sys.path.insert(0, 'tools')
from dlbin_seal import parse_ldld

# --- option id -> name ---
b = open('generated_weapon_customization_settings.dl_bin','rb').read()
for g in parse_ldld(b):
    base = g['payload_offset']
    at, count = struct.unpack_from('<QQ', b, base)
    for i in range(count):
        off = base + at + i*88
        oid = struct.unpack_from('<I', b, off + 0x08)[0]
        name_at = struct.unpack_from('<Q', b, off + 0x30)[0]
        start = base + name_at + 4                 # +4 skips the per-group tag word
        end = b.find(b'\x00', start)
        print(i, oid, b[start:end].decode('ascii', 'replace'))

# --- heat writes ---
d = open('generated_entity_deltas.dl_bin','rb').read()
BLOB, A3, S3, N3 = 0x1B3A8, 0x94D4, 12, 6119
for i in range(N3):
    fo, sz, bo = struct.unpack_from('<3I', d, A3 + i*S3)
    if fo in (0x54, 0x58, 0x5C, 0x78, 0x80):
        raw = struct.unpack_from('<I', d, BLOB + bo)[0]
        print(i, hex(fo), raw, struct.unpack_from('<f', d, BLOB + bo)[0])
```

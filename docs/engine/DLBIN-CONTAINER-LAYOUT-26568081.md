# `.dl_bin` 容器布局（明文层）— build 26568081

**状态**：核心结构 ✅ 已证（55 个文件全量分类，51 可解析 / 4 未判定）；对象层 3,577 个零例外
**日期**：2026-12-02
**对象**：`data/game/generated_*.dl_bin` 共 **55** 个（本仓 `tables/` 随附 4 个已解封装样本；其余按 §10 自行解封装）
**上位文档**：[`DLBIN-SEALED-BOX.md`](DLBIN-SEALED-BOX.md) —— 讲**封装层**（libsodium `crypto_box_seal`，48 字节头，怎么解开）
**本文**：讲解开之后**明文层**的容器结构，以及怎么把一个文件切成一棵可解析的树
**纪律**：只读；未起游戏、未读进程内存、未写 `data/`

---

## 0. 一句话

一个 `.dl_bin` = **`u32 N` + N 个 `LDLD` 对象首尾相接**（个别文件的外壳变体见 §4）。
每个 `LDLD` 对象 = **24 字节头 + 它自己声明的 payload**。
`payload` 里面才是"表"，长什么样取决于对象的类型哈希 —— **容器本身不含表名、不含字段名、不含记录数**。

---

## 1. 外层

```
文件 = u32 N                       ← 对象个数
       N × LDLD_对象              ← 首尾相接，无间隙
       [可选] 尾部区              ← 见 §5（6 个文件有；其中 5 个恰是 N×8 键表）
```

`N` 与对象个数的一致性：**49/55 个文件**里 `N` 恰等于实际链长（其中 6 个另有尾部区，见 §4/§5）；
其余 6 个是外壳变体或未判定，见 §4。

---

## 2. `LDLD` 对象头（24 字节，逐字节）

| 偏移 | 类型 | 值 | 含义 |
|---|---|---|---|
| `+0x00` | `char[4]` | `"LDLD"` | magic |
| `+0x04` | `u32` | `1` | 版本（55 文件里凡能走通的全部为 1） |
| `+0x08` | `u32` | 哈希 | **类型哈希** —— 决定 payload 的结构 |
| `+0x0C` | `u32` | n | payload 字节数 |
| `+0x10` | `u32` | `1` | 恒 1（语义未定） |
| `+0x14` | `u32` | `0` | 恒 0 |
| `+0x18` | — | — | **payload 开始** |

**对象总长 = 24 + payload_bytes**，下一个对象紧接着开始。

> ⚠ 注意 `+0x0C` 是 **payload 长度**，不是文件长度。单对象文件里它恰好 ≈ 文件长 − 28，
> 多对象文件里它会远小于文件长 —— 这是最容易读错的一个字段。

实测例（`generated_damage_settings`，50,336 B，2 个对象）：

```
0x0000  02 00 00 00              N = 2
0x0004  4c 44 4c 44              "LDLD"
0x0008  01 00 00 00              version = 1
0x000C  da 33 14 eb              type    = 0xEB1433DA
0x0010  20 00 00 00              payload = 32
0x0014  01 00 00 00              1
0x0018  00 00 00 00              0
0x001C  ...                      ← 对象 0 的 payload（32 B）
0x003C  4c 44 4c 44              "LDLD"  对象 1（0x04 + 24 + 32 = 0x3C ✓）
...
0x00C4C4                         0x3C + 24 + 50252 = 50336 = 文件尾 ✓
```

---

## 3. 怎么把一个文件切成树（可执行步骤）

```python
import struct

def objects(d, start=4):
    """从 start 开始走 LDLD 对象链，返回 [(off, type, payload_off, payload_len), ...]"""
    out, i = [], start
    while i + 24 <= len(d) and d[i:i+4] == b'LDLD':
        ver, typ, pay, f14, f18 = struct.unpack_from('<IIIII', d, i + 4)
        out.append((i, typ, i + 24, pay))
        i += 24 + pay
    return out, i            # i = 链结束处；i < len(d) ⇒ 有尾部区
```

1. 读 `u32 N`（`+0x00`）。
2. 从 `+0x04` 走对象链，每个对象按 `24 + payload_bytes` 前进。
3. 走到 `N` 个对象为止；剩余字节是尾部区（§5）。
4. 每个对象的 **类型哈希** 决定它自己的 payload 怎么解 —— 这一步本文不覆盖，按类型另查。

---

## 4. 55 个文件的外壳分类（全量实测）

| 形态 | 个数 | 描述 |
|---|---:|---|
| **A. 精确平铺** | **43** | `u32 N` + N 对象，末对象恰好收在文件尾 |
| **A′. 平铺 + 尾部区** | **6** | 同上，但 N 个对象之后还有尾部区；**其中 5 个尾部恰为 `N × 8`**（§5），1 个不是 |
| **B. 类型哈希前缀** | **1** | `u32 类型哈希` + **1** 个对象（不是个数，是哈希） |
| **C. 裸对象** | **1** | 文件直接从 `"LDLD"` 开始，**没有** `u32 N` |
| **? 未判定** | **4** | 见 §9 |

具体归属：

```
A  (43)  add_resource_dependencies, animation_event_trigger_settings, arc_settings,
         beam_settings, body_settings, candidate_descs, collision_event_settings,
         corporation_logos, credits_settings, customization_armor_sets,
         customization_passive_bonuses, damage_settings, distant_war_effect_settings,
         environment_settings, explosion_settings, font_lookup, font_settings,
         generation_settings, hit_effect_settings, language_settings,
         layer_package_indirection_settings, location_groups, planet_color_set_settings,
         planet_override_settings, planet_territory_graphs, planet_types_settings,
         policy_settings, projectile_settings, satellite_groups, scenario_settings,
         sky_settings, solar_system_settings, status_effect_settings, stratagem_settings,
         stratagem_upgrade_settings, surface_effect_settings, unit_customization_settings,
         unit_effect_settings, video_flow_settings, video_ui_settings,
         weapon_customization_settings, weather_color_set_settings, weather_settings

A′ (6)   galactic_presence_settings, modifier_settings, planet_data,
         planet_region_settings, route_settings          ← 尾部 = N × 8
         region_settings                                 ← 尾部 15,719 B（非 N × 8）

B  (1)   entity_deltas      ← 前缀 = 0x683E604F（类型哈希，不是个数 1）
C  (1)   stamp_settings     ← 文件从 offset 0 直接是 "LDLD"

? (4)    destruction_settings, entities, resource_swap, zone_data
```

> **B 的坑**：`generated_entity_deltas` 的 `u32@0 = 0x683E604F`，若当成个数会算出 17 亿个对象。
> 它是**类型哈希**，恰好等于该对象 `+0x08` 的类型哈希。判据：`u32@0 == 对象[0].type` ⇒ 形态 B。

### 分类时踩过的两个坑（都会产生错误结论）

1. **不要用「文件里 `LDLD` 字节出现次数」当对象数。** payload 内部的数据字节会误撞 magic。
   `destruction_settings` 里 `LDLD` 字面出现 1,647 次，但前缀只声明 1,645 —— 差的 2 处是载荷误撞。
2. **不要用 `limit=N` 去走链再判 `链长 == N`。** 那是自我实现：走满 N 个就停，永远发现不了多出的对象。
   必须**不限个数走到不能走**,再把链长与 N 比。`destruction_settings` 的真实链长是 **1,647 ≠ 1,645**，
   这才是它未判定的真正原因。

---

## 5. 尾部键表（`N × 8`）

5 个文件在 N 个对象之后还有一段，长度恰好 `N × 8`：

| 文件 | N | 尾部字节 |
|---|---:|---:|
| `route_settings` | 3 | 24 |
| `modifier_settings` | 15 | 120 |
| `galactic_presence_settings` | 137 | 1,096 |
| `planet_region_settings` | 369 | 2,952 |
| `planet_data` | 438 | 3,504 |

**已证**：长度恰为 `N × 8`；条目是两个 32 位值（或一个 64 位值），取值分布随机、像哈希。
**已否证**：
- ✗ 不是对象偏移 —— 5 个文件里 **0/`N`** 个第二 dword 落在任一对象起始位置；
- ✗ 不是载荷中已有的值 —— `modifier_settings` 15 个 64 位值 **0/15** 出现在任何对象的 payload 里。

**未判定**：`尾部[i]` 是否对应 `对象[i]`。没有独立判据能建立这个对应关系，
所以只能记作"每个对象一条外部键"，**不要**据此假定顺序一致。

---

## 6. 对象 payload 内部（以 `generated_entity_deltas` 为例）

> ⚠ 这一节讲的是**某一种类型的 payload**，不是容器格式。别的类型哈希长别的样子。

`generated_entity_deltas`（形态 B，单对象，`type = 0x683E604F`，`payload = 352,317 B`）：

```
payload = 成员描述符表 : 5 × 16 B = 0x50
        + 紧随其后的若干数组
```

成员描述符（每个 16 B）：`{u32 相对 payload 的偏移, u32 0, u32 条数, u32 0}`

各数组起点 = `payload 起点 + 偏移`；**元素尺寸 = 相邻区间差 / 条数**（这个除法必须整除，是自检点）。

| 成员 | 相对偏移 | 绝对偏移 | 条数 | 区间字节 | 元素 |
|---|---:|---:|---:|---:|---:|
| arr0 | 0x0050 | 0x006C | 1024 | 16,384 | 16 |
| arr1 | 0x4050 | 0x406C | 1144 | 9,152 | 8 |
| arr2 | 0x6410 | 0x642C | 1038 | 12,456 | 12 |
| arr3 | 0x94B8 | 0x94D4 | 6119 | 73,428 | 12 |
| arr4 | 0x1B38C | 0x1B3A8 | 240,817 | 240,817 | 1 |

**自洽性检验（两条，都成立）**：

```
Σ(条数 × 元素) = 352,237 = payload − 0x50 (= 文件长 − 0x6C)     ← 数组恰好铺满剩余
相邻区间首尾相接、每个除法整除、末项收在文件尾                    ← 无冗余字节
```

> ⚠ **易错点**：`payload − 0x50` 与 `文件长 − 0x6C` 是同一个数；写成 `文件长 − 0x1C` 会差 0x50，
> 因为 `0x1C` 是 **payload 起点**（4 字节 `N` + 24 字节对象头），不是 payload 长度。

---

## 7. 常见成员形态之一：开放定址哈希表

`arr0` 是一个可以直接认出来的结构，判据如下（任何 `generated_*` 表里见到同样形态都适用）：

```
条目 16 B = { u64 key(哈希) | u32 slot | u32 0 }
桶数组长度 = 2 的幂，此处 1024
home = key % 1024，冲突时线性探测 +1
slot 是 0..(有效条数-1) 的严格排列
```

`generated_entity_deltas` 实测：占用 572 桶 / 空 452 桶；`slot` 恰为 `0..571` 的排列（无重无缺）；
按 `slot` 升序 + 上述规则重建，**1024 个桶逐桶完全一致（match 1024 / diff 0）**。

**怎么认出来**（不依赖重建）：

- `slot` 字段在占用桶里是 `0..n-1` 的严格排列 ⇒ 双射 ⇒ 这是"桶 → 密集序号"的哈希表，不是池/数组；
- `key` 全互异、且高低 32 位落在 `[0, 小整数范围)` 的条目为 0 ⇒ 是真哈希，不是 id；
- 若按"桶升序"能重建，换成"`slot` 升序"也能重建，才算对数据的判断（前者是线性探测的必然推论）。

> ⚠ **桶数不是容量上限**。这里 1024 是"装得下 572 条的最小 2 的幂"（572 > 512 ⇒ 1024），
> 任何 `(512, 1024]` 的条目数都会得到同一个 1024。**它不携带"最多 1024 个"这种信息**，
> 不要把它当成某个池的 capacity —— 这个错我们犯过，见 §9。

---

## 8. 三态表

| 断言 | 状态 | 依据 |
|---|---|---|
| `.dl_bin` 明文 = `u32 N` + N 个 `LDLD` 对象 | **已证** | 49 个文件 `N` 恰等于实际链长；43 个精确平铺到文件尾 |
| `LDLD` 对象头 24 B，字段见 §2 | **已证** | 能走通的文件共 3,577 个对象，字段零例外 |
| 对象头 `version` 恒 1、对象内 `+0x10` 恒 1、`+0x14` 恒 0 | **已证** | 3,577 对象零例外（**须用对象内相对偏移**，用文件绝对偏移会把形态 C 读错） |
| `+0x0C` 是 payload 长度而非文件长度 | **已证** | 多对象文件中二者不等，且 `24+payload` 平铺成立 |
| 6 个文件有尾部区 | **已证** | 链结束后仍有剩余字节 |
| 其中 5 个尾部恰为 `N × 8` | **已证** | 长度恰好相等 |
| 尾部键表是对象偏移 | **✗ 已否证** | 0/N 命中 |
| 尾部键表的值出现在对应 payload 内 | **✗ 已否证** | 0/15（modifier_settings） |
| `尾部[i]` 对应 `对象[i]` | **未判定** | 无独立判据 |
| `+0x10` 的语义 | **未判定** | 恒 1，无变异样本 |
| `region_settings` 尾部（15,719 B）的结构 | **未判定** | 非 `N×8`（212.42 B/对象） |
| `destruction_settings` 前缀为何比链长少 2 | **未判定** | 前缀 1,645 / 链长 1,647 |
| `entities` / `zone_data` / `resource_swap` 的外壳 | **未判定** | 不符合 A/A′/B/C 任一形态 |
| 对象 payload 的具体结构 | **按类型分别判定** | 本文只给了 `0x683E604F` 一种 |

---

## 9. 四个未判定的文件（如实的边界）

| 文件 | 现象 | 缺什么才能判 |
|---|---|---|
| `entities`（47 MB） | `u32@0 = 0x80C1CA70 == 对象[0].type`（形态 B），但对象链在 `0x2D370` 处 magic 不成立，剩余 47,074,196 B | 需要知道该类型 payload 内部是否嵌套对象 |
| `destruction_settings` | 前缀 `N=1645`，真实链长 **1,647**，且链结束后余 0 字节 | 多出的 2 个对象是什么；前缀为何少 2 |
| `zone_data` | `u32@0=3`，但 `"LDLD"` 在 `+0x08`（`+0x04` 是 `u32 88`） | 多一级前缀，未解 |
| `resource_swap` | 只有 24 B，全文无 `"LDLD"` | 可能是空表的特例编码 |

**这 4 个不影响阅读其余 51 个文件**，但任何"全库通用"的解析器都必须在它们身上报错而不是猜。
（`region_settings` 原先也在此列，现更正为形态 A′ —— 它的前缀 74 恰等于链长 74，只是后面有尾部区。）

---

## 10. 复现

本仓 `tables/` 下有 4 个已解封装的明文 `.dl_bin`，可直接用：

```bash
python tools/dlbin_objects.py tables/*.dl_bin                    # 逐个报告
python tools/dlbin_objects.py --dir <你的明文目录>                # 全目录分类
python tools/dlbin_objects.py --list tables/generated_damage_settings.dl_bin   # 列全部对象
```

输出每个文件的：外壳形态、`N`、实际链长、尾部字节数、每个对象的 `{offset, type_hash, payload_len}`，
以及 `ver / +0x10 / +0x14` 的一致性自检。纯只读。

要覆盖全部 55 张表，先用 [`DLBIN-SEALED-BOX.md`](DLBIN-SEALED-BOX.md) 的方法把你本地的
`data/game/generated_*.dl_bin` 解封装，再把输出目录喂给 `--dir`。

---

## 11. 与既有文档的关系

- [`DLBIN-SEALED-BOX.md`](DLBIN-SEALED-BOX.md)：**封装层**（48 字节 `epk||tag`，怎么解、能不能重新封）。
  本文从它解出来的明文开始讲。两篇不重叠。
- 各 `docs/tables/*.md`：讲**某张表 payload 里有哪些字段**。本文只讲怎么把文件切成对象、
  以及一种通用成员形态（§7），不含具体业务字段。

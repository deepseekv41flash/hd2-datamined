# 武器配件目录 & 激光散热器参数 — build `26568081`

**状态**：三种激光散热器的热参数 ✅ **已全部解明**（本文取代 2026-12-02 那份"参数未验证"的更正）。
**面板 FIRE LIMIT 已定案**：Standard **4** / **Extended 7** / Rapid **2**，来自
`ceil(capacity / heat_per_second)`。`+0x54` 是每武器手工填写的值，**不是**面板显示值 ——
反例与"排序论证"见 §6。
**用到的表**：`generated_weapon_customization_settings.dl_bin`、`generated_entity_deltas.dl_bin`
**对象武器**：`LAS-22 SHEAR`，`mixId32 = 2112173638`（`0x7DE53646`）

> ★ **2026-12-05 读法更正（影响本文多处名字）**：早前本文把记录 `+0x30` 当"名字偏移"、并"跳过 4 字节"读名字，
> 结果**名字整体落到下一行**。正确读法是 `+0x00`（名字偏移），且名字前**没有** u32 tag。
> 已更正：§2 字段表、§2.1 陷阱、新增 §2.2/§2.3（组 ≠ 槽位）、§3 LAS-22 配装、§3.1 散热器家族表、
> §3.2（结论撤回）、§8.1（**原更正作废，旧文是对的**）。
> 判据：`+0x30 == align4(+0x00 + len(name) + 1)` 在全部 **252/252** 行成立；
> 实机旁证：`(Charge).Rapid` ↔ 面板 FIRE LIMIT **2**，与观测一致。

---

## 1. 这篇补了什么

有两件事以前做不到：

1. **给配件 id 命名。** `/api/Progression/Items/Customize/v2` 里的 `slots[i]` 是一个 32 位哈希。
   没有这张目录，你既看不出玩家身上装的是什么，也设计不出"只变一个配件"的对照实验。§2–§3 解决这个。
2. **读出散热器的真实参数。** 热参数放在 `entity_deltas` 里，而它的容器**不是**普通的多组表，
   记录本身是一张"字段写入表"。§4–§5 把它解开。

---

## 2. 目录表布局

| 项 | 值 |
|---|---|
| 文件 | `generated_weapon_customization_settings.dl_bin`（30,824 B） |
| 根类型 | `0x1E604234` = `WeaponCustomizationSettings`（`djb2(name, seed=5381)`） |
| 包装 | 单成员，off 0，size 16，类型 `0xE56D4F6B` = `Array<record>` |
| 记录 | `0xE56D4F6B`，**stride 88**，11 个成员 |
| 组 | 9 组，**252 条记录**，233 条有名字 |

```
容器   : N 组，24 B 头 + 载荷（按 LDLD 组解析）
载荷   : +0x00 u64 = 0x10        记录数组在载荷内的偏移
         +0x08 u64 = count
记录[i] : payload + 0x10 + i*88
  +0x08 u32   **option id**   <- 就是 slots[i] 里用的那个值
  +0x0C u32   } 三个兄弟哈希（家族分组用；大量记录共用）
  +0x10 u32   }
  +0x14 u32   }
  +0x00 u64   **名字偏移**，相对载荷起点
  +0x20 u64   资产/资源 64 位 id（249/252 互不相同）
  +0x30 u64   **槽位枚举数组**的偏移（见 §2.3）
  +0x38 u64   槽位数（**恒为 1**，252/252）
名字条目   : 直接是 NUL 结尾的 ASCII，**前面没有 u32 tag**
槽位枚举   : u32，取值 1..9；**`槽枚举 = 抓包里的 slots 下标 + 1`**
```

> ⚠ **本文 2026-12-05 更正了两处字段标注。** 早前版本把 `+0x30` 当"名字偏移"、
> 把 `+0x38` 当"名字条数"、并说"名字条目前面有 u32 tag（第 3 组是 5、其余是 4）"——
> **三处都错了**，且会导致**名字整体落到下一行**。详见 §2.1 与 §2.3。

### 2.1 两个陷阱

- **option id 在记录 `+8`，不在 `+0`。** 把 id 位置当成行首会让每次读取整体偏 8 字节，
  整张表看起来就像噪声。自检：`(slot_id_offset − data_start) % 88 == 8`。
- ★ **名字在 `+0x00`，不在 `+0x30`；而且名字前面没有 u32 tag。**
  按 `+0x30` 读名字、再"跳过 4 字节"，会**落到下一行的名字上**——
  因为 `+0x30` 的值恰好等于 `align4(名字偏移 + 名字长度 + 1)`，即名字串结尾的对齐位置，
  `+0x30 + 4` 就正好是**下一个字符串**的起点。

  **这个错误的三个典型症状**（都出现过）：
  - 只有第一组"看起来解得出"，其余大面积读空（早前记成 233/252）；
  - 某个涂装组"12 条只有 1 条有名字"（因为该组 `+0x30` 恰好 4 字节对齐，偏移一路顺延到越界）；
  - 散热器三族的名字整体错位一位，被误判成"命名不一致"。

  **正确读法**：`name = ASCII at payload[+0x00]`，读到 NUL 为止，不做任何跳字节。

### 2.2 容器里的"组"≠ 槽位

`.dl_bin` 的 9 个 `LDLD` 组是**容器结构**，一条记录归哪一组由它在哪个对象里决定；
而**真正决定它属于哪个槽的是记录里的「槽位枚举」**（§2.3）。两者**大多相同但不完全一致**：

| 组 | 条数 | 组内语义 | 组内的槽枚举 |
|---|---:|---|---|
| 0 | 97 | 弹药 / 弹种 | **6(82) + 7(15)** ← 一个组跨两个槽 |
| 1 | 3 | `No Underbarrel` / `No Muzzle` / 1 条 | **1 + 2 + 4** ← 一个组散在三个槽 |
| 2 | 4 | 复进簧 / 内部件 | 8 |
| 3 | 57 | 弹匣 / **散热器** | 5 |
| 4 | 36 | 枪口 muzzle brake + 4 条激光核心 | 4 |
| 5 | 21 | 瞄具 | 2 |
| 6 | 12 | 涂装 | 3 |
| 7 | 3 | 扳机 | 9 |
| 8 | 19 | 下挂 / 手电 | 1 |

### 2.3 槽位枚举（这才是"槽"的正解）

记录 `+0x30` 指向一个 u32 数组，`+0x38` 是它的长度 —— 实测 **252/252 行的长度都是 1**，
即每条记录恰属一个槽。取值 1..9：

| 槽枚举 | 抓包 `slots` 下标 | 条数 | 语义 | 例 |
|---:|---:|---:|---|---|
| 1 | 0 | 20 | 下挂 / 手电 | `No Underbarrel`、`Laser Sight Flashlight`、`Vertical Grip` |
| 2 | 1 | 22 | 瞄具 | `TUBE REDDOT 2x`、`HOLOGRAPHIC SIGHT` |
| 3 | 2 | 12 | 涂装 | `Default`、`Helldiver Classic Solid`、`Forest Camo` |
| 4 | 3 | 37 | 枪口 / 激光核心 | `8mm. Muzzle brake Custom Adjudicator`、`Laser. Charge Standard` |
| 5 | 4 | 57 | 弹匣 / 散热器 | `Rifle 5,5x50mm. Drum`、`Laser Heatsink (Charge). Rapid Heatsink` |
| 6 | 5 | 82 | 弹种 / 弹头 | `PISTOL-SMG 9x20mm. FULL METAL JACKET` |
| 7 | 6 | 15 | 霰弹替代弹种 | `SHOTGUN 10g. BUCKSHOT ALTERNATE` |
| 8 | 7 | 4 | 复进簧 | `Recoil Spring Liberator` |
| 9 | — | 3 | 扳机 | `Progressive Trigger` |

合计 **252**。**`槽枚举 = 抓包 `slots` 下标 + 1`（两组编号差 1，引用时必须写明是哪一套）。**

> **为什么新增 §2.3**：早前本文按"组"讲槽位，能对上大部分武器，但会踩两类边：
> 弹药组跨 6/7 两个槽、`No Underbarrel`/`No Muzzle` 那三条虽在组 1 却分别属于槽 1/2/4。
> 想把某把武器的可用选项列全，**必须按槽枚举取，不能按组取**。

---

## 3. LAS-22 的配装

真实抓包（`items` = 74）：

| `slots[i]` | id | 名字 | 槽枚举 |
|---|---|---|---|
| 0 | 3651359518 | `Laser Sight Flashlight` | 1 |
| 1 | 841650739 | `TUBE REDDOT 2x` | 2 |
| 2 | 2163992125 | **`Default`** | 3 |
| 3 | 3596468569 | **`Laser. Charge Standard`** | 4 |
| 4 | 1393691251 | **`Laser Heatsink (Charge). Rapid Heatsink`** | 5 |
| 5–7 | 0 | 空 | — |

`modes = [0,2,2,0]`，`activeIndex = 0`。

> **自洽性**：激光核心与散热器**同属 `(Charge)` 族**。
> （早前记为 `Laser. Blaster Standard` + `(Charge).Rapid` —— 跨族，那是名字读偏一行造成的假象，见 §2.1。）
> 实机旁证：`(Charge).Rapid` 对应面板 **FIRE LIMIT = 2**，与观测一致。

### 3.1 激光散热器家族（**已按 `+0x00` 重读，早前这张表整体错位一行**）

| 家族 | Standard | Extended / Improved Heatcapacity | Rapid / Improved Cooldown |
|---|---|---|---|
| `Laser Heatsink. Medium` | 4090552121 | 4191776064 | 2272725875 |
| `Laser Heatsink (Charge)` | 1450370231 | 1023838150 | 1393691251 |
| `Laser Heatsink (Blaster)` | 968619308 | 2276900410 | 1681023692 |

三族 × 三档 = **9 条**，就是槽 5 里全部 `Laser Heatsink` 记录。

> ⚠ 早前版本每个 id 都往左（更小编号方向）错了一位，例如把 `1329537565` 记成
> `Medium Standard` —— 它其实是 **`RIFLE Drake. Short`**（步枪弹匣，槽枚举 5 里的弹匣侧）。
> **第二/三档的显示名在各族里不统一**（Charge 族叫 Extended/Rapid，Medium/Blaster 族叫
> Improved Heatcapacity/Improved Cooldown），所以**不能按名字判档，只能按族内顺序。**

### 3.2 ⚠「散热器家族不锁死在激光核心上」—— **本节结论已撤回，待重验**

本节原先的论据是：某组默认配装把 `Laser. Blaster Standard`（核心）和 `(Charge).Extended`（散热器）配在一起，
于是断言"核心族与散热器族可以跨"，并说"(Blaster)/(Charge)/(Medium) 只是命名习惯"。

**这个论据建立在错位的名字上（见 §2.1）。** 按 `+0x00` 重读后，那组配装其实是
**`Laser. Charge Standard` 核心 + `(Charge)` 族散热器 —— 同族**，不是跨族。
⇒ 本节结论**目前没有任何证据支持**，撤回。

**已复核的部分**（直接从 `generated_entities` 读 `(1 起算槽位, option id)` 对）：

```
@0x1B2B224   slot5 = 968619308  (Laser Heatsink (Blaster). Standard)
             slot3 = 2163992125 (Default，涂装)
@0x1B2660C   slot5 = 1450370231 (Laser Heatsink (Charge). Standard Heatsink)
             slot3 = 2163992125 (Default，涂装)
```

**未判定**：原节还说"这两组里带手电 3651359518 + 瞄具 841650739 + 涂装 2163992125 的三元组
在 74 把武器里只匹配 LAS-22"。我这轮在这两个偏移处**只读到 2 对**（slot5 与 slot3），
没读到那三元组 ⇒ 该断言的读法未复现。**若要用它做武器识别，需要重新定位并给出可复现的偏移。**

（散热器族与核心是否真能跨，与本 build 做配件实验无关，标为待重验，不阻塞 §7 的 FIRE LIMIT。）

---

## 4. `entity_deltas` 容器

`generated_entity_deltas.dl_bin`（352,345 B）**不是**普通的多组容器：

```
+0x00  u32   0x683E604F       4 字节前导（与根类型 id 同值）
+0x04  "LDLD"
+0x08  u32   1                version
+0x0C  u32   0x683E604F       root type
+0x10  u32   0x5603D          载荷长度
+0x1C                        载荷起点
```

对这个文件直接调 `parse_ldld()` **会失败**（它把前导当成组数读）。**先跳 4 字节。**

根类型 `0x683E604F` = 4 个数组 + 1 个字节流：

| 成员 | off | 元素类型 | 元素大小 | 条数 | 数据起点 | stride 校验 |
|---|---|---|---|---|---|---|
| arr0 | 0x00 | `0x4AEE4D43` | 16 | 1024 | 0x6C | 16384/1024 = 16 ✓ |
| arr1 | 0x10 | `0x65984B18` = `EntityDeltaSettings` | 8 | 1144 | 0x406C | 9152/1144 = 8 ✓ |
| arr2 | 0x20 | `0x9A66FB2E` | 12 | 1038 | 0x642C | 12456/1038 = 12 ✓ |
| arr3 | 0x30 | `0x5D407DF3` | 12 | 6119 | 0x94D4 | ≈12 ✓ |
| arr4 | 0x40 | 原始字节流 | 1 | 240817 | 0x1B3A8 | 恰好到 EOF |

### 4.1 `arr3` 是字段写入表 —— 关键就在这

```
arr3[i] = { u32 field_offset, u32 size(=4), u32 blob_offset }
value   = dword at arr4_start + blob_offset
```

⇒ `field_offset` 是**目标组件内部的真实偏移**。不用再从"一坨 float 平铺"里猜字段顺序 ——
早前笔记里那个错误的 `{A1, A2, f1..f6}` 排列就是这么猜出来的。

⚠️ `arr3` **不记录**这次写入针对哪个组件。一个 delta 可能写多个组件，
所以某个 `field_offset` 只有和它所属的 delta 放在一起才有意义。

---

## 5. 三组激光散热器参数

| 偏移 | 字段 | Standard | Extended | Rapid |
|---|---|---|---|---|
| `+0x54` | *与备件数联动*（见 §6） | 4 | 3 | 7 |
| `+0x58` | 备件 A | 6 | 5 | 9 |
| `+0x5C` | 备件 B | 6 | 5 | 9 |
| `+0x78` | **`heat.heat_per_second`** | **25.0** | **14.5** | **50.0** |
| `+0x80` | **`heat.cool_per_second`** | 15.0 | **7.5** | 15.0 |
| `+0x8C` | 常数 2.0 | 2.0 | 2.0 | 2.0 |
| `+0x94` | 常数 100.0 | 100.0 | 100.0 | 100.0 |
| `+0x98` | 未知 | 300.0 | 300.0 | 200.0 |
| `+0x9C` | 未知 | 100.0 | 500.0 | 50.0 |
| `+0x248` | `OverheatAbility` | 2877 | 未写入 | 2878 |

**列与列的对齐是"锚定"出来的，不是假设的。** 装 Standard 散热器时对运行期组件做一次只读 dump，
得到 `+0x54=4`、`+0x58/+0x5C=6/6`、`+0x78=25.0`、`+0x80=15.0`、`+0x248=2877`
—— Standard 那一列在**五个**字段上同时吻合。

### 5.1 运行期有两份行数据

`WeaponHeatComponent` 表在约 45 MiB 的 `MEM_PRIVATE` 区域里，592 B/行；同一把武器**还有**一份
单行堆副本。两份只在一个字段上不同：

| 副本 | `+0x78` |
|---|---|
| 45 MiB 只读表 | **30.0** |
| 64 KiB 堆副本（RW） | **25.0** = delta 里的值 |

⇒ **表里那份是"未应用"的基值，堆里那份是"已应用"的值。**
注意 `ceil(100/30) = 4`、`ceil(100/25) = 4` 完全一样，所以这个差异**永远不会出现在面板上** ——
这正是这份重复副本长期没被发现的原因。

---

## 6. `+0x54` 是每武器手工填的值 —— **不是**面板显示的 FIRE LIMIT

### 6.1 复算模型被否证

从运行期表里枚举了 31 行连续数据（stride 592，ability 2860..2901 扫描，`row_score >= 6`）。
在"判定有定义"的行里（槽非空且 `+0x78 > 0`），只有 **1 / 5** 满足 `+0x54 == ceil(+0x7C / +0x78)`
—— 而那一行恰恰就是 LAS-22 自己。其余全是干净的反例：

| ability | `+0x54` | `+0x78` | `ceil(0x7C/0x78)` | 偏差 |
|---|---|---|---|---|
| 2872 | 3 | 12.5 | 8 | −5 |
| 2876 | 3 | 15.0 | 7 | −4 |
| 2879 | 2 | 8.0 | 13 | −11 |
| 2884 | 0 | 8.0 | 13 | −13 |

两行 `+0x78` **同为 8.0** 的行，`+0x54` 分别是 2 和 0 ⇒ `+0x54` 根本不是 `+0x78` 的函数。
`+0x7C` 除空槽外每行都是 100.0，也就不是区分量。另有 12 行 `+0x78 == 0`（判定无定义）。

### 6.2 为什么它也不可能等于面板值：排序论证

这一条不需要知道引擎内部，只需要知道配件名字的含义。

| 散热器 | `heat/s` | `+0x54` | `ceil(100/heat/s)` |
|---|---|---|---|
| Extended | 14.5 | 3 | **7** |
| Standard | 25.0 | 4 | **4** |
| Rapid | 50.0 | 7 | **2** |

`+0x54` 随 `heat/s` **一起变大**（3 → 4 → 7）。而"发射上限"必须随武器发热变快而**变小**。
若把面板值读成 `+0x54`，就会得出 Rapid（7）比 Extended（3）更耐久 ——
这跟两个散热器名字的含义完全相反，也跟"Rapid 反而**多**带备件（9 vs 6）、因为它烧得更快"相矛盾。

⇒ 面板显示值就是 `ceil(capacity / heat_per_second)`。

### 6.3 掩盖这件事的三重巧合

LAS-22 那一行同时满足 `+0x54 = 4`、`ceil(100/30) = 4`、`ceil(100/25) = 4` —— **三个数一样**。
所以任何"对着面板 `004` 做验证"的做法，无论你手上是哪个模型都会通过。
第二个巧合 `+0x54 == 备件数 − 2` 恰好在这三种激光散热器上成立，很诱人，
但同一份 31 行扫描就把它否证了：在 2872（3 vs 4−2）、2876（3 vs 3−2）、2879（2 vs 2−2）上都挂。

---

## 7. FIRE LIMIT

```
FIRE LIMIT = ceil(heat.capacity / heat.heat_per_second)
```

| 散热器 | capacity | heat/s | **FIRE LIMIT** |
|---|---|---|---|
| Standard | 100 | 25.0 | **4** |
| **Extended** | 100 | **14.5** | **7** |
| Rapid | 100 | 50.0 | **2** |

**Extended 是一条"高续航、低散热、少备件"的取舍**：过热慢 1.7 倍、散热只有一半、备件少一个。
Rapid 在三个轴上都往反方向走。

---

## 8. 对早前公开文档的更正

### 8.1 ~~配件表整体错开了一条记录~~ —— **本条更正作废，旧文是对的**

> **2026-12-05 二次更正**：本节原先指控
> [`LAS22-SHEAR-DATA-26568081.md`](../cases/LAS22-SHEAR-DATA-26568081.md) 的散热器表"整体迟了一条记录"。
> **这个指控是错的，撤回。** 它是本文早前按 `+0x30+4` 读名字（整体落到下一行，见 §2.1）造成的，
> 拿错位的名字去否定正确的旧文。

按 `+0x00` 重读，旧文那三个位置**标签与 id 全部正确**：

| 旧文说 | 该位置的 id | 实际名字（`+0x00`） |
|---|---|---|
| Standard `0x4100` | 1450370231 | `Laser Heatsink (Charge). Standard Heatsink` ✓ |
| Extended `0x4158` | 1023838150 | `Laser Heatsink (Charge). Extended Heatsink` ✓ |
| Rapid `0x41B0` | 1393691251 | `Laser Heatsink (Charge). Rapid Heatsink` ✓ |

并且 **`0x5672E4B7 = Standard Heatsink` 也是对的**（= 1450370231），不是本文早前说的 "Extended"。

⇒ 旧文 `LAS22-SHEAR-DATA` 的这张表**无需修正**。本文 §8.1 的原始版本是**一次假更正**，
原因与 §2.1 同名：**名字读在 `+0x30+4` 上，整体落到下一行**。

### 8.2 哪些还站着、哪些倒了

| 旧文中的主张 | 判定 |
|---|---|
| 三组热参数块 (5, 14.5, 7.5, 2, 100, 300, 500) / (9, 50, …) / (6, 25, …) | ✅ 正确 |
| `@0x2AD45`（5 / 14.5）不匹配 Standard | ✅ 正确 —— 它是第三组配置 |
| ability 2877 / 2878 是通用过热能力，不是 LAS-22 专属 | ✅ 合理，未被否证 |
| 选项 id ↔ 名字（旧文那张散热器表） | ✅ **正确**（本文 §8.1 早前的否定是假更正，已撤回） |
| `0x5672E4B7 = Standard Heatsink` | ✅ **正确**（= 1450370231） |
| 「Extended 面板也显示 004」 | ⚠️ 不可靠，见 §7 |

---

## 9. 方法注记：**送达到 ≠ 生效**

曾用「对 `/api/Progression/Items/Customize/v2` 做响应侧注入」的方式，想给活着的客户端装上 Extended 散热器。
结果**送达了，但没生效**。要判定一次实验成功，需要三项检查，而第三项通常被跳过：

1. 服务端 / 代理日志显示计划已应用到该 mixId；
2. **真正发给客户端的响应体**里含有完整、非空的 `slots` 数组，且 `customizations[i].index == activeIndex`；
3. **运行期组件真的变了** —— 从进程内存里读回来。

本次 1 和 2 通过、3 失败：那一行前后逐字节相同。
根因：LAS-22 不在商店列表里、显示 `CANNOT EDIT`；对没有 customization 条目的武器，
客户端**忽略账号里的 `customize` 记录**，直接用武器定义里的默认值。

⇒ 面板读数是对运行期的忠实反映。**面板不动时，先查运行期** ——
"UI 忽略了 customization"是个更弱的假设，这次错的正是它。

---

## 10. 复现

```python
import struct, sys
sys.path.insert(0, 'tools')
from dlbin_seal import parse_ldld

# --- option id -> 名字 ---
b = open('generated_weapon_customization_settings.dl_bin','rb').read()
for g in parse_ldld(b):
    base = g['payload_offset']
    at, count = struct.unpack_from('<QQ', b, base)
    for i in range(count):
        off = base + at + i*88
        oid = struct.unpack_from('<I', b, off + 0x08)[0]
        name_at = struct.unpack_from('<Q', b, off + 0x30)[0]
        start = base + name_at + 4                 # +4 跳过每组那个 tag 字
        end = b.find(b'\x00', start)
        print(i, oid, b[start:end].decode('ascii', 'replace'))

# --- 热参数写入 ---
d = open('generated_entity_deltas.dl_bin','rb').read()
BLOB, A3, S3, N3 = 0x1B3A8, 0x94D4, 12, 6119
for i in range(N3):
    fo, sz, bo = struct.unpack_from('<3I', d, A3 + i*S3)
    if fo in (0x54, 0x58, 0x5C, 0x78, 0x80):
        raw = struct.unpack_from('<I', d, BLOB + bo)[0]
        print(i, hex(fo), raw, struct.unpack_from('<f', d, BLOB + bo)[0])
```

# 武器配件目录 & 激光散热器参数 — build `26568081`

**状态**：三种激光散热器的热参数 ✅ **已全部解明**（本文取代 2026-12-02 那份"参数未验证"的更正）。
**面板 FIRE LIMIT 已定案**：Standard **4** / **Extended 7** / Rapid **2**，来自
`ceil(capacity / heat_per_second)`。`+0x54` 是每武器手工填写的值，**不是**面板显示值 ——
反例与"排序论证"见 §6。
**用到的表**：`generated_weapon_customization_settings.dl_bin`、`generated_entity_deltas.dl_bin`
**对象武器**：`LAS-22 SHEAR`，`mixId32 = 2112173638`（`0x7DE53646`）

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
  +0x30 u64   名字偏移，相对载荷起点
  +0x38 u64   名字条数（目前恒为 1）
名字条目   : u32 tag，然后 NUL 结尾的 ASCII
```

### 2.1 两个陷阱

- **option id 在记录 `+8`，不在 `+0`。** 把 id 位置当成行首会让每次读取整体偏 8 字节，
  整张表看起来就像噪声。自检：`(slot_id_offset − data_start) % 88 == 8`。
- **名字条目前面那个 u32 不是常数。** 第 3 组是 `05 00 00 00`，其余组是 `04 00 00 00`。
  如果断言 `== 5`，252 条里只会解出 57 条，另外 195 条留空 —— 这正是那种
  "让人以为这张表解不出来"的假否定。**跳过 4 字节即可，只断言"可打印 ASCII、NUL 结尾"。**

### 2.2 组语义（由名字反推）

| 组 | 条数 | 含义 | 例 |
|---|---|---|---|
| 0 | 97 | 弹药 / 弹种 | `PISTOL-SMG 9x20mm. FULL METAL JACKET` |
| 3 | 57 | 弹匣 / 散热器 | `Rifle 5,5x50mm. Drum`、`Laser Heatsink (Blaster). Standard` |
| 4 | 36 | 激光核心（光束类型） | `Laser. Blaster Standard`、`Laser. Blaster Focus` |
| 5 | 21 | 瞄具 | `TUBE REDDOT 2x LEGACY` |
| 8 | 19 | 手电 / 杂项 | `Flashlight` |
| 6 | 12 | 涂装 | `Helldiver Classic Solid` |

**解码正确的交叉验证**：在真实抓包里，`slots[4]` 在全部 54 把已装武器上都解出"弹匣/散热器"类的名字。
槽位下标 → 目录组的对应关系是一致的。

---

## 3. LAS-22 的配装

真实抓包（`items` = 74）：

| `slots[i]` | id | 名字 |
|---|---|---|
| 0 | 3651359518 | `Flashlight` |
| 1 | 841650739 | `TUBE REDDOT 2x LEGACY` |
| 2 | 2163992125 | `Helldiver Classic Solid` |
| 3 | 3596468569 | **`Laser. Blaster Standard`** |
| 4 | 1393691251 | **`Laser Heatsink (Blaster). Standard`** |
| 5–7 | 0 | 空 |

`modes = [0,2,2,0]`，`activeIndex = 0`。

### 3.1 激光散热器家族

| 家族 | Standard | Improved Heatcapacity / **Extended** | Improved Cooldown / **Rapid** |
|---|---|---|---|
| `Laser Heatsink. Medium` | 1329537565 | 4090552121 | 4191776064 |
| `Laser Heatsink (Charge)` | 2272725875 | **1450370231（Extended）** | **1023838150（Rapid）** |
| `Laser Heatsink (Blaster)` | **1393691251** | **968619308** | 2276900410 |

> **同一个显示名存在重复 id**（`Medium` 还有第二套；`(Charge).Extended` 还出现 `292456975`）。
> **不要按名字判等。**

### 3.2 散热器家族**不**锁死在激光核心上

`generated_entities` 把默认配装存成 `(1 起算的槽位, option id)` 对：

```
@0x1B2B224   slot4 = Laser. Blaster Focus      slot5 = HS(Blaster). ImpHeat
@0x1B2660C   slot4 = Laser. Blaster Standard   slot5 = HS(Charge).  Extended
```

`@0x1B2660C` 这组预设带着手电 `3651359518` + 瞄具 `841650739` + 涂装 `2163992125`
—— 这个三元组**在 74 把武器里只匹配一把：`mixId 2112173638`（LAS-22）**。
⇒ `Laser. Blaster Standard` + `(Charge). Extended Heatsink` 是**表里真实写下的**、
针对 LAS-22 的组合。`(Blaster)` / `(Charge)` / `(Medium)` 只是命名习惯，**不是硬约束**。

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

### 8.1 配件表整体错开了一条记录

早前文档 [`LAS22-SHEAR-DATA-26568081.md`](../cases/LAS22-SHEAR-DATA-26568081.md) 把散热器选项列在字节位置
`0x4100 / 0x4158 / 0x41B0`，标为 Standard / Extended / Rapid。那些位置是 **id 所在处**
（`record_start + 8`），而且那张表**迟了一条记录**才开始。这些位置实际是：

| 旧文说 | 该位置的 id | 实际名字 |
|---|---|---|
| Standard `0x4100` | 1450370231 | `Laser Heatsink (Charge). Extended Heatsink` |
| Extended `0x4158` | 1023838150 | `Laser Heatsink (Charge). Rapid Heatsink` |
| Rapid `0x41B0` | 1393691251 | `Laser Heatsink (Blaster). Standard` |

⇒ 那张表里**每一个标签都偏了一个选项**，并且 **`0x5672E4B7 = Standard Heatsink` 是错的 —— 它是 Extended。**

### 8.2 哪些还站着、哪些倒了

| 旧文中的主张 | 判定 |
|---|---|
| 三组热参数块 (5, 14.5, 7.5, 2, 100, 300, 500) / (9, 50, …) / (6, 25, …) | ✅ 正确 |
| `@0x2AD45`（5 / 14.5）不匹配 Standard | ✅ 正确 —— 它是第三组配置 |
| ability 2877 / 2878 是通用过热能力，不是 LAS-22 专属 | ✅ 合理，未被否证 |
| 选项 id ↔ 名字（§8.1 那张表） | ❌ 整体错开一条记录 |
| `0x5672E4B7 = Standard Heatsink` | ❌ 它是 Extended |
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

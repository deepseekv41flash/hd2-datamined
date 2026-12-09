# BUZZARD 空中支援家族（build 26926980 · 客户端已预埋，服务端未上架）

> 一句话：客户端里存在一整套新的空中支援（**BUZZARD** = 内部名 `BOMBER.*`，与 EAGLE 同类），
> **9 个战备行**（比上一版本页记的 6 个多 3 个），结构与数值齐全，但**服务端零下发** ⇒ "预埋未上架"。
>
> **2026-12-09 二次解析（本版）修掉了上一版两处硬错误**：①行宽不是 196 而是 **392**（上一版把 196 的
> 半格当成了行宽，行号因此全部翻倍）；②名字 locid 在本 build 位于 **`+0x28`**，不是 400 B 时代的 `+0x2C`。
> 详见 §2 与 [STRATAGEM-FIELDS §1](../tables/STRATAGEM-FIELDS-26088801.md) 的 build 复核块。

## 1. 家族成员（9 行，全部真实存在于战备表）

`generated_stratagem_settings.dl_bin` **组 1（g1）整组就是 BUZZARD**：

| # | 内部名 | 显示名（locid → 文本） | 行 id | 使用次数 | 冷却 |
|--:|---|---|---:|---:|---:|
| 1 | `BOMBER. CARPET (NAPALM)` | 2828579894 → **BUZZARD NAPALM BARRAGE** | 46 | 2 | 45 s |
| 2 | `BOMBER. CARPET (BOMB)` | 1746523391 → **BUZZARD 200KG BOMBING RUN** | 79 | 2 | 45 s |
| 3 | `BOMBER. NUKE` | 3526455643 → **（无文本）** | 156 | 1 | 45 s |
| 4 | `BOMBER. GUNPODS` | 3310795957 → **BUZZARD HEAVY STRAFING RUN** | 109 | 3 | 45 s |
| 5 | `BOMBER. CARPET (SMOKE)` | 939527895 → **（无文本）** | 140 | 3 | 45 s |
| 6 | `BOMBER. CARPET (GAS)` | 1571695738 → **（无文本）** | 20 | 2 | 45 s |
| 7 | `BOMBER. CARPET (WASP)` | 1753118391 → **BUZZARD PURSUIT MISSILE STRIKE** | 125 | 2 | 45 s |
| 8 | `BOMBER. CARPET (500)` | 5598237 → **（无文本）** | 115 | 1 | 45 s |
| 9 | `BOMBER. REARM` | 40532418 → **BUZZARD REARM** | 155 | ∞ | 300 s（回收时间） |

要点：

* **`WASP` 才是"追踪导弹打击"**（显示名 PURSUIT MISSILE STRIKE）。上一版本页把它记成独立的一行，
  现在看它就是 `CARPET (WASP)` —— 弹种代号 WASP，投的是会散开并各自锁敌的追击弹。
* **`GUNPODS` 才是"重火力扫射"**（HEAVY STRAFING RUN）。
* **`NUKE` 是独立行**，不在 CARPET 系列里（单发、1 次、`+0x60`=1）。
* 上一版只记了 6 行 ⇒ **漏了 `CARPET (SMOKE)` / `CARPET (GAS)` / `CARPET (500)`**。

描述文案（有文本的那几条）：

```
CARPET (BOMB)   The Buzzard will drop multiple 200kg bombs, creating a wide carpet of explosions.
CARPET (WASP)   The Buzzard will drop a barrage of pursuit missiles that automatically disperse
                and home in on individual targets near the beacon.
NUKE            The Buzzard will drop a single mini-nuke, obliterating almost any target close to
                impact. Extremely effective.
REARM           Order the Buzzard Bomber to return to the ship, where it can restock its armaments.
```

## 2. ★ 表几何（本版实测，取代上一版的 196 B 说法）

```
generated_stratagem_settings.dl_bin  78,312 B
  = u32 组数(=14) + 14 × [24 B 组头 + payload]
  行宽 = 392 B（不是 196，也不是 400）
  行定位指纹：+0x20 = 组内相对偏移 → 该行的内部名字符串（如 "BOMBER. CARPET (NAPALM)"）
  g1 payload 4,088 B = 9 行 × 392 + 560 B（内部名/描述串池）
```

**行数自检**：14 组共解出 **167 行**，且 `+0x10` 恰是 **1..167 的精确排列**（167 个值全不同、min 1、max 167）
⇒ 行定位无漏无误。ID 在本 build 从 `+0x00` 搬到了 **`+0x10`**（400 B 时代在 `+0x00`）。

**BUZZARD 行的公共特征**（8 条打击行 + 1 条 REARM）：

```
+0x3C category = 0            CloseAirSupport（与 EAGLE 同）
+0x48          = 6            本组恒 6（语义未解，与 EAGLE=4/5、ORBITAL=3 一样按族分）
+0xC8          = 155          = BUZZARD REARM 的行 id ⇒ 8 条打击行都"附赠"REARM
                              （与 EAGLE 家族 8 条全指 54 = EAGLE. REARM 完全同构，已双端验证）
+0xBC cost     = 1            打击行 1、REARM 0
+0xD4 beacon   = 1            Red
+0xE8          = 0xA4C6ED3D   8 条打击行共用；表内仅这 8 处出现 ⇒ BUZZARD 专属"弹药/机体包"
+0xA8 / +0xB0  = 每条打击行 2 个 8 字节 loadout 包 id（见 §4）
+0xC0 enabled  = 1
```

`+0x60`（400 B 时代记作"未知，Eagle 空袭 = 0，EAGLE REARM = 15"）实测是 **f32 小整数**：
`NUKE`=1、`GUNPODS/SMOKE/GAS`=2、`NAPALM/BOMB/WASP/500`=3、两个 REARM 都=15。
**候选语义：投弹波次/通场次数**（1 通场 vs 3 通场），⚠ 未证。

## 3. 与"地毯式轰炸"的关系：**同一个玩法概念，两套互不相干的行**

旧 dlbin 文档里那条"地毯式轰炸"是 **`MISSIONS CLAN STATION. Carpet Bombing Run`**，
它在当前 build 里**仍然存在**（组 7），并且和 BUZZARD 的 CARPET 系列**没有共用任何载荷/包**：

| | 旧文档的"地毯式轰炸" | BUZZARD 的 CARPET 系列 |
|---|---|---|
| 内部名 | `MISSIONS CLAN STATION. Carpet Bombing Run` | `BOMBER. CARPET (BOMB / NAPALM / SMOKE / GAS / WASP / 500)` |
| 显示名 | **CARPET BOMB**（有文本） | BUZZARD 200KG BOMBING RUN 等 |
| 当前 build 存在 | ✓ 组 g7，**行 id 113**（旧 build 记的是 id 106，行已整体重编号） | ✓ 组 g1，行 id 见 §1 |
| 家族 | CLAN STATION 任务行 | 空袭家族 |
| `+0x3C` 分类 | 0（CloseAirSupport） | 0（CloseAirSupport） |
| 冷却 | **900 s** | **45 s** |
| 使用次数 | 1 | 1 / 2 / 3 |
| cost | **5** | 1 |
| 载荷（`+0xA8/+0xB0`） | **全 0（无声明）** | 每行 2 个 loadout 包 id |
| `+0xE8` 包 | `0x25C728B8` | **`0xA4C6ED3D`（8 行共用）** |
| REARM 链 | 无（`+0xC8`=0） | `+0xC8`=155 → BUZZARD REARM |

⇒ **"有关"只在概念层**：两者都是"叫一架轰炸机来铺一片"。
**数据层完全分开**：不同的行、不同的包、不同的载荷、不同的冷却与花费。
`MISSIONS CLAN STATION.` 前缀意味着它走**战队空间站那套任务脚本**，载荷不在战备行里声明（靠任务状态）；
BUZZARD 的是**正规空投战备**，载荷用 loadout 包 id 明写。

## 4. 载荷：每条打击行带 2 个 loadout 包 id

`generated_entities` 里 `LoadoutPackageComponentData`（容器 `0x7A858691`）能查到这些 id 的消费方
（例：`0x07845048E3F5B64C` 命中该块）⇒ 它们是**配装包 id**，不是实体键（在 `generated_entities`
里按实体键查全为 0）。

| 行 | `+0xA8` | `+0xB0` |
|---|---|---|
| NAPALM | `07845048E3F5B64C` | `9F066B7B5617D0C3` |
| BOMB | `853468ECB8B2B3BD` | `36EDA77175D3B678` |
| NUKE | `A32D541A12C6AF80` | `A1434C9EF57B6055` |
| GUNPODS | `CA0F147128F5889B` | `BD3BF0AD3AF25798` |
| SMOKE | `7765BD5FA929AC5D` | `BD3BF0AD3AF25798` ← 与 GUNPODS 同 |
| GAS | `D9E955849D8C500E` | `BD3BF0AD3AF25798` ← 同上 |
| WASP | `20603956C12A6B3F` | `DFC97B3A114D552A` |
| 500 | `106265968562BFAB` | `DFC97B3A114D552A` ← 与 WASP 同 |
| REARM | 0 | `A585D499B10F1C53` |

⇒ 三组"第二个包相同"的配对：`GUNPODS/SMOKE/GAS` 共用一个，`WASP/500` 共用一个。
第一槽逐行不同 ⇒ 第一个包 = 该弹种专属，第二个包 = 共用的投送/机体侧载荷。

### 4.1 ★ 端到端：8 条打击行各自落什么弹、炸多大

第一个包（`+0xA8`）在 `generated_entities` 的 `LoadoutPackageComponentData` 里**唯一对应一个武器实体**
（17 个组件：`EagleComponentData` + `ProjectileWeaponComponentData` + `WeaponData` + `WeaponMagazine`
+ `Wieldable` + `Mount` ⇒ 挂在轰炸机挂架上的件）。该实体的 `EagleComponentData` 给出真正投下的弹种：

| 变种 | 弹药武器实体 | Eagle row | `+16` EaglePayload | `+20` 阵型 | **`+24` ProjectileType** |
|---|---|---:|---:|---:|---:|
| NAPALM | `0x96E9E6EC17C750D7` | 5 | 6 | 0 | **296** |
| BOMB | `0x575428472B5E37F4` | 3 | 6 | 0 | **137** |
| NUKE | `0x58249E9455FD41FC` | 9 | 5 | 6 | **105** |
| GUNPODS | `0x39974F898014EBC4` | 8 | 1 | 0 | **180** |
| SMOKE | `0x568631A3DF0CAD8C` | 6 | 6 | 0 | **331** |
| GAS | `0xC01BC29B92E204F2` | 4 | 6 | 0 | **171** |
| **WASP** | `0x867E6A333846323C` | 7 | 6 | 0 | **34** |
| 500 | `0xCF16A8A87B80CEFF` | 20 | 6 | 0 | **335** |

共同参数：`+8` 投放高度 **600**、`+12` **3**、`+40` **180**。

再追到爆炸与伤害（弹丸表 `+0x90` = 命中爆炸、`+0x9C` = 到期爆炸 → `ExplosionInfo` 的 `+0` label →
`+4` 伤害行 id → `DamageInfo`）：

| 变种 | 弹丸 | 命中爆炸 → 伤害 | 半径(内/外/冲击) | 到期爆炸 → 伤害 | 半径 |
|---|---|---|---|---|---|
| NAPALM | 296 | label 78 → id **409** = 150/150 AP3 demo30 stun60 push70 | 1.6 / 8 / 10 | — | — |
| BOMB | 137 | label 194 → id **473** = 150/150 AP4 demo30 stun15 push20 | 5.3 / 16 / 20 | — | — |
| NUKE | 105 | label 170 → id **440** = 150/150 AP10 demo20 stun40 push20 | 1 / 3 / 6 | label 310 → **id 501 = 10000/10000 AP10** demo60 stun100 push50 | 17 / 25 / 45 |
| GUNPODS | 180 | label 395 → id **230** = 350/200 AP 5/5/4/0 demo30 stun35 push3 | 2 / 4 / 5.5 | — | — |
| SMOKE | 331 | label 205 → id 440（同 NUKE 命中） | 1 / 3 / 6 | label 77 → dmgrow **0** ⇒ **无伤害**（纯烟幕） | — |
| GAS | 171 | label 205 → id 440 | 1 / 3 / 6 | label 85 → id **467 = 2500/2500 AP 6/6/6/6** demo40 stun100 push40 | 1 / 15 / 20 |
| **WASP** | **34** | label **334** → id **416 = 600/600 AP 3/0/0/0** demo30 stun25 push50 | **3 / 5 / 7** | label 334（同一行） | 同 |
| 500 | 335 | label 205 → id 440 | 1 / 3 / 6 | label 291 → id **473**（同 BOMB） | 10 / 25 / 35 |

⚠ `+0x90`/`+0x9C` 的"命中/到期"语义沿用 400 B 时代的弹丸字段图，本 build **未独立复核**；
其余每一跳（弹丸 id → 爆炸 label → 爆炸行 → 伤害 id）都是按表内容回溯的，可逐步重放。

### 4.2 `CARPET (WASP)` 的弹头 = **就是 W.A.S.P. Launcher 的爆炸那一段**

`W.A.S.P. Launcher` 在本 build 里是完整实体 `0xCC786F6491FE7E65`（26 组件：`ProjectileWeapon` row 269、
`Equipment` / `LoadoutEntry` / `WeaponCustomization` / `GuidanceTarget` …）：

```
W.A.S.P. Launcher 0xCC786F6491FE7E65
   ProjectileWeapon row 269 → ProjectileType **45**
      弹丸 45：直击伤害 id **258** = 200/200  AP 6/6/6/6  demo30 stun35 push25
               命中爆炸 label 392 → ExplosionInfo row 238 → 伤害 id **416** = 600/600 AP 3/0/0/0
                                              （半径 2.5 / 5 / 7）
BUZZARD CARPET (WASP)  →  弹丸 **34**
      弹丸 34：**无直击伤害**；命中与到期都是 label 334
               → ExplosionInfo row 258 → 伤害 id **416** = 600/600 AP 3/0/0/0（半径 3 / 5 / 7）
```

⇒ **同一个爆炸伤害行（416），同一个弹丸家族，但不是同一颗弹**：
发射器版是"直击 200 AP6 + 爆开 600 AP3"两段，空袭版只有"爆开 600 AP3"一段、半径略大（3/5/7 vs 2.5/5/7）。

副产物：全表 **只有两行** 携带 `AP(3,0,0,0) / demo30 / stun25 / push50` 这个签名 ——
**416 = 600/600**（WASP）与 **681 = 400/400**（BE-3「Hive」的微导弹 missileC）。
⇒ Hive 的微导弹与 WASP 是同一套破片/爆破模板的两个系数档，不是同一个弹头。

## 5. 完成度判定

| 判据 | 结果 |
|---|---|
| 9 行结构齐全（分类/冷却/次数/cost/beacon/enabled 全部有值） | **✓ 完整** |
| 每行都有内部名与载荷包 | **✓ 完整** |
| REARM 闭合（8 条打击行都 `+0xC8`→155） | **✓ 完整**，与 EAGLE 家族同构 |
| 显示名文本 | **5/9 有**（NAPALM / 200KG / STRAFING / PURSUIT / REARM）；NUKE 只有描述无名字；SMOKE / GAS / 500 三行名字、短名、描述三条 locid 全部取不到文本 |
| `+0xE8` 专属包 | 8 条打击行共用 `0xA4C6ED3D`，REARM 另用 `0x9C0A1D89` |
| 服务端下发 | **0**（MITM 线 489 个抓包文件按 locid 搜 0 命中） |
| 客户端 57 表的战团/货币 id | **0 命中**（战团完全服务端驱动） |

⚠ **本版修正上一版的判据**：上一版把"名字 locid 在字符串里查不到文本"当成"占位/未写完"的证据。
这条**不成立** —— 本 build 的导出串表 `exports/locid-strings-us-full.json` 只覆盖 167 行里的 148 个名字，
连**已上架的 `EAGLE. AIRSTRIKE`（locid 1481032983）**都取不到文本（它在 `refs/strings-en-26088801.json` 里有）。
⇒ **"取不到文本"是导出不全，不是游戏里没有**。要判文案完成度，必须先用 srkit 把**当前 build** 的
字符串包重新抽一遍（现存 `refs/strings-26088801/` 是旧 build 的）。在补齐之前，文案完成度只能记为
**"5/9 确认有文本、其余未知"**，不能记"缺失"。

## 6. 为什么仍判定"未上架"

| 判据 | 结果 |
|---|---|
| 服务端 489 个抓包文件按这 9 个名字 locid 搜 | **0 命中**（MITM 线独立验证） |
| 客户端 57 张 `generated_*.dl_bin` 搜第 27 战团 id 与 4 个货币 mixId | **0 命中** |
| 客户端是否有"按 1..1023 小序号索引物品"的表 | **没有**（战团 `itemIds` 是不透明序号，纯服务端） |
| 战备行里是否有后端 catalogue id / mixId | **没有** —— 整行 392 B 全是 locid、枚举、f32、包 id |

⇒ **BUZZARD 是纯客户端预埋**：结构、数值、载荷包都在客户端；"能不能买/能不能带"由服务端决定。
上线判据：**新战团 16 个位置里出现上表任一名字 locid**，或 **cat 0 新增行的名字 locid 落在上表内**。

## 7. 与社区名单的对应

社区/泄露图里的四条与内部名的真实对应：

```
迷你核打击      → BOMBER. NUKE
追踪导弹打击    → BOMBER. CARPET (WASP)   （"追击弹"= WASP 弹种）
重火力扫射      → BOMBER. GUNPODS
200KG 轰炸      → BOMBER. CARPET (BOMB)
```

社区图里没有、但客户端里也存在：**CARPET (NAPALM)**、**(SMOKE)**、**(GAS)**、**(500)**、**REARM** —— 共 5 条。

## 8. 工具

| 工具 | 用途 |
|---|---|
| 私密仓 `tools/stratagem_rows.py` | 本 build 的行定位与全字段解码（`--list` / `--find X` / `--dump N`）。行定位不靠固定 stride，靠 `+0x20`→内部名的自证指纹，stride 是**量出来**的 |

## 9. ★ 与 EAGLE 系列的同构性：**字段形式完全一样，没有新增字段**

问题：BUZZARD 是不是只是"EAGLE 换弹头 / 换数据 / 换资源"？**逐层比对结论：是，字段层没有任何结构差异。**

### 9.1 战备行层：同一结构，44 个偏移两边都用

把 `EAGLE. AIRSTRIKE`（组 g4）与 `BOMBER. CARPET (BOMB)`（组 g1）逐偏移比对：

```
两边都非零的偏移：44 个
只在一侧非零的偏移：各 1 个 —— EAGLE 的 +0x5C、BUZZARD 的 +0x60
```

那唯一一处差异**不是结构差异，是数据**：全表 167 行里 `+0x5C` 只被 13 行用（`EAGLE. AIRSTRIKE` = 10.0、
12 台载具 = 25.0），`+0x60` 被 83 行用（4.0 ×37 / 13.0 ×12 / 3.0 ×10 / 6.0 ×9 / 15.0 ×4 …），
两个都是普通 f32 字段，与家族无关。

四个"骨架字段"两边取值规则完全一致：

| 字段 | EAGLE | BUZZARD |
|---|---|---|
| `+0x3C` category | 0 (CloseAirSupport) | 0 (CloseAirSupport) |
| `+0xC8` extra stratagem | 8 条全指 **54**（`EAGLE. REARM` 的行 id） | 8 条全指 **155**（`BOMBER. REARM` 的行 id） |
| `+0xA8` 载荷槽① | 可在 `LoadoutPackageComponentData +8` 找到唯一宿主（AIRSTRIKE → row 393、500KG → row 395） | 同（每条打击行唯一宿主，见 §4.1） |
| `+0xB0` 载荷槽② | 表内 0 命中（资产/资源 id） | 同（1~3 处命中全是它自己那一行） |
| `+0x48` | 4 / 5 | 6（同字段不同枚举值） |
| `+0xBC` cost / `+0xD4` beacon | 1 / 1 (Red) | 1 / 1 (Red) |

### 9.2 实体层：连组件集合都完全相等

BUZZARD 的 8 个弹是 8 个**新实体**，每个 17 个组件；与 EAGLE 的弹逐组件比对：

```
EAGLE 弹 0xCA2C37FE5B5D2ACB   17 组件
BUZZARD 弹 0x575428472B5E37F4 17 组件
组件集合是否相等：True   （只在一侧有的组件：无）
```

两边都是 `EagleComponentData + ProjectileWeapon + WeaponData + WeaponMagazine + Wieldable + Mount +
OverlapDamage + Health + Faction + Tag + Visibility + Animation + EffectReference + Encyclopedia +
LoadoutPackage + Unit + WeaponWielder`。

弹本身的参数也全在同一张 `EagleComponentData`（336 B，22 行，其中 **8 行是 BUZZARD**）里，
用的是同样的字段：`+8` 投放高度（全是 **600**）、`+16 EaglePayload`、`+20 EagleAirstrikePattern`、
`+24 ProjectileType`（真正的弹种）、`+32`（几乎全 0）、`+40/+48/+52/+56/+60`（逐行微调，两族默认值相同：180 / 60 / 1.5 / 0.5 / 0.05）。

⇒ 实体层也没有"为 BUZZARD 新加的组件"。

### 9.3 所以差异只有四类，且都不是"结构"

1. **纯数据**：locid、`ProjectileType`、爆炸行、伤害行、冷却（45 s）、次数、payload 包、资产 id。
2. **新增实体行**（不是改指针）：`EagleComponentData` 从 14 行增到 22 行，8 个弹各自一套 17 组件的实体。
3. **新增一条 REARM 行**（id 155，回收 300 s；EAGLE 是 150 s）——机制同构、数值不同、行是新的。
4. **表内分页不同**：BUZZARD 独占组 **g1**（整组 9 行、含自己的内部名串池），EAGLE 在 **g4**。
   组件内部命名也是两套：`BOMBER.*` vs `EAGLE.*`（= 两种机型），飞行员 VO/角色名（`Buzzard 1, standing by.`
   / `Buzzard Pilot`）不在 dl_bin 里，要作者另外录。

### 9.4 一句话

> BUZZARD = **把 EAGLE 的战备行结构与弹药实体结构整套复制一份**，然后只替换
> 「弹种指针 + 爆炸/伤害行 + 载荷包 + 资产 id + 文案 locid + 冷却/次数」，
> 再加一条自己的 REARM 行、并单独放进一个表组。
> **字段形式与 EAGLE 完全一致，没有一个为 BUZZARD 新增的字段。**

## 10. ★ 弹头来源：6 个自建、1 个整套照搬 EAGLE、1 个用通用机炮弹

做法：先枚举**所有能出现弹丸类型（`ProjectileType` 枚举 `0xA2B5F333`）的字段** ——
从 typelib 反推，`generated_entities` 里共 **8 个容器 / 9 个字段**：

```
EagleComponent +24          ProjectileWeaponComponent +0 / +576
SeekingMissileComponent +176  BombardmentComponent +64
OrbitalAbilityComponent +532  SprayWeaponComponent +196
ObjectiveShellComponent +0    0x3A242F14（未命名）+0
```
（另有 `ProjectileInfo+0`、`ExplosionInfo+76` 在各自的表里，不属于实体表。）

再把 8 个 BUZZARD 弹丸 id 反查这 9 个字段的全部行：

| 变种 | 弹丸 | 引用者 |
|---|---:|---|
| NAPALM | 296 | **仅自己** |
| **BOMB** | **137** | 自己 + **EAGLE 弹实体 `0xCA2C37FE5B5D2ACB`**（`EagleComponent` row 2）|
| NUKE | 105 | **仅自己** |
| **GUNPODS** | **180** | 自己 + **3 个非 EAGLE 武器实体**（`ProjectileWeapon` row 51 / 172 / 173）|
| SMOKE | 331 | **仅自己** |
| GAS | 171 | **仅自己** |
| WASP | 34 | 自己 + 容器 `0x3A242F14` row 0 的宿主 `0xFBE953FA904E2385`（= WASP 弹 `EagleComponent+32` 里那个 u64，同一个件）|
| 500 | 335 | **仅自己** |

⇒ **弹丸层：6/8 是全新独有；BOMB 直接复用一颗 EAGLE 弹；GUNPODS 复用通用机炮弹。**

再往下一层看**爆炸行是否复用**（BUZZARD 用到的爆炸 label 集合：
`{77, 78, 85, 170, 194, 205, 291, 310, 334, 395}`），与 EAGLE 的 13 颗弹逐个比：

| 变种 | 命中/到期爆炸 | 与 EAGLE 的重叠 |
|---|---|---|
| NAPALM | 78 → 伤害 409 | 无 |
| **BOMB** | 194 → 伤害 473 | **完全来自 EAGLE**：弹丸 137 / 爆炸 194 / 伤害 473 与 `EagleComponent` row 2 一模一样 |
| NUKE | 170 → 440；到期 310 → **501（10000/10000 AP10）** | 无 |
| GUNPODS | 395 → 230（350/200 AP5/5/4/0） | 无（弹种通用，但爆炸与伤害是自己的）|
| **SMOKE** | 命中 **205** → 440；到期 **77**（dmgrow 0，无伤害）| **205 = `EAGLE. 500KG BOMB` 的命中爆炸**；**77 = `EAGLE. AIRSTRIKE SMOKE` 的爆炸** |
| **GAS** | 命中 **205** → 440；到期 85 → 467（2500/2500 AP6）| **205 = `EAGLE. 500KG BOMB` 的命中爆炸** |
| WASP | 334 → 416（600/600 AP3）| 无（但 **416 = W.A.S.P. Launcher 的 AoE**，见 §4.2）|
| **500** | 命中 **205** → 440；到期 **291** → 473 | **两条都来自 `EAGLE. 500KG BOMB`**（它的弹 PT 257 正是 `+0x90=205 / +0x9C=291`）|

（EAGLE 侧的锚点：`EagleComponent` row 11 → 包 → `EAGLE. AIRSTRIKE SMOKE`；row 12 → 包 → `EAGLE. 500KG BOMB`；
row 2 的包 `0x6C08AB3EF1CE0290` **没有任何战备行引用** ⇒ 是一颗"挂在表里但没人叫"的 EAGLE 弹。）

### 10.1 结论

> **不是"全部自己独有"，但也不是"整套换皮"：**
>
> * **弹丸层**：6/8 独有；`BOMB` **整套照搬**一颗 EAGLE 弹（连弹丸都不新建）；`GUNPODS` 用通用机炮弹（4 个实体共用，非 EAGLE）。
> * **爆炸/伤害层**：另有 `GAS` / `SMOKE` / `500` 三个变种**共用 `EAGLE. 500KG BOMB` 的命中爆炸（label 205 → 伤害 440）**，
>   `SMOKE` 的到期爆炸还与 `EAGLE. AIRSTRIKE SMOKE` 共用，`500` 的到期爆炸直接是 500KG 的那一条（291 → 473）。
> * **三层都完全不与别人共用**的只有 **`NAPALM` 与 `NUKE`**；`NUKE` 是唯一有独立大当量到期爆炸（10000）的。
> * 唯二的外部"跨家族"引用：`WASP` 的 AoE 伤害行 416 = **W.A.S.P. Launcher**（§4.2）；`GUNPODS` 的弹丸 180 = 通用机炮弹。
>
> 工程含义：BUZZARD 的**投送框架与 EAGLE 共用**，弹头是"多数新建 + 少数直接借用"的混合，
> 借用的都是**命中型小爆炸**（500kg 的命中段、烟幕弹的到期段），**主爆/大当量全部是自建**。

### 10.2 ⚠ 重要更正：毒气与烟幕**不是**由"命中爆炸 205"给的

上面那张表只说了"伤害与视觉走哪条爆炸"，但 **`GAS` 的毒气、`SMOKE` 的烟幕都不在伤害/命中爆炸里**，
它们在 **`ExplosionInfo` 的持续体积字段**上。字段名与语义由 HD2Runtime 的既有研究给出
（`refs/hd2runtime-repo/docs/weapon-feeds.md` §Stun-field donors、`research/stun-field-donors-*.json`）：

```
ExplosionInfo +88   FireTemplate
ExplosionInfo +92   StatusEffectTemplateType        （一次性命中施加的状态）
ExplosionInfo +100  persistent_status_volume        （StatusEffectTemplateType：爆炸留下一个该模板的体积）
ExplosionInfo +104  status_volume_effect_time       （秒）
```

原文：*"A lingering area effect is ExplosionInfo `persistent_status_volume` (+100) and
`status_volume_effect_time` (+104, seconds): the explosion leaves a volume of that template."*
体积模板的取值族是 `StaticField / Gas / Smoke / Freezing / …`。

把本 build 爆炸表里**所有带持续体积**的行拉出来（54 行，其中 6 行落在行网格之外属垃圾数据），
按体积模板分组，族内取值高度一致：

| `+100` 模板 | 时长 | fire / SE / 伤害 | 用它的是谁（按弹药/武器回查）| 结论 |
|---:|---|---|---|---|
| **14** | 30 s | 0 / 0 / **0** | `BOMBER. CARPET (SMOKE)`（label 77）、`EAGLE. AIRSTRIKE SMOKE`、另 1 个弹丸 | **烟幕** |
| **16** | 15 s | 14 / 2 / 有 | `BOMBER. CARPET (GAS)`（label 85）、**`EAGLE. Gas AIRSTRIKE`（label 348）**、**`SENTRYS. MORTAR GAS`（label 197）**、另 3 行 | **毒气** |
| 31 | 11.5 s | 17 / 5 / 有 | `CARRYABLE BOMB STING`（label 376，= 石烧器/燃烧弹）| 燃烧体积 |
| 15 | 7–20 s | 14 / 2 / 有 | 4 行（192 / 200 / 24 / 56）| 未定（毒气另一档？）|
| 30 | 10–18 s | 15 / 1 / 有 | 2 行（177 / 402）| 未定 |

⇒ **`BOMBER. CARPET (GAS)` 的毒气 = 与 `EAGLE. Gas AIRSTRIKE`、`SENTRYS. MORTAR GAS` 同一个 `+100 = 16` 模板**；
**`BOMBER. CARPET (SMOKE)` 的烟幕 = 与 `EAGLE. AIRSTRIKE SMOKE` 同一个 `+100 = 14` 模板**。
两者都是**复用既有爆炸体积模板**，只是挂在各自的到期爆炸行上。

同时要修掉 §10 表里一句会误导的写法：

| 变种 | 到期爆炸 | 真实作用 |
|---|---|---|
| **GAS** | label **85**：伤害 467（2500/2500 AP6，半径 1/15/20）+ **体积 16 / 15 s** | 主爆伤害 **+ 毒气云** |
| **SMOKE** | label **77**：伤害行 0（无直伤）+ **体积 14 / 30 s** | **只有烟幕，没有任何直接伤害** |

⚠ 那条与 `EAGLE. 500KG BOMB` 共用的 **label 205 只是"起爆电荷"**（半径 1/3/6、无持续体积、无状态体积），
它给的是命中瞬间的伤害与视觉，**不承担毒气/烟幕语义**。

### 10.3 毒气爆炸 `label 85` 是谁：**弹丸 211 = `ORBITAL. GAS STRIKE` 的炮弹**

把 `ProjectileType` 的 9 个字段全部反查，**弹丸 211 只有一个引用者**：

```
projectile 211  <-  BombardmentComponentData row 12  +64   弹丸列表槽 0
                   宿主实体 0x05F3C83A91075766
                   组件：BombardmentComponent + LoadoutPackage + OrbitalShip + StratagemFiresupport
                   载荷包 0x6369816737A36A40 -> 战备行 ORBITAL. GAS STRIKE
                              （行 id 44、∞ 次、冷却 75 s、cost 1）
```

弹丸 211 自身的关键字段：

```
+0x3C 直击伤害行 276 = 300/300  AP 7/7/6/6  demo50 stun60 push15
+0x90 命中爆炸 85   （半径 1/15/20、伤害 467、**+100=16 毒气体积 / +104=15 s**）
+0x9C 到期爆炸 0
+0x20 400、+0x24 5000、+0x88 80、+0xB8 83、+0xBC 60、+0xC4 12、+0xC8 45、+0xDC 1100
```

⇒ **`BOMBER. CARPET (GAS)` 与 `ORBITAL. GAS STRIKE` 用的是同一个爆炸行 `85`** ——
不是"同模板"，是**同一颗毒气爆炸**。BUZZARD GAS 只是把它挂在"到期"那一格，轨道气打击挂在"命中"那一格。

### 10.4 `+100 = 16` 就是 `Gas` 的三方交叉验证

| 爆炸 | `+100` / `+104` | 载体 |
|---|---|---|
| 85 | 16 / 15 s | **`ORBITAL. GAS STRIKE`**（弹丸 211）+ **`BOMBER. CARPET (GAS)`**（弹丸 171）|
| 348 | 16 / 15 s | **`EAGLE. Gas AIRSTRIKE`** |
| 197 | 16 / 15 s | **`SENTRYS. MORTAR GAS`** |
| 189 | 16 / 15 s | 实体 `0x0416984F4922757B`，百科名 **"Gas"**（15 组件、可投掷/放置）|
| 284 | 16 / 15 s | **`EMPLACEMENTS. GAS MINE DEPLOYER`** 的 `MinefieldComponentData +24`，+ 一枚毒气雷 throwable `0x693028644D27FFEF` |
| **101** | **16 / 10 s** | **S-11 `Speargun`**（`0x3828E2051AA9E897`，百科："…projectiles release a cloud of gas on impact"）|

最后一行是决定性的独立对照：HD2Runtime 的既有研究写的是
*"The Speargun's gas cloud is exactly this: its spear ends in an explosion with the **Gas** template for **10 s**."*
—— 本 build 里 S-11 的弹丸 131 的爆炸 101 正好是 `+100=16 / +104=10 s`。
⇒ **`+100 = 16` 即 `StatusEffectTemplateType_Gas`**，不是推断。

### 10.5 撤回一条误读

上一轮我说"弹丸 211 的 `+0xF4 = 189`，所以 189 也有弹丸引用"—— **这条是错的**。
`+0xF4` 在几乎每颗弹丸里都有值（125 / 61 / 60 / 181 …），它不是爆炸类型字段，值落在爆炸 label 数值区间纯属巧合。
`189` 的真实引用是 `ExplosiveComponentData row 59 +36`（见 §10.4 表格）。

### 10.6 ★ "起爆电荷"到底是什么：`impact_explosion` 那一支

字段名有现成的权威来源（`refs/hd2runtime-repo/docs/attack-outputs.md` §Slots）：

| 字段 | 成员 | 官方说明 |
|---|---|---|
| `hd2.fields.projectile.direct_damage` | **+60** DamageInfoType | 直击的伤害 / 穿甲 / 状态 |
| `hd2.fields.projectile.impact_explosion` | **+144** ExplosionType | **released when the projectile hits** |
| `hd2.fields.projectile.expiry_explosion` | **+156** ExplosionType | **released when the projectile expires** |

即：`+0x3C` / `+0x90` / `+0x9C` 是三支**互相独立**的钩子（直击伤害 / 击中时释放的爆炸 / 到期时释放的爆炸）。
373 颗弹丸的分类：`impact+expiry 都有` **40**、`只有 impact` **142**、`只有 expiry` **9**、`都没有` **182**。

**205 的完整使用面只有 4 颗弹丸，而且这 4 颗共用同一套"接触包"**：

| 弹丸 | 归属 | `+0x3C` 直击伤害 | **`+0x90` impact** | `+0x9C` expiry |
|---|---|---|---|---|
| 257 | **EAGLE. 500KG BOMB** | 265 | **205** | 291（473、半径 10/25/35）|
| 335 | **BOMBER. CARPET (500)** | 265 | **205** | 291（同上，同一行）|
| 171 | **BOMBER. CARPET (GAS)** | 265 | **205** | **85（毒气云）** |
| 331 | **BOMBER. CARPET (SMOKE)** | 265 | **205** | **77（烟幕）** |

```
direct_damage 265 = 2000 / 2000   AP 7/7/7/7   demo50 stun20 push15     ← 直击伤害
impact  205      = 150  / 150     AP 10        demo20 stun40 push20
                   半径 1 / 3 / 6 m，fire 14、SE 7、**+100 无持续体积**  ← 接触小爆
expiry  按变种     = 毒气云 / 烟幕 / 473 大爆 / 10000 核爆
```

⇒ **205 不是"通用起爆特效"，而是这 4 颗重炸弹共用的"接触爆炸"**：
弹丸**砸到东西**时给一发小范围高穿甲（AP 10）的接触爆 + 直击伤害 265；
真正的载荷（气云 / 烟幕 / 大当量）挂在 **expiry** 那一支。

**旁证：205 与 NUKE 用的 170 是一对双胞胎。** 两行 152 字节逐 dword 比，只有 **3 个**不同：

```
+0x00  205 vs 170          label 本身
+0x28  70192 vs 70200      ← 资源 id（连号，像命中特效资源）
+0x40  3803630160 vs 2871140711   SurfaceImpactType
其余全部逐字节相同（伤害 440、半径 1/3/6、fire 14、SE 7、无体积）
```
⇒ 同一发接触爆的两个视觉变体，按"砸到什么表面/哪一型炸弹"分工。

⚠ 仍未定（数据到头了，需要 RE 或实机）：见 §11。

## 11. 未定项：`impact` 与 `expiry` 的运行期语义

§10.6 已经把"205 是什么"从数据侧定死（= `impact_explosion`，4 颗重炸弹共用的接触爆，与 NUKE 的 170 是双胞胎）。
剩下四件事**只能从运行期拿**：

| # | 问题 | 为什么数据不够 | 验证手段 |
|--:|---|---|---|
| 1 | `impact` 与 `expiry` 的**触发条件分界**：命中实体 / 命中地形 / 命中水面 / 寿命耗尽，各走哪一支 | 表里只有"两支都存在"，没有触发谓词 | RE：找弹丸 tick 里两处 spawn-explosion 的调用点及其前置分支 |
| 2 | **是否互斥**：命中实体后还会不会继续走 `expiry` | 决定"毒气雷直接砸中敌人时还会不会放气"这一条玩法事实 | 实机（用已上架的 `EAGLE. 500KG` 代理：impact 205 + expiry 291，砸中敌人看 291 是否仍触发）|
| 3 | `+0x28` 资源 id（70192 / 70200）与 `+0x40 SurfaceImpactType` 如何解析成粒子/音效；为什么 500KG 与 NUKE 要用两发不同的接触爆 | 这两个都不是表内引用 | RE：找这两个字段的读者 |
| 4 | `direct_damage 265` 与 `impact 205` 是否**同帧叠加**（两段伤害同时结算）| 同上 | RE 或带读数的实机计量 |

**建议的 RE 简报（最小范围）**：

```
目标：ProjectileSettings +144 (impact_explosion) 与 +156 (expiry_explosion) 的触发路径
输入：本 build game.dll 镜像；弹丸 tick 的更新函数
产出：① 两支的调用点与前置分支（什么条件走哪一支）② 是否互斥 ③ +0x28 / +0x40 的读者
判据：调用点必须给出分支条件，不能只给"某处 call spawn_explosion"
```

### 11.1 RE 线第一轮回执（2026-12-09，落他们仓 `SHIELD-TRISTATE-RE-ANSWER.md` §19 / `d1c2289`）

**新结构：运行时爆炸槽池（✓ disasm，函数 `0x13B6C60`）**

```
0x13B6C60  cmp  edx, 8 / jae 0x13B6F28     ; 槽数 = 8
0x13B6C97  lea  r14, [rcx + 0x1AAA8]       ; 槽池 = owner + 0x1AAA8
0x13B6CA1  imul r9, r12, 0x98              ; 槽宽 = 152 = ExplosionInfo size64
0x13B6CAF  mov  ecx, [r14]                 ; slot+0x00 = label
0x13B6CB2  mov  byte [r14+0x91], 0         ; slot+0x91 = 占用位
0x13B6CDE  mov  r8d, [r14+0x28]            ; slot+0x28 = 资源 id
0x13B6CF5  call 0x13B8100                  ; (label, id)
0x13B6D32  mov  rcx,[r14+0x30] ; call [r8+0x60]
```
槽内布局：`+0x00 label / +0x04,+0x08,+0x0C,+0x10,+0x14 / +0x28 资源 id / +0x30 指针 / +0x91 占用位`。
**全镜像只有 18 处代码引用该槽池**（`+0x1AAA8`），集中在 `0x13B2xxx–0x13B9xxx` ⇒ 有界查询。

**Q3-a 已答：`ExplosionInfo +0x28` 是资源句柄**

```
0x13B8100  0x13B810E mov rax,[rip+0x1B0C5CB] → 0x2EC46E0（全局）
           0x13B811A mov rcx,[rax+0x18]
           0x13B811E mov rax,[rcx+0x1A8]
           0x13B8125 mov ecx,edx          ; id
           0x13B8127 call rax             ; 按 id 走资源系统的虚调用
```
⇒ 与 §10.6 的数据结论一致：205/170 的差别**只是资源句柄**（70192 / 70200 连号），不是行为。
（资源是粒子还是音效未细分。⚠ 该函数写的是 `[slot+0x91] = 0`，先读旧 label 再释放 —— 从形态看更像**释放/回收**那一支，
"填槽"应当写 `1`，已请 RE 复核；因此 `0x13B8100` 到底叫"引用"还是"释放"暂记未定。）

**Q3-b 未找到**：`+0x40 SurfaceImpactType` 的语义读者。269 处 `imul ×0x98` 行寻址后跟 45 条指令内，
该偏移的命中**全是 `movups` 整段拷贝**，没有取值后判断/调用。⇒ 记 **"未找到"**，不记"不存在"。

**Q1 / Q2 / Q4 未找到**，但有一条有信息量的负结果：

> `imul ×0x110`（272，弹丸行寻址）之后直接读该行 `+0x90/+0x9C` ＝ **0 处**
> ⇒ 这两个 label **不是 tick 时回表读**，而是 **spawn 时已拷进弹丸实例**。
> 所以按 `+0x90/+0x9C` 全局 grep 不可能定位触发点（`+0x90` 在 game.dll 有 563 处、`+0x9C` 有 593 处无关复用）。

**RE 已排除的四个假阳性**（记下来免得重复劳动）：

| 候选 | 排除原因 |
|---|---|
| `0xC7A250` 里 `[rsi+0x90]`/`[rsi+0x9C]` → `call 0x1360C90` | **HUD 设置 JSON 序列化**（相邻写 `"hud_tooltips"` / `"hud_stamina"` / `"hud_crosshair"`），那是递增字段偏移 |
| `0x13BC720` 的"label 来自 +0x90" | 实际是 **`[rsp+0x90]`**（栈），过滤时漏排除栈基址 |
| `0x11C5416`（`imul×272` 邻域同时见 +0x3C/+0x90/+0x9C） | 是 **ProjectileSettings 逐字段相等比较**（`mov eax,[rdx+0x90]; cmp [rcx+0x90],eax`），不是触发点 |
| `0x6F2D85` / `0x6F4340` | 整段结构体拷贝 |

### 11.2 我方对 RE 摘录的两处复核（已回信，待他们重取）

| # | 我要他们重查的点 | 证据 |
|--:|---|---|
| 1 | `0x13B6C60` 是**释放**侧不是填槽侧 | 它写 `[slot+0x91] = 0`，且先读旧 label 再释放；填槽应写 `1` |
| 2 | "`+0x04..+0x14` 五个 id 走同一函数"与表内容冲突 | 本 build 有效行的这 5 个 dword = `{伤害 id, 0, 0, 半径1(float), 半径2(float)}`；`+0x08/+0x0C/+0x1C/+0x24` 在 445 条有效行里 433~445 行为 0（非零的 11/10/13/6 处全落在表尾垃圾行）；把 `1.0f` 喂进资源释放函数不成立 |

建议给 RE 的过滤方式：18 处引用按 `mov byte [rX+0x91], 1`（填）/ `,0`（清）分组，先取"填"那组再找调用者。

### 11.3 RE 线第二轮回执（`4e7e422`）—— 两处复核全部有结论，其中一条推翻了我的假设

**① 填/清成对，我的"释放侧"判断被采纳**

```
清槽 0x13B6C60   ...  mov byte [r14+0x91], 0     ; 先读旧 label → 释放 → 清 0
填槽 0x13B6300   ...
   0x13B6339  mov edx,[rdx+0x50]      ; 目标槽索引
   0x13B633F  call 0x13B6C60          ; ★ 填之前先清目标槽
   0x13B64A8  mov [r14+0x8C], edi     ; =0
   0x13B64AF  mov byte [r14+0x91], 1  ; ★ 占用=1（填）
   0x13B64BF  mov byte [r14+0x91], dil; 失败路径=0
   0x13B6567  cmp byte [r14+0x90], dil; 另有 +0x90 标志字节
```
全镜像写 `1` 的只有 9 处，落在爆炸区的就是 `0x13B64AF`。

**② ★ 我的假设被推翻：`owner+0x1AAA8` 的 8×152 是运行时爆炸实例池，不是 `ExplosionInfo` 行拷贝**

判据只有一条，且极干净：

```
填槽侧 0x13B6514  mov rcx, qword ptr [r14+0x20]   ; 把 +0x20 当【指针】解引用，传给 0x527D90 / 0x13B42A0
数据行            +0x20 = 30.0f / 75.0f / 250.0f  ; 是【f32 半径】
```
同一个字段不可能既是指针又是半径 ⇒ **只是尺寸同为 152，字段布局不同**。
所以"别把 `1.0f` 喂进资源释放函数"这条**在数据行上完全正确**，错的是我顺手把它套到了运行时段上。
运行时槽的真实语义（RE）：`+0x04..+0x14` = 运行时句柄（非零则逐个释放）、`+0x28` = 另一个句柄（205→70192 / 170→70200 与数据自洽）、
`+0x38` = u64（传给 `0x1316F10`）、`+0x30` = 指针（走虚函数释放）、`+0x90/+0x91` = 两个标志字节。

`0x13B8100` 的措辞按我要求改成「按 id **释放/引用**资源句柄（查 vs 释放待定）」。

**③ Q1 进展（未完）**：填槽链已上爬

```
0x13B6300  ← 0x13B96A8 (in 0x13B85C0: mov eax,[rbp+0x40]; imul r8,rax,0x98; add r8,0x1AAA8; add r8,r12)
           ← 0x1417B91 (in 0x14173B0: lea rcx,[r15+0x269C270]; movaps xmm1,xmm7; call 0x13B85C0)
           ← 0xB280D3  (fn 0x14173B0 的唯一调用者)
```
但 `0x14173B0` 内同时有 `'%s/Stats/profile/%u/summary'` ⇒ 是个大而杂的更新函数，**不能据此认定它是弹丸 tick**。
下一轮：确认 `call 0x13B85C0` 的实参（`rcx = r15+0x269C270`、`xmm1`）是否由命中事件驱动。

## 12. 实机测试路线：用 `+0xC8` 把 BUZZARD 挂到 **RESUPPLY** 上

### 12.1 为什么是 Resupply

- 旧路线验证过的宿主就是 **RESUPPLY**：带上它就白送额外战备，**不占配装位**，且能**同时带多条**（历史最高 **7 跳**）。
- Resupply 是默认战备，**永远在配装里**，所以不需要改配装、不依赖解锁。
- 本 build 的宿主行：`CONSUMABLES. RESUPPLY` = **行 id 36**（组 g3，文件偏移 `0x2A08`），当前 `+0xC8 = 0`。

### 12.2 本 build 的现成 id（392 B 行，id 在 `+0x10`）

```
宿主  36  CONSUMABLES. RESUPPLY      @0x2A08   +0xC8 = 0 （改成链首）
BUZZARD
  79  CARPET (BOMB)     @0x1990      46  CARPET (NAPALM)   @0x1808
 156  NUKE               @0x1B18     109  GUNPODS          @0x1CA0
 140  CARPET (SMOKE)     @0x1E28      20  CARPET (GAS)      @0x1FB0
 125  CARPET (WASP)      @0x2138     115  CARPET (500)      @0x22C0
 155  REARM              @0x2448   （+0xC8 = 0，链尾）
```

### 12.3 两条可跑的链（都无环，各自以 REARM 收尾）

```
链 A（7 跳，对齐历史记录）
  36 → 79 → 156 → 109 → 46 → 125 → 115 → 155 → 0
  即 Resupply 附赠：200KG / NUKE / GUNPODS / NAPALM / WASP / 500 / REARM

链 B（补完剩下三个 + 毒气烟幕）
  36 → 20 → 140 → 155 → 0
  即 Resupply 附赠：GAS / SMOKE / REARM
```

⚠ 代价：BUZZARD 那 8 条打击行原本 `+0xC8` 都指向 155（自带 REARM）。挂链会**覆盖**其中 6 条的该字段 —— 只要链尾回到 155 就仍有 REARM，不进环即可。

### 12.4 落地方式（内存写，因为改盘路线已死）

```
锚点：ASCII "BOMBER. CARPET (NAPALM)"，文件偏移 0x25E0（表内唯一）
      base = 进程内命中地址 − 0x25E0
行  = base + 文件偏移（上表已给）
写   = +0xC8 (u32) ← 下一跳 id
守卫：写前校验宿主行 +0x10 id == 36 且 +0x28 locid 命中已知值；写后回读；
     逐跳写完后跑一次"从 36 顺着 +0xC8 走，必须在 155 后归 0"的环检测
```

### 12.5 成功判据（沿用旧文档的 ✓✓ 判据）

1. 战备条**出现** BUZZARD 条目（名字或缺文本都算出现）；
2. **能按呼叫码**；
3. **掉下来预期的东西**（200KG 出炸弹、GAS 出毒气云、NUKE 出 10000 大当量）。

若只满足 1/2 不满足 3 ⇒ 大概率是 `+0xB0` 那个**表外资产 id** 的资源未驻留（紫问号 / 空投无实体），
此时改用「整行移植」：把宿主行除 `+0x10` 外的 388 B 全抄成 BUZZARD 行，让资源走它自己的加载路径。

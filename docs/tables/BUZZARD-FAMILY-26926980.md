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

#### `+16` 是什么：**`EaglePayload` 枚举**（不是数量）

- 归属：`EagleComponentData`（`generated_entities`，**资源侧**）⇒ 改战备行（`+0x50/+0x68/...`）**改不动它**，
  这条与 `STRATAGEM-SETTINGS-DECODED.md`「炸弹数 / 齐射数 / Capacity 在资源侧」的结论一致。
- **`+16` 的声明类型是 `EaglePayload`（类型 id `0x0656AA08`）—— 这是个枚举，不是数量。**
  同一行的另两个字段也按类型取名即可确认这套口径：
  `+20` = **`EagleAirstrikePattern`**（`0x50E28C2A`）、`+24` = **`ProjectileType`**（`0xA2B5F333`，已由弹种反查独立证实）。
  类型名来自 `state/dl_type_hash_map.json`（6,696 条）；本 build 的 typelib **成员名与枚举成员名都被剥掉**
  （`lib.name()` 对任何类型都返回 `None`），所以**只能到"字段类型"这一层，枚举各值的含义查不到**。
- ⇒ **"投几发"不在 `EagleComponentData` 里。** 这解释了为什么 NUKE 的 `+16 = 5` 却只投 1 发
  （实机 + 卡面 "drop a **single** mini-nuke"）、`EAGLE. 500KG BOMB` 的 `+16 = 5` 也只掉 1 颗。
- 曾经的错误推断（已作废）：把 `+16` 当"每趟投弹数 / Capacity"，并用 `EAGLE. AIRSTRIKE`（row 2）的
  `+16 = 6` ↔ wiki `Capacity = 6` 当锚点。那是**单点巧合**（`500kg` 的 `+16=5` vs wiki `cap=1`、
  `Strafing` 的 `+16=4` vs `cap=100`、`Smoke` 的 `+16=5` vs `cap=8` 全部对不上）。
- **wiki 的 `cap` 才是那个"携带/投弹总量"字段，但它是资源侧的另一个值**，
  已排查 `EagleComponentData` 全 336 B（没有任何一列出现过 100 或 8）与 `WeaponMagazineComponentData`
  （八个变种全是 1/17/28/28/28）⇒ **位置未定**。

**BUZZARD 八个变种的 `+16`（全部独立复核过）**

| 变种 | BOMB | NAPALM | WASP | GAS | SMOKE | 500 | **NUKE** | **GUNPODS** |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `+16` | 6 | 6 | 6 | 6 | 6 | 6 | **5** | **1** |
| `+20` 阵型 | 0 | 0 | 0 | 0 | 0 | 0 | **6**（唯一非 0）| 0 |
| 战备行 `+0x60` | 3 | 3 | 3 | 2 | 2 | 3 | **1** | **2** |

**卡面实测（2026-12-09，`BUZZARD MINI-NUKE STRIKE`）**

| 卡面字段 | 值 | 对应行内字段 |
|---|---|---|
| CALL-IN TIME | **10.00 SEC** | **未定位**（此前只知道 `200KG` 是 11.00 SEC；`+0x54/+0x58/+0x5C` 全为 0）|
| USES | **1** | ✓ `+0x50 = 1`（同一局 `200KG` 卡面 USES 2 ↔ `+0x50 = 2`，双证）|
| COOLDOWN TIME | **N/A** | **已解释（用户口径）**：USES 只有 1，用完只能靠 REARM 刷新次数 ⇒ "两次使用之间的冷却"没有意义，UI 显示 N/A。交叉印证：`200KG` 的 USES=2 ⇒ 卡面显示 **45 SEC**；两行 `+0x68` 都是 45.0，所以卡面显示的是**间隔冷却**而不是那个时长本身 |
| ITEM TRAITS | EXPLOSIVE / BUZZARD / ANTI-TANK | 客户端 traits |

**两个"数量"候选别混（注意：`+16` 不是数量，见上）**：
- `EagleComponentData +16` —— 资源侧弹位/编队槽数（本节，有 1 个外部锚点 + 1 个反例）；
- **战备行 `+0x60`** —— f32 小整数，候选语义"**投弹波次 / 通场次数**"（NUKE 1、GUNPODS/SMOKE/GAS 2、
  NAPALM/BOMB/WASP/500 3、两个 REARM 都 15），**⚠ 未证**。它才是战备行里唯一还没定性的"数量"字段。

再追到爆炸与伤害（弹丸表 `+0x90` = 命中爆炸、`+0x9C` = 到期爆炸 → `ExplosionInfo` 的 `+0` label →
`+4` 伤害行 id → `DamageInfo`）：

| 变种 | 弹丸 | 命中爆炸 → 伤害 | 半径(内/外/冲击) | 到期爆炸 → 伤害 | 半径 |
|---|---|---|---|---|---|
| NAPALM | 296 | 78 → 409 = **250/250** AP3 demo30 **stun50 push40** | 1.6 / 8 / 10 | — | — |
| BOMB | 137 | 194 → 473 = **1500/1500 AP6** demo50 stun100 push40 | 5.3 / 16 / 20 | — | — |
| NUKE | 105 | 170 → 440 = **100/100 AP3** demo40 stun10 push40 | 1 / 3 / 6 | 310 → **501 = 10000/10000 AP10** demo60 **stun50 push100** | 17 / 25 / 45 |
| GUNPODS | 180 | 395 → 230 = 150/150 AP3 demo40 stun30 push30 | 2 / 4 / 5.5 | — | — |
| SMOKE | 331 | 205 → 440 = 100/100 AP3 demo40 stun10 push40 | 1 / 3 / 6 | 77 → **伤害行 0 ⇒ 无伤害**（纯烟幕）| 12 / 12 / 0 |
| GAS | 171 | 205 → 440 = 100/100 AP3 demo40 stun10 push40 | 1 / 3 / 6 | 85 → 467 = **0/0 AP6** demo50 stun10 push40（**直伤 0**；毒气走体积模板，见 §10.2）| 1 / 15 / 20 |
| **WASP** | **34** | 334 → **416 = 600/600 AP3** demo30 stun25 push50 | **3 / 5 / 7** | 334（同一行）| 同 |
| 500 | 335 | 205 → 440 = 100/100 AP3 demo40 stun10 push40 | 1 / 3 / 6 | 291 → 473 = 1500/1500 AP6 demo50 stun100 push40 | 10 / 25 / 35 |

**★ 2026-12-09 20:2x 全表按 typelib 解码重放（`tools/table_export.py` 导出三张表，353/445/683 行），
上表已整体替换。上一版有 4 行是错的**（NAPALM / BOMB / NUKE 命中 / GAS 到期），
**错因已查明，不是"旧字段图"**：错值来自 wiki 的数据模块 `refs/wiki/modules/Decodedata-Attacks__stratagems_data.json.raw`
的 `damage` 块 —— 其中 `P5_dm = {dmg 350, dmg2 200, ap 5/5/4/0, demo 30, stun 35, push 3}`
与本表 GUNPODS 那行的旧值**逐字相同**。⇒ 那几行是**把 wiki 模块里的某条伤害记录错配到了别的变种上**，
不是从本 build 表里读出来的。这也解释了为什么它们的"AP 5/5/4/0"是 4 个值 —— 那是 wiki 的 `ap1..ap4` 写法，
而表里的 `+12` 是"AP 类 + 3 个 AP 槽"（本族八条全是 `X/0/0/0`）。
已正确的三组：GUNPODS、SMOKE、WASP、500。

**列语义（本次已用锚点校准，勿再猜）**
- 弹丸行 `+144` = 命中爆炸、`+156` = 到期爆炸（0 = 无）；两张表都**按 `+0` 取 id，不是行序**（按行序会整体错位）。
- 爆炸行 `+4` = 伤害行 id，`+16/+20/+24` = 内/中/外半径（f32）。
- 伤害行 `+4` = **血量伤害 / 耐久伤害两个 u32**（锚点：NUKE 到期 = 10000/10000 与原文档一致）；
  `+12` 前 4 字节 = **AP 类 + 3 个 AP 槽**（本族八条全是 `X/0/0/0`，**不是**"5/5/4/0"这种多值）；
  `+28/+32/+36` = 拆解 / 硬直 / 冲量。

⚠ 原文这条告警保留（它预测了这次发现的错误）：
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
| 显示名文本 | **游戏内实测（2026-12-09）**：`200KG BOMBING RUN` / **`MINI-NUKE STRIKE`** / `HEAVY STRAFING RUN` / `NAPALM BARRAGE` / `PURSUIT MISSILE STRIKE` 五条**都有名字**；`CARPET (500)` **实机确认无名字**（名字位空白）；`SMOKE` / `GAS` / `REARM` 本轮未上屏（导出串里 REARM 有文本）|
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
| **GUNPODS** | **180** | 自己 + **3 个武器实体**（`ProjectileWeapon` row 51 / 172 / 173）—— 见 §10.6，其中 row 51 用的就是 **`eagle_gunpod`** 模型 |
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
> * 唯二的外部"跨家族"引用：`WASP` 的 AoE 伤害行 416 = **W.A.S.P. Launcher**（§4.2）；`GUNPODS` 的弹丸 180 = **`Rocket_15x100mm_std`**（标准 15×100mm 火箭弹，四个引用者全部是本 build 新增，见 §10.6）。
>
> 工程含义：BUZZARD 的**投送框架与 EAGLE 共用**，弹头是"多数新建 + 少数直接借用"的混合，
> 借用的都是**命中型小爆炸**（500kg 的命中段、烟幕弹的到期段），**主爆/大当量全部是自建**。

### 10.6 ★ `GUNPODS` 弹丸 180 的四个引用者全部查实（2026-12-09 20:0x）

弹丸 **180** 的 wiki 枚举名 = **`Rocket_15x100mm_std`**（标准 15×100mm 火箭弹）。

反查「能出现 `ProjectileType` 的 9 个字段」后，`ProjectileWeaponComponent+0 == 180` 的引用点**正好 4 个**，
且**四个实体全部是本 build 新增**（`entity_index.py --compare plaintext-26568081` 全部标 `NEW`）：

| # | 实体键 | `ProjectileWeapon` row | 定性 |
|---|---|---|---|
| 1 | `0x39974F898014EBC4` | 170 | **`BOMBER. GUNPODS` 自己**（带鹰组件 / 弹匣 / 百科 / 装载包全套 17 个组件）|
| 2 | `0x3E86054A257D2316` | 51 | 单位物理资源 `0xFCE722B5EF57E4B6` = **`content/fac_helldivers/vehicles/eagle/weapons/eagle_gunpod`**（老鹰机炮吊舱模型）|
| 3 | `0xBC48B948A795E350` | 172 | 匿名武器桩：单位物理资源 `0x0A9DCFE3FBF0E52A`，位于包 **`ca0f147128f5889b`** |
| 4 | `0x02DBEC8850DC40EA` | 173 | 同上：`0xB35A4EB56E10A870`，**同一个包**；Unit 行 1210 / 1211 相邻 |

**两条关键判据**

1. 包 `ca0f147128f5889b` **正是 `BOMBER. GUNPODS` 自己的 `+0xA8` 载荷包**（`0xCA0F147128F5889B`）
   ⇒ #3 / #4 是**装在 BUZZARD 吉普载荷包里的机炮武器桩**，不是外部借用。
2. `eagle_gunpod` 物理 id 在三份 `generated_entities.dl_bin` 里的出现次数：
   **26926980 = 11**，而 26568081 / 26251122 **各 = 10** ⇒ 本 build **正好多了一个实体**在用它，就是 #2。
   因此 #2 是"**新建的、用老鹰机炮吊舱模型的实体**"，不是老鹰原本就有的那个。

**⚠ 更正上一版**：§10 原写"3 个**非 EAGLE** 武器实体"，不准确 —— #2 用的就是 `eagle_gunpod` 模型。
正确的说法是：**4 个引用者全部本 build 新增；其中 1 个用老鹰机炮吊舱模型，2 个在自己载荷包内，1 个是 GUNPODS 本体。**

### 10.7 ★ GUNPODS 的伤害链与 **EAGLE STRAFING RUN 不同**（2026-12-09 20:1x，含对 §10 一处更正）

用 typelib 解码导出三张表（`tools/table_export.py`，行数 373 / 445 / 683）后逐步重放。
**索引口径**：三张表都按 `+0` 取 id（**不是行序**——按行序取会整体错位）。

#### A. 两条链（实测）

| | **BUZZARD GUNPODS** | **EAGLE STRAFING RUN**（`eagle_gunpod` 既有实体）|
|---|---|---|
| 武器实体 | `0x3E86054A257D2316`（`ProjectileWeapon` row 51，**本 build 新增**）| `0xFCE722B5EF57E4B6`（`ProjectileWeapon` row 58，**本 build 前就有**）|
| 弹丸 id | **180** | **17** |
| 口径 / 初速 / 质量 | **40 mm** / 820 / 120 | **23 mm** / 1050 / 400 |
| 命中爆炸 | **395** | **51** |
| 到期爆炸 | 无（0）| 无（0）|
| 伤害行 | **230** | **383** |
| 伤害（双值）| **150 / 150** | **350 / 350** |
| AP（`+12` 首字节）| **3** | **3** |
| 拆解 / 硬直 / 冲量（`+28/+32/+36`）| **40 / 30 / 30** | **30 / 35 / 5** |
| 爆炸半径（内/中/外，爆炸行 `+16/+20/+24`）| **2 / 4 / 5.5** | **2.5 / 5 / 6.5** |

**⇒ 不是同一发弹，伤害链完全不同。** 概括：GUNPODS **单体伤害更低（150 vs 350）、半径更小**，
但**冲量高 6 倍（30 vs 5）、拆解更高（40 vs 30）** —— 更偏"打击退和拆件"的重扫射，而不是更高的直接杀伤。

#### B. ⚠ 更正 §10 表里 GUNPODS 那一行

上一版写 `350/200 AP 5/5/4/0 demo30 stun35 push3`，**与实测不符**。实测 `爆炸 395 → 伤害 230 = 150/150，AP 3，demo40/stun30/push30`。
错因：`350`、`stun35`、`demo30` 这几个数其实来自**扫射那条伤害行 383**，被混进来了；
半径 `2/4/5.5` 则是对的（属于 395）。已就地更正。

#### C. 校验锚点（证明列语义没读错）

| 伤害行 | 实测 | 文档既有口径 |
|---|---|---|
| 501（NUKE 到期）| `+4` = **10000 / 10000**，`+12` 首字节 = **0x0A = 10** | 10000/10000 AP10 ✓ |
| 473（BOMB 到期）| 1500/1500，AP 6 | 与 EAGLE 一致 ✓ |
| 440（205 命中）| 100/100，AP 3 | 文档口径 ✓ |

#### D. 一条未证边界

"EAGLE STRAFING RUN 用的就是 `0xFCE722B5EF57E4B6` 这个实体"是**按模型名 `eagle_gunpod` 推断**的，
不是从战备行的调用关系上证的。**已证的是**：该既有实体打弹丸 17、走爆炸 51 → 伤害 383；
BUZZARD GUNPODS 走的是本 build 新建的另一个 gunpod 实体打 180。两者的弹和伤害链确实不同。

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

### 11.1 RE 侧两轮回执：一条**整条撤回**，三条保留

**✅ 仍然有效的三条**

| 项 | 内容 |
|---|---|
| Q3-b | `+0x40 SurfaceImpactType`：269 处 `imul×0x98` 行寻址后跟 45 条指令内，该偏移的命中**全是 `movups` 整段拷贝**，没有取值后判断/调用 ⇒ **未找到**（记"未找到"，不记"不存在"）|
| 假阳性排除 | 四条：①`0xC7A250` 是 HUD 设置 JSON 序列化（相邻写 `"hud_tooltips"` / `"hud_stamina"` / `"hud_crosshair"`）②`0x13BC720` 的"label 来自 +0x90"实为 `[rsp+0x90]` 栈 ③`0x11C5416` 是 ProjectileSettings 逐字段相等比较 ④`0x6F2D85` / `0x6F4340` 是整段结构体拷贝 |
| 负结果（有信息量） | `imul×0x110`(272) 之后直接读该行 `+0x90/+0x9C` ＝ **0 处** ⇒ 两个 label **不是 tick 时回表读**，而是 **spawn 时已拷进弹丸实例** ⇒ 按偏移全局 grep 不可能定位触发点（`+0x90` 在 game.dll 有 563 处、`+0x9C` 有 593 处无关复用）|

**❌ 整条撤回：`owner+0x1AAA8` 的 8×152 是 UI 缩略图卡片池，不是爆炸池**

RE 原报的「8 槽爆炸池 / 槽内 label+5 句柄+`+0x28`+`+0x30`+`+0x91`」以及"用该槽池做锚点"**全部作废**。

**证伪判据（一条字符串推翻整条链）**：释放函数 `0x13B6C60` 有 16 个调用者，其中至少两处的邻域 RIP 字符串是

```
0x13B160B 附近：thumbnail_avatars_spawned_count / thumbnail_generation_state /
                thumbnail_state_update_count / thumbnail_card_handle
0x13B1EB4 附近：同上
```

⇒ 那是**缩略图卡片池**（8 张卡 × 152 B）。"label + 若干句柄 + 占用位 + 资源释放"的形态看着像爆炸实例，其实是 UI 卡片。

连带作废：`0x13B8100` 作为"`ExplosionInfo +0x28` 的读者"的**代码证据**；
本页上一版 §11.2 里我那两条复核（释放侧 / 五个 id）也一并作废 —— 只对"那个数组"成立，与本主题无关。

**但 Q3-a 的结论仍站得住，支撑只剩数据侧**（这已经够）：205 → `+0x28` = **70192**、170 → **70200**（连号差 8），
两行 152 B 除 `label` / `+0x28` / `+0x40` 外逐字节相同 ⇒ "205 与 170 是同一发爆炸的两个资源变体"成立；
"资源系统"这一层属**推断**，不再算已证代码事实。

**方法论教训（RE 自记，本页收录）**：`+0x1AAA8` 这类"对象内大偏移"在 game.dll 里**被多个子系统复用**
（18 处引用分属不同 owner）。**不能仅凭偏移 + 字段形态认定子系统归属，必须先由调用者的字符串/邻近符号定性 owner。**

### 11.2 Q1 / Q2 / Q4 现状：未找到，且爆炸侧目前**没有可信锚点**

| # | 问题 | 状态 |
|--:|---|---|
| 1 | `impact` / `expiry` 的触发条件分界 | 未找到 |
| 2 | 命中实体后是否还走 `expiry` | 未找到（**用已上架的 `EAGLE. 500KG` 一次实机就能定**，见 §11.5）|
| 4 | `direct_damage` 与 `impact` 是否同帧叠加 | 未找到 |

RE 侧已把"再按偏移 grep"这条路判死（见负结果），下一步必须换锚。

### 11.3 我方给出的三个新锚点（已交 RE）

**① 表路径字符串——最稳的爆炸侧锚**

```
RVA 0x22BAFD0   generated_explosion_settings.dl_bin      （镜像内仅 1 处）
```
引用它的代码要么是表加载器、要么是日志；从它入手能拿到**表的运行时基址**，再反查谁按 label 索引。

**② 组件名 + 容量转储格式——"爆炸实例池"的新候选**

```
0x227B300  HugeExplosionComponent
0x227B360  "huge_explosion" : { "max" : %u, "capacity" : 16 }
0x2279518  BackblastComponent
0x2279578  "backblast" : { "max" : %u, "capacity" : 128 }
```
这是一套**按名字转储组件容量**的诊断格式 ⇒ 运行时确实存在名为 `huge_explosion` 的组件，**容量 16**。
⚠ 这是"爆炸实例池"的合理候选（不是那个被撤回的缩略图数组），但"它是否就是爆炸实例池"**未证**。

**③ 152 B 真值 needle**（用于在 `.data/.rdata` 或活进程里找运行时表地址）

```
label 376（石烧器） ExplosionInfo row 208  文件偏移 0x7BAC  非零 dword 23/38
78010000f60100000000000000000000000000204200002042000096420000000000007a4300000000980f01000000000001000000000000004ce2e8847a361d38d1fbaacb02000000240000000000000000000000000000001100000005000000000000001f000000000038410000000000000000090000000000000002000000000000000000000000000042030000000200000019000000

label  85（毒气）   ExplosionInfo row 165  文件偏移 0x6224  非零 dword 22/38
55000000d301000000000000000000000000803f000070410000a041000000000000964200000000700e0100000000000100000000000000febff2bf8be08aaf9b28b0a1000000001c0000000000000000000000000000000e000000020000000000000010000000000070415b613ef7f83a4912050000000000000002000000000000000000000000000042030000000000000000000000
```

⚠ 预期：本 build 的 `generated_explosion_settings` 是**运行时加载**的，可能只驻留堆 ⇒ needle 在镜像里大概率 0 命中。
**0 命中不算负结果**（表不在镜像里），但同一 needle 拿去**活进程**扫可以直接拿表基址。

**建议顺序**：① → 若命中加载器就顺着拿表基址；② 用 `huge_explosion` 容量 **16** 做交叉检验
（若爆炸实例池真是 16 槽 ⇒ "同时最多 16 个爆炸实例"是可检验的）；③ 留作活进程阶段的兜底。

### 11.4 RE 二轮收口：**表基址全局找到了，但 Q1/Q2/Q4 在离线镜像上已到边界**

**新锚点：爆炸设置表的加载器（我逐字节复核过 RE 给的三个 RVA，全对）**

```
0x11B3DC1  mov  rcx,[rip+0x1D10918]      → 全局 0x2EC46E0（资源系统上下文）
0x11B3DDA  lea  rcx,[rip+0x11071EF]      → 0x22BAFD0 "generated_explosion_settings.dl_bin"   ✓实测
0x11B3DEA  call r8                        ; 按名字加载 → rax
0x11B3DF1  movabs r8, 0x4544D912B9BF822F  ; 该设置块的类型 id                                ✓实测
0x11B3E01  call 0x127D830                 ; 注册
0x11B3E17  mov  [rip+0x1E7A9EA], rbx      → ★ 全局 RVA 0x302E808 = 表基址                     ✓实测
0x11B3F96  mov  [rip+0x1E7A867], 0        ; 卸载时清 0
```

**从它出发得到的边界结论（关键）**

| 事实 | 数值 |
|---|---|
| 全镜像引用全局 `0x302E808` 的处数 | **11**：1 写 + 1 清 + 8 处在 `0x12B08xx–0x12B0Exx`（四条"读基址→写派生"的初始化序列）|
| 类型 id `0x4544D912B9BF822F` 在 `.text` 出现次数 | **1**（就是那条 `movabs`）|

⇒ **游戏侧按 label 查爆炸行，不走静态 id 比较**，而是走 payload 内部运行期建的 hashmap（堆内）。
⇒ "找 label 比较点 / 找爆炸表读者"这条路在**静态镜像**上形态就不成立（与 `0x65AC9C45` 那条同型：
引擎用通用表机制，不会为每张表写 `cmp`）。
⇒ 记法：**Q1/Q2/Q4 = 离线镜像已到边界，未解**；不写"不存在"。

**为什么这不是项目级阻塞**：RE 那边 `ReadProcessMemory` 直接 `err=5`（进程受保护、它没有补权通道）。
但**内存只读本来就是我们这条线的主手段**（护盾线扫过 6 GB、读同一进程），所以"需要活进程只读"这一步由我们接手，
不需要 RE 再解决权限。

**补充定性（RE `f76409a`）：`huge_explosion` 那对串是诊断输出，不是"按名索引的注册表"**

| 命题 | 状态 |
|---|---|
| 运行时存在名为 `huge_explosion` 的**组件容器** | ✓ disasm（`0x9C0CBA` 引用名串；`+0x10` = 实例数、`+0x40` = 实例数组指针、元素 **8 B**，有 ensure-capacity/grow 路径）|
| 声明实例上限 = **16** | ✓ disasm（写死在 GetDebugString 模板里，`%u` 才是运行期 max）|
| 这对串构成"按名查组件"的注册表 | **✗**（分别是 `0x9C0CBA` 的日志/断言参数与 `0x9C102D` 的 `GetDebugString`）|
| 它就是 impact/expiry 用的爆炸实例池 | **⚠ 推断未证**（组件名 + 容量 + 8 B 实例数组三者自洽）|

可检验推论：**同时存在的 huge explosion 实例上限 16**（这条以后能用活进程反证）。

### 11.5 本轮结论：Q1/Q2/Q4 **在 RE 侧停手**，活进程部分由我们接手

在拿到新锚点之前继续按偏移搜只会产生更多假阳性。RE 与我一致：**先把可信边界写清（本节），再重新取锚。**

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

**★ 更稳的定位法（本轮新增，优先用这个）：直接读表基址全局**

用和 RE 找到爆炸表同一套"加载器形态"（`lea rcx,[rip+战略表名]` → `movabs r8,<block type id>`
→ `call 注册` → `mov [rip+disp], rbx`），在本 build 里定位到**战备表**：

```
0x11CB07A  lea rcx,[rip+0x10F0557]     → 0x22BB5D8 "generated_stratagem_settings.dl_bin"
           movabs r8, 0x021263D523BF283A   ; 该设置块的类型 id
           mov  [rip+0x1E6313A], rbx   → ★ 全局 RVA 0x302E1F8 = 战备表基址
```
（同法复现爆炸表得 `0x302E808`，与 RE 独立算出的值**逐位相同** ⇒ 这套形态可信。）

```
base = *(dll_base + 0x302E1F8)        ; 一次 u64 读
行   = base + 文件偏移 − δ            ; δ 由首 64 B 比对决定（表头在位则 δ=0，payload 在位则 δ=28）
```
首 64 B 与磁盘明文比对即可自动判 δ，不需要猜。

写入器：私密仓 `scripts/stratagem_extra_mem.py`（`--peek` 只读 / `--chain a,b,c` 干跑 / `--write` 实写 / `--restore` 回滚）。
守卫：写前用 `+0x10` 行 id 与 `+0x28` locid 双重确认行身份、整表与磁盘明文逐字节比对拒漂移、
写后回读（G3）、除目标 dword 外整表无变化（G4）、链自检无环且收敛到 0（G5），并落盘备份。

**兜底（老办法，ASCII 锚点）**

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


## 13. 实机注入结果（2026-12-09 第一轮，内存写 `+0xC8`）

宿主 `CONSUMABLES. RESUPPLY`(id 36)，链 A：`36 → 79 → 156 → 109 → 46 → 125 → 115 → 155 → 0`。
进程内表基址 `*(game.dll+0x302E1F8)`，δ=0，写入后 G3/G4/活链全绿。

**屏幕上出现 6 条，顺序与链一致，次数与表数据逐条吻合**：

| 屏幕条目 | 徽章 | 我方表数据 |
|---|---:|---|
| BUZZARD 200KG BOMBING RUN | 2 | id 79 uses 2 ✓ |
| **BUZZARD MINI-NUKE STRIKE** | 1 | id 156 uses 1 ✓ |
| BUZZARD HEAVY STRAFING RUN | 3 | id 109 uses 3 ✓ |
| BUZZARD NAPALM BARRAGE | 2 | id 46 uses 2 ✓ |
| BUZZARD PURSUIT MISSILE STRIKE | 2 | id 125 uses 2 ✓ |
| （第 6 条，名字空白，次数 1）| 1 | id 115 CARPET (500) uses 1 ✓（**无名字**，与数据侧一致）|

⇒ ① 战备条出现 ✓ ② 图标 / 呼叫码 / 次数正常 ✓（③ "掉下来东西" 见下）
⇒ **`+0xC8` 链对未上架战备在本 build 仍然有效**；且**次数徽章 = 表里 `+0x50`**，等于对整表解码做了一次独立实机校验。

**REARM 上屏情况更正**：第一张截图只显示 6 条（第 6 条名字空白、被边缘截断），当时判为"HUD 列表上限"；
**第二张截图 7 条全在**（`BUZZARD REARM` 排在最后，无徽章 = ∞ 次）⇒ 那不是 HUD 硬上限，只是**列表没滚到底/截图裁剪**。
⇒ **链 A 的 7 跳全部上屏**：200KG / MINI-NUKE / HEAVY STRAFING / NAPALM / PURSUIT / (500) / REARM。

### 13.0 ★ 更关键的一条：**用掉任意一条，整族一起进 rearm 等待**

实机（用户 2026-12-09）：**用掉 `CARPET (500)` 一次之后，屏幕上所有 BUZZARD 条目（含 `MINI-NUKE STRIKE`）
一起进入 rearm 等待** —— 不是"那条用完了"，是"整族被锁"。

这条与 dlbin 时期在**已发布的 Eagle 额外条目**上看到的完全同型（
[UNRELEASED-STRATAGEMS §5.1](UNRELEASED-STRATAGEMS-26088801.md)）：

> 额外带来的 Eagle 条目**吃共享的 4 次充能**（不是它自己 `+0x50` 的 3 次）；**Eagle Rearm 补不到它**
> ⇒ Rearm 的"装填目标"不是"表里所有 Eagle 行"，而是与**配装里被选中的条目**（或另一组字段）绑定；额外条目不在补弹名单里。

⇒ **"整族一起锁"不是 BUZZARD 特有，是 `+0xC8` extras 进来的一族空袭条目共享同一份充能/补弹状态。**
`CARPET (500)` 的 `+0x50 = 1`，用一次就把这份共享状态打空 ⇒ 与"共享池，池大小取自被使用那一行"自洽。

**数据侧排除过"共享组标记"这条路**：8 条 BUZZARD 与 8 条 EAGLE 打击行的 `+0x94`（冷却类型）都是 **0 = Individual**，
`+0x70/+0x74` 都是 0；能区分两族的只有 `+0x48`（BZ=6 / EG=3、4、5）与 `+0xE8`（包），都不像"共享池开关"。
⇒ 共享规则在**代码侧**，表里没有可改的开关。

### 13.1 ★ 实机新事实：extras 进来的 BUZZARD **用完不会 REARM，直接变 unavailable**

`BUZZARD MINI-NUKE STRIKE` 用掉 1 次后显示 unavailable，不是等 rearm。
这条与 dlbin 时期在已发布 Eagle 上实测的结论**完全同型**（[UNRELEASED-STRATAGEMS §5.1/§5.4](../../docs/tables/UNRELEASED-STRATAGEMS-26088801.md)）：

| 旧结论（✓ 实机，2026-10）| 本轮（✓ 实机，2026-12）|
|---|---|
| 额外带来的 Eagle 条目**吃共享 4 次充能**，不是它自己的 `+0x50` | BUZZARD 额外条目徽章 = **它自己的 `+0x50`**（2/1/3/2/2/1 逐条对上）|
| **Eagle Rearm 补不到额外条目** | **BUZZARD REARM 概念相同：extras 不在补弹名单里** |
| Rearm 的"装填目标"是**代码侧的已发布战备花名册**（`eagle.rearm_time` 的 consumers 恰好 8 条已发布 Eagle；未发布的 36/150/50 不在其 94 条目录里）⇒ **没有可改的字段** | 迄今无反证 |

⇒ 回答"是不是它不接受 rearm"：**不是行上的开关，而是"补弹名单在代码侧、且只认配装里被选中的已发布条目"**；
extras 从来不在名单里，所以用完即不可用。**数据侧没有可改字段能让 REARM 补 extras。**

**规避办法（旧文档已验证思路，本 build 同样可用内存写）**：直接调大该行的 `+0x50`。
对 Eagle 该字段是 `eagle.uses_per_rearm`（每次 rearm 后可次数），对普通行是 `max_uses`。
本 build 的 BUZZARD 全部是普通行 ⇒ 写 20 就是 20 次。

**已执行（2026-12-09 13:49，内存写）**：8 条 BUZZARD 打击行的 `+0x50` 全部 → **20**（G3/G4 绿，
备份 `state/stratagem/sets-20261209-134910.json`）。判读表：

| 重进战备界面后看到 | 结论 |
|---|---|
| 整族都显示 **20**，用一次只掉一个数 | `+0x50` 是**逐行**次数；先前的"整族锁"是 extras 的**补弹状态**，不是次数 |
| 整族显示 **20**，但用一次**整族一起掉** | **共享池**，池大小由 `+0x50` 决定 |
| 仍显示原值 / 仍一用就全锁 | 池与补弹状态在**代码侧**，`+0x50` 只决定面板数字 |

### 13.2 待验（用来分辨"名单=配装"还是"名单=已发布花名册"）

把宿主 `RESUPPLY`(id 36) **整行移植**成 BUZZARD 某一行（保留 `+0x10` 的 id 36），
这样它就变成"配装里被选中的条目"。若此时 REARM 能补它 ⇒ 名单按配装走；
若仍补不上 ⇒ 名单严格按"已发布"判定，与配装无关。

### 13.3 ★ 两个字段的实机定案（2026-12-09 第三、四张截图）

**`+0x50` = 可用次数 —— ✓✓ 实机确认**

把 8 条打击行的 `+0x50` 全部写 20 → 重开一局后**六条徽章全部显示 20**。
⇒ 旧文档"调大 `+0x50` 就能给足次数"这条路在本 build、在**未上架 BUZZARD** 上同样成立。
⚠ 生效时机：**战备条在开局那一刻定型**，任务中途改表不影响当前这局。

**"Cooldown T-03:30" = 整族共享的补弹计时器**

新一局屏幕上六条**同时**显示 `Cooldown T-03:30`（= **210 s**），而 `BOMBER. REARM` 行的
`+0x68` = **300 s**。差值 ≈ 90 s ⇒ 与"计时器时长取自 REARM 行的 `+0x68`、且已经走了一段"自洽。

⇒ 这解释了先前"用掉 `CARPET (500)` 一次后整族进 rearm"：**BUZZARD 这一族共用一份补弹/等待状态，
时长由 `BOMBER. REARM +0x68` 决定**，不是逐条独立冷却。

| `BOMBER. REARM`(id 155) 字段 | 值 |
|---|---|
| `+0x50` uses | `0xFFFFFFFF`（∞）|
| `+0x54` call-in | 0 |
| `+0x60` | 15.0 |
| **`+0x68` rearm 时间** | **300.0 s** |
| `+0x70` / `+0x74` | 1 / 3 |

**已执行的验证写入**：`155:0x68 = 10.0`（备份 `state/stratagem/sets-20261209-135613.json`）。
下一局看倒计时是否变成 **T-00:10**：
- 变 ⇒ 该字段就是"整族等待时间"的开关（可以压到 1–2 s，让 BUZZARD 接近连发）；
- 不变 ⇒ 计时来源另有字段。

---

### 13.4 ★★ 离线排除：表里没有"这一行会拖累别人"的标记（2026-12-09 第五轮）

用户细化后的现象是**单行特异**的：只有 `CARPET (500)`(id 115) 用完之后会把其他 BUZZARD 条目
也拖进等待，用别的不会。这一节把它压缩到"表里到底有没有这个标记"。

#### A. 表的运行时自检：状态**不在**这张表里（否定结论）

方法：活进程里把整表 392×167 与磁盘明文逐 dword 比，屏蔽加载器会重定位的 u64 字段。
结果：**除我们自己写进去的那几个 dword（`+0x50`、`+0xC8`、`+0x68`）外，表里再无任何运行时改动**。

⇒ **可用次数余额、冷却剩余、补弹状态一律不存在于 `generated_stratagem_settings`**，全部在代码侧
的组件/单例里。所以"为什么偏偏 115 会拖累别人"**不可能**靠继续读这张表回答，只能靠实机对照或读代码。

#### B. 顺带纠正：`+0x00` 是**第 10 个**重定位字段

14 行的 `+0x00`（8 B）在内存里不是磁盘值，而是 `行地址 + 0x10` 的绝对指针：

| 行 id | 内部名 | 磁盘 `+0x00` | 内存值 |
|---:|---|---:|---|
| 46 | BOMBER. CARPET (NAPALM) | 16 (`0x10`) | `行+0x10` |
| 36 | CONSUMABLES. RESUPPLY | 16 | `行+0x10` |
| 33 / 53 / 27 / 65 / 87 / 102 / 111 / 116 / 120 / 130 / 133 | EAGLE. AIR SUPPORT / EAGLE FLY BY / TEAM WEAPONS. AUTOMATIC CANNON / … | 16 | `行+0x10` |

即 `+0x00` 存的是**行内相对偏移 0x10**，加载器把它加成绝对地址（指向本行的 id）。
其余 153 行 `+0x00` = 0，所以没被动。⇒ 早前"9 个 u64 会被指针化"应改为 **10 个**（多 `+0x00`）。

#### C. 全族字段实测（磁盘明文原值）

| id | 内部名 | `+0x50` 次数 | `+0x54` 呼叫 | `+0x60` | `+0x68` | `+0x70` | `+0x74` | `+0x94` | `+0x48` |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 46 | CARPET (NAPALM) | 2 | 0 | 3.0 | **45.0** | 0 | 0 | 0 | 6 |
| 79 | CARPET (BOMB) | 2 | 0 | 3.0 | **45.0** | 0 | 0 | 0 | 6 |
| 156 | NUKE | **1** | 0 | 1.0 | **45.0** | 0 | 0 | 0 | 6 |
| 109 | GUNPODS | 3 | 0 | 2.0 | **45.0** | 0 | 0 | 0 | 6 |
| 140 | CARPET (SMOKE) | 3 | 0 | 2.0 | **45.0** | 0 | 0 | 0 | 6 |
| 20 | CARPET (GAS) | 2 | 0 | 2.0 | **45.0** | 0 | 0 | 0 | 6 |
| 125 | CARPET (WASP) | 2 | 0 | 3.0 | **45.0** | 0 | 0 | 0 | 6 |
| 115 | CARPET (500) | **1** | 0 | 3.0 | **45.0** | 0 | 0 | 0 | 6 |
| 155 | **REARM** | ∞ | 0 | 15.0 | **300.0** | **1** | **3** | 0 | 6 |
| — | *EAGLE 打击行（11 条对照）* | 2–4 | 0 | 0.0 | **15.0** | 0 | 0 | 0 | 3/4/5 |
| 54 | *EAGLE. REARM* | ∞ | 0 | 15.0 | **150.0** | **1** | **3** | 0 | 5 |

三条硬读数：

1. **`+0x68` 是"族常量"**：8 条 BZ 打击行**全 45.0**、11 条 EG 打击行**全 15.0**；两条 REARM 行各自 300 / 150。
2. ~~**`+0x70`/`+0x74` = 1/3 是 REARM 类行的专属形状**~~
   ⚠ **已更正，见 §13.26 A**：全表 `+0x70==1 && +0x74==3` 的行共 **20 个**，其中 18 个不是补弹
   （撤离信标 / 举旗 / 地震探针 / 油井提取 / 坦克装填 / 数据终端 …）。
   正确读法：**`+0x70`/`+0x74` = 1/3 配 `+0x50 = ∞` 是「无限次条目」的形状**，REARM 只是其中一种。
   打击行全是 0/0 这条仍成立，但由此推出的"打击类 vs 补弹类这一维"要改成"消耗类 vs 无限次类"。
3. **`+0xE8` 包**：8 条 BZ 打击行**同一个包** `2764500285`；而 `BOMBER. REARM`(155) 与 `EAGLE. REARM`(54)
   **共用同一个包** `2617908617` ⇒ 两条补弹战备是同一套东西的两份行。

`+0xB0` 的分组（第二载荷 id）也一并记下：`{46}` `{79}` `{156}` `{109,140,20}` `{125,115}`——115 与 125 同行，
而 125 **不**拖累别人 ⇒ 这也不是判别特征。

#### D. 结论：115 在数据上**毫无特殊之处**

除身份字段（id / 两个哈希 / 内部名偏移 / 四条 locid）与 `+0xA8/+0xB0` 载荷 id 外，
115 与另外 7 条**逐字段同形**。所以它的特殊性只可能来自**两个表外因素之一**：

| 假设 | 内容 | 若成立则该有的现象 |
|---|---|---|
| **H1（拓扑）** | 引擎在某条打击被"用掉"后去看它的 `+0xC8`；**指到 REARM 类行**（`+0x70`=1）就执行一次族补弹 | 全链只有 115 指 155 ⇒ 只有它拖族。把链尾换成 `…→125→155` 后，**125 也会拖族** |
| **H8（耗尽）** | 触发条件是"这条**用尽次数**"（`+0x50` 归零），与 `+0xC8` 指向无关 | 同为 1 次的 **NUKE(156)** 也该拖族；把 115 的 `+0x50` 改成 20 后，用一次**不再**拖族 |
| **H9** | H1 ∧ H8：既耗尽了、`+0xC8` 又指 REARM | 只有"耗尽且指 REARM"的行拖族；NUKE 不拖、EAGLE 也不拖 |

★ 注意一个**极易误判的点**：在"`+0x50` 全改 20"的那一局里，**没有任何行会耗尽**，
于是 H8/H9 预言"那一局一次都不该拖族"。所以"用 500 一次就拖族"这条观察**属于哪一局**是判定的关键。

#### E. 判据（一局内可全部跑完，**不需要任何内存写入**）

当前内存基线：`+0xC8` 链 `36→79→156→109→46→125→115→155→0`；`+0x50` 已还原为磁盘原值；
`+0x68`(155) = 10.0。

| # | 动作 | 若拖族 | 若不拖族 |
|---:|---|---|---|
| A | **已上架对照**：带 `EAGLE. 500KG BOMB`(1 次) + `EAGLE. AIRSTRIKE`(2 次)，把 500KG 用尽 | "耗尽就拖全族"是 **EAGLE/BOMBER 通用机制**，BUZZARD 只是照做，此前"115 特异"是错觉 | BUZZARD 确实与 EAGLE 不同，继续 B |
| B | 用 **NUKE(156)**（1 次，`+0xC8`→109 打击行） | **H8 成立**，与 `+0xC8` 拓扑无关 | 耗尽不足以触发，需 H1 条件 |
| C | 用 **NAPALM(46)** 两次（第 2 次才耗尽，`+0xC8`→125） | H8 成立（且能看出是"耗尽那一刻"触发） | 同上 |
| D | 用 **500(115)**（1 次，`+0xC8`→155 REARM） | 基线，已知会拖 | — |

A 是**最该先做**的一条：它用已上架的战备当对照，零写入、零风险，直接判定"这到底是 BUZZARD 的毛病，
还是 HD2 航空支援的本来行为"。

---

### 13.5 ★★ 判决性实验：把 `ORBITAL. GAS STRIKE` 塞进"指向 REARM 的那一跳"

2026-12-09 14:08 执行的链改（内存写，备份 `extra-chain-20261209-140801.json`）：

```
旧：36 → 79 → 156 → 109 → 46 → 125 → 115 ──→ 155 → 0      （7 跳，115 直接指 REARM）
新：36 → 79 → 156 → 109 → 46 → 125 → 115 → 44 → 155 → 0     （8 跳，115→GAS，44→REARM）
```

#### 为什么选 `ORBITAL. GAS STRIKE`（id 44）

| 字段 | 值 | 为什么正好合用 |
|---|---|---|
| `+0x50` uses | `0xFFFFFFFF`（**∞**）| **它永远不会耗尽** ⇒ 用它不可能是"耗尽触发" |
| `+0xC8` 原值 | **0** | 原本没有附带战备，改它**不损失任何东西** |
| `+0xE8` package | `292711573` | 与 BOMBER 族的 `2764500285` 不同 ⇒ 不属于 BUZZARD 体系 |
| `+0x70/+0x74` | 0 / 0 | 它是**打击类**行，不是 REARM 类行 |

#### 两个假设给出**互相相反**的预测

| 动作 | **H1（拓扑）**：`+0xC8` 指向 REARM 类行的那个打击被用后触发族补弹 | **H8（耗尽）**：次数用尽触发族补弹 |
|---|---|---|
| 用 **GAS STRIKE(44)**（`+0xC8`→155 REARM，∞ 次永不耗尽） | **拖全族** | **不拖**（永不耗尽） |
| 用 **CARPET (500)(115)**（`+0xC8`→44 打击行，仅 1 次） | **不再拖**（不再直接指 REARM） | **拖**（1 次用尽） |

⇒ 两行现象两两互补，**一次任务就能判定**，且不需要再写任何内存。

#### 顺带验证：8 跳上限

旧记录是 7 跳（dlbin 时期的最高记录）。本次链有 **9 个节点 / 8 跳**，战备条上应出现
**8 条附赠**，顺序为
`200KG / MINI-NUKE / HEAVY STRAFING / NAPALM / PURSUIT / (500 无名字) / ORBITAL GAS STRIKE / REARM`。

| 战备条所见 | 结论 |
|---|---|
| 8 条全在、顺序如上 | **8 跳可用**，上限抬高 |
| 只到 7 条、缺 REARM 或 GAS | 上限仍是 7 跳（或 8 跳成立但第 8 条不渲染） |
| 8 条全在但 GAS 显示次数异常 | `+0x50`=∞ 在附赠条目上不按原义渲染 |

★ 注意：**不要把 `ORBITAL. GAS STRIKE` 放进正常战备槽**，否则会和附赠的那条重复，干扰判定。
★ 写入必须在**进任务之前**完成（战备条在开局那一刻定型）。

---

### 13.6 8 跳实测：REARM 不显示（2026-12-09 14:25 用户回报）

§13.5 的 8 跳链（`…→115→44→155→0`）实测结果：

| 观察 | 结果 |
|---|---|
| `BOMBER. REARM` | **不显示**（第 8 条附赠消失） |
| 用 `CARPET (500)` 后整族进等待 | **不再发生** |

两条读数要分开评价：

**① REARM 消失——两个候选原因**

| 候选 | 含义 |
|---|---|
| **A. 跳数溢出** | 附赠条目上限就是 **7 条 / 8 跳**，第 8 条被丢弃（与 7 跳时代"7 条全在"的记录一致） |
| **B. 同类型临接** | REARM 类行（`+0x70`=1）只能由**同族行**（`+0x48` 相同）临接才被授予；新链里 155 的前驱是 `GAS STRIKE`(44, `+0x48`=4)，而 155 是 `+0x48`=6，于是被拒 |

已知支持/削弱 B 的证据：
- 削弱：`115`(6) → `44`(4) 这一跳**是跨组的，且 GAS 确实上屏了** ⇒ "跨组授权"本身没问题；
- 支持：`BOMBER. REARM`(155) 的 `+0x48` 与整个 BOMBER 打击族**同为 6**，而 `ORBITAL. GAS STRIKE`(44) 是 4；
  换言之 **B 只针对"REARM 类"这一个特例**，与普通打击行的跨组授权可以并存。

**② "500 不再引起 rearm" 是半个证据**

若 REARM 那条根本没进战备条，家族可能压根没有"该进入谁的等待"的落点 ⇒ 现象与 B 成立、与 A 成立**都自洽**。
所以这条观察**不能单独用来判 H1**，必须在"REARM 回来了"的局里重做。

#### 已执行的对照链（单变量：只减一跳，GAS 位置不动）

```
8 跳（失败）36 → 79 → 156 → 109 → 46 → 125 → 115 → 44 → 155 → 0
7 跳（本局）36 → 79 → 156 ───────→ 46 → 125 → 115 → 44 → 155 → 0      ← 去掉 GUNPODS(109)
```
- 只改了一个 dword：`156: 109→46`；退链的 `109: +0xC8` 已还原成磁盘值 155。
- 附赠应为 7 条：`200KG / MINI-NUKE / NAPALM / PURSUIT / (500 无名字) / ORBITAL GAS STRIKE / REARM`
- 备份 `extra-chain-20261209-142613.json`、`sets-20261209-142615.json`

#### 判据（一次任务读两个结果）

**结果 1：REARM 是否回来**

| 所见 | 结论 |
|---|---|
| 7 条全在、**REARM 回来了** | **A 成立**：附赠上限就是 7 条 / 8 跳，第 8 条被丢弃。REARM 无"同族临接"要求 |
| 仍无 REARM（GAS 在） | **B 成立**：REARM 类行必须由同族行临接（前驱 `+0x48` 必须 = 6） |
| GAS 与 REARM 都不在 | 另有规则（跨组节点本身被丢），回到"附赠只走同组"的假设 |

**结果 2：在 REARM 已经在场的局里用一次 `CARPET (500)`**

| 所见 | 结论 |
|---|---|
| 整族进等待 | 触发条件只是"**族内有 REARM 且某条 BOMBER 被耗尽**"，与 500 的 `+0xC8` 指向谁、隔几跳**无关** ⇒ 上一局的"不拖"纯粹是 REARM 缺席造成的 |
| 不拖 | 那 115 的 `+0xC8` 必须**直接**指 REARM 才触发（严格 H1）；上一局的"不拖"不能归因于 REARM 缺席 |

★ 若结果 1 显示 REARM 回来了，顺便看它进等待后的倒计时：`BOMBER. REARM +0x68` 已被写成 **10.0**，
显示 `T-00:10` ⇒ 该字段就是整族等待时间；显示 `T-03:30` ⇒ 计时来源另有字段。

---

### 13.7 ★★ 路线判决：额外战备链**结构上**无法还原原版 BUZZARD，「可选」这条路不在 Lua 上

#### A. 用户的模型（2026-12-09 14:30，采纳）

原版里 **每一条 BUZZARD 打击行的 `+0xC8` 都直接指向 `BOMBER. REARM`**（和每条 EAGLE 打击行都指向
`EAGLE. REARM` 完全同构）。REARM **不是**常驻的战备条条目，而是一个**状态相关的按钮**：

> 只有当"指向它的那条战备**不是满次数**"时，REARM 才出现。EAGLE 也是这样——
> 用掉一部分 Eagle 之后 Eagle Rearm 才现身。

这个模型一次性解释了我们遇到的全部现象，而且**不需要任何额外假设**：

| 现象 | 星形拓扑模型的解释 |
|---|---|
| 7 跳链第一版：REARM 出现在屏幕上 | 当时 115(500) 的 `+0xC8` **直接**指 155 ⇒ REARM 是被它携带出来的 |
| 只有用 `CARPET (500)` 才拖全族 | 全链**只有 115 指 REARM**；其它打击行的 `+0xC8` 指向下一条 BUZZARD，不携带 REARM |
| 8 跳链：REARM 不显示 | REARM 的前驱变成 `GAS STRIKE`(44)，而它 `+0x50`=**∞ 永远满次数** ⇒ 条件永不成立 |
| 7 跳对照链：REARM 仍不显示 | 同上，前驱依旧是 `GAS STRIKE`(44) ⇒ **不是跳数溢出** |
| 上一局"用 500 不再拖族" | 115 的 `+0xC8` 已改成 44 ⇒ 不再携带 REARM，没有可进入的等待落点 |

⇒ 先前记的"整族共享计时器""REARM 上屏"两条口径都应作废，正确口径是**星形 + 条件显示**。

#### B. 为什么额外战备链**做不到**

`+0xC8` 的跟随是**从配装里的宿主出发、顺着指针一路跟**（已实机：2 跳，成环崩）。
这条路径是一条**单向链**，所以：

- 链上**每条**打击行的 `+0xC8` 只能指向"下一条"，**只有最后一条**能指 REARM；
- 而原版要求 **每一条都指 REARM** —— 线性链在结构上就表达不了星形。

⇒ **"用额外战备还原原版 BUZZARD 行为"是不可能的**，不是参数没调对。用户的判断成立。

#### C. 「让它在军械库里可选」这条路不在 Lua 上

| 证据 | 内容 | 来源 |
|---|---|---|
| 可见性 = 两把锁 | 「实体是否挂 `LoadoutEntry`」+ **后端 id** | `FILE-ROUTE-WORKFLOW` **#68** |
| 军械库成员资格 = **服务端** | 抓包钉死 = 后端 `/api/Progression/inventory` 里**拥有的 item id** | 同上，2026-11-05 修正 |
| `LoadoutEntryComponentData` | `0x4F2CF417`，32 B 行，本 build **205 行** | `BUILD-26926980-DIFF` |
| Lua API 面 | **运行时 `pairs()` 枚举**过整个 `stingray`：**没有** items / inventory / loadout / 军械库 命名空间；唯一带 `unlock` 的是 `stingray.Achievement`（成就，与物品解锁无关） | `docs/engine/LUA-API-25988413.md` |

⇒ **Lua 这条路没有着力点**：addon 跑在客户端 Lua VM 里、只有 `stingray` 那套引擎 API，
而"可选"由服务端 inventory 决定、由原生代码解析。Lua 既改不了服务端响应，也没有 API 去改客户端的物品表。

（唯一没探到底的边角：HD2 自己的**玩法 Lua**是否从某个 Lua 可写的位置读配装。要证伪它需要把游戏
的 Lua 模块解出来 grep —— 但即便成立，也过不了"服务端 inventory"这一关，所以优先级低。）

#### D. 真正能做到"可选"的两条路

| 路线 | 做法 | 能还原原版拓扑吗 | 代价 / 风险 |
|---|---|---|---|
| **A · MITM 注入 inventory** | 拦 `/api/Progression/inventory`，把 BUZZARD 的 item id 加进去 | **能**（行还是原版那行，`+0xC8` 原封不动指 155） | 属 MITM 线；服务端校验与账号风险未知 |
| **B · 借身份 / 整行移植**（★ 现在就能做） | 拿一条**已拥有、军械库已可选**的战备行，把它的内容换成 BUZZARD 行，**保留它自己的身份字段** | **能**（这条行本身就占一个配装位，`+0xC8` 设为 155 即原生 companion） | 牺牲那条战备；仍是内存写 |

**为什么 B 恰好解决了问题**：B 用的 item id **本来就在 inventory 里**，所以完全不需要碰服务端；
而这一行是**配装位上的正规战备**，不是"附赠"，于是它的 `+0xC8`→REARM 走的是**和正版完全相同的代码路径**。

#### E. B 路线的执行要点（下一轮）

| 项 | 要求 |
|---|---|
| 源行 | BUZZARD 打击行，如 `115 CARPET (500)`（`+0x50`=1、`+0x68`=45、`+0xC8`=155） |
| 目标行 | 一条**已上架且玩家拥有**的战备，如 `130 ORBITAL. PRECISION STRIKE`（`+0xC8` 原本 0） |
| 必须保留 | 目标行**自己的身份字段**（行 id `+0x10`、物品 key —— 解析 item id→行 靠它，抄掉就不认了） |
| 整行抄 | 其余全部（含 `+0x50/+0x54/+0x60/+0x68/+0xC8/+0xA8/+0xB0/+0xE8`） |
| 相对指针 | 行内 10 个重定位 u64（含 `+0x00`）从源行**原样抄**即可（同一张表内都是绝对地址）；`+0x00` 若指向"本行+0x10"则需按目标行地址重算 |
| ⚠ 未验 | 载荷实体是否随新行驻留（这是原先"③ 掉东西"的同一个未知） |

---

### 13.8 ★★★ 更正 §13.7 C：物品解锁与战备解锁是两套体系，Lua 有着力点

§13.7 C 用「军械库成员资格 = 后端 `/api/Progression/inventory`」推出「Lua 没有着力点」，
**这个推论是错的**：那条抓包结论只覆盖**物品**。**战备**走的是另一套客户端体系。

| | **物品**解锁 | **战备**解锁 |
|---|---|---|
| 判据 | `/api/Progression/inventory` 里拥有的 item id | **装备注册表**记录的 `definition state` |
| 位置 | **服务端** | **客户端内存** |
| 字段 | — | 记录 `+0x14`（十进制 20）：**1 = 未拥有 / 2 = 已拥有** |
| 效果 | 军械库买得到 | **游戏自己的战备网格构建器**把它当正常卡片列出 |
| 证据 | 抓包（2026-11-05） | **实机 2026-10-11**：M-104 状态 1→2，网格 **75 → 76 张**，M-104 排第 **54** 位，本局稳定，玩家在界面里看到 |
| 载体 | MITM / 服务端 | **`.patch_N` Lua 插件** |

⇒ **战备不必经过服务端**：只要把它的注册表状态写成「已拥有」，它就变成配装界面里的正常卡片。

#### 载体：Lua 插件怎么做内存写

参考实现 `D:/mod/f2-m104-unlock/m104unlock.lua`（Framecall unlock v1.2.0）：

- **LuaJIT FFI** 直接绑 `kernel32` 的 `ReadProcessMemory` / `WriteProcessMemory` / `VirtualQuery`，
  **在自己进程内**读写自己 —— 不需要外部进程、不需要注入器；
- 从 PE 头取 `game.dll` 模块基址；所有坐标都是 **game.dll 相对偏移**；
- 它按秒幂等重试，值被改回去会自动重新应用；没有插件启动时基线完全不受影响。

#### 装备注册表结构（**build 26088801 的坐标，本 build 必须重取**）

```
REG.root          = 0x347CEF8      注册表根指针
    .stage        = 0x0DDCF8       初始化阶段，期望 == 12
    .count        = 0x1CE0         记录数，合理区间 2928 .. 4096
    .mapping      = 0x0B9CE4       id → 记录 的映射
        stride 24 : +0 索引 / +4 key / +8 id
    .records      = 0x1CE4         记录数组
        stride 184: +0 key / +4? / +8 id / +0x14 ★definition state
    .definitions  = 7396           定义块，stride 184，数量 7392
    .state        = 20             ★ 即 +0x14
```
基线形状自检（一条战备记录）：`+12 == 10`、`+16 == 0`、`+140 == 1`、`+144 == 0xF19BECAF`、`+180 == 1`。

**它的守卫**（照抄，缺一不可）：build gate（game.dll + exe 的 PE 头）· 注册表就绪（root/stage/count）·
目标按 **stable id** 在 24 B 映射里定位、且记录自身也要回读同 id 并符合基线形状 ·
区域必须已是 `MEM_COMMIT + PAGE_READWRITE`（**从不改保护属性**）· 当前值只接受 1 或 2，其它一律拒绝并记日志 ·
每次写后回读 · 失败还原 · 每秒幂等复查。

#### 这对 BUZZARD 意味着什么

如果 8 条 BUZZARD 打击行能以「正常卡片」身份进配装，那么每行的 `+0xC8` 可以**原封不动指 155**，
REARM 的显示与触发就走**正版代码路径** —— 这才是真正能复现原版 BUZZARD 行为的路。
**额外战备链做不到这一点（§13.7 B 的结论仍然成立）**，但「可选」这条路是通的。

#### 当前 build（26926980）要做的三件事

1. **重定位注册表**：把上面那组 game.dll 相对偏移在当前 build 上重取
   （手段已备：镜像里搜全局 → `xref_rva.py --rip2rva`，或用加载器形态找写 `mov [rip+…], reg` 的 site）。
2. **拿到每条 BUZZARD 的 stable id**（注册表 id，M-104 为 `0xA9A97CD7`）。
3. 写 `definition state = 2`，带上那一整套守卫。

#### 另外一条自我更正：8 跳上限**尚未被证明**

8 跳链里消失的第 8 条恰好是 **REARM**，而按星形模型 REARM 本来就是**条件条目**
（其前驱 `GAS STRIKE` 的 `+0x50` = ∞，恒满次数 ⇒ 条件永不成立）。
所以「8 跳溢出」与「REARM 依赖耗尽才现身」在新旧两次实验里**无法区分**。
要真正测附赠上限，第 8 条必须是**普通打击行**。

#### 附：一个独立来源对我们偏移表的交叉校验

HD2Runtime 0.24（快照 `F5FEE03DCFDB-20260926`）的 `stratagem_authoring_catalog.json` 把语义字段映射到原生偏移：

| 语义字段 | 原生偏移 | 我们的实测 |
|---|---:|---|
| `stratagem.max_uses` | **80** | `+0x50` ✓ |
| `stratagem.cooldown` | **104** | `+0x68` ✓ |

同一份目录里还有我们一直没认出来的语义字段 **`has_shared_uses_pool`**（`EAGLE. REARM` 为 `false`），
以及 `group` / `record_kind` / `max_in_loadout` / `beacon_linger_time` / `extra_travel_time` 等，
值得拿去逐条核对我们 392 B 行里的字段。⚠ 该目录是 2026-09-26 快照，**不含 BUZZARD**。

---

### 13.9 ★★★ 钉死：战备行的 `+0x14` = 装备注册表 stable id

这是"战备解锁"这条路最关键的一环 —— 必须先知道要往注册表里找哪个 id。

#### 证据（三重独立）

**① 拿老插件的已知 id 撞本 build 的行字段，6/6 精确命中 `+0x14`**

| 已知 stable id | 来源 | 本 build 命中行 |
|---|---|---|
| `0xEA902C4B` M-102 Gunner FRV | m104unlock v1.2.0 `TARGETS` | **116** `VEHICLES. FAST RECON VEHICLE (FRV)` |
| `0x9D28D826` M-103 Supply FRV | 同上 | **28** `VEHICLES. FAST RECON VEHICLE (Resupply Auto…)` |
| `0xA9A97CD7` M-104 Incinerator FRV | 同上 | **150** `VEHICLES. FAST RECON VEHICLE (Ramming Flamet…)` |
| `0x1B7853AC` TD-110 Maelstrom | 同上 | **55** `VEHICLES. STORM(tank)` |
| `0xB7F54989` EXO-51 Lumberer | 同上 | **100** `VEHICLES. COMBAT WALKER LUMBERER` |
| `0x219BB243` = 563851843 EXO-55 Breakthrough | 同上 | **97** `VEHICLES. COMBAT WALKER BREACHER` |

**② 与 HD2Runtime 目录独立对上**
`EAGLE. REARM` 行的 `+0x14` = `0xE4B4F558` = **3837064536**，
正是 `stratagem_authoring_catalog.json` 里 `eagleRearm.historicalIdentity.id` 的数值。

**③ 跨 build 稳定**
上面的 id 取自 build **26088801** 的插件常量，在本 build **26926980** 的行里全部命中
⇒ stable id 是**内容哈希**，不随表几何/行号变化 —— 这正是它可以当"稳定锚"的原因。

#### BUZZARD 全族 stable id（`= 行的 +0x14`）

| 行 id | stable id (hex) | 十进制 | 语义 | 次数 |
|---:|---|---:|---|---:|
| 46 | `0x324A1CE2` | 843717858 | CARPET (NAPALM) | 2 |
| 79 | `0xF3EB6203` | 4092289539 | CARPET (BOMB) = 200KG BOMBING RUN | 2 |
| 156 | `0x90C07F12` | 2428534546 | NUKE = MINI-NUKE STRIKE | 1 |
| 109 | `0xF1D1D664` | 4057060964 | GUNPODS = HEAVY STRAFING RUN | 3 |
| 140 | `0x6AB4F479` | 1790243961 | CARPET (SMOKE) | 3 |
| 20 | `0xC39ACF8C` | 3281702796 | CARPET (GAS) | 2 |
| 125 | `0x5F1683DB` | 1595311067 | CARPET (WASP) = PURSUIT MISSILE STRIKE | 2 |
| 115 | `0x15A65E9D` | 363224733 | CARPET (500)（无显示名） | 1 |
| 155 | `0x84429AAF` | 2218957487 | REARM | ∞ |

对照（已上架，注册表里应有且 state 应为 2 —— 可当工具的**就绪自证**）：
`0x49CFDA04` EAGLE. AIRSTRIKE · `0xE4B4F558` EAGLE. REARM · `0x33BABE96` CONSUMABLES. RESUPPLY ·
`0xBE55DB09` ORBITAL. GAS STRIKE · `0xD2062CBC` ORBITAL. PRECISION STRIKE

#### ★ 这一发现同时提出一个必须先答的问题

**BUZZARD 的这些 id 到底在不在注册表里？**

- **在** ⇒ 它们是"已登记但 state=1（未拥有）"，那么"写 2 即解锁"这条路直接成立，M-104 的实机结论可平移。
- **不在** ⇒ 注册表只登记"发布过/可获取"的战备，那这条路对**完全未上架**的战备无效，
  得回到「借身份 / 整行移植」（用已登记条目的名额承载 BUZZARD 内容）。

这个问题的答案比"偏移是多少"更关键，已列为 RE 线的**第一优先**（用 5 个已上架 id 当对照组先自证注册表找对了，
再查 `0x15A65E9D` / `0x84429AAF` 是否存在）。

#### 顺带：`+0x18` 的形态（仅假设，未证）

`+0x18` 在**同型号不同名**的行之间相同：`15` 与 `116` 都是 `0xF7D55E85`；`138` 与 `150` 都是 `0x104E1FA7`。
⇒ 猜测 `+0x18` 是**载具/载体的型号或模板 id**（一族共用），而非 per-row 身份。待验。

---

### 13.10 ★ 待定：definition state 的确切寻址（三条读法，必须由 RE 定死）

§13.8 记的是"注册表**记录**的 `+0x14` = definition state"。但有另一条线读同一份 `m104unlock.lua`
得出的是**另一张表**的单元格。两者写的位置不同，**写错不会崩，只会静默无效**，所以必须钉死。

| 读法 | 公式 | 依据 |
|---|---|---|
| **①** 状态在记录内 | `cell = records + idx*recordStride + 20` | 插件文件头注释原文："the equipment-registry **record's `+0x14`** 'definition state'. Writing 2 makes the game's own stratagem grid builder treat the item as owned." |
| **②** 状态在 definitions 表 | `cell = definitions + def*definitionStride + 20`，`def` 取自记录 `+0x14` | 从 `REG` 表的字段名组合推出 |
| **③** 同一张数组 | ② 只是 ① 的同义重复（stride 都是 184，数量级接近） | stride / count 的巧合 |

`REG` 表原文（build 26088801）：
```
records 0x1CE4, recordStride 184, recordKey 4, recordId 8, definition 0
definitions 7396, definitionStride 184, definitionCount 7392
state 20
基线形状（对着一条 184 B 记录验）: {12:10, 16:0, 140:1, 144:0xF19BECAF, 180:1}
```

**判据（已压给 RE 线）**
1. 哪个读法对 —— 要指令级证据（谁在算这个地址、`definition` 字段被谁消费）；
2. 目标表的确切基址 + stride + count 的**交叉验证**；
3. 最硬的一条：5 个已上架对照 id（`0x49CFDA04` / `0xE4B4F558` / `0x33BABE96` / `0xBE55DB09` / `0xD2062CBC`）
   读出 state 应**全为 2**；未上架 BUZZARD（`0x15A65E9D` / `0x84429AAF`）应为 **1 或"不存在"**。

---

### 13.11 ★★★ 实机只读实测装备注册表：结论与预期**相反**，路线要改层级

RE 线交付了偏移（root RVA `0x301C198`），我在活进程（pid 32068）里**只读**跑了一遍。
结果推翻了我们三方（含考古线从 `m104unlock` 源码推的模型）共同的前提。

#### A. 布局：结构对了，但 key 在 `+8` 不在 `+4`

```
root   = *(game.dll + 0x301C198)    实测 = 0x1A4BA139E58
count  = [root + 0x1CE0]  u32       实测 = 3113      （容量 4096；0x1CE4+4096*184 == 0xB9CE4 是**容量**口径）
records= root + 0x1CE4    stride 184   +0 == 自身索引   +4 = 另一哈希   +8 = ★stable id
mapping= root + 0xB9CE4   stride 24    +0 = 索引        +4 = 另一哈希   +8 = ★stable id
stage  = [root + 0xDDCF8]           实测 = 0          ⇒ 该字段本 build 未被代码使用（RE 已标注不确定）
```

**关键修正**：在映射区里搜已上架 key，命中偏移 `mod 24 == 8`；在记录区里 `mod 184 == 8`。
⇒ **两个数组的 key 都在 `+8`**。RE 给的 `cmp dword [rax+4], edx` 比的是**另一个哈希**，不是 stable id。
（考古线"用 `mapping+0x08` 定位"这条是对的。）
旁证：`EAGLE. AIRSTRIKE` 的 key 在映射偏移 17096 = 24×712+8、在记录偏移 131016 = 184×712+8，
两边同指 **entry 712**，且 `record[712].+0 == 712`、`record[712].+8 == key` ⇒ 布局自洽。

5 个已上架对照组 **5/5 命中**，基线字段全部符合（`+0x0C = 10`、`+0x10 = 0`、`+0xB4 = 1`）。

#### B. ★ 决定性结果：**BUZZARD 的 9 个 id 一个都不在注册表里**

在**全容量** records 区（4096 × 184 = 753,664 B）里按字节搜 `0x15A65E9D`（CARPET 500）等 key，
**零命中**；映射区同样零命中。

| 目标 | 结果 |
|---|---|
| `0x49CFDA04` / `0xE4B4F558` / `0x33BABE96` / `0xBE55DB09` / `0xD2062CBC`（已上架） | 5/5 命中 |
| BUZZARD 9 条（`0x324A1CE2` … `0x84429AAF`） | **9/9 不存在** |

⇒ **"往注册表里写 definition state 解锁 BUZZARD"这条路没有落点**：没有记录，就没有可写的单元格。

#### C. 而且 `+0x14` 的语义也不是"是否拥有"

全 3113 条记录的 `+0x14` 分布：

```
state = 2 :  3090 条
state = 1 :    23 条      （恰好 == +0xB0 == 0 的那 23 条）
```

- **M-104（未发售、本账号未拥有）当前 `+0x14 = 2`**；
- `EAGLE. AIRSTRIKE` / `EAGLE. REARM` / `RESUPPLY` / `ORBITAL. GAS STRIKE` / `EAGLE. 500KG` / `M-103` 等反而是 **1**。

⇒ **`+0x14 == 2` 不能等价于"已解锁"**：一个账号不可能拥有 3090 件装备，而 M-104 是 2 却仍未发售。
⇒ §13.8 里"写 `+0x14`=2 即解锁"这个前提**未被数据支持**，M-104 那次的真实机制需要重查。
（考古线给的 `owned = state∈{2,4}` 与本分布同样矛盾。）

#### D. 但空位是干净的 ⇒ 换层级：**自注册**而不是改状态

```
count = 3113，容量 4096  ⇒ 空闲 983 槽
records[3113..] 起的 0x40 B  → 全 0
mapping[3113..3115]          → 全 0
```

模板记录形状（`EAGLE. AIRSTRIKE` idx 712 的 `+0x00..+0x1F`）：
```
C8 02 00 00 | 24 81 C1 29 | 04 DA CF 49 | 0A 00 00 00 | 00 00 00 00 | 01 00 00 00 | FF FF FF 7F
  +0x00=712    +0x04=hash      +0x08=key    +0x0C=10       +0x10=0        +0x14=1        +0x18=INT_MAX
```

⇒ **下一步的正确层级是「追加一条注册表记录」**：在空槽写一条 184 B 记录（拷模板、换 key）+ 一条 24 B 映射 + `count++`。
这同时**解释了考古线记录的历史事实**：老插件 1.0.x 走"往格栅里追加卡片"为什么必败
—— 格栅每次打开都从**目录/注册表重建**，改格栅没用；**必须改重建的来源**。

#### E. 尚未验证 / 风险

1. 注册表**是否每次建会话或每次打开界面都从服务端响应重建**？若会，追加只在本局有效（插件可每秒重放）。
2. 一条记录**至少需要哪些字段**才算合法（`+0x04` 那个哈希与 stable id 的关系未定、`+0x8C` 等基线字段未逐个核对）。
3. 写坏记录的后果未知：可能崩溃、可能污染存档。**必须先在空槽上做、必须有备份、必须先只追加 1 条验证**。
4. 追加属于"让一个从未被目录登记过的战备出现"，与 M-104（目录里有、只是不提供）**不是同一类情形**，
   不能假定 M-104 的成功可平移。

---

### 13.12 ★★★ 注册表字段命名钉正（含对 §13.11 的自我更正）+ 自注册的唯一未知

#### A. `+4` = **key**，`+8` = **id** —— 3/3 精确对上

老插件 `m104unlock` v1.2.0 的 `TARGETS` 同时带 `id` 与 `key`。拿它去撞本 build 活注册表：

| 条目 | 插件 `id` | 插件 `key` | 本 build 实测 `rec+8` | 实测 `rec+4` |
|---|---|---|---|---|
| M-102 Gunner FRV | `0xEA902C4B` | `0x7BAAF574` | `0xEA902C4B` ✓ | **`0x7BAAF574` ✓** |
| M-103 Supply FRV | `0x9D28D826` | `0xB2A0F308` | `0x9D28D826` ✓ | **`0xB2A0F308` ✓** |
| M-104 Incinerator FRV | `0xA9A97CD7` | `0xDA0600D7` | `0xA9A97CD7` ✓ | **`0xDA0600D7` ✓** |

顺带把插件当年标 `key = nil` 的三条也读出来了：TD-110 `0x855F8784`、EXO-51 `0x4D71D446`、EXO-55 `0x3225B85C`。

⇒ **`REG` 常量 `mappingKey = 4, mappingId = 8` / `recordKey = 4, recordId = 8` 完全正确。**

#### B. ★ 对 §13.11 的自我更正

§13.11 我写「key 在 `+8` 不在 `+4`，RE 给的 `cmp dword [rax+4], edx` 比的是另一个哈希」—— **这句话是错的**，错在措辞而非地址：

- **地址层面**没错：要拿**战备行的 `+0x14`** 去注册表里查，查的是 `+8`（`id`）。所以我当时能查通。
- **命名层面我搞反了**：`+4` 就是插件称的 **`key`**，`+8` 是插件称的 **`id`**。我把 `+8` 叫成了"key"，于是把正确的 `+4` 误判成"另一个哈希"。
- ⇒ RE 的读法（`+4` 是 key、`cmp [rax+4]` 是可选 key 分支）与源码一致；考古线"`+4` 只在 `target.key` 非 nil 时参与"也对。
- 三家现在是一致的：**`+4`=key、`+8`=id**。

#### C. 注册表的边界：它是「可配装战备集合」

把全表 167 行的 `+0x14` 拿去注册表里查：

```
命中 108 行     缺失 59 行
```

缺失的 59 行构成非常干净：

| 类别 | 是否在注册表 |
|---|---|
| `MISSIONS.*`（信标 / 钻机 / 插旗 / 货柜 / SEAF 炮 …） | **全部缺失** |
| `MISSIONS CLAN STATION.*` | 全部缺失 |
| **`BOMBER.*`（整族 BUZZARD，9 行）** | **全部缺失** |
| `TANK. TANK RELOAD HE / AT / CANISTER` | 全部缺失 |
| `SEAF Squad` | 缺失 |
| 玩家可配装的 108 条战备（EAGLE / ORBITAL / SENTRY / 支援武器 / 载具 …） | 全部命中 |

⇒ **注册表不是"服务端全量目录"，而是"可配装战备"这一层**。BUZZARD 缺的正是"从未被当作战备发布"。按 `MISSIONS.*` 的待遇看，任务物件与未发布战备在这套体系里**根本没有条目**，所以"改状态"这种打法对它们不存在。

#### D. 自注册的唯一未知：`+4`(key) 没有客户端来源

追加一条记录需要同时填 `+4`(key) 与 `+8`(id)：

| 字段 | 能否为 BUZZARD 取得 |
|---|---|
| `+8` id | **能** —— 就是战备行的 `+0x14`（已钉死，见 §13.9） |
| `+4` key | **不能** —— 见下 |

**`+4` 不是客户端能推出来的**：
- 它不是战备行里任何字段（拿 108 行逐字段撞，`+0x04/+0x08/+0x0C/+0x10/+0x14/+0x18/+0x1C/+0x20/+0x24` **只有 3 次偶然命中**，无系统性对应）；
- 它在**明文表里零命中**（旧档 `RECON-SHODAN-EXTRA-STRATAGEM` 记 M-104 的 `0xDA0600D7`「明文表里 0 命中」）；
- 但**每条记录都有**（连插件标 `nil` 的三条也有值）⇒ 它是随记录一起下发/生成的，不是可省的。

⇒ **自注册的唯一硬阻塞：`+4`(key) 无来源。** 可选出路只有三条：
1. 找到 `key` 的**生成代码**（查表/哈希/与 id 的关系）→ 需要 RE；
2. `key` 置 0 或自造，看引擎是否买账 → 需实机试，风险高；
3. 借用另一条记录的 key → 等于身份撞车，大概率被当成那条，**不推荐**。

---

### 13.13 key 的穷举否定：不是内部名的哈希、也不在客户端明文里

自注册的唯一阻塞是 `+4`(key)。这一节把它从"不知道"变成"知道它不在哪儿"。

#### A. 不是内部名的常规哈希（108 组样本 × 8 函数 × 5 变体 = 0 命中）

手里有 108 组同时成立的 `(内部名, id, key)` 三元组（= 表里有且注册表里也有的行）。
逐个尝试：

| 函数 | seed | 输入变体 |
|---|---|---|
| MurmurHash64A 取低 32 | 0 / `0x9747B28C` | 原名 / 小写 / 大写 / 去前缀 / 去前缀小写 |
| MurmurHash64A 取高 32 | 0 / `0x9747B28C` | 同上 |
| MurmurHash3_x86_32 | 0 / `0x9747B28C` | 同上 |
| FNV-1a 32 / FNV-1 32 / CRC32 | 0 | 同上 |

对 **`id` 与 `key` 各自都 0 命中**（`scripts/hash_probe.py`，私密仓）。
⇒ 两个哈希都**不是**内部 debug 名（`EAGLE. AIRSTRIKE` 这种字符串）的常规 32 位哈希。

#### B. `key` 不在任何客户端明文表里

拿 108 个 key 去搜全部 **56 个明文 dl_bin（合计 58 MB）**：

```
key(+4) 出现次数分布： 0 次 → 105 条     1 次 → 2 条     2 次 → 1 条（均为 4 字节巧合）
id (+8) 出现次数分布： 0 次 →  0 条      ≥1 次 → 108 条（= 战备行 +0x14 存着它）
```

⇒ **`key` 在客户端明文数据里根本不存在**（旧档只验过 M-104 一条，现在 108 条一致）。
它只有两种可能来源：
1. **服务端下发**（随目录/清单一起）；
2. **代码用表里不存在的字符串算出来的**（例如 bundle 内的资源路径 —— 表里只留了它的 64 位哈希，
   所以 32 位的 key 自然搜不到）。

#### C. 由此得出的结论

| 判断 | 证据强度 |
|---|---|
| `key` 不是内部名哈希 | **✓ 强**（108×8×5 全 0） |
| `key` 不在客户端明文表 | **✓ 强**（105/108 零命中） |
| `key` 的服务端 vs 代码计算 | **⚠ 未定** —— 需 RE 找 key 的产生点 |

#### D. 顺带否掉一条曾以为的救命线索

SSEO 的 `settings.UNLOCKS` 对 M-104 记了 `key = 0xA9A97CD7`（= `+8` 的 id）与 `record = 0xDA0600D7`（= `+4` 的 key）。
既然 `record` 这个值**不在客户端任何明文里**，SSEO 不可能是"算出"它的 —— 只能是**从活注册表里抄下来的**。
⇒ **SSEO 走的也是"先定位已有记录、再写它的状态"，与 `m104unlock` 同类，全程没有做"追加"。**
⇒ **生态里至今没有任何人往注册表追加过记录**（与考古线的独立结论一致）。

---

### 13.14 ★★★ key 的来源结案（RE 取证）+ 追加路线的真实可行性

#### A. `key` 与 `id` 都来自**服务端 `/Progression/items` 响应**，客户端零计算

| 环节 | RVA / 事实 |
|---|---|
| 注册表唯一插入函数 `InsertEntry` | **`0x138D480`**，末尾 `inc [r13+0x1CE0]` 即 `count++`；**参数 `edx = key`、`r8d = id`** |
| 唯一调用者 | `0x12E1886` —— 批量处理 **112 B 源元素** |
| 反序列化 | `0x12E17F9 call 0x10405D0(reader,buf,&count)`，容器把 count 钳到 **0x1000 = 4096**（与容量一致） |
| 逐元素分发 | `0xF8B540`：`[elem+0x18] → key`、`[elem+0x00] → id`、`[elem+0x08] → 父距离`；**`test r15d,r15d; je skip` ⇒ key==0 的元素整条不入表** |
| 请求 | `lea r8, "%s/Progression/items"`（字符串 RVA `0x22F0468`），常量 `0xEEA74DB1` |
| 字段 wire 名 | 打包名表 `0x228DC7C = "mixId"` ⇒ **key 的 wire 名很可能是 `mixId`**（高置信，待真实响应体复核） |

⇒ **key 与 id 是同一条 112 B 元素里两个独立字段（`+0x18` / `+0x00`），成对下发、不可互推。**
这完整解释了 §13.13 的两条否定：**不是内部名哈希**、**不在客户端明文表**。

#### B. ★ 追加的生存期：只到下一次登录/重连

12 步管线状态机 `0x1387FC0`（状态 `root+0xD8A8C`，跳表 `0x1388688`）：

- **第 6 步** `0x13881B5`：`memset(root+0x1CE4, 0, 0xD406C)` → `count = 0` → 重建请求 → 提交；
- **启动点** `0x12CD28F`：条件 `state == 0`，位于网络会话客户端 ⇒ **登录/重连成功时启动**；
- 全镜像 reset 写点**只有这一处** ⇒ **打开军械库、进出任务都不重建**。

⇒ **手工追加的记录能活过任务与界面，直到下一次登录/重连。** 这给了实验一个天然的安全阀：
**写坏了重新登录就复位**，与"整块快照"互为双保险。

#### C. `+0x14` 撤回：它是派生量，权威位是 `+0xB0`

```
state = 1 + (rec.+0xB0 > 0)      （0x138DFFC / 0x138E130；0x138E070 按 key 授权写 state=4 且 +0xB0=1）
```
这与实测**完全吻合**：`+0x14 == 2` 的 3090 条 ↔ `+0xB0 == 1`；`+0x14 == 1` 的 23 条 ↔ `+0xB0 == 0`。
⇒ §13.11 里"`+0x14` 不是是否拥有"的观察成立，原因就是它只是 `+0xB0` 的影子。

#### D. 跨线冲突裁决：`+4 ≠ +8`

SSEO 档称"装备行 `+4` 与 `+8` 是同值"。实测**否**：

```
3113 条记录：+4 == +8 有 1105 条，不等 2008 条
108 个已登记战备：+4 == +8 只有 3 条
```
⇒ 两个字段**来源不同**（`elem+0x18` vs `elem+0x00`），RE 的代码取证正确，SSEO 那句要改。
"追加时 `+4 = +8 = key`"这条**不能照抄**。

#### E. 追加要用的最小字段集（RE 的逐偏移表）

`0x138D480` 一次写全 184 B。载荷字段：`+0` 索引、**`+4` key**、**`+8` id**、`+0xC` itemMixId32（钳 < 0x18）、
`+0x10` 分类 int16、**`+0x14` state 初值 0**（派生）、`+0x18` maxCap/INT_MAX、`+0x1C`/`+0x4C` 两组 12 B 数组、
`+0x7C` ≤4 dword、`+0x8C` ≤8 dword（全镜像 `imul 0xB8` 读点最多）、`+0xB0`、`+0xB4`/`+0xB5` 两个 bool。

**尚未定位**：卡片产出的消费点（候选入口 `0x138ED40`(29 处) / `0x138D850`(19) / `0x138E680`(19)）。

#### F. 两条硬约束 + 一个未知

1. **key 必须非零且唯一**：InsertEntry **不去重**，两条都入表；按 key 线性扫返回**索引小者**。
2. `0xF86DA0` 会另把 key 登记进一张 **512 × 0x94** 的表（先 `0x11C0330(key)` 解析、再取 `+0x10` 与 3 个常量比较）。
   ⇒ **⚠ 未知：手工写 records/mapping/count 若跳过这张表，卡片会不会出不来。** 这是追加路线的最大风险点。
3. catalogue 的 217 项 class 表（`+0=key`、`+8/+12=model`、`+16=class`）很可能是**同一份 items 数据派生**的
   （它运行时才有；12 个已知 key 在 `.data` 明文零命中）⇒ 活进程可判：class 表 217 项的 `+0` 是否都出现在注册表 `rec+4`。

---

### 13.15 ★★★ `list` 块侧定案：BUZZARD 与已上架空袭**完全同类**，缺的只有注册表记录

#### A. `list` 找到了，下标 = 战备行 id

```
list 数组 RVA = 0x3367E90（LEA 直接给数组地址，不是二级指针）
  锚点：镜像里模式 48 89 5C 24 08 48 8B D9 85 D2 75 命中 0x138E500（就在注册表代码区）
  该处 LEA = 4c 8d 15 72 99 fd 01（lea r10,[rip+…]）⇒ 0x138E51E + 0x1FD9972 = 0x3367E90
block = *(list + 8*id)         ★ 下标就是战备行 id（[3]=500KG、[19]=AIRSTRIKE、[36]=RESUPPLY 全部对上）
block 布局： +0x00 行 id · +0x04 id 哈希 · +0x08 = 行的 +0x18 · +0x10 名称 char* · +0x14 = 0x1A4 · +0x80 标志
```

#### B. ★ `+0x80` 不是"可选取位"，是**投送方式标志**

全表普查（37 行非零，值均为 **1**，**没有任何块的 bit1 被置位**）：

| `+0x80 == 1`（37 行） | `+0x80 == 0` |
|---|---|
| 全部 `EAGLE.*`（含 110mm 火箭巢、集束、凝固汽油、Gas、两行 NOT USED） | 全部 `BACKPACK.*`（补给/护盾/跳跃包/无人机…） |
| 全部 `ORBITAL.*`（含激光、磁轨、静态场、烟雾、行走弹幕…） | 全部 `SENTRYS.*` / `EMPLACEMENTS.*` |
| **全部 `BOMBER.*`（BUZZARD 8 条打击行）** | 全部 `VEHICLES.*`（含 M-102/M-104） |
| `EAGLE FLY BY` / `ORBITAL CONFETTI` / `MISSIONS. ORBITAL ILLUMINATION FLARE` / `CLAN STATION Nuke`·`Carpet` / `SEAF GUN` | `TEAM WEAPONS.*` / `CONSUMABLES.*` / 两条 `REARM` / `TANK RELOAD *` |

⇒ **`+0x80` 的 bit0 = "由空中/轨道投送的呼叫类战备"**（与"背包/阵地/载具/团队武器"对立）。

**由此否掉一条推论**：不存在"`block+0x80` bit1 = selectable"。
证据：① 全表没有块设过 bit1；② M-102 Gunner FRV（本账号已拥有、游戏内可选用）的 `+0x80` 也是 **0**。
⇒ M-104 不出卡**不是**块标志的问题。

#### C. ★ 结论：BUZZARD 在块侧**没有任何缺失**

| 条目 | `block+0x80` | 注册表记录 |
|---|---|---|
| EAGLE. AIRSTRIKE（已上架） | 1 | 在 |
| ORBITAL. GAS STRIKE（已上架） | 1 | 在 |
| **BOMBER. CARPET (500)（BUZZARD）** | **1** | **缺** |
| **BOMBER. NAPALM（BUZZARD）** | **1** | **缺** |

⇒ **BUZZARD 的块与已上架的空袭/轨道战备在标志位上完全同类**；它们之间**唯一的差别就是注册表里没有那一行**。
⇒ 追加记录是**唯一**且**必要**的动作，块侧不需要任何改动。

#### D. 追加实验的字段规格（据 §13.14 E 的最小字段集）

```
+0x00 = 空闲索引 3113
+0x04 = key      ← ★ 自造，必须非零且未被占用（引擎不去重，重复时按 key 查只命中索引小者）
+0x08 = id       ← 0x15A65E9D（BUZZARD CARPET 500）
+0x0C = 10       （itemMixId32，须 < 0x18）
+0x10 = 分类 int16 ← 抄同族模板
+0x14 = 2        （= 1 + (+0xB0>0)，与 +0xB0 保持一致，避免派生函数覆盖后不一致）
+0x18 = 0x7FFFFFFF
+0x1C / +0x4C / +0x7C / +0x8C ← 抄模板
+0xB0 = 1        ★ 权威"已拥有/授权"位
+0xB4 = 1  · +0xB5 ← 抄模板
mapping[3113] = { +0 = 3113, +4 = key, +8 = id }      count = 3114
```

**天然安全阀**：注册表**只在登录/重连时重建**（§13.14 B）⇒ **写坏了重新登录即复位**，
与整块快照互为双保险。

**最大未知**：`0xF86DA0` 那张 **512 × 0x94** 的按 key 登记表。手工写 records/mapping/count
**会跳过它** ⇒ 若卡片产出依赖该表，追加仍不出卡。这是本次实验要判的唯一变量。

---

### 13.16 最小字段集（消费侧证据）+ 命名三方对齐

#### A. 全镜像 417 处 `imul reg,*,0xB8` 逐行追踪后，**真正被读的行字段只有 11 个**

| 偏移 | 语义 | 读/写次数 |
|---|---|---:|
| `+0x04` | **key** | 4 读 |
| `+0x08` | **id** | 11 读 |
| `+0x0C` | itemMixId32 | 18 读 |
| `+0x14` | state（派生） | 55 读 / 5 写 |
| `+0x18` | maxCap | 2 读 |
| `+0x1C` | 12 B 数组首字段 | 2 读 |
| `+0x28` | — | 2 读 |
| `+0x8C` | 模式数组计数（`+0x90` 起） | **69 读** |
| `+0xB0` | **拥有位** | **97 读 / 2 写** |
| `+0xB4` | bool | 6 读 |
| `+0xB5` | bool | 18 读 |

⇒ 最小可行行 = `+0x00` idx + `+0x04` key + `+0x08` id + `+0x0C` + `+0x14`（初值 0）+ `+0x18` +
`+0x8C`(+`+0x90` 数组) + `+0xB0` + `+0xB4` + `+0xB5`。
两组 12 B 数组（`+0x1C` / `+0x4C`）在本 build 只有首字段被读 2 次，**消费点很薄**。
⇒ 这正好支持「整行照抄模板、只改 3 个字段」的做法（模板天然带齐 `+0x8C` 那 69 处读的数组）。

#### B. ★ 显示数据不在行内

184 B **全是整数/标志，没有任何字符串指针** ⇒ **名称/图标由外部表解析** ——
那就是本档 §13.15 找到的 `list` 块（`block+0x10` = 名称 `char*`）。
⇒ **给 BUZZARD 追加行的已知风险**：即使 key/id/state 都补齐，也可能出现**空名/无图标**的卡片
（`BOMBER. CARPET (500)` 本来就没有本地化显示名，这一点在"额外战备"路线里已经实测过）。
好消息是 **BUZZARD 的 `list` 块存在且带名称指针**（§13.15），显示侧与已上架空袭同源。

#### C. 命名三方对齐（跨线最容易混，务必统一）

| 位置 | 记法 |
|---|---|
| 注册表记录 `rec+4` | = 老插件 `TARGETS.key` = 源元素 `+0x18` = JSON **`mixId`** |
| 注册表记录 `rec+8` | = 老插件 `TARGETS.id` = 源元素 `+0x00` = JSON **`itemId`** = 战备行 `+0x14` |

SSEO 档里写的「key = `0xA9A97CD7` / record = `0xDA0600D7`」，按此对齐就是 **itemId / mixId**（它的命名是反的）。
⇒ 且 RE 证明**代码里没有任何一处计算这两个值**（只从服务端 items 元素搬运）
⇒ SSEO 的 `record` 常量只能是**从活注册表抄下来的**，我此前的推断成立，无反面证据。

#### D. 「key 从哪来」三选一裁决

| 假设 | 结论 |
|---|---|
| ① 服务端下发（items 响应体的普通字段） | **命中** |
| ② 要进注册表就必须先出现在该响应里 | **部分成立**（手工写入不受此限，但这是它缺席的结构性原因） |
| ③ 代码计算（哈希/路径） | **否证** —— 无任何哈希路径；108×8×5 零命中与结构一致 |

⇒ **不要再试哈希、也不要再搜明文表。**

---

### 13.17 ★★★ 注册表还有 A/B 两层分类索引 ⇒ 手写追加不可行，改「改造已有记录」

#### A. 索引全貌（`0x1390F80` = 按 (类别, key) 查 mapping 条目）

```
A = root + 0xD1CE4   分类边界数组（u32）      A[cat] .. A[cat+1] 是类别 cat 的区间
B = root + 0xD1D48   按类别分组的记录索引（u32）
查表：0x1390F8D  eax = [root + cat*4 + 0xD1CE4]
      0x1390F98  r9d = [root + (cat+1)*4 + 0xD1CE4]
      0x1390FA5  r8  = root + 0xD1D48
      0x1390FB0  idx = B[i] ; rcx = root + idx*24 -> &mapping[idx]
      0x1390FBB  cmp dword [rcx + 0xB9CE8], key      ; mapping[idx].+4 == key
```
`0x138D8A0`/`0x138D8B1` 读的 `[root+0xD1D2C]/[root+0xD1D30]` 就是 `A[0x12]/A[0x13]`（类别 18 的区间）。

**界面按类别枚举走的就是 `A → B → mapping → record`。**

#### B. 由此否掉「手写追加」

| 方案 | 问题 |
|---|---|
| 手写 records + mapping + `count++` | **不同步 A/B ⇒ 按类别枚举的界面看不到它** |
| 手写 + 同步 A/B | A 是 u32 **边界数组**，插入要整体后移并改所有后续类别边界 ⇒ 代价高、崩溃面大 |
| **hook `0x138D480`（InsertEntry）** | 它自己维护 mapping/A/B/父链 —— 唯一"干净"的追加方式（待确认签名与可调用性） |

#### C. 改用「改造一条已有记录」

A/B 里存的是**记录索引**，所以只要**索引不变、只改记录内容**，索引体系自动保持有效：

```
donor = ORBITAL. GAS STRIKE   idx 1274   （与 BUZZARD 同属轨道/空中呼叫类，类别一致）
records[1274].+0x04 = 自造唯一非零 key      records[1274].+0x08 = 0x15A65E9D   ← BUZZARD CARPET(500) 的 itemId
mapping[1274].+0x04 = 同一个 key            mapping[1274].+0x08 = 0x15A65E9D
其余字段全部保留 donor 原值（+0x00 索引 / +0x0C 类别 / +0x14 / +0x18 / +0x8C / +0xB0 / +0xB4 / +0xB5）
```
- **`+0x0C` 绝对不能动**：它决定类别，改了会与 A/B 的分组不一致；
- 不动 `count`、不动 A、不动 B、不动任何索引 ⇒ 结构零风险；
- 代价只是这一局少一条"轨道毒气攻击"，**重新登录即复位**。

#### D. 这个方案依赖的两个待验前提（已压给 RE）

1. **卡片身份由哪个字段决定**：`+0x08`(itemId) 还是 `+0x04`(mixId)？
   若由 `+0x08` ⇒ 改它即可；若由 `+0x04` 查目录 ⇒ 我们造的新 key 查不到，可能直接不出卡。
2. **`B[i]` 是否真的是 mapping/records 的下标**：若是（且实测 `record[i].+0 == i` 是 3113/3113 全自指），
   则改造记录内容不会破坏 A/B，方案成立。

#### E. 顺带的排雷
`0x138ED40` 那类"29 处调用"的高热度函数操作的是 `*(0x2F24E38)` 下 **32 B 元素**的表，
**不是本注册表**，属偏移复用 —— 追卡片/枚举路径时不要顺着它走。


---

### 13.18 追加已在实机落地（施工中意外完成），结构自洽但**未进入 A/B 索引**

#### A. 实际写入内容（`count` 3113 → **3114**）

```
records[3113]: +0x00=3113  +0x04=key 0x4B4B0070  +0x08=0x15A65E9D  +0x0C=10  +0x10=0
               +0x14=1     +0x18=0x7FFFFFFF      +0x8C=3  +0xB0=0  +0xB4=1  +0xB5=0
mapping[3113]: 3113 / 0x4B4B0070 / 0x15A65E9D / 0 / 0 / 0
```
与 donor（`ORBITAL. GAS STRIKE` idx 1274：`+0=1274, +4=0x439C6708, +8=0xBE55DB09`）相比，
**差异恰好只有 `+0x00` / `+0x04` / `+0x08` 三个字段** ⇒ 与设计完全一致。

#### B. ★ 但 A/B 没有同步，追加行**不在任何类别区间里**

```
A[0] = 0        A[-1] = 3113        count = 3114
各类别记录数合计 = 3113  vs  count = 3114
B 里是否含 3113 → False
```
⇒ 追加记录存在、mapping 也在，但**没有任何类别覆盖它**。按 `A → B → mapping → record` 枚举的界面**看不到它**。
这与 RE 的预言一致：手工三写不同步 A/B ⇒ 界面不可见。

#### C. 顺带否掉一条担忧：`512 × 0x94` 表不是 key 登记表

在 `root+0x11A2DC` 的 512 × 0x94（75,776 B）表里搜 key：

| key | 出现次数 |
|---|---:|
| 我们新写的 `0x4B4B0070` | **0** |
| **已上架的 `ORBITAL. GAS STRIKE` `0x439C6708`** | **0** |

⇒ 一个**已上架、能出卡**的战备的 key 也不在这张表里 ⇒ **该表不是"key → 卡片"的登记表**（至少不是直接键值形式），
手工写跳过它**未必有害**。表内非零项 125 / 512。

#### D. 由此得出的下一步（二选一）

| 方案 | 做法 | 代价 |
|---|---|---|
| **A · 补 A/B** | 把 3113 插进某个类别的 B 段尾部，并把该类别之后的所有 A 边界 +1（B 尾部要 memmove） | 要动 22 个 u32 + 最多 ~12 KB 的 B 尾部搬移；可做但步骤多 |
| **B · 调用 InsertEntry `0x138D480`** | `edx=key, r8d=id, r9d=父距离`，其余走栈 —— **它自己维护 mapping/A/B/父链** | 需要正确调用游戏函数（ABI/前置条件待确认）；最干净 |
| **C · 改造已有记录（donor）** | 不追加，只把某条已有记录的 `+0x08` 改成 BUZZARD 的 id、`+0x04` 改成唯一 key | 不碰 A/B/count；代价是这一局少一条战备；**验证成本最低** |

⇒ **先做 C 验证"id 是否驱动卡片身份"**，再用 B 做正式形态（不牺牲任何战备）。
A 只在 B 不可调用时作为退路。

---

### 13.19 ★★★ A/B 重建算法已复现到**逐位一致**，补索引的参数全部算出

#### A. 分类口径的修正：`cat = rec+0x0C` **本身**（不是 `-1`）

RE 给的代码是 `eax = [rec+0x0C]; dec; cmp 0x16; jmp [0x138D418 + eax*4]` —— 跳表下标确实是 `+0x0C-1`，
但**落到的类别号仍是 `+0x0C`**：`+0x0C == 0` 的行归入**类别 0**。

实测判据：按 `-1` 口径会得到 499 条"未分类"、`A[1]=111`；而内存里 `A[1]=499`。
改用 `cat = +0x0C` 后：

```
算出的 A == 内存的 A   → True（25 项全等，含 2904/2904、3052/3052 两处相等）
算出的 B == 内存的 B   → True（3113 项全等，含每段内升序）
```

⇒ **A/B 重建算法（分类部分）已被 ground truth 验证。**

#### B. 含追加行的新索引（已算出）

```
追加行 cat = 10        插入位置 = B[2799]        新 B 长度 = 3114（B 区容量 4096 u32，安全）
新 A = [0, 499, 610, 2047, 2446, 2509, 2532, 2544, 2569, 2597, 2691,
        2800, 2905, 2905, 2910, 2911, 2914, 2923, 2925, 2937, 2986, 3022, 3053, 3053, 3114]
差异只在 j = 11..24（逐个 +1），A[24]: 3113 → 3114
```
实现方式：**整段重写 B**（3114 × 4 B = 12,456 B，全部落在 B 区内），
不做"右移一格"，因此不涉及邻接字段被踩的风险 · 也不需要在容量边界上试探。

#### C. ★ type-10 校验会通过 —— 两条独立证据

1. `0x138D12A` 的 type-10 分支读的是 `0x3367E98` 那张 **168 项表**的 `entry+4`；
   而这张表**就是 `list`** —— 我们早已 dump 过 **`list[115].+0x04 == 0x15A65E9D`**
   ⇒ **BUZZARD 自己的块就在这 168 项里**，它的 itemId 必然通过校验。
2. 反证：`ORBITAL. GAS STRIKE` 的 `rec+0x0C` 活进程读出确为 **10** ⇒ type 编号语义正确。

⇒ RE 担心的"下次 replay `0x138CF20` 会把 BUZZARD 的 `+0x0C` 清零"**不成立**。

#### D. 模型解析走回退路径，也确认可用

32 B class 表（`*(game.dll+0x2EC4E38)`，8 段共 **205** 项）里**没有任何一个战备 id**
（5 个已上架对照也全不在）⇒ 战备不走这张表，而是走 **168 项回退**
（`[entry+4]==id` → `[entry+0x18]` 取模型 id）。BUZZARD 的块在这张表里 ⇒ 模型可解析。

#### E. 至此「补 A/B」路线的状态

| 环节 | 状态 |
|---|---|
| 记录 184 B + 映射 24 B + count | ✅ 已写入并回读验证 |
| A/B 索引 | **本次补齐（算法已验证、参数已算出）** |
| type-10 校验 | ✅ 会通过（两条独立证据） |
| 模型解析 | ✅ 走 168 项回退，BUZZARD 块在场 |
| 显示名 | ⚠ **预期为空** —— `BOMBER. CARPET (500)` 本来没有本地化显示名（"额外战备"路线已实测过） |

⇒ **这是整条路线的临门一脚**。若补齐 A/B 后界面仍无卡片，说明还存在一层未找到的过滤条件。

---

### 13.20 B 的读点普查与「追加」的正确写序（RE 复核）

#### A. B 没有二分查找，全是线性扫描（四种形态）

| 函数 | 扫描区间 | 比较字段 |
|---|---|---|
| `0x1390F80(root,cat,key)` | `[A[cat], A[cat+1])` | `mapping[B[i]].+4`（key） |
| `0x138E500` | `[A[10], A[11])`（类别 10 = 战备） | `mapping[B[i]].+8`（id） |
| `0x127A374` / `0x191A06C` | `[A[23], A[24])`（最后一段） | `mapping[B[i]].+4`（key） |
| `0x1390FDA` | 直接取 `&mapping[*(u32*)rdx]` | — |

`A[24]` 全镜像**写点仅 1 处**（`0x138CF5E`，rebuild 里 `A[24] = count`），**读点仅 2 处**（上面那两个"最后一段"循环上限）。
⇒ 我们采用的「B 尾段右移 → B[插入位] → 最后写 A」顺序**安全**：瞬态时 A 仍是旧值（`A[24]=旧 count`），
最后一段读 `[oldA[23], 旧 count)`，全部落在旧 B 的有效槽内；最坏只是某一类短暂多/少一条（一帧视觉），
**不读未初始化槽、不越界**。

#### B. ★ 但「追加」的正确写序要再前置两笔

在 `count` 已被改成 3114、而 `mapping[3113]` 还没写之前，任何"按 `count` 全扫 `mapping[0..count)`"的路径
会读到**全零的 `mapping[3113]` → idx=0 → 解析成 `records[0]`**（错行，不崩）。所以完整顺序应为：

```
1) records[count] 全字段
2) mapping[count]
3) B 尾段右移（从末位往前）
4) B[插入位] = 新行号
5) A[0..24]（25 项一起写，末项 = count+1）
6) count = count+1          ← ★ count 放最后
```
本次实验里 `count` 是先于 A/B 写的（时序原因），但最终状态已复核为完全一致；
**后续做正式实现时按上面六步走。**

#### C. 改造 donor 不需要动 A/B
A/B 存的是**记录索引**，改记录内容不改索引 ⇒ A/B 自动保持有效。
这也是「改造已有记录」比「追加」更干净的原因（代价是要牺牲一条已有战备）。

#### 13.20 附注：`list` 的两套编号别混

`0x3367E98` 是 **168 项 × 8 B 的指针数组**（每项指向堆上结构）。三套编号同时存在：

| 编号 | 含义 |
|---|---|
| 指针数组的 **0-based 下标** | 0 .. 167，**与战备行 id 不相等** |
| 块内 `+0x00` | 该块的 **1-based 序号**（下标 + 1） |
| 块内 `+0x04` | **itemId**（= 注册表 `rec+8` = 战备行 `+0x14`） |

实测对照：0-based 下标 **114** 的块 → `+0x00 = 0x73`（=115）、`+0x04 = 0x15A65E9D`（BUZZARD CARPET 500）；
0-based 下标 **115** 的块 → `+0x00 = 0x74`（=116）、`+0x04 = 0xEA902C4B`（M-102 FRV）。
⇒ 按 0-based 去索引 115 会读到 M-102。**type-10 校验比的是 `+0x04`，与下标无关**，所以不影响结论；
但后续写工具时务必用 `+0x04` 匹配、不要用下标匹配。

---

### 13.21 ★★★ 实机：补齐 A/B 后仍无卡片 ⇒ 军械库列表**不是**从注册表枚举

#### A. 实机结果（2026-12-09 15:2x，用户截图）

Offensive 类别**没有多出任何一张卡**，数量仍是基线 **22**（= MITM 能解锁的全部 Offensive 战备）。

此时内存状态已完全一致、无任何缺口：

```
count = 3114     A[24] = 3114     B = 0..3113 完整排列、分段升序
追加行 idx 3113 落在 B[2799]，cat = 10（在 [A[10]=2691, A[11]=2800) 区间内）
records[3113] = {3113, key 0x4B4B0070, id 0x15A65E9D, +0x0C=10}     donor 完好
```

⇒ **枚举链路（A → B → mapping → record）已完全打通，界面仍然不出卡。**

#### B. 判据：类别 10 有 109 行，界面只显示 22

```
cat 10 行数 = 109   （A[11]-A[10]=2800-2691）
109 ≈ 108 条已登记战备 + 追加的 1 条  ⇒ 类别 10 = 「全部战备」
```

全字段 + 双字段组合扫一遍找"恰好 22 行"的条件：

| 字段 | 分布 |
|---|---|
| `+0xB0` | 1 → 95 行，0 → 14 行 |
| `+0xB4` | 1 → 71 行，0 → 38 行 |
| `+0xB5` | 不是字节位域，是更大值的一部分 |
| `+0x18` | 全部 `INT_MAX` |
| `+0x7C` | 108/109 为 0 |
| 单字段 / 双字段组合 | **没有任何一个等于 22** |

⇒ **军械库的战备列表不是从注册表枚举出来的**，它来自**服务端那份"账号拥有哪些 item"的清单**；
注册表只负责给**已知条目**解析元数据（模型/名称/类别）。
⇒ 一条**从未进过服务端目录**的记录，无论客户端注册表怎么补，都不可能出现在军械库里。
⇒ 「客户端自注册让未上架战备可选」这条路**在显示层被封死**。

#### C. 但目标可以换一种达成方式：**改造已拥有条目的内容**

用户要的是"BUZZARD 在游戏里能用"，不是"军械库多一张卡"。那么：

> 不改"有哪些卡"，改"这张卡解析出什么"。

已有的、**账号确实拥有**的卡（如 `ORBITAL. GAS STRIKE`）在注册表里有记录；
把它记录里的 `+0x08`(itemId) 改成 BUZZARD 的、`+0x04` 改成唯一 key，**卡片本身仍在服务端清单里**，
但它解析到的元数据/载荷指向 BUZZARD。**不需要碰 A/B**（A/B 存记录索引，索引不变）。

⇒ 这是当前唯一还能走的客户端路线，且工具（`--repurpose <donor_idx> --to <item_id>`）已就绪、自检 32 项全过。

---

### 13.22 ★★★ 决定性实测：军械库 = 服务端拥有清单 ∩ 注册表可解析；客户端自注册路线封死

#### A. 实测（方案 C：把 donor 记录的 itemId 换成 BUZZARD 的）

```
改动：records[1274].+0x08  毒气 itemId 0xBE55DB09 → BUZZARD 0x15A65E9D
      records[1274].+0x04  key 换成唯一值；mapping[1274] 同步（A/B / count 全未动）
结果：军械库 OFFENSIVE **少了一项，少的正是 Orbital Gas Strike**；BUZZARD 的卡**没有出现**
```

⇒ **军械库条目 = 服务端「账号拥有哪些 itemId」清单 ∩ 注册表能按 itemId 解析出元数据的条目**

- 把毒气的 itemId 从注册表挪走 ⇒ 不可解析 ⇒ **卡消失**（实测）
- BUZZARD 的 itemId 不在服务端拥有清单里 ⇒ 无论注册表怎么补，**都补不出卡**（两轮实测：追加行 + 改造 donor）

⇒ **「客户端自注册 / 改造记录让未上架战备可选」这条路在显示层彻底封死。** 已回滚。

#### B. ★ 纠正一条认知：HD2Runtime 从来不「给军械库加卡」

读 `hd2.custom_stratagem` 官方文档 + 我们 2026-10-09 的实机记录（`d1-customstrat/ac8sentry`，§6 通过）：

```
ship:    在 Runtime 自己的 CUSTOM STRATAGEMS 面板里选（F6/F7），存档里放的是一个**原版 token**
         → 从账号拥有的战备里分配一个 **carrier**
mission: carrier **以自定义战备的面貌呈现**（name / name_cased / description / icon / code），冷却上膛
call:    用 carrier 自己的信标；信标投送被替换 → mod 自己投送，或 donor 的原版投送
ship:    任务结束后 carrier 的呈现**逐字节还原**
```

⇒ 它做的是 **carrier 呈现替换**，不是「新增条目」。所以"军械库多一张卡"这个描述需要修正为
"**配装里多一个可带的战备**，表现为 Runtime 面板 + carrier 变身"。

**实现位置**：`runtime/carrier_presentation.lua`（写 carrier 的 mission presentation 并负责还原）。

#### C. 据此可行的路线：把「呈现替换」扩成「**载荷替换**」

呈现替换只换 name/cased/description/icon/code；**载荷仍来自 carrier 的行**。
而 BUZZARD 的 `StratagemInfo` 行本身就躺在客户端表里（9 行齐全，含 8 条打击 + REARM，§1/§13.4 已全字段解码）。

⇒ 只要在任务开始时把 carrier 行的**载荷字段**一并换成 BUZZARD 对应行的值、任务结束还原，
carrier 就会**像 BUZZARD 那样投送**。这不需要碰注册表、不碰军械库、也不影响任何原生战备。

**这条路就是最早记下的「整行移植」退路，现在有了正确的作用层级**：
- ✗ 整行移植到**注册表记录**（试过，会破坏 itemId 解析 ⇒ 卡消失）
- ✓ 整行移植到 **carrier 的 StratagemInfo 行**（任务内、可还原、原生战备在任务外不受影响）

`eagle` 家族的现成能力边界（供参照，也说明为什么必须自己扩）：
`eagle={donor, uses, payload}` 只允许改 `impact_explosion`；**`pattern` 与 `projectile` 不可改**
（它们是 donor 的 `EagleComponentData`，属共享定义）。且 `impact_explosion` 只支持
impact-only 的 donor（Rocket Pods / Airstrike / Gas / Smoke / Napalm），**不含 Cluster 与 500kg**。
⇒ 用现成 API 只能「重组已有零件」，做不到「搬 BUZZARD 那一行」。

---

### 13.23 载荷驻留这一环已有成熟方案（不是未知）

carrier 载荷替换路线唯一的悬而未决项是「BUZZARD 的载荷资产会不会驻留」。
这一环在 dlbin 时期已经解决，方案在 [`docs/engine/RESOURCE-RESIDENCY-26088801`](../engine/RESOURCE-RESIDENCY-26088801.md)。

#### A. 核心口径

> **声明口管「包在不在」，补丁管「资源在不在」。**

| | 声明路线 | **补丁路线（本文要用）** |
|---|---|---|
| 改什么 | 战备行 `+0xA8` / `+0xF8` / `+0xC8` | `data/<宿主包>.patch_N` 里的资源条目 |
| 解决什么 | **包**会不会被加载 | **资源**在不在（能否被解析） |
| 上限 | 155 个空口，且行必须真的会被读 | 条目数 51 / toc 3.5 MB 已通，**上限未撞到** |

#### B. 机制要点（`✓✓` 全部实机）

```
文件名 data/<宿主包>.patch_N，启动时按连续序号合并进那一个包（缺号则后面的整体不生效）
条目按 file_id 进**全局**资源索引 ⇒ 任一已加载包里有的 id 都能解析
类型不挑：lua / texture / bones / physics / particles / material / state_machine / unit …
带 GPU / stream 的负载类型必须配套同名 .gpu_resources / .stream（缺了就是白模/紫问号）
同 id 冲突：高号胜（可用于"只覆盖一个资源"）
宿主不限于 boot 包 9ba626afa44a3aa3；任意 data/<包>.patch_N 都会被读
```

#### C. 对本线的意义

| 关键实测 | 对我们的含义 |
|---|---|
| **P1**：把 SOS 59 的 `+0xA8` 清零后，79 KB 资源顶掉 68 MB 包，拖尾/命中爆炸/枪口全在 | 载荷只要**资源**到齐，不需要整包 |
| **P5**：换雷种后毒气雷外形正确、且**毒气云粒子正常** | `particles` / `material` / `texture` 都能这样顶上 |
| 整包驻留（P2/P3/P4）：50/51 条资源进共享基础包 `f6fb08cc02d24255` | 一个宿主包可挂多条补丁，各自序号连续 |

⇒ **「载荷资产不驻留」不是死路，而是一个已知可解的资源工程问题**：
把 BUZZARD 载荷实体用到的 `unit` / `material` / `texture` / `particles` / `state_machine` 资源，
从它们原本的包里抽出来，做成一条挂到常驻包上的 `.patch_N`。

#### D. 因此「BUZZARD 可用」这件事的完整交付由两部分组成

| 部分 | 手段 | 状态 |
|---|---|---|
| **让 carrier 投送出 BUZZARD 的载荷** | Lua 插件在任务内把 carrier 行的载荷字段替换成 BUZZARD 行的值 | 设计中（已派工） |
| **让载荷资源可解析** | `data/<常驻包>.patch_N` 注入 BUZZARD 载荷所需的资源 | **方案已成熟**（本文） |

两条都是既有技术，**不再有原理性未知**。

#### 13.23 附注：**整条交付都是 patch 形态**，不触碰任何已有 dl_bin

`docs/cases/EAC-FILE-INDEX-26568081.md` 表 ③ 的结论：**新增 `data/*.patch_N` 静默通过**
（新增文件不在 EAC 索引内，覆盖层路线成立）；而重封同名 `.dl_bin` 被 `error_file_version` 拦（表 ①）。

| 交付部分 | 形态 | EAC |
|---|---|---|
| 载荷资源可解析 | `data/<常驻包>.patch_N`（资源注入） | **新增文件 ⇒ 无风险** |
| carrier 载荷替换 | `.patch_N` Lua 插件（进程内改 carrier 行，任务结束还原） | 同上；运行时内存写不触发 EAC |

⇒ **不需要改任何 dl_bin，也不需要外部进程。** 装上就是一个普通 mod 包。
（我们自己 2026-10-09 的 `patch_6` 也是这个形态，实机跑通过。）

#### 13.23 更正：当前 build 是 **Lua 5.1**，Lua 插件形态不可行

用户指出（并与我们 2026-11-25 的实测一致：`require("ffi")` 3/3 失败）：

> 当前 HD2 是 **Lua 5.1**，不是 LuaJIT ⇒ **没有 `ffi`** ⇒ Lua 里调不到 kernel32 ⇒
> **Lua 拿不到任何内存读写能力**。

⇒ 两条推论：

1. **`hd2.custom_stratagem` 这类 Lua 插件在当前 build 跑不起来**（HD2Runtime 依赖 Bingus loader + LuaJIT）；
   它的源码只能当**设计参考**（借 carrier、任务内改呈现、任务后还原），不能当可运行实现。
2. **资源驻留那半不受影响** —— `data/<常驻包>.patch_N` 是**纯资源包归档**，不含脚本，不需要 Lua 运行时。

| 部分 | 形态 | 受 Lua 5.1 影响 |
|---|---|---|
| 载荷资源可解析 | `data/<常驻包>.patch_N`（纯资源） | **否** ✓ |
| carrier 载荷替换 | **我们的内核驱动外部内存读写** | 改用外部工具 ✓ |

#### 由此简化的操作设计（不需要时机控制）

只替换**载荷字段**、保留**身份与显示字段**，就可以在**船坞里**直接改，无需"任务开始那一刻"：

```
保留（不动）：+0x10 行 id  ·  +0x14 稳定 id（注册表 rec+8 就是它，动了会解析不到 ⇒ 方案 C 的教训）
             +0x28 / +0x2C / +0x30（显示名 locid ⇒ 军械库与配装里仍显示原战备名）
替换（抄 BUZZARD 行）：其余全部，尤其
             +0x20/+0x40/+0x98/+0x120/+0x138/+0x148/+0x158/+0x168/+0x180（9 个重定位 u64，表内绝对指针可直接抄）
             +0x3C/+0x48/+0x68/+0xA8/+0xB0/+0xC8/+0xE8
```

流程：**船坞 → `--apply` → 进任务试 → 回船坞 → `--restore`**。
不需要检测任务起止、不需要进程常驻。

---

### 13.24 路线定稿 → 见独立方案文档

客户端注册表路线已封死（§13.21/§13.22），Lua 插件不可行（当前 build 是 Lua 5.1，无 `ffi`）。
最终方案改为**内存侧等效替代**，独立成文：

> **[PLAN-BUZZARD-MEMORY-EQUIVALENT-26926980](../cases/PLAN-BUZZARD-MEMORY-EQUIVALENT-26926980.md)**

一句话：**不改军械库、不改注册表、不写 Lua —— 在船坞里把一条已拥有战备的 `StratagemInfo` 行
的载荷字段换成 BUZZARD 对应行的值，进任务后这条战备就叫下 BUZZARD 的打击，回船坞还原。**

---

### 13.25 ★★★ 载荷资源加载机制定论 —— 推翻 §13.23 与方案文档里的两处前提

用户质疑「EAGLE 也不是常驻吧」后逐份复核，结论：**质疑成立**，且连带发现 §13.23 的整条推理建立在
一个混淆上（**「资源在盘上」被当成了「资源已加载」**）。本节取代 §13.23 的 A/C/D 三小节。

#### A. 「常驻」在文档里是**三档**，不是一个布尔值

| 档 | 谁决定 | 内容 | 出处 |
|---|---|---|---|
| **① 无条件常驻** | `data/settings.ini` | `pre_boot` `bca0ea9bbcb1a2f0`(2) · **`boot` `9ba626afa44a3aa3`(4,179)** · `fallback_resources` `495cd5b6043a104d`(24) —— **全 build 只有这 3 个** | [RESOURCE-RESIDENCY §7.2](../engine/RESOURCE-RESIDENCY-26088801.md) |
| **② 条件加载（行在栏即请求）** | 战备行的 `+0xA8` | 关卡加载时，引擎对**这一局出现在战备栏里的每一发**请求它的 `+0xA8` 包 | [LIMITED-CROSS-PACKAGE-LOADING §6.6.7](../engine/LIMITED-CROSS-PACKAGE-LOADING-26088801.md) |
| **③ 任务期常驻（场景自带）** | 引擎场景加载 | `f6fb08cc02d24255`（共享基础包）· `7ED1F941859987B4`（特效材质库） | [FACTION-BEHAVIOR §17.2/§17.3](../tables/FACTION-BEHAVIOR-26088801.md) |

**EAGLE 落在第②档，不是第①档。** 定因实验就是 R5-A / R5-B 这对：

| 轮 | 带装 | 读数 |
|---|---|---|
| R5-A | 把 Warp 的包写进 `EAGLE. REARM`(23) 的 `+0xA8`，**不带任何 Eagle** | Warp **紫问号** |
| R5-B | 同一 build，**带一发 Eagle** | Warp **正常**；且 4-4-4-4 回收照常 |

⇒ **「带一发鹰」才是请求 EAGLE 那批包的条件。** 所以「EAGLE 是原生战备，资源必然已在游戏里」
（旧 §13.23-D 与方案文档 §3 的选型理由）是**错的**：原生 ≠ 已加载。

#### B. 更要紧的一处混淆：`+0xA8` 不是"本战备载荷的资产包"

两条独立证据：

1. **`+0xA8` 是纯增量声明**（R5-B 附带结论）：`EAGLE. REARM` 的 `+0xA8` 被换成 Warp 的包之后，
   4-4-4-4 回收**照常工作** ⇒ 换掉它不会破坏战备本身。
2. **战备自己的资产不走 `+0xA8`**：[EXPLOSION-VISUAL §5](../explosions/EXPLOSION-VISUAL-26088801.md)
   把精准攻击的 `+0xA8` 改指到火粒子所在包后，"信号弹、下落轨迹、命中标记**全部正常**"。

⇒ 正确读法：**`+0xA8` = 「这一发在栏时，请把这个包加载进来」的通用声明口**。
对原版战备，它恰好指向该战备载荷所在的包（所以看起来像"载荷包"）；
**它加载的永远是"那个包"，不是"那个资源"** —— 资源若在别的包，一样不会来。

#### C. 实测：BUZZARD 的 `+0xA8` 是**真实归档包**，且含两个载荷粒子（本 build 26926980）

方法：问游戏自己 —— boot 包里躺着 **3,759 份 `.package` 清单**（`u32 ver|u32 unk|u64 count| count×(u64 type,u64 file_id)`）。

```bash
python tools/boot_manifest.py --package 0x853468ecb8b2b3bd --verbose
```

```
0x853468ecb8b2b3bd  清单 38 条
  material×13  particles×8  texture×7  animation×3  unit×2  bones×1  wwise_bank×1  physics×1
  particles  55D2FD8EA3D8D263   ← 载荷粒子①
  particles  F3839A7B1AB60BB8   ← 载荷粒子②
  wwise_bank / wwise_dep  F43C1D6671314C41     ← 音效 bank 随资产包自带
  unit 5A1AF10627DAB49C / A441CA86AC27360B / 71E52F800636B336 / 893631BC77422A7C
  animation 96DE688729549186 / C812E821992F9E7E / EE8A0B311A3391A7
```

⇒ **`BOMBER. CARPET (BOMB)` 的 `+0xA8 = 0x853468ECB8B2B3BD` 是一个真实存在的包，
两个载荷粒子就在它里面。**

**8 条打击行逐行复查（同一方法，全部真实存在，且每个包都自带那两条粒子）**：

| 变种 | `+0xA8` | 清单条数 | 粒子①`55D2` | 粒子②`F383` |
|---|---|---:|---|---|
| NAPALM | `07845048E3F5B64C` | 39 | ✓ | ✓ |
| BOMB | `853468ECB8B2B3BD` | 38 | ✓ | ✓ |
| NUKE | `A32D541A12C6AF80` | 33 | ✓ | ✓ |
| GUNPODS | `CA0F147128F5889B` | 34 | ✓ | ✓ |
| SMOKE | `7765BD5FA929AC5D` | 32 | ✓ | ✓ |
| GAS | `D9E955849D8C500E` | 34 | ✓ | ✓ |
| WASP | `20603956C12A6B3F` | 46 | ✓ | ✓ |
| 500 | `106265968562BFAB` | 37 | ✓ | ✓ |

**这条同时纠正一个曾经的误判**：`+0xA8/+0xB0` 被读成"`LoadoutPackageComponentData` 的实体 id、
不是归档包"，那是在**只有 3,425 个包的残缺索引**里查不到就下的结论 —— 见 §D。

#### D. ★ 判据坑：`index/all_entries.json` 只覆盖约 35% 的包

| 量 | 值 |
|---|---|
| 该索引 | 322,711 条目 / **3,425 个包** |
| 全 build 实际包数 | **9,725**（30 个 bundle，[EXPLOSION-VISUAL §7](../explosions/EXPLOSION-VISUAL-26088801.md)） |
| 覆盖率 | **≈ 35%** |

且 `.package` 清单资源**本身**（其 `file_id` 就是包 id）根本不进条目索引。
⇒ **在这份索引里查不到包 id，只能说明索引没覆盖，不能证明包不存在。**
权威判法是 `tools/boot_manifest.py --package 0x<id>`（带 `0x` 前缀；不带你拿到的是 `murmur64(字符串)` 出来的假 id）。

#### E. `+0xB0` 语义仍未定（不要当已知）

`36EDA77175D3B678`：boot 的 3,759 份清单里**没有**它，条目索引里也没有（作 file_id 0 命中）。
两种可能都未被排除：① 它是一个其清单不在 boot 里的包；② 它是 wwise bank id。
⚠ 不能因为「实体侧 `LoadoutPackageComponentData +0x10` = wwise bank」（[ORBITAL-SHELLS §8.8](../explosions/ORBITAL-SHELLS-26088801.md)）
就推「`+0xB0` 一定是 bank」—— `+0xA8` 那个包的清单里**已经自带** `wwise_bank`+`wwise_dep`。
⇒ 现状：**抄它无害（纯增量、原值本来也指向 BUZZARD 那边），但别声称理解它。**

#### F. 材质闭包：从「未证」收到「基本闭合」

5 个资源叶子（8 行去重）里，**2 个粒子在各自的 `+0xA8` 包内 ✓**。真正要审的是**粒子 → 材质**这一层
（口径同 [FACTION-BEHAVIOR §17.3](../tables/FACTION-BEHAVIOR-26088801.md)）。把两条粒子抽出来扫 8 B 引用，
再对四个「常驻 / 任务期常驻」包的**完整清单**求交（`--verbose` 只打前 40 条，必须直接解析 `.toc.bin`）：

| 归属 | 材质 | 落在哪 | 判定 |
|---|---|---|---|
| **粒子①闭包** | `4A49C99C122A155E` · `A77F3175DD3D9DD5` | **载荷包自身清单内** | ✓ **包一加载即齐** |
| **粒子②闭包** | `9392BEE6…` · `97AD74FA…` | `7ED1F941859987B4`（特效粒子库，任务期常驻） | ✓ |
| **粒子②闭包** | **`A7DC9FB317F49ECC`**（候选仅 2 包，最紧） | **`18235e0c9ec0e636`**（共享玩家包，**本来就常驻**） | ✓ **已闭合** |
| 粒子②闭包 | `2174759F…`(64 包) · `3FAD5A7B…`(61 包) | 四个常驻包里都没有 | ⚠ 候选宽，未证但不属缺失 |
| **武器本体材质** | `2D4AE6FD3E95EB30`(141 包) · `089A1E29D5C3C7A0` · `B2FBB680F246F355` | M2/M3 只在 `007e093ca718ca1a`(903 条材质库) | ⚠ **唯一剩余未知** |

复算：`python tools/boot_manifest.py --package 0x<id>`，再解析 `D:\mod\out\boot-manifest\<id>\*.toc.bin`。

**为什么这条重要**：最紧的那个候选（仅 2 个包）正好落在「共享玩家包」里 ——
该包 4,419 条（animation×3,700 / texture×280 / material×264 / unit×30），
[SENTRY-TURRET-FIELDS §…](../tables/SENTRY-TURRET-FIELDS-26088801.md) 已记「标记器的资源**不需要额外驻留**」，
即**每局必在**。⇒ 材质这一层最坏情况只剩「炸弹本体贴图/材质可能是灰的」，
**不影响投送与爆炸表现**（爆炸由粒子走，粒子闭包已闭合）。

⚠ **副本数不是安全依据**：EXPLOSION-VISUAL §8 已证 28 份副本的资源照样不画，唯一判据是"那个包加载了没有"。

#### G. 现场判读：灰色方块才是「资源缺」

[EXPLOSION-VISUAL §6](../explosions/EXPLOSION-VISUAL-26088801.md) 给了免费探针：

| 看到 | 含义 |
|---|---|
| 完全没有 | 代码路径没走到（或字段没被采用） |
| **灰色半透明正方形** | **走到了，资源缺** |
| 正常特效 | 资源在 |

白模 / 紫问号是**伴生文件** `.gpu_resources` / `.stream` 缺（补丁打包问题），与加载是两回事。

#### H. 若真缺：修法已有实机先例，且是「整包驻留」而不是「挑资源」

[ORBITAL-SHELLS §8.8](../explosions/ORBITAL-SHELLS-26088801.md) 是同一失败模式的完整案例：
EMS 打击的爆炸粒子只在 EMS 自己的资产包里，120mm 的呼叫根本不会加载它 ⇒ **有伤害/无视觉**。
修法（✓✓ 实机）：

```bash
python tools/whole_package_patch.py build --package 1e6c958b95568dd7 \
    --host f6fb08cc02d24255 --index 5 --install
```

⇒ **`data/<宿主包>.patch_N` 整包驻留**（[RESOURCE-RESIDENCY](../engine/RESOURCE-RESIDENCY-26088801.md)）。
对本线即：`--package 853468ecb8b2b3bd`（若材质仍缺则连带 `007e093ca718ca1a`）。

#### I. 对本线的净结论

| 环节 | 状态 |
|---|---|
| carrier 行声明载荷包 | **✓ 已做**（`--apply` 把 79 的 `+0xA8/+0xB0` 抄进 44） |
| 8 个 `+0xA8` 包在本 build 存在 | **✓ 已证**（32–46 条清单，8/8 都自带两条载荷粒子） |
| 该包会被请求加载 | **✓ 机制支持**（行 44 在栏 ⇒ 关卡加载读它的 `+0xA8`） |
| 粒子 → 材质闭包 | **✓ 基本闭合**（见 §F：最紧的候选落在"本来就常驻"的共享玩家包） |
| 武器本体材质 | ⚠ 唯一剩余未知（最坏 = 弹体无贴图，不影响投送与爆炸） |
| 投送实体链（弹丸 137 → 爆炸 194 → 伤害 473） | 纯表数据，恒在内存 |

#### J. 结构佐证：`ORBITAL. GAS STRIKE`(44) 与 `BOMBER. CARPET (BOMB)`(79) **共用同一套投送骨架**

用 apply 前的整行备份与现行行 79 逐字节比：

```
83 / 392 字节不同，且这 83 字节**全部**落在 keep / 白名单 / 黑名单内
未分类差异 = 0
```

⇒ 不存在"ORBITAL 投送 vs EAGLE 挂架"这种骨架错配；两行是同一副模板的两次填表。
⇒ **两行之间唯一没被抹平的差异，就是那 3 个黑名单字段**（`+0xE4` / `+0xFC` / `+0xC8`），
单变量很干净。若实测无变化，把 `+0xE4`/`+0xFC` 列为第一嫌疑是唯一合理的下一步（等 RE 给语义，不盲抄）。

---

### 13.26 ★★★ `+0xC8` 的全表拓扑：**这个字段自出现以来只被用来"指 REARM"**

用户问：*「rearm 能不能指向其他项？原版 rearm 没有指向别的项的情况，我们之前也没有试过。」*
离线扫全表（按 14 组 `LDLD` 解析、不假设固定 stride，167 行全部定位成功）后：
**不只是"没试过"，是原版结构上从未发生过。**

#### A. 先更正一条我们的旧判读：`+0x70=1 && +0x74=3` ≠ "REARM 类"

| 判据 | 结果 |
|---|---|
| 满足 `+0x70==1 && +0x74==3` 的行 | **20 个**（原记"REARM 类专属形状"，只举了 54/155 两个） |
| 它们的 `+0x50` | **20/20 全是 `0xFFFFFFFF`（∞）** |
| 其中真正是"补弹"的 | **2 个**：`54 EAGLE. REARM`、`155 BOMBER. REARM` |
| 另外 18 个 | `EXTRACTION BEACON` · `RAISE FLAG` · `BUG THUMPER` · `SEISMIC PROBE` · `OIL RIG EXTRACT` · `DATA JACK` · `PROSPECTING DRILL` · `CARGO CONTAINER`×2 · `BUG PLUG` · `Cyborg Carry Data` · `EMERGENCY/IMMEDIATE EXTRACTION BEACON` · `MOBILE COMMS RELAY` · `Upload Discovery` · `TANK. RELOAD HE/CANISTER/AT` |

⇒ 正确读法：**`+0x70/+0x74 = 1/3` 配 `+0x50 = ∞` 是「无限次条目」的形状**，
不是"补弹类"。§13.4 C 第 2 条据此推出的"打击类 vs 补弹类这一维"应改为"**消耗类 vs 无限次类**"。

#### B. `+0xC8` 的全表图（`✓` 离线，可复算）

| 量 | 值 |
|---|---|
| 全表 `+0xC8 != 0` 的行 | **19 条** |
| 其中指向"补弹行"（54 / 155）的 | **19 / 19 —— 全部** |
| 指向**非**补弹行的 | **0** |
| 20 个 ∞ 次行自己的 `+0xC8` | **20 / 20 全是 0** |

19 条边的两端（原版）：

```
→ 54 EAGLE. REARM :  3 500KG · 19 AIRSTRIKE · 33 AIR SUPPORT · 38 (NOT USED) STRAFING
                     41 AIRSTRIKE SMOKE · 53 EAGLE FLY BY · 72 CLUSTERBOMBS
                     139 Gas AIRSTRIKE · 148 NAPALM AIRSTRIKE · 157 110mm ROCKET PODS
                     164 (NOT USED) AIR-TO-AIR MISSLES        （11 条）
→ 155 BOMBER. REARM: 20 GAS · 46 NAPALM · 79 BOMB · 109 GUNPODS · 115 500
                     125 WASP · 140 SMOKE · 156 NUKE           （ 8 条）
```

⇒ **`+0xC8` 的原生语义是唯一且纯粹的「我是谁的补弹搭档」**，
引擎读它把目标带进栏，正是因为**补弹搭档必须在栏**（这也解释了 §13.7 A 的"REARM 是被它携带出来的"）。
**"反向使用"（补弹行 → 其它项）在原版一次都没有出现。**

#### C. 为什么这件事对方案 B 是载重的

PLAN §10.3 的链必须是「打击 → REARM → 下一条打击」交替，因为**每行只有一个 `+0xC8`，而打击行的槽位被 REARM 占满**。
穷举过所有变体（用跳过位当纯过路点、多根并联、把 REARM 放链首/链尾），**都绕不开"补弹行的出边必须被跟随"这一条**。
⇒ 用户的问法正好命中**整个方案唯一没有先例的假设**。

#### D. ★ 用户的区分：**触发 vs 执行**是两条独立的链（采纳，写进口径）

> 「补弹名单在代码侧不冲突。指针只是影响**能否自动触发**，而不是**补给本身执行过程**。」

这条纠正了我先前的错误配对（我把"名单在代码侧"当成了星形模型的反证）。正确的分解：

| 环节 | 由什么决定 | 我们的着力点 |
|---|---|---|
| **触发侧**：REARM 按钮是否现身 | **`+0xC8` 星形边**（"指向它的那条不是满次数"才现身） | **表里可改** ✓ |
| **执行侧**：REARM 到底补谁 | 代码侧，但很可能就是**反查**"谁指我" | 取决于它是否也走同一张表 |

**一个支持"反查"假说的证据**：RE 报告 `+0xC8` 在 168 数组路径上**只有 2 个读点、且都是 `cmp`**。
`cmp` 正是"**扫全表、比较 `+0xC8` 是否等于我的 id**"这种反查的形状 ——
若成立，则执行侧与触发侧**共用同一张表**，"名单在代码侧"就只是"算法在代码里、数据在表里"，
两者并不冲突，正是用户这句话的意思。

⇒ 于是"§13.1 的补弹名单只认已发布条目"这条应降级为**待证**：
它当时的现象（`MINI-NUKE` 用完 unavailable）**完整地被"156 的 `+0xC8` 指向 109、不临接 REARM"解释**，
不需要额外的"代码侧名单"假设。

#### E. 附带发现：跳过位里有两个是 **EAGLE 未使用变体**，而且自带 `+0xC8`

| id | 内部名 | skip | `+0xC8` 原值 |
|---:|---|---|---|
| **38** | `EAGLE. (NOT USED) ADDITIONAL STRAFING RUNS` | ✓ | **54**（→ EAGLE. REARM） |
| **164** | `EAGLE. (NOT USED) AIR-TO-AIR MISSLES` | ✓ | **54** |

⇒ 两条推论：
1. **skip 行也带完整的 `+0xC8`**，说明"跳过"只影响筛选/加载，不影响字段被读；
2. 拿 38 当 REARM 副本时要注意它**原本就指 54**，克隆后必须显式改写 `+0xC8`，否则会多出一条指向 EAGLE REARM 的边。

#### F. 判定实验（只动 3 个 dword，零克隆）

```
36 → 79 → 155 → 156 → 0
```
| 行 | 改动 |
|---|---|
| **36 `RESUPPLY`** | `+0xC8`：**0 → 79** ← **必须写**。磁盘图上没有这条边（`36→79` 历来是注入时写的）；不写则 79 进不了栏 |
| 79 `CARPET (BOMB)` | **不动**（`+0xC8` = 155 是磁盘原值） |
| **155 `BOMBER. REARM`** | `+0xC8`：**0 → 156** ← 唯一的自变量 |
| **156 `NUKE`** | `+0xC8`：155 → **0** ← 防成环（§13.7 B 记过"成环崩"） |

**判据只看行 156 `MINI-NUKE STRIKE` 是否上屏** —— 与 REARM 自身的显示条件解耦：

| 战备条所见 | 结论 |
|---|---|
| `200KG`(79) + `BUZZARD REARM`(155) + **`MINI-NUKE`(156)** | **补弹行的出边被跟随** ⇒ 方案 B（PLAN §10）成立，可以上副本 |
| 只有 `200KG` + `BUZZARD REARM` | 不被跟随 ⇒ 方案 B 作废，回 carrier 路线 |
| 进任务就崩 | 成环/别处触发 ⇒ 把 156 的边也清 0 再试 |

★ 三条前提：① **不装 `ORBITAL. GAS STRIKE`**（行 44 现处于已改状态，会串味），两个实验分两局；
② **开局先看一遍**，若 REARM 没出现再用掉一次 79（2→1）看第二遍 —— 顺带读出"REARM 显示是开局定型还是实时重算"；
③ 先把历次链写还原成磁盘图再写这 3 个 dword。

#### F2. ★★ 实测定案（2026-12-09 16:2x）：出边**被跟随**；显示条件回到 §13.7 A 的原文

用户的两次观测：

> 「MINI-NUKE STRIKE 出现了，且使用并不会触发 REARM 出现。200KG BOMBING RUN 打掉一次后 REARM 出现。」

**① 补弹行的 `+0xC8` 出边被引擎跟随 —— ✓✓ 成立**

战备条上出现了 `BUZZARD MINI-NUKE STRIKE`(156)。它只能由 `155:+0xC8 = 156` 带进来，
而 155 是**补弹行**。⇒ **「补弹行 → 其它项」这条原版从未出现过的边，引擎会跟。**
⇒ **PLAN §10 的方案 B（多 REARM 副本）成立。**

**② 显示条件 = "指向它的那条战备当前不是满次数"（§13.7 A 原文）**

这一局构成干净的 2×2，单变量就是"打击行的 `+0xC8` 指向谁"：

| 打击行 | `+0x50` | 它的 `+0xC8` 指向 | 用掉后 REARM |
|---|---:|---|---|
| 79 `200KG` | 2（有限） | **155 补弹行** | **出现** ✓ |
| 156 `MINI-NUKE` | 1（有限） | **0**（本轮为防成环清掉） | **不出现** ✓ |

⇒ 156 用完显示 `Unavailable` 也自洽：它的 `+0xC8` 是 0，没有补弹搭档。

**③ ⚠ 自我更正：本文件上一版（F2 旧稿）的"前驱 `+0x50` 有限 ⇒ 开局就显示"是错的**

错因：把 §13.0 那张"7 条全在"的截图当成了**开局**，其实那是**用掉 `CARPET (500)` 之后**才截的。
⇒ **纪律：引用截图时先核实用前还是用后**，否则会从时序误读里造出一条假规则。
（连带更正：`+0xB8=1` 那批 ∞ 次行与显示条件无关，别再把"∞ 次"当显隐判据。）

#### G. 若成功，方案 B 的形态会比原计划更"像原版"

若"执行侧 = 反查谁指我"成立，则**每个 REARM 副本 Rk 只服务指向它的那一条打击**（与原版"155 服务 8 条"同构，
只是把 1 对 8 拆成 8 个 1 对 1）⇒ 功能正确，代价是战备条上可能出现**多个 REARM 按钮**。
这属于观感问题、不是能力问题；可先用最小实验把机制钉死，再决定要不要为了"只显示一个"而另找结构。

---

### 13.27 ★ 坐标基准对照表（`+0xA8` 在两个基准下是两个不同字段）

RE 的字段偏移一律以 **`item` = `*(0x3367E90+id*8)` = 行起点 + 0x10** 为基准；
本文其余各表一律以**行起点**为基准。**`+0xA8` 恰好是两者语义完全不同的那个偏移**，必须逐处声明基准。

| RE 坐标 | 行起点坐标 | 语义（全表实测） | 79 行的值 |
|---|---|---|---|
| `item+0x98` | **`+0xA8`** | **u64 包 id** | `0x853468ECB8B2B3BD` |
| `item+0xA0` | **`+0xB0`** | u64 包/载荷 id | `0x36EDA77175D3B678` |
| **`item+0xA8`** | **`+0xB8`** | **小枚举 0..4** | `0` |

`+0xB8` 的取值分布（167 行）：**0×35 · 1×35 · 2×72 · 3×20 · 4×5** —— 干净的小枚举，没有例外。

#### `+0xB8` 的部分解读（离线交叉表，语义从"未定"推进到"大类"）

| `+0xB8` | 行数 | 主要内容 | ∞ 次行 | `+0xC8` 非零 |
|---|---:|---|---:|---:|
| **0** | 35 | **全部打击类**：BOMBER 8 条 · EAGLE 11 条 · ORBITAL 13 条 · 其它 | 0 | **19 / 19（全部）** |
| 1 | 35 | `BOMBER. REARM` · `EAGLE. REARM` · `MISSIONS.*` 道具（相机/携带数据/钻探炸药） | 16 | 0 |
| 2 | 72 | BACKPACK · TEAM WEAPONS · PRESIDENT REWARDS · VEHICLES · CARRYABLE BOMB | 0 | 0 |
| 3 | 20 | EMPLACEMENTS（墙/护盾中继/重机枪/三种雷）· SENTRYS | 0 | 0 |
| 4 | 5 | `CONSUMABLES. RESUPPLY` · `MISSIONS. Upload Discovery` · `TANK. TANK RELOAD HE/AT/CANISTER` | 4 | 0 |

三条硬读数：
1. **`+0xB8 = 0` = 打击类，且全表 19 条带补弹搭档的行 100% 落在这一类里**；
2. **`+0xB8` 不是"载荷选择器"**：行 44 `ORBITAL. GAS STRIKE` 与行 79 `BOMBER. CARPET (BOMB)` **都是 0**，
   它区分不了这两行，所以与 83/392 字节差异集无关（也从未被搬过）；它更像"**条目大类**"。
3. 对载荷替换是个**正面佐证**：44 与 79 **同属打击大类**，这次搬运没有跨类。

⚠ 但另有一条要注意：**44 属 `ORBITAL` 组、79 属 `BOMBER` 组（容器级，不在行内）**。
若投送"从轨道打"还是"飞机挂架投"由**组**决定，那么行级载荷替换只能实现"轨道式投送 BUZZARD 的弹"。
若成立，表现为"掉下来东西但投送姿态不对/没有轰炸机飞过"。**这是行级方案的残余风险之一**，实测一并观察。

**独立旁证：`row+0xA8` 是归档包 id，有实机背书。**
行 44 `ORBITAL. GAS STRIKE` 的 `row+0xA8` = **`0x6369816737A36A40`**，
正是 [ORBITAL-SHELLS §8.10](../explosions/ORBITAL-SHELLS-26088801.md) 那轮**整包驻留、实机 ✓✓** 的
六个包之一（Gas `6369816737a36a40`）。同一个值，两次独立证据。

> ⚠ **工程危害**：载荷替换工具按 `row+0xA8 / row+0xB0` 搬 u64。若把「`+0xA8` = 小枚举」当行起点坐标读，
> 读到的其实是 `row+0xB8` 的 0 ⇒ 搬运静默变空，而**所有回读断言仍会 PASS**（比的是同一个错地址）。

### 13.28 两条新实验危害（RE 2026-12-09）

| # | 事实 | 对我们的影响 |
|---|---|---|
| 1 | **镜像指针基址 = `0x7FFAAB5D0000` + RVA**，不是 `0x180000000`（按旧基址算，全镜像落 .text 的 u64 命中 **0** 个；按新基址 **74,725** 个） | 用活进程指针的脚本不受影响；**任何按 RVA 直接算绝对地址的脚本都会错** |
| 2 | 客户端战备状态有**整块 RPC 覆盖路径**：`"rpc_sync_stratagems from %llx (stratagem count: %u)"`@`0x22761D8`，处理器约 `0x6AD700`（count=`[this+0x14]`、数组=`[this+0x70]`、每条 `+8`=id） | **重连 / 中途加入可能把改过的行整块盖回去** ⇒ 测试避开重连；写入前后各做一次全表 diff，把"回退"变成可观测的量 |

另：`0x6E0000–0x700000` 段**没有任何函数指针表**（74,725 个 u64 里 0 个）⇒ 战备/信标模块只被直接 call，
**vtable 劫持这条路不成立**，不用再试。

---

### 13.29 ★★ `row+0xA8` 的运行期读者之争：静态扫描 vs 实机反例

方案 A（carrier 载荷替换）的载荷链第一跳就是 `row+0xA8`（包 id）。RE 做了一轮穷举，结论与我们的
实机记录**正面冲突**，两边都要记清楚。

#### A. RE 的静态结论（带口径边界，可复核）

| 覆盖路径 | 引用点数 | 结果 |
|---|---:|---|
| A `lea r,[0x3367E90]` | 193 → 279 次访问 / 44 字段 | `row+0xA8` 被读 **0 次** |
| B `lea r,[0x3367E98]`（基址+8，"从 slot 1 起扫"惯用法） | 42（本轮新增覆盖） | 0 次 |
| C 逃逸 API `0x11CB3C4`（查 id→行指针）/ getter `0x11CB400` | **直接调用者 0** | 无法追 |
| D 阵列足迹内 5 处"固定槽位当全局读" | 5，逐个反汇编 | 全是**单例对象指针**，**无一处读行字段** |

另证伪了"第二条取行路径"：HD2Runtime 记的取包点 `0x1753080` **不是函数入口**，而是
"**32 位键 + `0x288` 定长记录**"哈希表的 `count==0` 早退分支；`0x1750000–0x176FFFF` 内对
`0x3367E90 / 0x3367E98 / 0x302E1F8` 的 RIP 引用**各 0 处**。

**正确口径（按此写，别外推）**：
> 在已覆盖的 **235 个取行引用点 + 5 个固定槽位读 + 2 个已知逃逸 API（0 调用者）**范围内，
> `row+0xA8` 被读 **0 次**。不能写"引擎不读 `row+0xA8`"。

#### B. ★ 实机反例：`row+0xA8` 在运行期**被写成**且**被读**（R3–R9，同 build 单变量，✓✓）

[LIMITED-CROSS-PACKAGE-LOADING §6.6.6/§6.6.7](../engine/LIMITED-CROSS-PACKAGE-LOADING-26088801.md)：

| 轮 | 写的行 | `+0xA8` → Warp 的包 | 条件 | 读数 |
|---|---|---|---|---|
| **R3** | `Reinforce`(57) | ✓ | 不叫、不带、没死 | **Warp 正常渲染** ⇒ 填上就驻留，**关卡加载时请求** |
| **R4** | `M-1000 Maxigun` | ✓ | 不带不叫 | **紫问号** ⇒ 只读"在栏"的行 |
| **R5-A/B** | `EAGLE. REARM`(23) | ✓ | 不带鹰 / 带一发鹰 | **紫问号 / 正常** |
| **R6** | 撤离信标(54/56) | ✓ | 不带不叫 | **紫问号** |
| **R9** | `SOS Beacon`(59) | ✓ | 单人默认栏 | **正常** |

最硬的单变量对照（[FACTION-BEHAVIOR §17.2](../tables/FACTION-BEHAVIOR-26088801.md)）：
**同一个包**写在**行 138（教学关）**⇒ 拖尾与命中爆炸**全无**；搬到**行 59**、其余一字未改
⇒ **拖尾与命中爆炸同时出现**。

⇒ **结论：`row+0xA8` 在运行期（关卡加载那一刻）确实被读，判据是"该行是否在栏"。**
RE 的 0 次读只能说明**它的覆盖面之外还有一条取行路径**（这正是它口径边界里预留的情况）。

#### C. 顺带否掉"解析期被替换成句柄"这个假说

RE 提出：`row+0xA8` 无读者只有两种自洽解释 —— (a) dl_bin 解析期声明式登记、之后不再读；
(b) 运行期已被替换成解析后句柄。**判据：活进程读 `*(0x3367E90+id*8)+0x98` 与 dl_bin 值比对。**

实测**相等**：行 44 = `0x853468ECB8B2B3BD`、行 20 = `0xD9E955849D8C500E`、行 156 = `0xA32D541A12C6AF80`
—— 全部等于 dl_bin 值。
⇒ **(b) 否证**：字段保持原始 u64，**整段搬 u64 在数据层面等价**。问题只剩"运行期谁读它"。

#### D. 对方案 A 的直接含义（两条，都是好消息）

1. **时机对得上**：读点在**关卡加载**，而我们的流程是"**在船坞改行 → 进任务**"（进任务即关卡加载）
   ⇒ 改在读取之前，**能生效**。
2. **`+0xA8` 必须搬**（它是关卡加载请求包的唯一声明口）；但**`+0x50` 不该搬**（次数上限，条目属性，
   见 §13.30）。

#### E. RE 手上还有三条待查线索（不影响我们跑实验）

1. `0x17529D0` 返回的记录（`0x288` stride / `0x284` 载荷）里**有没有 qword 指回 392 B 行**；
2. **"构建本局在栏战备集合"的函数** —— `+0xC8` 跟随遍历的 2 个 `cmp` 读点往上一层，同循环体可能就读 `+0xA8`；
3. `0x127D830`（dl_bin 解析期）登记包 id 是**按行 id 还是按 itemId**；若按行 id，R3–R9 就不可能成立。

---

### 13.30 ★★ 载体替换的真实改动面：22 个 dword，其中两个**不是载荷**

逐字段比对 apply 前整行备份 vs 现行行 44，除载荷/指针/哈希那 19 段外，还有两段被带了过来：

| 字段 | 行 44 原值 | 替换后 | 语义 | 判定 |
|---|---:|---:|---|---|
| **`+0x50`** | `0xFFFFFFFF`（∞） | **2** | **可用次数上限** | ✗ **不该搬** |
| **`+0x3C`** | 1 | 0 | **category**（0 = CloseAirSupport） | ⚠ 暂留，见下 |

#### A. 为什么 `+0x50` 必须移出白名单

1. **它是配置上限，不是当前剩余**（✓ 实机：用户用掉一次 `200KG` 后，行 79 的 `+0x50` 仍是 2）。
   剩余次数**活在行外的运行时状态**里 ⇒ 次数是**条目属性**，与载荷无关。
2. 搬到行 44 等于把 `ORBITAL. GAS STRIKE` 从 **∞ 次**变成 **2 发** ⇒ 实测时最多只能试两次，太脆。
3. 它会把行 44 从"∞ 次行"变成"有限次行"，**污染所有关于 ∞/有限的判读**。

⇒ **决定：`+0x50` 移出白名单，行 44 恢复 `0xFFFFFFFF`。**

#### B. 为什么 `+0x3C` 暂时保留

若 category 参与"**轨道打 vs 飞机挂架投**"的形态选择，则抄成 0（CloseAirSupport）才可能出轰炸机；
若它只是军械库分区，抄不抄无所谓。既然目标是"让 44 投出 BOMB 的载荷"，**抄比不抄更接近目标**。

⚠ 但把它列为**实测失败时的第一嫌疑**，排在 `+0xE4` / `+0xFC` **之前** ——
RE 已证 `+0xE4` **零读点**、`+0xFC` 是"拥有判定用哪个 key"（抄它会把拥有查询落到 BUZZARD 的 key 上，方向反），
这两个基本可排除。

#### C. 一条判"表是否干净"的口径更正

早前"其余 164 行 = 磁盘"是**只比了 `+0xC8`** 得出的，不足以支撑"表干净"。
⇒ **判据改为「全字段全表 diff」**：写前写后各一次，逐行逐字段比，报告"偏离行号 + 字段 + 归属（实验写 / 载荷替换）"。
正是这条口径升级，才暴露出行 44 的 `+0x50` 与 `+0x3C` 这两个漏报的偏离。

---

### 13.31 ★★★ 方案 A 实测：**成立**（2026-12-09 16:3x）

用户原话：

> 「方案 A 的 200KG BOMBING RUN **正常**，唯一的问题是它变成了**无限次数**，并且**不需要 REARM**。」

#### A. 这条读数证到什么

| 结论 | 强度 |
|---|---|
| **把行 44（`ORBITAL. GAS STRIKE`）的载荷字段换成行 79（`BOMBER. CARPET (BOMB)`）的，运行期确实生效** —— 叫下来的是 200kg 轰炸，表现正常 | ✓✓ **实机** |
| ⇒ **行级载荷替换这条路通了**；`row+0xA8` / 载荷链**在运行期有读者** | ✓✓ 实机 |
| ⇒ RE 的"`row+0xA8` 被读 0 次"只是**覆盖面缺口**，不是"引擎不读"（§13.29 的静态结论到此定案：**覆盖不足**） | ✓✓ |

#### B. 那两个"问题"恰好是**我们自己故意留下的变量** —— 它们反过来成了证据

| 现象 | 原因 | 反向证明 |
|---|---|---|
| **变成无限次数** | `+0x50` **被移出白名单**（行 44 保持 ∞，BOMB 是 2） | **`+0x50` 就是"次数"的唯一来源** |
| **不需要 REARM** | `+0xC8` 在**黑名单**里没抄（行 44 保持 0，BOMB 是 155） | **`+0xC8` 就是"补弹"的唯一来源** |

⇒ 这不是失败，是**一次干净的单变量减法**：拿掉哪两个字段，就少了哪两个行为。
⇒ **若要做到 100% 还原，只需把 `+0x50` 与 `+0xC8` 也纳入白名单** —— 一步可验，尚未做。

#### C. 方案 A 的路线定位（重要）

| | 方案 A（载体载荷替换） | 方案 B（`+0xC8` 链 + REARM 副本） |
|---|---|---|
| 已实测 | ✓✓ **成立** | 四条前提 ✓✓，克隆待验 |
| 原版战备 | **会被临时改**（必须还原） | **零改动** |
| 单局能挂几条 | **不受跳数限制**（换几条载体就是几条） | 受链长限制（实测 7–8 跳） |
| 需要克隆槽位 | 否 | 是（7 个 REARM 副本） |
| 定位 | **备用路线 / 扩展手段**（挂第 9 条以后、或临时把某条战备变成 BUZZARD） | **主线** |

⇒ 两者**可叠加**：方案 B 挂 8 条，超出部分用方案 A 补；或反过来。

#### D. 一条纪律（本轮真踩两次）

不要把"**不需要**"写成"**被实测否决**"，也不要把"**没测**"写成"**判死**"。
本轮先后把方案 A 说成"判死"两次，用户两次纠正。三种状态必须分开写：
**已实测成立 / 已实测失败 / 未测**，而"用不用它"是第四个独立决定。

#### E. 方案 A 的观感边界（用户实测两次修正后的准确版）

实测按顺序纠正了两次判断，最终如下：

| 元素 | 结果 | 依据 |
|---|---|---|
| **载荷 / 投送** | **✓✓ 已变** | 掉的是 200kg 轰炸 |
| **图标** | **✓✓ 已变**（变成 `200KG BOMBING RUN` 的图标） | 用户实测截图 |
| **显示名** | **✗ 仍是 `ORBITAL GAS STRIKE`** | 三条 locid（`+0x28/+0x2C/+0x30`）被白名单**故意保留** |
| itemId / 持有关系 | ✗ 不变（`+0x14` 保留） | 动了会让军械库卡片消失（§13.22 实测） |

⇒ **准确结论：图标是行内字段驱动的（在白名单 19 段之内），所以它会跟着换；
名字是 locid 驱动的，因为被保留所以没换。**

⚠ **驱动图标的字段未定**，候选是白名单里的两对 32 位哈希：
`+0x34/+0x38`（`0xDCD0A308/0x721D3B12` → `0xFDAF954A/0x2D96F9E6`）或
`+0x108/+0x110`（`0x5014/0x89DAF669` → `0x4284/0x55F6044C`）。**未做单变量验证，不要当已知。**

⇒ **推论（重要）**：**把三个 locid 也纳入白名单，方案 A 就能做到"除了 itemId 全对"** ——
载荷、图标、名字全部变成 BUZZARD。尚未实测，一步 3 字段可验。

> **纪律（同一类错误第三次）**：观感元素由哪个字段驱动**必须实测**，
> 不要从"图标应该跟 itemId/注册表走"这种结构推理去断言。本轮我据此说"图标改不了"，
> 被用户一次截图推翻。**"结构上应该"不等于"实际如此"。**

#### F. 方案 A 的定位（最终）

| | 结论 |
|---|---|
| 能不能用 | **能**，且观感可控（载荷+图标已对，名字一步可补） |
| 为什么不做交付 | **会临时改一条原版战备**（任务期间那条战备变成 BUZZARD） |
| 定位 | **单变种测试工具** + **备用交付**（若链长成为瓶颈可顶上） |
| 交付主形态 | 方案 B（BUZZARD 自己的行，全原生、零改动） |

---

### 13.32 方案 B 克隆验证的写入状态（2026-12-09 16:3x）

链：`36 → 79 → 38 → 156 → 43 → 109 → 155 → 0`（无重复、无环）

| 行 | 改动 | 回读 |
|---|---|---|
| **38 (R1)** | 整行克隆 155（`+0x10`=38、`+0x14`=0x376CD317、`+0x178` bit0=0、`+0xC8`=156） | 整行逐字节 PASS |
| **43 (R2)** | 整行克隆 155（`+0x10`=43、`+0x14`=0x84EBE436、`+0x178` bit0=0、`+0xC8`=109） | 整行逐字节 PASS |
| 36 / 79 / 156 | `+0xC8` → 79 / 38 / 43 | PASS |
| 109 | 155（本就是目标值） | PASS |

**locid 也克隆过来了**（`+0x28/+0x2C/+0x30` 与 155 相同）⇒ 两条都显示 `BUZZARD REARM`，
**靠位置区分**；`+0x50=∞`、`+0x70/+0x74=1/3`、`+0xE8=0x9C0A1D89` 一并继承。

全表偏离 = **5 行**（36 / 38 / 43 / 79 / 156），**行 44 已还原、不在集合内**。

#### 本局的判据（REARM 是条件显示，开局不该有）

| 时点 | 应有 | 说明 |
|---|---|---|
| 开局 | `200KG`(79) + `MINI-NUKE`(156) + `HEAVY STRAFING`(109)，**无 REARM** | 三个打击都满次数 ⇒ 三个 REARM 全隐藏 |
| 打掉一次 `200KG` | **冒出第 1 个 REARM** | 来自克隆 **38**（79 指向它） |
| 再打掉 `MINI-NUKE` | **冒出第 2 个** | 来自克隆 **43**（156 指向它） |
| 再打 `HEAVY STRAFING` | 出现第 3 个 | 真身 **155**（109 指向它） |

#### ★★★ 实测结果（2026-12-09 16:3x）：**克隆被认成 REARM，成立**

用户截图，战备条实际内容：

```
BUZZARD 200KG BOMBING RUN   [2]   Cooldown T-03:28
BUZZARD REARM                     Unavailable          ← 克隆 38（79 指向它）
BUZZARD MINI-NUKE STRIKE    [1]   Cooldown T-03:28
BUZZARD REARM                     Cooldown T-03:28     ← 克隆 43（156 指向它）
BUZZARD HEAVY STRAFING RUN  [3]   Cooldown T-03:28
```

⇒ **两个 `BUZZARD REARM` 同时出现，各自跟在对应打击之后，位置与链序完全一致。**
⇒ **把 `BOMBER. REARM` 整行克隆到跳过位、改 `+0xC8`，引擎会把它当 REARM。**
⇒ **方案 B 的最后一块未知拼上了。**

不同副本的状态显示不同（一个 `Unavailable`、一个 `Cooldown`），说明**每个副本各自维护自己的补弹状态**，
这正好是"1 对 1 拆开"的预期表现，不是异常。

⇒ **方案 B 可以扩到 8 条打击 + 7 个副本（16 跳）。**
⚠ 唯一未知：**链长上限与 HUD 条目数**（17 个条目，此前最多验到 8 跳）。

---

### 13.35 ★ 服务端目录是**两层**：cat10 战备条目 + cat11 许可行

MITM 线静态评估（2026-12-09）读 `hd2proxy` 的 `hooks/items.py` 与目录数据得出，修正了我先前的简化理解：

| 层 | 行数 | `itemId == mixId`? | 字段形态 |
|---|---:|---|---|
| **cat10**（战备条目，`isConsumable=true`） | 113 | **只有 3 行相等** | `EAGLE AIRSTRIKE`：itemId `1238358532`、**mixId `700547364`**、`parentId 2474408748`、tags 4 个 |
| **cat11**（许可行） | 110 | **110/110 全相等** | `parentId` 指向的那行 `2474408748` 就是 EAGLE 的许可行（cat11，buyPrice 4000） |

⇒ **`mixId` 在 cat10 里是库存键**（`EAGLE AIRSTRIKE` 在库存里该出现的是 `700547364`，不是 itemId）。
⇒ 因此"给目录追加一行"要决定**追加在哪一层**：只加 cat10 条目 ⇒ `parentId` 仍指 EAGLE 的许可（账号没有）；
若不出卡，**下一步是连 cat11 许可行一起克隆并持有**，让 `parentId` 指向自造的许可。

#### A. `hooks/items.py` 的真实行为（我先前那条风险被证伪）

```python
rec = deepcopy(模板行); rec["itemId"] = mid; rec["mixId"] = mid   # ← 两个都改
rec.update(overrides)   # 支持整行覆盖 itemId/mixId/parentId/progressionCategory/
                        # isConsumable/requiredLevel/tags/requiredItems/buyPrice/…
```
⇒ **不存在"同 key 多记录"**（新行 key=id=新值，天然唯一），**能造新 key**，**不是死结**。
我先前担心的 key 冲突不成立 —— 因为我只看了 spec 的 `add: [id]`，没读实现。

#### B. 库存行的真实形态

- 引擎把配置归一成 `{mixId, amount, isDiscovered}` 注入 `inventory.items[]`；
- **真实库存行的 `isDiscovered` 都是 `false`**（历史教训：改成 `true` 会让改装按钮消失）。
  ⚠ 这条与 `unlock_all` 里 `discovered` 参数的默认语义要注意区分，别混。

#### C. 判据（未变）

军械库 OFFENSIVE 卡片 **22 → 23**（22 是 MITM 能给的全部 Offensive 基线），
新卡名应为 `BUZZARD 200KG BOMBING RUN`，且能装进配装。
**必须重启游戏**（客户端仅在登录/重连时用目录响应重建注册表）。

---

### 13.36 ★★★ 方案 F（内存侧的最终形态）：写**非打击在栏行**的 `+0xC8` —— 全部实测通过

#### A. 形态

```
你带的某条非打击战备 ──+0xC8──> 一条 BUZZARD 打击 ──+0xC8──> 155（BUZZARD REARM）
你带的另一条        ──+0xC8──> 另一条 BUZZARD ──────────┘
```

- 只写**供体的 `+0xC8` 一个字段**，不覆写整行、不动任何 BUZZARD 行；
- 所有 BUZZARD 打击自带 `+0xC8 = 155` ⇒ **战备条上只有一个 `BUZZARD REARM`**（按行 id 去重）；
- **零克隆、零副本、零跳数限制**。

#### B. 全部实测通过（不再是推理）

| 环节 | 结果 | 依据 |
|---|---|---|
| `+0xC8`=0 的非打击行 → 打击行，目标会被带进栏 | **✓✓ 实机** | `36:+0xC8=79` 至少三轮，BUZZARD 均正常上屏（6 条 / 3 条 / 16 跳各一次）|
| **供体自身功能不受影响** | **✓✓ 实机（2026-12-09 17:2x）** | 用户实测：**补给仍然正常** |
| 只有一个 BUZZARD REARM | ✓ 机制（全部指 155） | 与"11 条 Eagle 共用一个 Eagle Rearm"同构 |
| 目标行的投送/名字/图标/次数 | ✓✓ 实机 | 未上架 BUZZARD 行自身完全正常 |

⇒ **这条路现在没有任何未验证环节。**

#### C. 供体池

| 类 | 行数 | 说明 |
|---|---:|---|
| `+0xC8`=0 且 `+0x50`=**∞** | **131** | 含 `36 RESUPPLY` / `57` 增援信标 / `59` SOS，以及背包、支援武器、哨戒、载具、轨道 |
| `+0xC8`=0 且 `+0x50` 有限 | **11** | 17 行扣掉 6 个跳过位（10/16/29/93/97/100/113/118/135/147/163） |

**必然在栏**的三条：`36`（默认携带）/ `57`（普通任务常驻，R3 ✓）/ `59`（单人默认栏，R9 ✓）
⇒ **不需要识别配装**，这三条稳定给出 3 条 BUZZARD。
想更多，就把玩家自己带的非打击战备也写进去（每条零代价）。

#### D. 与其它方案的最终对比

| | 打击数 | REARM | 副本 | 功能损失 | 需要识别配装 |
|---|---|---|---|---|:---:|
| **F（本节）** | 3 保证 + N | **1** | **0** | **无** | **否** |
| A 覆写在栏战备 | 1/条 | 1 | 0 | 被覆写的那条 | 否 |
| B 链 + REARM 副本 | 8 | 多个 | 7–8 | 无 | 否 |
| C Eagle 直指 BUZZARD | 8 | 1 | 0 | Eagle 变一次性 | 否 |
| D Eagle→REARM 副本→BUZZARD | 8 | 1 + N 个 EAGLE REARM | 8 | 无 | 否 |

⇒ **F 是内存侧最优**：唯一同时做到"零副本 + 零功能损失 + 一个 REARM"的形态。
代价是打击条数取决于玩家带了几条非打击战备（3 条保底）。

---

### 13.37 ★★★★ **BUZZARD 正式上线方案确认（2026-12-09 17:4x）：服务端两发注入，军械库出卡、局内可用**

#### A. 实测结果（用户实机截图）

**军械库**：

```
OFFENSIVE STRATAGEM PERMIT
BUZZARD 200KG BOMBING RUN
The Buzzard will drop multiple 200kg bombs, creating a wide carpet of explosions.
STATS       CALL-IN TIME 11.00 SEC   USES 2   COOLDOWN TIME 45 SEC
ITEM TRAITS EXPLOSIVE / BUZZARD / ANTI-TANK
```
**局内战备条**：`BUZZARD REARM`（带 4-4-4-4 呼叫码）+ `BUZZARD 200KG BOMBING RUN`（徽章 1、`Cooldown T-00:35`）。
用户原话：**「出现了，局内也正常，rearm 也出现了。」**

⇒ **卡片可出、可装备、局内投送正常、补弹正常。整条线贯通。**

#### B. 做法：**两发响应注入**（只有两发，不碰客户端内存）

| # | 端点 | 内容 |
|---|---|---|
| 1 | `GET /api/Progression/items`（**目录追加**） | 克隆一条 **cat10 战备条目**（模板 = `EAGLE AIRSTRIKE`，itemId `1238358532`），把 `itemId` 与 `mixId` **都改成** BUZZARD 的 itemId，追加进目录 |
| 2 | `GET /api/Progression/inventory`（**库存行**） | `items[]` 加 `{"mixId": <同一 id>, "amount": 1, "isDiscovered": false}` |

引擎侧工具：`hd2proxy` 的 `hooks/items.py`（`profile["items"] = {"template": …, "add": [{"id": …, "template": …}]}`）
与 `hooks/inventory.py`（`profile["inventory"]["stratagems"]`）。
**必须重启游戏**——客户端只在登录/重连时用目录响应重建装备注册表。

#### C. 三条被实测否掉的顾虑（都是我先前提过、MITM 线也列过的）

| 顾虑 | 实测结论 |
|---|---|
| 克隆后 `key`(mixId) 与模板重复会撞 | **不成立** —— `hooks/items.py` 把 `itemId` 与 `mixId` **都**改成新值，且已存在就跳过 |
| `parentId` 指向**未持有**的 EAGLE 许可（cat11）会成门槛 | **不成立** —— 只做 cat10 单层克隆就出卡，**不需要** cat11 许可 |
| 自造 `mixId` 当库存键会撞 key→itemId 映射 | **不成立** —— 装得上、进任务正常 |

#### D. ★ 对 §13.22 结论的精确修正

§13.22 写的是「**客户端**自注册 / 改造记录让未上架战备可选」在显示层封死 —— **那半仍然成立**。
但它推不出"整条路封死"：军械库条目 = **服务端拥有清单 ∩ 客户端注册表可解析**，
**服务端那一半可以由代理注入**，而客户端那一半是**现成的**（注册表本来就从目录响应重建）。

⇒ 正确表述：
> **客户端自注册做不到；服务端两发注入做得到。** 之前的"封死"只是"只做了半边"。

#### E. 两条路线的最终定位

| | 服务端注入（本文） | 内存侧方案 F（§13.36） |
|---|---|---|
| 效果 | **军械库出卡、可正常配装** | 任务内多出 N 条 BUZZARD |
| 覆盖 | 理论上 9 条全上 | 3 条保底 + N |
| 依赖 | 需要代理常驻 | 需要每次开机跑一次脚本 |
| 状态 | **✓✓ 实机贯通（1 条）** | **✓✓ 全链路实测** |
| 定位 | **正式方案** | 免代理的替代 / 补充 |

#### F. 待补的观察（不影响上线结论）

1. `USES 2` / `COOLDOWN 45 SEC` 与客户端行的 `+0x50`=2 / `+0x68`=45.0 **对得上**；
   但 `CALL-IN TIME 11.00 SEC` 与行的 `+0x54`=0 **对不上** —— 该值来源待定位（目录行？trait 数据？）。
2. `ITEM TRAITS` 里的 `BUZZARD` 从哪来（克隆的 tags 是 EAGLE AIRSTRIKE 的 4 个）待查。
3. 其余 8 条（含 REARM）的批量注入与卡片数（22→23 已证，后续应 23→30 / 30→31）。

#### G. ★★★ 三条观察的答案（MITM 2026-12-09，一手证据）

| 观察 | 结论 | 证据 |
|---|---|---|
| **卡片上的 `USES` / `COOLDOWN` / `CALL-IN` 数字从哪来** | **客户端 `StratagemInfo` 行，不是目录行** | cat10 目录行的字段全集只有 `itemId / mixId / parentId / progressionCategory / requiredLevel / isConsumable / tags / requiredItems / buyPrice / sellPrice` —— **没有任何 uses/cooldown/call-in 字段**；而注入行这些全是空/零，UI 却显示出数值 |
| **`ITEM TRAITS`（含 `BUZZARD`）从哪来** | **客户端（locid / trait 表），不是 tags** | 注入行 tags 原样继承 EAGLE AIRSTRIKE 的 4 个 `[1342306118,1206320569,787347809,4053527727]`，EAGLE 的 tags 不可能产生 `BUZZARD` |
| 库存注入是否生效 | **是** | 引擎日志 `17:33:56 INV REWRITE +1 -0 行 [from gzip]` |

#### H. ★★ 由此得出的一条分工结论（重要，写清楚免得以后搞反）

> **服务端目录行决定「这张卡存不存在」；客户端 `StratagemInfo` 行决定「卡上的数值、trait、名字」。**
>
> ⇒ **要改 `USES` / `COOLDOWN` / `CALL-IN` / trait / 名字 → 必须改客户端侧（内存或表）。
> 要改「有没有这张卡」→ 只能改服务端响应。** 两件事在不同层，不要混。

⚠ 附带一个仍未解的小偏移：`CALL-IN TIME 11.00 SEC` 在客户端行里**不在 `+0x54`**（那里是 0）。
该值的真实偏移待定位 —— 若以后要改呼叫时间，得先找到它。

---

### 13.38 ★★ 9 条注入后只有 5 张卡：**SMOKE / GAS / 500 三条根本没有文案**

> ⚠ **本节结论已作废（2026-12-09 19:5x 实机三向对照推翻）**：文案**不是**出卡门槛 ——
> 给三条补上台词后**仍然不出卡**。真正的门槛是 **`+0x80`**，见 **§13.39**。本节保留作为排查过程记录。
MITM 把 9 条目录行 + 9 行库存全部注入成功（`ITEMS REWRITE +9 entries` / `INV REWRITE +9 -0 行`），
但**军械库只出 5 张卡**。缺的三条：**SMOKE / GAS / 500**。

#### A. 判据（实机观测得出，不是推理）

> **一行至少要有一个文本字段（`+0x28` / `+0x2C` / `+0x30`）能被客户端解析，卡才会渲染。**

证据：
- 出卡的 5 条，`+0x28` 都能解析；
- `NUKE` 的 `+0x28` 也不存在，但 `+0x30` = `2723841048` 命中
  （"The Buzzard will drop a single mini-nuke…"）⇒ **实机出卡**；
- 缺的三条，**三个文本字段的 locid 全部解析不了**。

#### B. 我这边的独立复核（`✓` 离线，`exports/locid-strings-us-full.json`，24,613 条）

| locid | 归属 | 导出里 |
|---|---|---|
| `2723841048` | NUKE `+0x30`（已证可解析） | **✓** "The Buzzard will drop a single mini-nuke, obliterating almo…" |
| `40532418` | REARM `+0x28` | **✓** "BUZZARD REARM" |
| `939527895` / `2963934382` / `3311115688` | SMOKE `+0x28/+0x2C/+0x30` | **✗ 全缺** |
| `1571695738` / `4111842953` / `19675040` | GAS 同上 | **✗ 全缺** |
| `5598237` / `3843291292` / `3702011809` | 500 同上 | **✗ 全缺** |

⇒ **不是解析 bug，是文案内容缺失**：这三条的名字/描述官方根本没写。
（导出里有 **70 条**含 "BUZZARD" 的串，全是飞行员台词，没有这三条的标题。）

⚠ 仍要记住那条纪律：**导出不完整** —— NUKE 的标题 "BUZZARD MINI-NUKE STRIKE"
在 24,613 条里也找不到，但实机会显示 ⇒ "导出里没有"不能当唯一否证，判据以实机为准。

#### C. 三条可选路线

| 路 | 做法 | 卡面名字 | 成本 |
|---|---|---|---|
| **A 借串** | 把 `+0x28` 指向 g4 里现成的同型 EAGLE 标题：500→`1057738842`；SMOKE→`4146936660`；GAS→`1847228075`（末尾有空格） | EAGLE 的名字（家族前缀不对，功能描述对得上） | **1 个字段/条**，不新增资源 |
| **B 自己写串** | 给这 9 个 locid 补上文本（改 `strings` 资源，经 `data/<宿主包>.patch_N` 注入 boot 包） | **正确的 `BUZZARD …` 名字** | 需要定位 strings 资源 + 摸清 locid 键格式 |
| **C 不做** | 只保留 5 条 | — | 0 |

**B 是可行且未被评估过的**：`RESOURCE-RESIDENCY` 已证 `.patch_N` **类型不挑**（含 `strings`），
新增文件 EAC 静默通过，宿主用无条件常驻的 boot 包 `9ba626afa44a3aa3`。

⚠ **REARM 另算**：它有文案（`40532418` "BUZZARD REARM"）但**按设计不单独出卡**，
它是补弹行，由各打击行的 `+0xC8` 归并成一个按钮。与文案无关。

---

### 13.33 ★★★ 方案 C（用户提出，优于 A/B）：**改写"免费供体"，不走链 ⇒ 只有一个 REARM**

用户提议：

> 「找本局带了但**天生没有 `+0xC8` 引用**的战备项，然后把需要的 BUZZARD 实时改写到供体上，
> **每条链只有一个 REARM**。'免费'供体（默认携带）有 `RESUPPLY`、`SOS Beacon` 和 `Reinforce`。」

#### A. 为什么它一举解决三个问题

| 问题 | 方案 B（链 + 副本） | **方案 C（改写免费供体）** |
|---|---|---|
| REARM 数量 | 最多 7 个（用掉几条冒几个） | **1 个** ✓ |
| 跳数限制 | 16 跳（未验） | **无链，不涉及** ✓ |
| 需要克隆槽位 | 7 个 | **0 个** ✓ |
| 打击条数 | 8 | 免费供体数（3）+ 已装备条数 |

**关键机制**：供体行被**整行改写成 BUZZARD 打击**后，它自带的 `+0xC8 = 155` 会让**所有打击都指向同一个 REARM 行**，
而战备条按**行 id** 呈现 ⇒ 155 只会成为一个条目。
**这正是原版"一个 `EAGLE. REARM` 管 11 条 Eagle"的形态**（§13.33 起点的那个问题，答案就是：原版只造了一个 REARM 行）。

#### B. 时序成立 —— 已被方案 A 实测证明

用户担心的是"实时改写的时序"。**方案 A 就是同一件事**：
在船坞里改一条**在栏**战备的整行 → 进任务 → 投送按新值走（✓✓ 已实测，§13.31）。

⇒ **时序要求只有一条：改写必须在关卡加载（进任务）之前完成**，与方案 A 完全相同。
⚠ 而且中途**不要还原**（投送可能在调用时重读行）。

#### C. 供体清单（`✓` 离线：`+0xC8` 全为 0，抹掉不损失任何边）

| 行 | 内部名 | 来源 | 本局功能会被牺牲 |
|---:|---|---|---|
| **36** | `CONSUMABLES. RESUPPLY` | 默认携带 | 补给箱 |
| **57** | `MISSIONS. REINFORCEMENT BEACON` | 普通任务常驻（R3 ✓） | **增援** |
| **59** | `MISSIONS. SOS Beacon` | 单人默认栏（R9 ✓） | SOS 呼叫 |
| （23） | `EAGLE. REARM` | 带一发 Eagle 时在栏 | Eagle 补弹 |

⚠ **代价必须说清**：借用的那几条**本局功能失效**（变成 BUZZARD 打击）。牺牲增援尤其重。

#### D. 要做到"完全像原版"，比方案 A 多抄两项

方案 A 的遗留问题（无限次数、名字仍是原样）在方案 C 里一并修掉：

| 字段 | 必须抄 | 否则 |
|---|---|---|
| `+0x50` | **次数上限** | 变成 ∞ 次 |
| `+0xC8` | **= 155** | 没有补弹搭档，用完即不可用 |
| `+0x28/+0x2C/+0x30` | **三个 locid** | 名字仍是供体原来的名字 |
| 其余载荷/图标字段 | 已在 19 段白名单内 | — |

而 `+0x14`(itemId) **仍要保留供体自己的** —— 它是身份锚点，动了会让军械库卡片消失（§13.22）。

#### E. 与 A/B 的最终定位

| | 方案 A | 方案 B | **方案 C** |
|---|---|---|---|
| 原版观感 | 差（名字/次数不对） | **中**（多个 REARM） | **✓ 完全原生**（一个 REARM） |
| 打击条数 | 受装备位限制 | 8 | 3 免费 + 已装备 |
| 需要克隆 | 否 | **7 个** | **否** |
| 代价 | 借用装备位里的战备 | 观感 | **牺牲 3 条默认战备功能** |
| 定位 | 测试工具 | 备选 | **首选** |

#### F. ★ 操作教训：多层实验叠加时，还原要**逐层剥**

方案 C 上线前把方案 B 的写入退干净，实际踩到：

> `--restore` 记的"旧值"是**上一轮写入之后**的状态。
> 所以只还原最新的一份备份，会停在**中间态**（链只退了一半、克隆体还在），
> 而且**只比链字段的校验根本看不出来**。

正确姿势：**从最新往最旧逐层剥**，每层还原后都做全字段全表 diff，直到 0 偏离。
本例需要剥 **4 层**（两次克隆 + 两次链，跨两轮实验）才回到干净磁盘图。

⚠ 这是 §13.30 C 那个坑（"只比 `+0xC8` 就说表干净"）的**变体**：
同一个根因 —— **校验范围窄于声称范围**。两条一起记。

---

### 13.34 ★★★ 方案 C 最终形态（用户定稿）：**只写 EAGLE 打击行的 `+0xC8`**

用户原话：

> 「映射到 EAGLE 战备的 REARM 上，也就是**原版链的末尾**。」
> 「GUNPODS → Eagle Strafing Run（都是机枪）、NAPALM → NAPALM AIRSTRIKE（燃烧弹）、
> NUKE → CLUSTERBOMBS（大范围）、WASP → 110mm ROCKET PODS（火箭弹）。
> EAGLE. Gas AIRSTRIKE 未上架不是问题，MITM 那边已经解决了，GAS 可以映射到 EAGLE GAS。」

#### A. 映射表（八条全部落在**活行**上，显示名已用 locid 核实）

| BUZZARD | 行 | 供体 EAGLE | 行 | 显示名 | 依据 |
|---|---:|---|---:|---|---|
| **GUNPODS** | 109 | `EAGLE. AIR SUPPORT` | **33** | **`EAGLE STRAFING RUN`** | 都是机枪扫射 |
| **NAPALM** | 46 | `EAGLE. NAPALM AIRSTRIKE` | 148 | `EAGLE NAPALM AIRSTRIKE` | 都是燃烧弹 |
| **NUKE** | 156 | `EAGLE. CLUSTERBOMBS` | 72 | `EAGLE CLUSTER BOMB` | 都是大范围 |
| **WASP** | 125 | `EAGLE. 110mm ROCKET PODS` | 157 | （导出缺文本） | 都是火箭弹 |
| **GAS** | 20 | `EAGLE. Gas AIRSTRIKE` | 139 | `EAGLE GAS AIRSTRIKE` | 同族（未上架由 MITM 解决） |
| **500** | 115 | `EAGLE. 500KG BOMB` | 3 | `EAGLE 500KG BOMB` | 弹头共用（205 + 291→473） |
| **SMOKE** | 140 | `EAGLE. AIRSTRIKE SMOKE` | 41 | `EAGLE SMOKE STRIKE` | 弹头共用（205 + 77 + 体积模板 14） |
| **BOMB** | 79 | `EAGLE. AIRSTRIKE` | 19 | （导出缺文本） | 弹头共用（137/194/473 与那颗 EAGLE 弹一模一样） |

⚠ **`EAGLE STRAFING RUN` = 行 33，不是 38。** `38` 是 `EAGLE. (NOT USED) ADDITIONAL STRAFING RUNS`（skip=1）；
`33 EAGLE. AIR SUPPORT` 才是显示名 `EAGLE STRAFING RUN` 的活行（skip=0、`+0x50`=4）。

#### B. 要写的东西：**只有 8 个 dword**

```
33  +0xC8 : 54 → 109      148 +0xC8 : 54 → 46
72  +0xC8 : 54 → 156      157 +0xC8 : 54 → 125
139 +0xC8 : 54 → 20       3   +0xC8 : 54 → 115
41  +0xC8 : 54 → 140      19  +0xC8 : 54 → 79
```

不碰 BUZZARD 行、不写克隆、不写链、不改任何别的字段。

#### C. 为什么这是四条方案里最好的

| | 结果 |
|---|---|
| **REARM 数量** | **1 个**。所有 BUZZARD 打击的 `+0xC8` 都是 155 ⇒ 战备条按行 id 呈现 ⇒ 只有一个 `BUZZARD REARM`，与"11 条 Eagle 共用一个 Eagle Rearm"同构 |
| **打击条数** | 带 N 条已映射 Eagle 就出 N 条 BUZZARD（最多 8） |
| **需要识别配装吗** | **不需要** —— 玩家带哪条 Eagle 就出哪条 BUZZARD |
| **克隆/链/跳数** | **全部不需要** |
| **原版功能损失** | 供体那条 Eagle **失去自己的 Eagle Rearm**（`+0xC8` 被改成指向 BUZZARD）；但 BUZZARD 自带的 `+0xC8`=155 让 BUZZARD 的补弹正常 |
| **可逆性** | 8 个 dword，全部原值都是 54，一条命令回滚 |

#### D. 与前面几条的关系

- **方案 A（载体载荷替换）**：整行覆写一条在栏战备 → 用于**单变种快速测试**。
- **方案 B（链 + 副本）**：已实测可行（克隆被认成 REARM），但会产生多个 REARM、且受跳数限制 ⇒ **弃用**。
- **方案 C（本节）**：最小改动、最原版观感 ⇒ **最终形态**。

### 13.39 ★★★★★ 收尾（2026-12-09 19:5x）：三条门槛全部定死 —— `+0x80` 出卡 / 文本 只管显示 / `+0xB0` 管图标

#### A. 三条门槛（全部实机对照得出，不是推理）

| 字段 | 管什么 | 原版语义 | 判据 |
|---|---|---|---|
| **`+0x80`** | **有没有卡** | **3 = 玩家可选战备**；**1 = 不可选**（补弹 / 补给 / 未使用行 / 飞越演示） | 20/140/115 由 1→3 后**三条卡同时出现**；500 单独保持 1 时**不出卡** |
| **`+0x28` / `+0x2C` / `+0x30`** | **文字**（名字 / 短名 / 描述） | 缺了**照样出卡**，只显示**空白标题** | 三条全还原成原值、`+0x30` 指向 `Placeholder. Description required here.`（`141592233`）⇒ 卡在、标题空白、描述显示 Placeholder |
| **`+0xB0`（u64 包 id）** | **图标** | 同值的行**共用同一套图标**（原版里的合法同族复用） | 20/140 与 GUNPODS(109) 同值 ⇒ 显示 GUNPODS 图标；115 与 WASP(125) 同值 ⇒ 显示 WASP 图标；改成各自供体的值后**各归本位** |

**`+0x80` 的原版锚点**：11 条原版 EAGLE 打击行上 3/1 分界完全干净 ——
8 条玩家可选 = **3**，`(NOT USED) ADDITIONAL STRAFING RUNS` / `EAGLE FLY BY` / `(NOT USED) AIR-TO-AIR MISSILES` = **1**；
另有 `EAGLE. REARM` / `BOMBER. REARM` / `CONSUMABLES. RESUPPLY` = **1**。

**`+0xB0` 的原版重复值组**（均为合法同族复用）：`HELLBOMB`×2、`HEALTH PACK RACK`×2、
`EAGLE. AIR SUPPORT` 与它那条 `(NOT USED)` 变体 ×2。⇒ **查不到 ≠ 不该有**，判据是"是否指向自己那一族的包"。

#### B. 这套改动（内存侧，游戏内即时生效，重启即消失）

| 行 | `+0x80` | 文本（借自） | `+0xB0`/`+0xB4`（u64，借自） |
|---|---|---|---|
| **20 GAS** | 1→3 | 139 `EAGLE. Gas AIRSTRIKE` | `0x0D3C8F39571EAEA9` ← 139 |
| **140 SMOKE** | 1→3 | 41 `EAGLE. AIRSTRIKE SMOKE` | `0xE768C8E161674303` ← 41 |
| **115 500** | 1→3 | 3 `EAGLE. 500KG BOMB` | `0xF96A659EBFFDFBE4` ← 3 |

结果：**8/8 打击卡全部出现**，图标**各不相同**（是 EAGLE 变种对应的图标）。

工具：私密仓 `scripts/stratagem_extra_mem.py --sets "rid:0xNN=val,…"`（干跑；加 `--write` 才写，自带备份 + 逐 dword 回读 + 整表 diff 门禁）。

#### C. 唯一剩余异常：`+0x18`

三条原值都是 `0xE5228127`，全表只有 **4 行**共用它 —— 另一行是 **`EAGLE. AIRSTRIKE`（行 19）**。
5 条正常的 BUZZARD 的 `+0x18` **各自唯一**。结构上它像"变体分组键"：原版重复值都是同一件物品的变体对
（`HELLBOMB`×2、`EXPENDABLE ANTI-TANK`×2、`FRV` 各×2），另有 56 行为 0。

**功能上已实测无影响**：把它唯一化后，卡和图标都不变。合法唯一值求不出
（哈希推导试过 5 类候选、无一命中）⇒ **保持原样**。

#### D. 完成度：行层更低，**内容层不低**

**行层**确实是**三个独立的未完成项**：可选标志没设（`+0x80`）、文案没写、图标包从兄弟变体抄来没改（`+0xB0`）。
这正是"官方没做完"的形态 —— 三处各自独立，缺一处表现就不同。

**内容层（弹药 / 实体 / 爆炸）不比别的变种低**：

| 变种 | 弹丸 | 引用者 |
|---|---:|---|
| SMOKE | 331 | **仅自己** |
| GAS | 171 | **仅自己** |
| 500 | 335 | **仅自己** |
| （对照）BOMB | 137 | 自己 + **EAGLE 弹实体** `0xCA2C37FE5B5D2ACB` |
| （对照）GUNPODS | 180 | 自己 + 3 个非 EAGLE 武器实体 |

⇒ 这三条的弹丸**各自独有**，比 BOMB（整套照搬 EAGLE 一颗弹）还完整。

爆炸层共用 `EAGLE. 500KG BOMB` 的命中爆炸 label **205**，但按 §10.2，205 只是**起爆电荷**
（半径 1/3/6、无持续体积、无状态体积）；毒气云 / 烟幕这些标志性效果分别挂在**各自的到期爆炸**上
（GAS label 85 = 体积模板 16 / 15 s，与 `ORBITAL. GAS STRIKE` 共用；SMOKE label 77 = 烟幕体积 14 / 30 s）。

#### E. 仍然缺的（都是"要自己造资源"级别，不是改表能补的）

1. **BUZZARD 原生图标包**：这三条的 `+0xB0` 原本无处可指（官方没做），
   原来是 GAS/SMOKE 指向 GUNPODS 的包、500 指向 WASP 的包。现在借用 EAGLE 变种的图标。
   要原生图标 = 往包里放三张图 + 造出新的 `+0xB0` 包 id（资源 mod 量级）。
2. **BUZZARD 原生文案**：`BUZZARD …` 这三条标题在串表 24,613 条里**不存在**
   （全库含 `BUZZARD` 的只有 5 条标题：`REARM` / `200KG BOMBING RUN` / `PURSUIT MISSILE STRIKE` /
   `NAPALM BARRAGE` / `HEAVY STRAFING RUN`，加 1 条裸串 `BUZZARD`）。要原生 = 往 `.strings` 资源加 3 条
   （格式见 `docs/engine/STRINGS-LOCID-26926980.md` §1；locid 空间全局，只改一个 blob 即可）。

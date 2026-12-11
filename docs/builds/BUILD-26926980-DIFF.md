# 更新后差异：26568081 → 26926980（8.0.0「湮灭之翼」）

> 全部只读、离线：解封 `data/game` 里的密封盒后逐表比对，未启动游戏、未碰进程内存。

> ## ⚠ 勘误（2026-12-12）：分类摘要里的"真敌人 3"含一个新识别的玩家模板
>
> 「换版分类摘要」（约第 108–118 行）仍写**真敌人 3**，其中一个是
> **带 Shield 的玩家角色模板**，不是敌人。同文后部（约第 144–152 行）已更正该身份，
> 并说明**两个**真正的新敌人与它的区别。⇒ 计数以更正后为准（**2 个真新敌人 + 1 个玩家模板**）。

> 权威清单见 [`refs/build.json`](../../refs/build.json)（由 `tools/build_manifest.py` 生成，含每表 sha256）。
> 本机明文：`D:\mod\refs\dlbin\plaintext-26926980\`（56 表 / 60,319,170 B）。

## 0. 一句话

**这是本仓库追过的影响面最大的一次更新**：不是"只改代码和打包"，而是
`LoadoutItemType` 多出两个**全新装备类别**、四张核心表的**行宽全部变化**、
`generated_entities` 多出 **57 个实体 / 5 个新组件类型**、伤害表**整体重新编号**。
任何按旧行宽写死偏移的解析器在这个 build 上都会**静默读错**（不报错）。

官方口径（Steam 新闻，gid 1851095567590636）：**Wings of Annihilation: 8.0.0** ——
新 Automaton 敌人（Cyborg Hound / Siege Cruiser / Autonomous Strafer / Fleet Carrier）、
新任务与巨型城市重做、**Combat Belt 战斗腰带（2 个 Utility Items 槽）**、
终端小游戏新增 7 种、气体不再减速玩家、以及若干既有武器平衡。
**官方没有任何新增武器条款** —— 表里那 4 把新武器是随 build 预埋、未放出的内容。

---

## 1. 表级差异（56 表）

```
相同 24 · 变化 31 · 新增 1 · 消失 0
```

变化最大的 8 张：

| 表 | 旧 | 新 | Δ |
|---|---:|---:|---:|
| `generated_region_settings` | 259,627 | 3,182,383 | **+2,922,756** |
| `generated_entities` | 47,259,396 | 48,884,826 | **+1,625,430** |
| `generated_destruction_settings` | 1,643,910 | 1,689,804 | +45,894 |
| `generated_generation_settings` | 10,396 | 50,476 | **+40,080**（约 4.9×） |
| `generated_location_groups` | 397,106 | 418,110 | +21,004 |
| `generated_zone_data` | 518,478 | 505,524 | −12,954 |
| `generated_hit_effect_settings` | 72,620 | 84,860 | +12,240 |
| `generated_surface_effect_settings` | 305,804 | 317,004 | +11,200 |

新增一张表：**`generated_minigames_settings.dl_bin`（18,020 B）** —— 对应官方"新增 7 种终端小游戏"。

> 更正：早前记录写的是「相同 24 / 变化 32 / 新增 1」，三者相加 57 ≠ 56 —— 多算了一张。
> 现在以 `refs/build.json` 的 sha256 比对为准。

### 1.1 密封盒与密钥

`dlbin_seal.py open-key` 用同一把 `recipient.sk` 解 **57/57**（56 张表 + typelib），
解封后大小恒等于磁盘 −48 B，`damage_settings` 解出的容器组 id 与旧 build 相同
（`0xEB1433DA` / `0xE0A72CF0`）⇒ **密钥与封包格式本版未变**。

---

## 2. 结构级变化（这是本次的重点）

四张表的行宽都变了，而且方向不同（有的 +8、有的 −24、有的 +32）。
**typelib 是唯一可靠的来源**：它给每行的成员偏移；名称在零售版被剥（`ns == 0`），但几何完好。

| 表 | 行宽 | 行数 | 关键位移 |
|---|---:|---:|---|
| `HealthComponentData`（`0xB3915DE3` 在 entities 内） | 22,096 → **22,072**（−24） | 507 → 525 | 伤害区数组 **+520 → +512** |
| `WeaponDataComponentData` 行（`0xD25FC7F7`） | 1,240 → **1,272**（+32） | 374 → 397 | **`+192` 处插入 32 B 新结构**，其后字段整体 +32 |
| `damage_settings` 行 | 76 → **84**（+8） | 661 → 683 | 状态槽 **`+44` → `+52`**；且 **id 被重新编号** |
| `projectile_settings` 行 | 272（不变） | 355 → 373 | 行宽未变 |
| `beam_settings` 行 | 112 → **120**（+8） | 30 → 32 | 行宽 +8，头部仍 16 B |
| `LoadoutEntryComponentData` 块 | 13,536 → 13,944 | 行 199 → 205 | 哈希图 6,368 → 6,560 |
| `ProjectileWeaponComponentData` 块 | 180,760 → 192,424 | 行宽 616（不变） | — |

### 2.1 typelib 自身的规模

```
nt（类型）      1208 → 1234  (+26)
ne（枚举）       345 →  350  (+5)
nm（成员）      7349 → 7653  (+304)
nv（枚举值）    9072 → 9386  (+314)
ns（字符串表）     0 →    0   ← 零售版始终剥名字
```

### 2.2 `LoadoutItemType` 多出两个**全新类别**

`generated_entities` 的 `LoadoutEntryComponentData`（`0x4F2CF417`）行 32 B：
`+0` 后端目录 id · `+4` `LoadoutItemType` · `+8` dlc_pack_id · `+12` equipment_tags[5]。

```
LoadoutItemType（0x9D56B669）值数 8 → 10，值表起点 358 → 361
旧值：0 Unknown · 1 Primary · 2 Support · 3 Sidearm · 4 Throwable · 5 PermanentGear · 6 Backpack · 7 Count
⇒ 新 Count 移到 9；**type 7 与 type 8 是全新类别**
```

类型分布（同一解析器、唯一变量是 build）：

```
            1     2     3     4    5    6    7    8   合计
26568081   59    46    28    27    3   36    -    -    199
26926980   60    45    29    28    3   36    1    3    205
```

**type 8 = Utility Items**（官方原文点名成员：MS-11 指示器、B/MD C4 引爆器）。
type 7 目前只有 1 个成员（id=0，带 `Mount`+`InteractableMinigame`+`InteractableObjectiveTerminal`），
形态是可架设端，名字未定。

---

## 3. `generated_entities`：57 个新实体 / 4 个消失

用 block 0（`EntitySettingsHashmap` `0x80C1CA70`）枚举，旧 1,453 → 新 1,506。

分类（按组件签名）：

```
真敌人 3     0x6914D7705E2E23C5(地面) · 0x63EA7ED216ED6BD1(人形) · 0x4C9A462B334458E7(飞行)
舰队/轨道 2   0x6E77E3BC9AAB2282(TargetableFleetShip) · 0xFC356CA886A1C077(OrbitalShip)
导弹 3       带 SeekingMissile + ThrusterGroup（一个带 Explosive）
鹰式空袭 7    带 Eagle 组件，health 均 100、活跃区均 11
武装实体 5    带 ProjectileWeapon/WeaponMagazine（一个带 WeaponWindUp）
座位/炮位 11  带 SeatCollection + InteractableStateSwitch
空降舱 2      HellpodPayload + HellpodRack + UnitCustomization，health 均 200
其余         目标物 / 舰船道具 / NPC 语音 等
```

### 3.1 组件类型

**新增 5 个**（filediver 的 6,700 名录里没有）：

```
0x5977FCD0 (240 B)   宿主：1 个 objective + 1 个未知实体
0x65AC9C45 (176 B)   宿主：1 个未知实体
0x3A242F14 ( 48 B)   宿主：1 个未知实体
0xDE5E42AA (160 B)   宿主：1 个未知 unit
0x6A773559 (256 B)   宿主：Stingray（enemy）+ 1 个未知实体
```
**消失 1 个**：`0x1DDF9A2D`。

⚠ 这 5 个都挂在**敌人/目标物**上，**没有一个在载具上**。

### 3.2 三条战斗敌人的部位与生命值（实测）

```
0x6914D7705E2E23C5  AiCharacter+AiEnemy+Trample+Woundable+LootDrop，无投射武器（近战）
  主血量 420 · 活跃区 12 · 视距 55 m / 听觉 40 m
  zone0 420@护甲2 · zone1 150@2 · zone2 10@2 · zone3~6 各 200@2
  zone7 300@护甲1 durable0.10 affects_main0.75 · zone8~11 各 20@护甲0

0x63EA7ED216ED6BD1  Avatar+Inventory+Shield+Trample
  主血量 125 · 活跃区 6 · 护甲全 0
  ⚠ **2026-12-09 更正：这个不是敌人，是「带个人护盾的玩家角色模板」。**
     阵营是掩码(1=超级地球/2=终结虫/4=自动机/8=光明)：它 = **1**，与 `avatar_helldiver`、
     FX-12 战备同一阵营位；本 build 两个真新敌人都是 **8**。
     全 279 块完整组件集比对：它 = `avatar_helldiver`(0x4D1C334D294DFA97) **+ 恰好 2 个组件**
     （`ShieldComponentData` row 10 + 本 build 新增的 `0x65AC9C45`），少的 0 个；
     两者 Health 行前 24 B 逐字节相同（HP 都 125）；旧 build 无此实体。
     原分类是"按组件签名"得到的，按签名分不出玩家角色与玩家角色的带盾变体。
  zone0 85（affects_main **1.5**）· zone1 60@1.0 · zone2~5 35/45@0.85
  ⚠ 旧文档把 affects_main 描述为 0–1 的分摊比例；这里实测有 1.5，形态是倍率（爆头区）

0x4C9A462B334458E7  Boids+SearchlightEnemy+VehicleCrash+OverlapDamage
  主血量 1,200 · 活跃区 4 · 护甲 3
  zone0 800 · zone1 300 · zone2 300 · zone3 500
  Boids 速度 450 · 视距 500 m · Searchlight 700/1600/1600/1000

0x6E77E3BC9AAB2282  TargetableFleetShip
  主血量 18,001 · 活跃区 1 · zone0 护甲 **10**（满）· durable **1.0**
  ⇒ 只有耐久类伤害能进
```

---

## 4. 弹丸 / 伤害 / 光束

### 4.1 `projectile_settings`：355 → 373（+18），行宽 272 不变

字段（沿用 [`EXPLOSION-PROJECTILE-25988413`](../explosions/EXPLOSION-PROJECTILE-25988413.md)）：
`+0` 类型 id · `+24` 口径 · `+28` 颗粒数 · `+32` 初速 · `+36` 质量 · `+60` 伤害行。

**锚点复核**：旧 build 里行 **200 与 212** 的 `+60` 都 = 116，且两者口径都是 **5.5**
—— 与旧文档「AR-23 家族 5.5 mm 共用伤害行 116」逐项吻合。
⚠ 文档里的「200/212」是**行号**，不是 `+0` 的值（`+0` 不是 1..N 顺序）。

18 条新弹丸（口径/颗粒/初速/质量 → 标准/耐久伤害，穿甲四档）：

```
356   8.0   1    800    14    →   70/7     (3,3,3,0)
357   8.0   1    920    11    →   95/24    (2,2,2,0)
358  10.0   1      1    10    →  600/225   (5,5,5,5)   初速 1 m/s
359  66.0   1     70   350    →  500/500   (4,4,3,0)
360   9.0   1    320     7    →  100/32    (2,2,2,0)
361  25.0   1    500   100    → 1500/1500  (7,7,7,7)
362 360.0   1    300 70000    → 4000/4000 (8,7,6,6)   轨道级
363   9.0   1    320     7    →   90/18    (2,2,2,0)
364  20.0   1    350    25    →  150/75    (3,3,3,0)
365 360.0   1    100 70000    →   20/2     (0,0,0,0)   同口径但零伤害
366   1.0   1    150    10    →   60/10    (4,4,3,0)
367  50.0   1     30  1000    →  500/500   (8,7,6,0)
368   5.5   1   1000   4.5    →   65/6     (2,2,2,0)   AR-23 同族口径
369 360.0   1    100 70000    →   20/2     (0,0,0,0)
370   8.0  20    120     2    →   16/3     (2,2,2,0)   20 颗粒
371  10.0   1     20  1000    →   15/15    (4,4,4,0)
372  75.0   1    200  2500    →  600/600   (5,5,3,0)
373  85.0   1    250  3300    →  750/750   (5,5,5,0)
```

### 4.2 ★ `damage_settings`：行宽 76 → 84、661 → 683，**且 id 被重新编号**

```
文件 50,336 → 57,472 B
行宽 76 → 84（+8）：在 +44 处插入一个新字段，状态槽从 +44 移到 +52
行数 661 → 683
两版都满足不变量「+0 的 id 是 1..N 的精确排列」
```

**但 id 不稳定 —— 这是本次最容易踩的坑：**

```
旧行 116（AR-23 家族，伤害 90 / 耐久 22）的内容，在新表里出现在 id **118**
旧 build 弹丸 tid=281（AR-23，口径 5.5 / 初速 900）→ +60 = 116
新 build 同族弹丸（口径 5.5 / 初速 900，行 215）→ +60 = **118**
全表 355 个弹丸里 **351 个**的 +60 变了（位移 +1 … +19 不等）
```

⇒ **「新增 22 行（662–683）」这种按 id 的说法是错的。** 正确读法是按内容或按引用对齐：

```
按内容（去掉随 +8 位移的状态槽后的 6 字段元组）：
  旧唯一内容 608 · 新唯一内容 628 ⇒ 24 条新内容、4 条消失
```

### 4.3 `beam_settings`：30 → 32（+2），行宽 112 → 120

两条新光束 id = **31、32**。`BeamWeaponComponentData +0` 就是光束表 id，
全库 26 个 BeamWeapon 实体里**只有两个**引用新光束：

```
0x1448D494665D01A0 → 光束 31   Gazer Spire（enemy）
0x262351741C53FF0C → 光束 32   Gazer Spire（enemy）
```
⇒ **两条新光束都是敌人的**，不是玩家内容。

### 4.4 `status_effect_settings`：可读串新增仅 2 条

```
RadiationStingBomb
Sting_Bomb_Blinding
```
（都属 BOM-30 的效应。）

---

## 5. 战备表：体积**缩小** 4,064 B 却新增了行

```
generated_stratagem_settings  82,376 → 78,312 B （−4,064）
```
新增的可读行名（去噪后 16 条）：

```
BOMBER. CARPET (500) / (BOMB) / (GAS) / (NAPALM) / (SMOKE) / (WASP)
BOMBER. GUNPODS / BOMBER. NUKE / BOMBER. REARM
CARRYABLE BOMB STING
TEAM WEAPONS. PIERCER RIFLE STING
TEAM WEAPONS. HARPOON GUN
ORBITAL CONFETTI
VEHICLES. FAST RECON VEHICLE (Flamer) / (Gunner) / (Resupply Auto Turret) (Booster)
```

⚠ 该表**体积缩小但行数增加** ⇒ 行网格重排过。任何按固定行数/固定 `STRIDE` 读的旧代码会
**静默漏行**：`tools/stratagem_extra.py --show` 在新 build 上从第 150 行起输出 `row#153` 这类占位垃圾。

---

## 6. 对既有文档的影响（必读）

| 文档 | 状态 | 说明 |
|---|---|---|
| [`WEAPONDATA-FIELDS.md`](../../examples/WEAPONDATA-FIELDS.md) | ⚠ **+192 之后的偏移全部 +32** | 见 §2 表；`Ergonomics` 356 → 388 |
| [`HEALTH-COMPONENT-26088801`](../tables/HEALTH-COMPONENT-26088801.md) | ⚠ **主血块头部重排** | 只有 `+0` health 可照用；区数组 +520 → +512，区字段不变 |
| [`DAMAGE-SETTINGS-26088801`](../tables/DAMAGE-SETTINGS-26088801.md) | ✗ **行宽与 id 双双失效** | 76 → 84；id 重新编号，不能跨 build 按 id 对 |
| [`EXPLOSION-PROJECTILE-25988413`](../explosions/EXPLOSION-PROJECTILE-25988413.md) | ✓ 仍有效 | 弹丸行宽 272 未变，锚点已复核 |
| [`ENTITY-TABLE-25988413`](../tables/ENTITY-TABLE-25988413.md) | ⚠ `LoadoutItemType` 值数 8 → 10 | type 7/8 是全新类别，旧 7=Count 已移到 9 |

---

## 7. 工具与清单的变化

```
新增  tools/build_paths.py     明文目录的单一事实源（env: HD2_PLAINTEXT / HD2_BUILD）
新增  tools/build_manifest.py  扫描明文目录生成 refs/build.json（每表 sha256）
新增  refs/build.json          当前 build 指纹 + 与上一 build 的逐表 diff
刷新  tables/*.dl_bin          26088801 → 26926980；新增 beam / status_effect 两张
```

> **为什么要 sha 清单**：读表出错最常见的形态是"读到过期的表"——文件在、结构对、内容旧，
> 不报错。这次 `tables/` 里的四张表就一直是 `26088801` 的副本（落后 3 个 build）。

# LAS-22 SHEAR 数据表全解（build 26568081）

> 对象：未发布武器 **LAS-22「切变」/ SHEAR**（mixId `2112173638` / type key `0x7DE53646`）。
> 本文全部结论来自**随游戏发布的明文数据表**（`data/game/generated_*.dl_bin` 解密后的明文）
> 与 `dl_library.dl_typelib`，外加两处公开来源交叉核对（见 §7）。
> 字段名来源：**xypwn/filediver** 的 Go 结构体（一手）+ 社区 wiki 存档；未标注来源的偏移均为本文实测。

---

## 0. 怎么读这些表

`.dl_bin` 明文零字段名——`dl_library.dl_typelib` 的 `string_bytes = 0`，类型与成员名全部被剥掉。
但 typelib 里有完整的**结构布局**，而类型 id 是**符号名的 djb2 变体**：

```
type_id(name) = (djb2(name, seed = 5381) - 5381) & 0xFFFFFFFF
```

于是「已知类型名 → 算出 id → 取布局」完全可复现。验证过的对照：

| 名字 | type_id |
|---|---|
| `ProjectileSettings` | `0xBD4042C2` |
| `BeamSettings` | `0xC5085606` |
| `WeaponHeatComponent` | `0x3A90B51F` |
| `BeamInfo` | `0xAD88CC41` |
| `DamageInfo` | `0x260CBE2B` |
| `ProjectileType` | `0xA2B5F333` |
| `BeamType` | `0xAD8F0477` |

文件布局（`generated_projectile_settings` / `generated_beam_settings` 同构）：

```
0x00  28 B  文件头，magic "LDLD"，+0x04=0x444C444C，+0x0C=根类型 id，+0x10=数据字节数
0x1C  16 B  数组头
0x2C        行，步长 = 行类型的 size64
```

**行序 ≠ 类型值**：每行首字段就是它自己的类型值，必须按首字段建索引。

| 表 | 根类型 | 行类型 | 行宽 | 行数 | 整除校验 |
|---|---|---|---:|---:|---|
| `generated_beam_settings` | `BeamSettings` | `BeamInfo` | 112 B | **30** | (3404−44)/112 ✓ |
| `generated_projectile_settings` | `ProjectileSettings` | `ProjectileInfo` | 272 B | **355** | (96604−44)/272 ✓ |
| `generated_damage_settings` | — | `DamageInfo` | 76 B | **662** | 数据起点 **0x18**，(50336−24)/76 ✓ |

---

## 1. LAS-22 本体：是镰刀模板的别名

`generated_entities.dl_bin` 里两者各出现一次，相距 32 字节、同一记录形状：

```
Scythe  0xE673DCC8 @0xB30B4 : {0, 0xE673DCC8, 1, 0, 0x11EF4115, 0x8161DB6F, 0xDF534D7F, 0}
LAS-22  0x7DE53646 @0xB30D4 : {0, 0x7DE53646, 1, 0, 0x11EF4115, 0x8161DB6F, 0xDF534D7F, 0}
                                                     ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^ 完全相同
```

⇒ **LAS-22 的实体记录与镰刀模板逐字节相同**，除自身 key 外无任何差异。
⇒ 武器层面的差异**不在实体层**，而在「热组件 + 定制行 + 散热器 delta」。

定制行（`generated_weapon_customization_settings`，row 121，stride 4872）5 个槽：

```
{1, 0xD9A3531E} {2, 0x322A9233} {3, 0x80FBE63D} {4, 0xD65DC159} {5, 0x5672E4B7 = Standard Heatsink}
```

---

## 2. 三种散热器 → 一整包 delta

散热器选项表（`generated_weapon_customization_settings`，**88 B 定长条目**）：

| 选项 | optionId | addPath | 表中位置 |
|---|---|---|---|
| Standard | `0x5672E4B7` | `0xB889C472C393E06B` | `0x4100`（addPath @`0x4118`） |
| Extended | `0x3D0687C6` | `0x7DCA2947CCDA8F56` | `0x4158`（@`0x4170`） |
| Rapid | `0x53120A73` | `0xB4E981030087D094` | `0x41B0`（@`0x41C8`） |

`generated_entity_deltas.dl_bin` 按 **addPath** 索引到一个小整数：
`Standard → 185`、`Extended → 183`、`Rapid → 184`。

在 `entity_deltas` 里能直接读到带 `overheat_ability` 的热参数块
（4 字节对齐，整数值 + f32 序列 + u8 + u32 ability）：

| 块 | 整数 | f32 序列 | ability |
|---|---|---|---|
| `@0x2AD45` | 5 | 14.5, 7.5, 2.0, 100.0, 300.0, 500.0 | **2877** |
| `@0x2AE9F` | **9** | **50.0**, 15.0, 2.0, 100.0, 200.0, 50.0 | **2878** |
| `@0x83C8`、`@0x2AFFD` | — | — | 2877 / 2878 的其它引用 |

⚠ **ability 2877 / 2878 是通用过热 ability，不是 LAS-22 散热器专属编号**：
`@0x2AD45` 那块的值（5 / 14.5）与 LAS-22 装 Standard 时的实际表现对不上，
说明至少还有另一把武器在用它。

**游戏内可复现的观测**（不需要任何工具）：同一把 LAS-22，
装 Standard / Extended 时面板 **FIRE LIMIT = 004**，装 Rapid 时 **002**；
Rapid 的散热器备件明显更多（9 vs 6）。

---

## 3. 两种光束：`BeamType 8` vs `BeamType 24`

（社区常用名：`LaserCannon_Turret` / `Medium_Focused`）

`BeamInfo` 行 112 B。两者**实际差异只有三处**：

| off | `beam[8]` | `beam[24]` | 说明 |
|---|---|---|---|
| `+0x000` | 8 | 24 | 类型值本身 |
| `+0x004` | 0 | **0.1f** | 差 |
| `+0x008` | **1000.0f** | **200.0f** | **差（量级最大）** |
| `+0x030` | `0x698B1C70167A03AE` | `0x1EBE3CA801A89646` | **差（粒子效果资源）** |
| `+0x018`~`+0x028` | 1.0 / 1.0 / 1.0 / 1.0 / 0.15 | 完全相同 | |
| `+0x048` / `+0x04C` / `+0x054` / `+0x05C` / `+0x064` / `+0x068` | 同值 | 同值 | |
| `+0x00C` | **`DamageInfoType`** | **513** | **519** | **差 —— 见 §3.1，这是光束伤害的入口** |
| `+0x02C` / `+0x058` | `SurfaceImpactType` / `HitEffectDamageType` | 24 / 7 | 25 / 8 | 差 |

`+0x030` 反查到资源表：两者都是 **`particles`** 类型资源，
`beam[8]` 的 `toc_size = 10,712`、`beam[24]` 的 `toc_size = 14,052`。
（资源名未命名，`name` 字段回落为哈希本身。）

**⚠ 两种光束都不含 5 或 278** —— beam 行里没有任何字段能直接映射到弹丸 5 / 278。

**`+0x008`（1000 vs 200）的语义仍未确认**，量级上像射程或聚焦度，但无字段名佐证。

---

## 4. 两种弹头：弹丸行相同，伤害行不同

### 4.1 `ProjectileInfo`（272 B）—— 逐字节只有 3 字节不同

```
+0x000..0x001 : 05 00  ->  16 01     自身 ProjectileType（5 -> 278）
+0x03C        : 8c     ->  8d         DamageInfoType（396 -> 397）
其余 269 字节完全相同
```

字段名来自 filediver 的 `rawProjectileInfo`（与本文实测偏移逐一吻合）：

| off | 字段 | `proj[5]` / `proj[278]` |
|---|---|---|
| `+0x000` | `Type` | 5 / 278 |
| `+0x010` | `HudIcon` | `0x6A6598587D4BC8F5` |
| `+0x018` | `Calibre` | 10.0 |
| `+0x01C` | `NumProjectiles` | 1 |
| **`+0x020`** | **`Speed`** | **2000.0** |
| **`+0x024`** | **`Mass`** | **12.0** |
| `+0x028` / `+0x02C` | `Drag` / `GravityMultiplier` | 0 / 0 |
| `+0x030` | `SimulationSteps` | 1 |
| `+0x034` | `UnkFloat`（疑 simulation_delta） | 6.0 |
| `+0x038` | `LifeTime` | 0 |
| **`+0x03C`** | **`DamageInfoType`** | **396 / 397** |
| `+0x040` | `PenetrationSlowdown` | 0.25 |
| **`+0x048`** | **`ParticleThrusterEffectPath`** | `0x686DD89BB38E16C5`（particles, 2,416 B） |
| `+0x058` | `ParticleThrusterEffectLength` | 2.0 |
| **`+0x070`** | **`DisintegrationParticleEffectPath`** | `0x91FC00C325F5200B`（particles, 11,876 B） |
| `+0x088` | `ExplosionThresholdAngle` | 80.0 |
| `+0x090` | `ExplosionTypeOnImpact` | 64 |
| `+0x0A8` | `DecalSize` | 0.1 |
| `+0x0AC` / `+0x0B0` | `SurfaceImpactType` / `RicochetImpactType` | 11 / 11 |
| `+0x0BC` | `RicochetThresholdSpeed` | 60.0 |
| `+0x0C4` / `+0x0C8` | `RicochetSpreadVertical` / `Horizontal` | 3.0 / 15.0 |
| `+0x0F4` | `UnkBitfield` (u16) | 121 |
| `+0x0F8` | `RaycastTemplate` | 3 |
| `+0x104` | `UnkVector` (Vec3) | (0, 0, 0) |

> 说明：filediver 的结构对应**更早的 build**，自 `+0xA4` 起有 4 字节错位；
> 上表该段按 typelib 里 `SurfaceImpactType` 的真实位置对齐，`+0xA4` 之前全部严格吻合。

**⇒ 两种弹丸的飞行/命中/特效参数完全一致**（速度 2000、质量 12、寿命、跳弹、爆炸阈值、
粒子效果……全部相同）。差异**只在它们指向的伤害行**。

### 4.2 `DamageInfo`（76 B）—— 这里才是真正的差异

| off | 字段（filediver） | `[396]`（proj 5） | `[397]`（proj 278） |
|---|---|---:|---:|
| `+0x00` | `Type` | 396 | 397 |
| **`+0x04`** | **`Damage`** | **700** | **1200** |
| **`+0x08`** | **`DurableDamage`** | **700** | **1200** |
| `+0x0C..0x18` | `ArmorPenetrationPerAngle[4]` | 5 / 5 / 5 / 1 | 5 / 5 / 5 / 1 |
| **`+0x1C`** | **`DemolitionStrength`** | **20** | **25** |
| `+0x20` | `ForceStrength` | 40 | 40 |
| `+0x24` | `ForceImpulse` | 30 | 30 |
| `+0x28` | `ElementType` | 0 | 0 |

两行 76 字节里**只有 6 个字节不同**（`+0x0/+0x4/+0x5/+0x8/+0x9/+0x1C`）。

**⇒ 散热器换掉的过热弹丸差异是：**
- `Damage` **700 → 1200**
- `DurableDamage` **700 → 1200**
- `DemolitionStrength` **20 → 25**
- 穿甲 5/5/5/1、硬直 40、冲量 30 **不变**

**⚠ 方向反直觉**：Rapid 过热更快、备件更多，但**过热弹丸伤害更高**（1200 vs 700）。
建议实测核对（两种散热器各打同一敌人，比对伤害跳字）。

---

## 5. 一句话总结

> LAS-22 的实体就是镰刀的别名；它的全部差异在**热组件 + 散热器 delta**。
> 散热器是一整包：**过热参数 + 光束（`+0x008` 1000→200、不同粒子资源）+ 过热弹丸的伤害行（700→1200）**。
> 弹丸的飞行参数完全不变，变的只是它指向的伤害行。

---

## 6. 仍未确认

1. 全部字段的**语义名**依赖 filediver 与 wiki；`UnkFloat` / `UnkFloat2` / `UnkBitfield` / `UnkVector`
   以及 `+0x004`（beam）等仍是未命名项。
2. **`beam +0x008`（1000 vs 200）到底是什么**——射程？聚焦？未定。
3. 三个 64 位粒子资源哈希对应的资源**均未命名**（`name` = 十六进制本身），只能到「类型 + 体积」。
4. `entity_deltas` 的热参数块只解出外形（整数值 + f32 序列 + u8 + ability），
   **字段顺序与热组件偏移的对应关系未证**。
5. `@0x2AD45` 那块（ability 2877、值 5 / 14.5）属于哪把武器未确认。

## 7. 数据与工具来源

| 来源 | 用途 |
|---|---|
| `data/game/generated_*.dl_bin` + `dl_library.dl_typelib`（游戏本体，build 26568081） | 全部数值与结构布局 |
| [xypwn/filediver](https://github.com/xypwn/filediver) `datalibrary/projectile_settings.go`、`damage_settings.go` | `ProjectileInfo` / `DamageInfo` 字段名（一手） |
| 社区 wiki（helldivers.wiki.gg）存档 | 命名体系交叉核对（`overheat_temperature` / `temp_gain_per_second` / `magazines` 等） |
| 资源名表（`bundles` 索引） | 64 位哈希 → 资源类型与体积 |

类型 id 哈希、表几何与行索引方式均可按 §0 复现。

---

## 3.1 光束的伤害：`BeamInfo +0x00C` → `DamageInfo`

`BeamInfo` 的 25 个成员里，`+0x00C` 的类型是 `DamageInfoType`（`0x39D2F78D`，由 §0 的哈希算出并吻合）。
所以**光束自己的伤害不写在 beam 行里，而是由 `+0x00C` 指向一条 `DamageInfo` 行**：

```
beam[8]  → DamageInfo[513]
beam[24] → DamageInfo[519]
```

两条 76 字节的行**只有 8 个字节不同**：

| off | 字段 | `[513]`（beam 8 · Standard/Extended） | `[519]`（beam 24 · Rapid） |
|---|---|---:|---:|
| `+0x00` | `Type` | 513 | 519 |
| `+0x04` | `Damage` | **350** | **350** |
| `+0x08` | **`DurableDamage`** | **70** | **200** |
| `+0x0C` | **`ArmorPenetrationPerAngle[0]`** | **2** | **4** |
| `+0x10` | `ArmorPenetrationPerAngle[1]` | **2** | **4** |
| `+0x14` | `ArmorPenetrationPerAngle[2]` | **2** | **4** |
| `+0x18` | `ArmorPenetrationPerAngle[3]` | **0** | **4** |
| `+0x1C` | **`DemolitionStrength`** | **10** | **20** |
| `+0x20` | `ForceStrength` | 0 | 0 |
| `+0x24` | `ForceImpulse` | 0 | 0 |
| `+0x28` | `ElementType` | 0 | 0 |

**⇒ 两种光束的核心差异是穿甲，不是基础伤害：**

| | 基础伤害 | 耐久伤害 | 穿甲（四档角度） | 拆迁 |
|---|---:|---:|---|---:|
| **beam 8**（Standard / Extended） | 350 | 70 | **2 / 2 / 2 / 0** | 10 |
| **beam 24**（Rapid） | 350 | **200** | **4 / 4 / 4 / 4** | 20 |

**基础伤害相同（350），但 Rapid 的光束穿甲从 AP2 提到 AP4，且四档角度全部 4**
（beam 8 的极端角穿甲是 **0**）。耐久伤害 70 → 200，拆迁 10 → 20。

这与 `+0x008`（1000 → 200）放在一起，构成一个清晰的取舍：
**Standard 射程更远（1000）、穿甲低（AP2/极端角 0）；Rapid 射程近得多（200）、穿甲高（AP4 全角）。**

> ⚠ `+0x008` 的语义仍无字段名佐证，上面「射程」一词是按量级推断，**未证**。
> 但 `+0x00C` → `DamageInfoType` 这条是**类型哈希验证过的**，光束伤害的位置确定无疑。

**⇒ 因此 LAS-22 的三层伤害都要分别看：**
1. **光束持续伤害** → `BeamInfo +0x00C` → `DamageInfo[513 / 519]`
2. **满热弹丸直击伤害** → `ProjectileInfo +0x03C` → `DamageInfo[396 / 397]`
3. 弹丸的爆炸伤害 → `ProjectileInfo +0x090 / +0x09C` 的 `ExplosionType`（本次未展开）

---

## 8. 如何复现本文里的「游戏内观测」

本文的数值结论全部来自数据表，**不需要进游戏**。但有几处结论带「游戏内观测」成分
（面板 `FIRE LIMIT` 显示 `004` / `002`、散热器备件数量、满热是否真的吐弹丸），
而 **LAS-22 是未发布武器**，正常账号拿不到，需要先让它可装备。

- **解锁工具**：`hd2-proxy-toolkit`（公开仓，有 release）可在本地解锁物品拥有权，
  使未发布武器出现在武器库里。**只用它解锁「拥有」，不改任何数值/配件记录。**
- **观测步骤**：
  1. 用上述工具解锁后进入武器库，选中 LAS-22，读面板 `FIRE LIMIT`（这是判断当前散热器档位最快的手段：
     `004` = Standard / Extended，`002` = Rapid）
  2. 进任务，按住开火直到满热；满热时会触发一次爆发（官方描述：*"If allowed to fully overheat,
     the weapon discharges a massive, explosive energy burst before requiring a heat sink replacement."*）
- **账号差异**：LAS-22 的默认散热器由**服务端账号记录**决定，不由本地 `dl.bin` 决定。
  本地 `dl.bin` 的定制行（§1，`slot5 = 0x5672E4B7` = Standard）只在账号记录里**没有可用配件槽**时生效。
  所以同一台机器上，不同账号看到的面板数值可以不同——这不是数据表变了。

> 这一段只描述可复现的观测路径；**本文所有数值本身仍只来自 §0 的数据表**。

## 9. 本文结论的强度分级

| 结论 | 强度 | 依据 |
|---|---|---|
| 表几何（行宽/行数/数据起点）、行按首字段索引 | **已证** | 整除校验 + 首字段 = 自身类型值 |
| 类型 id = `djb2(name,5381)−5381` | **已证** | 7 个类型与 typelib 对照全中 |
| `BeamInfo +0x00C` 是 `DamageInfoType` | **已证** | 成员类型哈希 = `0x39D2F78D` = `DamageInfoType` |
| 光束伤害 350 / AP 2-2-2-0 vs 4-4-4-4 | **已证** | `DamageInfo[513]` / `[519]` 逐字节 |
| 弹丸行 5 与 278 仅差 3 字节 | **已证** | 逐字节比对 |
| 弹丸伤害 700 vs 1200 | **已证** | `DamageInfo[396]` / `[397]` + filediver 字段名 |
| LAS-22 实体 = 镰刀别名 | **已证** | 两条 32 B 记录除 key 外逐字节相同 |
| 散热器是一个 delta 整包 | **已证（结构）/ 推断（字段顺序）** | `entity_deltas` 块外形已解，字段↔偏移对应未证 |
| `beam +0x008`（1000 vs 200）= 射程 | **未证** | 无量级以外的证据 |
| `FIRE LIMIT` = 起始散热器数而非秒 | **未证** | 旁证倾向此解，缺一条字段读数 |
| ability 2877 / 2878 是通用过热 ability | **未证** | 存在与 LAS-22 参数不符的同 ability 块 |

---

## 4.3 第三层：弹丸爆炸（两种弹头**完全相同**）

`ProjectileInfo` 有两个爆炸字段：

| 字段 | 偏移 | `proj[5]` | `proj[278]` |
|---|---|---:|---:|
| `ExplosionTypeOnImpact` | `+0x090` | **64** | **64** |
| `ExplosionTypeExpire` | `+0x09C` | 0（无） | 0（无） |

**⇒ 两种过热弹丸的爆炸完全相同。** 差异**只在直击伤害行**（§4.2），爆炸层没有任何不同。

`generated_explosion_settings.dl_bin`：数据起点 `0x2C`、行宽 **152 B**、共 **448 行**、
按 `Type` 索引（430 个不同 `Type`，`Type=64` 唯一命中）。
行类型 `ExplosionInfo`（`0x11B8B5CD`，40 成员），字段名来自 filediver 的 `rawExplosionInfo`。

### `ExplosionInfo[64]`

| off | 字段 | 值 |
|---|---|---|
| `+0x00` | `Type` | 64 |
| **`+0x04`** | **`DamageType`**（`DamageInfoType`） | **398** |
| `+0x08` | `UnkHash` | 0 |
| `+0x0C` | `UnkBool` | 0 |
| `+0x10` | **`InnerRadius`** | **2** |
| `+0x14` | **`OuterRadius`** | **4** |
| `+0x18` | **`StaggerRadius`** | **3** |
| `+0x1C` | `ConeAngle` | 0 |
| `+0x20` | `CameraShakeRadius` | **25** |
| `+0x38` | `ParticleEffectPath` | `0xB5991A661A4067C3` |
| `+0x40` | `AudioEvent` | `3544801671` |
| `+0x44` | `CraterType` | 4 |
| `+0x48` | `SurfaceImpactType` | 30 |
| `+0x4C` | `HitEffectDamageType` | 0 |
| `+0x50` | `NumShrapnelProjectiles` | 0（无破片） |
| `+0x54` | `ShrapnelProjectileType` | 0 |
| `+0x58` | `NoiseTemplate` | 15 |
| `+0x5C` | `WindEffectTemplate` | 2 |
| `+0x60` | `FireTemplate` | 0 |
| `+0x64` | `PersistentStatusVolume` | 0 |
| `+0x68` | `StatusVolumeEffectTime` | 0 |

爆炸的伤害行 `DamageInfo[398]`：`Damage 300` / `DurableDamage 300` / `AP 3-0-0-0` /
`Demolition 20` / `ForceStrength 30` / `ForceImpulse 20`。

---

## 10. 三层伤害总表（LAS-22 全套）

| 层 | 入口 | DamageInfo | Damage | Durable | AP（直/小/大/极） | 拆迁 | 硬直 | 冲量 |
|---|---|---|---:|---:|---|---:|---:|---:|
| **光束持续 · beam 8**（Standard / Extended） | `BeamInfo[8] +0x00C` | `[513]` | 350 | 70 | **2/2/2/0** | 10 | 0 | 0 |
| **光束持续 · beam 24**（Rapid） | `BeamInfo[24] +0x00C` | `[519]` | 350 | **200** | **4/4/4/4** | 20 | 0 | 0 |
| **满热弹丸直击 · proj 5**（Standard / Extended） | `ProjectileInfo[5] +0x03C` | `[396]` | **700** | 700 | 5/5/5/1 | 20 | 40 | 30 |
| **满热弹丸直击 · proj 278**（Rapid） | `ProjectileInfo[278] +0x03C` | `[397]` | **1200** | **1200** | 5/5/5/1 | **25** | 40 | 30 |
| **弹丸爆炸**（两种弹头共用） | `Proj +0x090 → ExplosionInfo[64] +0x04` | `[398]` | 300 | 300 | 3/0/0/0 | 20 | 30 | 20 |

### 由此得到的完整取舍

散热器不是「调一个数值」，而是**换整套战斗参数**：

| | Standard / Extended | Rapid |
|---|---|---|
| 光束射程参数（`+0x008`） | 1000 | 200 |
| 光束穿甲 | **2 / 2 / 2 / 0** | **4 / 4 / 4 / 4** |
| 光束耐久伤害 | 70 | **200** |
| 过热速度 | 慢（面板 004） | **快（面板 002）** |
| 散热器备件 | 6 | **9** |
| 满热弹丸直击伤害 | 700 | **1200** |
| 爆炸层 | 完全相同 | 完全相同 |

**基础伤害（光束 350 / 弹丸 300 爆炸）两者相同**，差的是**穿甲、耐久伤害、过热节奏、备件与弹丸直击伤害**。

---

## 11. 更正：Extended 的热参数**未验证**（2026-12-02 追加）

本文早前把「Standard / Extended」并列、只给一组数值，依据是旧文档 `HEAT §14.3` 记「两者同为
`overheat_ability 2877` / `BeamType 8`」。**这是继承的假设，并非本文实测。**

事实上 `generated_entity_deltas` 里带 `overheat_ability` 的热参数块共有**三个不同配置**：

| 块 | A1 | A2 | f1 | f2 | f3 | f4 | f5 | f6 | ability |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| `@0x2AD45` | 5 | 5 | **14.5** | 7.5 | 2 | 100 | 300 | 500 | 2877 |
| `@0x2AFFD` | **6** | **6** | **25** | 15 | 2 | 100 | 300 | 100 | 2877 |
| `@0x2AE9F` | **9** | **9** | **50** | 15 | 2 | 100 | 200 | 50 | 2878 |

与已知配置对照：

- **Standard**：散热器备件实测 `6 / 6`、每秒升温 `30.0`（表副本）/ `25.0`（堆副本）
  ⇒ 匹配 **`@0x2AFFD`（2877-B）**
- **Rapid**：备件 `9 / 9`、升温 `50.0` ⇒ 匹配 **`@0x2AE9F`（2878）**
- **Extended**：**从未测过**。`@0x2AD45`（2877-A，5/5，升温 14.5）是第三种配置，
  「升温更慢」符合 Extended 的语义，但**把 2877-A 认作 Extended 属于推断，未证**。

### 结论更正

| 说法 | 状态 |
|---|---|
| Standard 与 Extended 的 `BeamType` 同为 8、`overheat_ability` 同为 2877 | **沿用旧文档，本文未独立验证** |
| Standard 与 Extended 的**热参数相同** | **撤回**。同一 ability 下存在不同的热参数配置（2877-A vs 2877-B），所以「同 ability」推不出「同热参数」 |
| Extended 的过热速度与 Standard 不同 | **（用户提出，数据倾向支持）**，但需实测 `+0x58 / +0x5C / +0x78 / +0x60` 才能定 |

**⇒ 本文 §10 总表里「光束 · beam 8（Standard / Extended）」这一行，其光束数值对两者应为同一行（BeamType 8 是共用的），
但 §2 与本节涉及**热参数**的表述只对 Standard 成立，不适用于 Extended。**

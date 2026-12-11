# build `26926980` 明文表几何（56 张）

> 由 `tools/table_geometry_now.py --md` 生成，**别手改**。明文总量 60,319,170 B，元素行合计约 95,799。

> 几何口径：明文 = u32 组数 + N × `LDLD` 组头(24) + 各组载荷；组载荷 = 数组描述符(16) + rows × stride + 尾块。
> **stride 取元素类型大小**（容器类型不是一行）；**行数以描述符为准**；尾块是组内字符串 blob，不是 padding。

| 表 | 明文字节 | 组 | 主类型 | 元素 | 行 × 步长 | 尾块 | 行数来源 |
|---|---:|---:|---|---|---|---:|---|
| `add_resource_dependencies` | 196 | 2 | 0x06F9ABD0 | 0x06F9ABD0 | 7 × 16 B | 0 | 描述符 |
| `animation_event_trigger_settings` | 175,052 | 1 | AnimationEventTriggerSettings | AnimationEventTriggerSetting | 221 × 24 B | 169,704 | 描述符 |
| `arc_settings` | 1,708 | 1 | ArcSettings | ArcInfo | 16 × 104 B | 0 | 描述符 |
| `beam_settings` | 3,884 | 1 | BeamSettings | BeamInfo | 32 × 120 B | 0 | 描述符 |
| `body_settings` | 116 | 2 | HelldiverBody | HelldiverBody | 2 × 32 B | 0 | 按载荷除 |
| `candidate_descs` | 812 | 1 | CandidateDescriptions | CandidateDescription | 12 × 40 B | 288 | 描述符 |
| `collision_event_settings` | 14,444 | 1 | CollisionEventSettings | CollisionEventSetting | 180 × 80 B | 0 | 描述符 |
| `corporation_logos` | 364 | 1 | CorporationLogos | CorporationLogo | 8 × 40 B | 0 | 描述符 |
| `credits_settings` | 368,228 | 1 | CreditsRowSettings | CreditsRowData | 4,515 × 64 B | 79,224 | 描述符 |
| `customization_armor_sets` | 460,916 | 434 | HelldiverCustomizationKit | HelldiverCustomizationKit | 6,934 × 64 B | 6,720 | 按载荷除 |
| `customization_passive_bonuses` | 4,112 | 34 | HelldiverCustomizationPassiveBonusSettings | HelldiverCustomizationPassiveBonusSettings | 41 × 56 B | 996 | 按载荷除 |
| `damage_settings` | 57,472 | 2 | DamageArmorAngles | DamageArmorAngles | 1 × 32 B | 0 | 按载荷除 |
| `destruction_settings` | 1,689,804 | 1693 | DestructionSettings | DestructionSettings | 8,206 × 168 B | 139,280 | 按载荷除 |
| `distant_war_effect_settings` | 1,588 | 8 | DistantWarEffectPool | DistantWarEffectPool | 28 × 48 B | 48 | 按载荷除 |
| `entities` | 48,884,826 | 279 | EntitySettingsHashmap | EntitySettingsHashmap | 1 × 131072 B | 56,210 | 按载荷除 |
| `entity_deltas` | 362,608 | 1 | ComponentEntityDeltaStorage | ComponentEntityDeltaStorage | 4,532 × 80 B | 20 | `20 + 4,532×80 = 362,580` 精确（**已离线验证**，见下） |
| `environment_settings` | 10,962 | 17 | EnvironmentSettings | EnvironmentSettings | 17 × 576 B | 758 | 按载荷除 |
| `explosion_settings` | 71,548 | 1 | ExplosionSettings | ExplosionInfo | 445 × 152 B | 3,864 | 描述符 |
| `font_lookup` | 604 | 6 | FontLookup | FontLookup | 19 × 24 B | 0 | 按载荷除 |
| `font_settings` | 5,980 | 6 | FontSettings | FontSettings | 50 × 112 B | 232 | 按载荷除 |
| `galactic_presence_settings` | 161,392 | 142 | 0xF8F9EC3E | 0xF8F9EC3E | 142 × 1000 B | 14,844 | 按载荷除 |
| `generation_settings` | 50,476 | 1 | LevelGenerationSettings | LevelGenerationSettings | 106 × 472 B | 416 | 按载荷除 |
| `hit_effect_settings` | 84,860 | 1 | HitEffectSettings | HitEffectInfo | 1,767 × 48 B | 0 | 描述符 |
| `language_settings` | 3,948 | 1 | LanguageListSettings | LanguageListEntry | 15 × 208 B | 784 | 描述符 |
| `layer_package_indirection_settings` | 108 | 1 | PackageLayerTagIndirection | PackageLayerTagIndirection | 5 × 16 B | 0 | 按载荷除 |
| `location_groups` | 418,110 | 13 | LevelGenerationLocation | LevelGenerationLocation | 7,454 × 56 B | 370 | 按载荷除 |
| `minigames_settings` | 18,020 | 1 | 0x3663E121 | 0x06625D62 | 7 × 24 B | 17,808 | 描述符 |
| `modifier_settings` | 1,764 | 15 | Modifier | Modifier | 52 × 24 B | 32 | 按载荷除 |
| `planet_color_set_settings` | 1,964 | 1 | 0x9E5B02C2 | 0x80EB67CF | 30 × 64 B | 0 | 描述符 |
| `planet_data` | 373,044 | 438 | LevelGenerationPlanetData | LevelGenerationPlanetData | 438 × 632 B | 82,208 | 按载荷除 |
| `planet_override_settings` | 37,298 | 13 | PlanetOverrideSettings | PlanetOverrides | 44 × 40 B | 35,014 | 按载荷除 |
| `planet_region_settings` | 61,485 | 369 | PlanetRegionSettings | PlanetRegionSettings | 369 × 128 B | 2,441 | 按载荷除 |
| `planet_territory_graphs` | 1,574,628 | 11 | SavedPlanetTerritoryGraph | SavedPlanetTerritoryGraph | 28,105 × 56 B | 480 | 按载荷除 |
| `planet_types_settings` | 16,844 | 1 | SolarSystemObjectTypes | SolarSystemObjectType | 88 × 24 B | 14,688 | 描述符 |
| `policy_settings` | 480 | 1 | PolicySettings | PolicySettings | 14 × 32 B | 4 | 按载荷除 |
| `projectile_settings` | 101,500 | 1 | ProjectileSettings | ProjectileInfo | 373 × 272 B | 0 | 描述符 |
| `region_settings` | 3,182,383 | 83 | GenerationRegionSettings | GenerationRegionSettings | 70 × 45264 B | 255 | 按载荷除 |
| `resource_swap` | 24 | 0 | — | — | — | 0 | 按载荷除 |
| `route_settings` | 436 | 3 | RouteSettings | RouteSettings | 3 × 112 B | 0 | 按载荷除 |
| `satellite_groups` | 83,413 | 36 | LevelGenerationSatelliteGroup | LevelGenerationSatelliteGroup | 3,429 × 24 B | 249 | 按载荷除 |
| `scenario_settings` | 8,092 | 39 | ScenarioSettings | ScenarioSettings | 149 × 48 B | 0 | 按载荷除 |
| `sky_settings` | 12,484 | 40 | SkySettings | SkySettings | 480 × 24 B | 0 | 按载荷除 |
| `solar_system_settings` | 91,764 | 1 | SolarSystemSettings | SolarSystemSettings | 3,822 × 24 B | 8 | 按载荷除 |
| `stamp_settings` | 682,348 | 1 | StampHashMap | StampHashEntry | 4,096 × 112 B | 223,556 | 描述符 |
| `status_effect_settings` | 14,464 | 2 | StatusEffectSettings | StatusEffectInfo | 75 × 160 B | 1,140 | 描述符 |
| `stratagem_settings` | 78,312 | 14 | StratagemSettings | StratagemInfo | 167 × 392 B | 12,284 | 描述符 |
| `stratagem_upgrade_settings` | 133 | 1 | StratagemCustomizations | StratagemCustomizationInfo | 1 × 64 B | 25 | 描述符 |
| `surface_effect_settings` | 317,004 | 1 | SurfaceEffectSettings | SurfaceEffectInfo | 7,924 × 40 B | 0 | 描述符 |
| `unit_customization_settings` | 24,792 | 12 | UnitCustomizationSettings | UnitCustomizationSettings | 377 × 64 B | 372 | 按载荷除 |
| `unit_effect_settings` | 72,436 | 1 | UnitEffectSettings | UnitEffectSetting | 488 × 112 B | 17,736 | 描述符 |
| `video_flow_settings` | 1,940 | 1 | VideoFlowSettings | VideoFlowSettings | 59 × 32 B | 24 | 按载荷除 |
| `video_ui_settings` | 1,124 | 1 | VideoUISettings | VideoUIElement | 9 × 120 B | 0 | 描述符 |
| `weapon_customization_settings` | 31,056 | 9 | WeaponCustomizationSettings | WeaponCustomizableItem | 254 × 88 B | 8,340 | 描述符 |
| `weather_color_set_settings` | 25,916 | 1 | WeatherColorSets | WeatherColorSet | 132 × 196 B | 0 | 描述符 |
| `weather_settings` | 164,380 | 184 | WeatherSettings | WeatherSettings | 190 × 656 B | 35,320 | 按载荷除 |
| `zone_data` | 505,524 | 87 | ZoneSettings | ZoneSettings | 421 × 1064 B | 44,253 | 按载荷除 |

> **2026-12-12 离线验证（这条不再是"按载荷除"的猜测）**
>
> 用 `generated_entity_deltas.dl_bin` 明文实测：文件是**单个 LDLD 对象**
> （`type=0x683E604F`、`payload_len=362,580`），payload 首 20 B 为根头 `(80, 0, 1024, 0, 16464)`，
> `20 + 4,532 × 80 = 362,580` **整除且精确**。
>
> 关键反证：若把它当**交错的 16 B 子数组**读，`(u64,u64)` 序列是噪声
> （相邻升序比例只有 52–60%、字段普遍是巨大随机值），**不是** `(offset,count)` 表。
> 而字段字典给出该 80 B 类型正是**五个 16 B 成员**的复合体
> （`EntityDeltaTypeData` / `EntityDeltaSettings` / `ComponentDeltaSettings` /
> `ComponentModificationDelta` / `primitive`），与 80 B 步长吻合。
>
> ⇒ **按 4,532 条 80 B 复合记录读取是正确的**；此前"根描述符 + 若干子数组"的担心
> （来自 26568081 的另一套容器分析）不适用于本 build 的这段 payload。
> 另注：约 40% 记录五成员全零，属**合法的空 delta**，不是读取错位。

## 怎么用

1. 要一张表的行/N 行第几条 ⇒ 用这张表的 `组` 与 `行 × 步长`；行偏移 = 组载荷起点 + 16 + i×stride。
2. `行数来源 = 描述符` 的行数才是文件自己声明的（爆炸表就是 445，不是拿长度除出来的 470）；   带尾块的表，尾块是组内字符串 blob，**别当 padding 覆盖写**。
3. 逐条 doc 的依赖与失效判定见 [`BUILD-26926980-REFRESH`](BUILD-26926980-REFRESH.md)。

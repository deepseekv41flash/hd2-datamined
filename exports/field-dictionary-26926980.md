# build `26926980`：逐表字段偏移

> 由 `tools/dev_export.py` 生成，**别手改**。偏移是**行内偏移**。
> `primitive` = typelib 里 `type_id = 0`，**不区分 i32 / f32**（引擎把两种都当 4 字节裸槽）。

## `add_resource_dependencies` · 0x06F9ABD0（16 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 16 | 0x1F0B6202 | 16 |

## `animation_event_trigger_settings` · AnimationEventTriggerSetting（24 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 8 | primitive |  |
| +8 | 16 | AnimationEventTrigger | 136 |

## `arc_settings` · ArcInfo（104 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 4 | ArcType |  |
| +4 | 4 | primitive |  |
| +8 | 4 | primitive |  |
| +12 | 4 | primitive |  |
| +16 | 4 | primitive |  |
| +20 | 4 | primitive |  |
| +24 | 4 | primitive |  |
| +28 | 4 | primitive |  |
| +32 | 4 | primitive |  |
| +36 | 4 | DamageInfoType |  |
| +40 | 8 | primitive |  |
| +48 | 8 | primitive |  |
| +56 | 4 | primitive |  |
| +64 | 8 | primitive |  |
| +72 | 4 | HitEffectDamageType |  |
| +76 | 4 | primitive |  |
| +80 | 8 | primitive |  |
| +88 | 4 | primitive |  |
| +92 | 1 | primitive |  |
| +96 | 4 | primitive |  |
| +100 | 1 | primitive |  |

## `beam_settings` · BeamInfo（120 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 4 | BeamType |  |
| +4 | 4 | primitive |  |
| +8 | 4 | primitive |  |
| +12 | 4 | DamageInfoType |  |
| +16 | 4 | primitive |  |
| +20 | 4 | primitive |  |
| +24 | 4 | primitive |  |
| +28 | 4 | primitive |  |
| +32 | 4 | primitive |  |
| +36 | 4 | primitive |  |
| +40 | 4 | primitive |  |
| +44 | 4 | SurfaceImpactType |  |
| +48 | 8 | primitive |  |
| +56 | 8 | primitive |  |
| +64 | 8 | primitive |  |
| +72 | 4 | primitive |  |
| +76 | 4 | primitive |  |
| +80 | 4 | RaycastTemplate |  |
| +84 | 4 | primitive |  |
| +88 | 4 | HitEffectDamageType |  |
| +92 | 4 | primitive |  |
| +96 | 4 | ExplosionType |  |
| +100 | 1 | primitive |  |
| +104 | 4 | DangerLevel |  |
| +108 | 1 | primitive |  |
| +112 | 4 | ExplosionType |  |

## `body_settings` · HelldiverBody（32 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 4 | HelldiverCustomizationBodyType |  |
| +4 | 4 | primitive |  |
| +8 | 4 | primitive |  |
| +12 | 4 | primitive |  |
| +16 | 4 | primitive |  |
| +24 | 8 | primitive |  |

## `candidate_descs` · CandidateDescription（40 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 4 | primitive |  |
| +8 | 8 | primitive |  |
| +16 | 4 | primitive |  |
| +20 | 4 | primitive |  |
| +24 | 16 | CandidateTierSpeech | 8 |

## `collision_event_settings` · CollisionEventSetting（80 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 8 | primitive |  |
| +8 | 4 | primitive |  |
| +12 | 4 | primitive |  |
| +16 | 4 | primitive |  |
| +24 | 48 | EffectSetting | 48 |
| +72 | 1 | primitive |  |
| +76 | 4 | primitive |  |

## `corporation_logos` · CorporationLogo（40 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 4 | Corporation |  |
| +8 | 8 | primitive |  |
| +16 | 8 | primitive |  |
| +24 | 8 | primitive |  |
| +32 | 8 | primitive |  |

## `credits_settings` · CreditsRowData（64 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 8 | primitive |  |
| +8 | 4 | MenuFontStyle |  |
| +12 | 4 | primitive |  |
| +16 | 4 | primitive |  |
| +24 | 8 | primitive |  |
| +32 | 8 | primitive |  |
| +40 | 4 | primitive |  |
| +48 | 8 | primitive |  |
| +56 | 4 | primitive |  |
| +60 | 4 | primitive |  |

## `customization_armor_sets` · HelldiverCustomizationKit（64 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 4 | primitive |  |
| +4 | 4 | primitive |  |
| +8 | 4 | primitive |  |
| +12 | 4 | primitive |  |
| +16 | 4 | primitive |  |
| +20 | 4 | primitive |  |
| +24 | 4 | HelldiverCustomizationRarity |  |
| +28 | 4 | HelldiverCustomizationPassiveBonus |  |
| +32 | 8 | primitive |  |
| +40 | 4 | HelldiverCustomizationKitType |  |
| +44 | 4 | primitive |  |
| +48 | 16 | HelldiverBodyTypePieces | 24 |

## `customization_passive_bonuses` · HelldiverCustomizationPassiveBonusSettings（56 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 4 | HelldiverCustomizationPassiveBonus |  |
| +4 | 4 | primitive |  |
| +8 | 8 | primitive |  |
| +16 | 16 | HelldiverCustomizationPassiveBonusModifier | 16 |
| +32 | 16 | HelldiverCustomizationStatModifier | 12 |
| +48 | 4 | primitive |  |

## `damage_settings` · DamageArmorAngles（32 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 16 | primitive |  |
| +16 | 16 | primitive |  |

## `damage_settings` · DamageInfo（84 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 4 | DamageInfoType |  |
| +4 | 8 | primitive |  |
| +12 | 16 | primitive |  |
| +28 | 4 | primitive |  |
| +32 | 4 | primitive |  |
| +36 | 4 | primitive |  |
| +40 | 4 | ElementType |  |
| +44 | 4 | primitive |  |
| +48 | 1 | primitive |  |
| +52 | 32 | DamageStatusEffectInfo | 8 |

## `destruction_settings` · DestructionSettings（168 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 144 | DestructionEventLevel | 48 |
| +144 | 1 | primitive |  |
| +148 | 4 | primitive |  |
| +152 | 1 | primitive |  |
| +152 | 1 | primitive |  |
| +152 | 1 | primitive |  |
| +152 | 1 | primitive |  |
| +156 | 12 | CApiVector3 | 12 |

## `destruction_settings` · DestructionTemplates（16 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 16 | DestructionTemplate | 16 |

## `destruction_settings` · DestructionHashMap（16 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 16 | DestructionHashEntry | 16 |

## `distant_war_effect_settings` · DistantWarEffectPool（48 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 4 | DistantWarEffectPoolType |  |
| +4 | 4 | DistantWarEffectPoolLoadType |  |
| +8 | 8 | primitive |  |
| +16 | 8 | CApiVector2 | 8 |
| +24 | 8 | CApiVector2 | 8 |
| +32 | 16 | DistantWarEffect | 24 |

## `entities` · EntitySettingsHashmap（131072 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 131072 | EntitySettings | 32 |

## `entities` · EntityNetworkDataArray（15640 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 15640 | EntityNetworkData | 8 |

## `entities` · VisibilityComponentData（3960 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 2880 | ComponentIndexData | 16 |
| +2880 | 1080 | VisibilityComponent | 12 |

## `entities` · TagComponentData（343296 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 19072 | ComponentIndexData | 16 |
| +19072 | 324224 | TagComponent | 544 |

## `entities` · VistaShipPositionComponentData（192 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 128 | ComponentIndexData | 16 |
| +128 | 64 | VistaShipPositionComponent | 16 |

## `entities` · LocalUnitComponentData（2928 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 1952 | ComponentIndexData | 16 |
| +1952 | 976 | LocalUnitComponent | 16 |

## `entities` · WeaponMagazineComponentData（56608 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 9408 | ComponentIndexData | 16 |
| +9408 | 47200 | WeaponMagazineComponent | 160 |

## `entities` · RandomSlotComponentData（120 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 96 | ComponentIndexData | 16 |
| +96 | 24 | RandomSlotComponent | 8 |

## `entities` · GameModeMissionComponentData（648 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 544 | ComponentIndexData | 16 |
| +544 | 102 | GameModeMissionComponent | 6 |

## `entities` · GameModeComponentData（2128 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 608 | ComponentIndexData | 16 |
| +608 | 1520 | GameModeComponent | 76 |

## `entities` · 0xD74E6E1A（128 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 32 | ComponentIndexData | 16 |
| +32 | 96 | 0x08768DE0 | 96 |

## `entities` · MusicIntensifierComponentData（7448 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 4256 | ComponentIndexData | 16 |
| +4256 | 3192 | MusicIntensifierComponent | 24 |

## `entities` · ReinforcementLocationComponentData（40 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 32 | ComponentIndexData | 16 |
| +32 | 4 | ReinforcementLocationComponent | 4 |

## `entities` · SpawnOnPlayersComponentData（2552 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 928 | ComponentIndexData | 16 |
| +928 | 1624 | SpawnOnPlayersComponent | 56 |

## `entities` · PowerSwitchTargetComponentData（48 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 32 | ComponentIndexData | 16 |
| +32 | 12 | PowerSwitchTargetComponent | 12 |

## `entities` · 0x295933BE（64 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 32 | ComponentIndexData | 16 |
| +32 | 32 | 0xE2582184 | 32 |

## `entities` · PowerGeneratorComponentData（200 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 160 | ComponentIndexData | 16 |
| +160 | 40 | PowerGeneratorComponent | 8 |

## `entities` · HitEffectComponentData（24400 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 9760 | ComponentIndexData | 16 |
| +9760 | 14640 | HitEffectComponent | 48 |

## `entities` · StratagemScramblerComponentData（240 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 128 | ComponentIndexData | 16 |
| +128 | 112 | StratagemScramblerComponent | 28 |

## `entities` · ObjectiveWidgetPriorityComponentData（544 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 480 | ComponentIndexData | 16 |
| +480 | 64 | ObjectiveWidgetPriorityComponent | 4 |

## `entities` · 0x5977FCD0（240 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 64 | ComponentIndexData | 16 |
| +64 | 176 | 0xEF293196 | 88 |

## `entities` · OrbitalTargetPriorityComponentData（792 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 704 | ComponentIndexData | 16 |
| +704 | 88 | OrbitalTargetPriorityComponent | 4 |

## `entities` · StratagemBlockerComponentData（368 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 224 | ComponentIndexData | 16 |
| +224 | 140 | StratagemBlockerComponent | 20 |

## `entities` · ObjectiveVehicleDeliveryComponentData（40 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 32 | ComponentIndexData | 16 |
| +32 | 8 | ObjectiveVehicleDeliveryComponent | 8 |

## `entities` · LoadoutEntryComponentData（13944 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 6560 | ComponentIndexData | 16 |
| +6560 | 6560 | LoadoutEntryComponent | 32 |
| +13120 | 820 | primitive |  |

## `entities` · LoadoutPackageComponentData（36512 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 18240 | ComponentIndexData | 16 |
| +18240 | 18272 | LoadoutPackageComponent | 32 |

## `entities` · ObjectiveConvoyComponentData（72 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 64 | ComponentIndexData | 16 |
| +64 | 8 | ObjectiveConvoyComponent | 4 |

## `entities` · ResourceDependencyComponentData（65624 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 65536 | ComponentIndexData | 16 |
| +65536 | 88 | ResourceDependencyComponent | 88 |

## `entities` · LevitationAreaComponentData（96 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 64 | ComponentIndexData | 16 |
| +64 | 32 | LevitationAreaComponent | 16 |

## `entities` · 0xA43A4273（40 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 32 | ComponentIndexData | 16 |
| +32 | 4 | 0x7FDC1DB9 | 4 |

## `entities` · ObjectiveCarryDeployAreaComponentData（176 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 128 | ComponentIndexData | 16 |
| +128 | 48 | ObjectiveCarryDeployAreaComponent | 12 |

## `entities` · MeleeAttackComponentData（8176 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 5440 | ComponentIndexData | 16 |
| +5440 | 2736 | MeleeAttackComponent | 16 |

## `entities` · ShipCustomizationComponentData（12368 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 32 | ComponentIndexData | 16 |
| +32 | 12336 | ShipCustomizationComponent | 12336 |

## `entities` · NpcDialogueComponentData（4368 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 2496 | ComponentIndexData | 16 |
| +2496 | 1872 | NpcDialogueComponent | 24 |

## `entities` · KillStreakComponentData（168 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 32 | ComponentIndexData | 16 |
| +32 | 136 | KillStreakComponent | 136 |

## `entities` · ShipModulesSyncComponentData（72 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 32 | ComponentIndexData | 16 |
| +32 | 40 | ShipModulesSyncComponent | 40 |

## `entities` · ShipMasterComponentData（168 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 32 | ComponentIndexData | 16 |
| +32 | 132 | ShipMasterComponent | 132 |

## `entities` · PrespawnLocationComponentData（48 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 32 | ComponentIndexData | 16 |
| +32 | 16 | PrespawnLocationComponent | 16 |

## `entities` · ObjectiveDeliverableVehicleComponentData（40 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 32 | ComponentIndexData | 16 |
| +32 | 4 | ObjectiveDeliverableVehicleComponent | 4 |

## `entities` · KeypadCodeRevealComponentData（216 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 192 | ComponentIndexData | 16 |
| +192 | 24 | KeypadCodeRevealComponent | 4 |

## `entities` · DormancyComponentData（616 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 448 | ComponentIndexData | 16 |
| +448 | 168 | DormancyComponent | 12 |

## `entities` · BackpackComponentData（1160 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 1120 | ComponentIndexData | 16 |
| +1120 | 35 | BackpackComponent | 1 |

## `entities` · TutorialComponentData（296 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 32 | ComponentIndexData | 16 |
| +32 | 260 | TutorialComponent | 260 |

## `entities` · ConvoyComponentData（48 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 32 | ComponentIndexData | 16 |
| +32 | 12 | ConvoyComponent | 12 |

## `entities` · CorpseDecayerComponentData（2560 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 2048 | ComponentIndexData | 16 |
| +2048 | 512 | CorpseDecayerComponent | 8 |

## `entities` · BackblastComponentData（2080 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 672 | ComponentIndexData | 16 |
| +672 | 1408 | BackblastComponent | 64 |

## `entities` · VehicleCollisionInfoComponentData（6448 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 5728 | ComponentIndexData | 16 |
| +5728 | 716 | VehicleCollisionInfoComponent | 4 |

## `entities` · DamagePropagatorComponentData（472 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 416 | ComponentIndexData | 16 |
| +416 | 52 | DamagePropagatorComponent | 4 |

## `entities` · WeaponAttachmentComponentData（400 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 352 | ComponentIndexData | 16 |
| +352 | 44 | WeaponAttachmentComponent | 4 |

## `entities` · AiSquadMemberComponentData（6736 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 4896 | ComponentIndexData | 16 |
| +4896 | 1836 | AiSquadMemberComponent | 12 |

## `entities` · WeaponAssistedReloadComponentData（952 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 224 | ComponentIndexData | 16 |
| +224 | 728 | WeaponAssistedReloadComponent | 104 |

## `entities` · VistaEffectComponentData（40 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 32 | ComponentIndexData | 16 |
| +32 | 4 | VistaEffectComponent | 4 |

## `entities` · EquipmentShowcaseComponentData（21000 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 5600 | ComponentIndexData | 16 |
| +5600 | 15400 | EquipmentShowcaseComponent | 88 |

## `entities` · EnvironmentalEffectTagComponentData（480 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 384 | ComponentIndexData | 16 |
| +384 | 96 | EnvironmentalEffectTagComponent | 8 |

## `entities` · EnvironmentalHazardComponentData（680 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 416 | ComponentIndexData | 16 |
| +416 | 260 | EnvironmentalHazardComponent | 20 |

## `entities` · VoIntensityComponentData（312 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 64 | ComponentIndexData | 16 |
| +64 | 248 | VoIntensityComponent | 124 |

## `entities` · BuoyancyComponentData（2376 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 288 | ComponentIndexData | 16 |
| +288 | 2088 | BuoyancyComponent | 232 |

## `entities` · ExplorationRewardComponentData（336 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 192 | ComponentIndexData | 16 |
| +192 | 144 | ExplorationRewardComponent | 24 |

## `entities` · WeatherControlComponentData（648 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 288 | ComponentIndexData | 16 |
| +288 | 360 | WeatherControlComponent | 40 |

## `entities` · EffectSwitcherComponentData（160 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 32 | ComponentIndexData | 16 |
| +32 | 128 | EffectSwitcherComponent | 128 |

## `entities` · VehicleStorageComponentData（160 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 32 | ComponentIndexData | 16 |
| +32 | 128 | VehicleStorageComponent | 128 |

## `entities` · WeaponWindUpComponentData（720 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 320 | ComponentIndexData | 16 |
| +320 | 396 | WeaponWindUpComponent | 36 |

## `entities` · CharacterVoiceComponentData（152 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 128 | ComponentIndexData | 16 |
| +128 | 20 | CharacterVoiceComponent | 4 |

## `entities` · EntityBindComponentData（3280 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 2912 | ComponentIndexData | 16 |
| +2912 | 364 | EntityBindComponent | 4 |

## `entities` · EnemyPackageComponentData（10368 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 5184 | ComponentIndexData | 16 |
| +5184 | 5184 | EnemyPackageComponent | 32 |

## `entities` · 0x2CDEC6D5（136 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 32 | ComponentIndexData | 16 |
| +32 | 100 | 0xF579C11B | 100 |

## `entities` · EncyclopediaEntryComponentData（61512 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 22368 | ComponentIndexData | 16 |
| +22368 | 39144 | EncyclopediaEntryComponent | 56 |

## `entities` · WorldLootManagerComponentData（30024 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 608 | ComponentIndexData | 16 |
| +608 | 29412 | WorldLootManagerComponent | 1548 |

## `entities` · StaticPositionComponentData（3864 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 3744 | ComponentIndexData | 16 |
| +3744 | 117 | StaticPositionComponent | 1 |

## `entities` · NavigationComponentData（11048 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 8032 | ComponentIndexData | 16 |
| +8032 | 3012 | NavigationComponent | 12 |

## `entities` · GuardForceComponentData（1008 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 672 | ComponentIndexData | 16 |
| +672 | 336 | GuardForceComponent | 16 |

## `entities` · RaycastSchedulerComponentData（352 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 32 | ComponentIndexData | 16 |
| +32 | 320 | RaycastSchedulerComponent | 320 |

## `entities` · EagleSpawnerComponentData（168 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 96 | ComponentIndexData | 16 |
| +96 | 72 | EagleSpawnerComponent | 24 |

## `entities` · UnitComponentData（299680 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 57056 | ComponentIndexData | 16 |
| +57056 | 242624 | UnitComponent | 136 |

## `entities` · FactionComponentData（103192 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 17920 | ComponentIndexData | 16 |
| +17920 | 85272 | FactionComponent | 152 |

## `entities` · MaterialSwapComponentData（92160 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 1536 | ComponentIndexData | 16 |
| +1536 | 90624 | MaterialSwapComponent | 1888 |

## `entities` · ShieldComponentData（5544 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 512 | ComponentIndexData | 16 |
| +512 | 5032 | ShieldComponent | 296 |

## `entities` · HiveMindComponentData（22288 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 608 | ComponentIndexData | 16 |
| +608 | 21680 | HiveMindComponent | 1084 |

## `entities` · VehicleComponentData（78592 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 640 | ComponentIndexData | 16 |
| +640 | 77952 | VehicleComponent | 3712 |

## `entities` · ObjectiveComponentData（593712 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 6944 | ComponentIndexData | 16 |
| +6944 | 586768 | ObjectiveComponent | 2704 |

## `entities` · OrbitalShipComponentData（632 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 608 | ComponentIndexData | 16 |
| +608 | 19 | OrbitalShipComponent | 1 |

## `entities` · NoiseComponentData（960 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 768 | ComponentIndexData | 16 |
| +768 | 192 | NoiseComponent | 8 |

## `entities` · 0xF34610E9（112 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 96 | ComponentIndexData | 16 |
| +96 | 12 | 0x12C7212F | 4 |

## `entities` · SquadTransportComponentData（1200 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 192 | ComponentIndexData | 16 |
| +192 | 1008 | SquadTransportComponent | 168 |

## `entities` · RechargeComponentData（112 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 96 | ComponentIndexData | 16 |
| +96 | 16 | RechargeComponent | 4 |

## `entities` · InteractableMinigameComponentData（1099456 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 2464 | ComponentIndexData | 16 |
| +2464 | 1096992 | InteractableMinigameComponent | 14064 |

## `entities` · ObjectiveCarryDeliveryComponentData（1288 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 736 | ComponentIndexData | 16 |
| +736 | 552 | ObjectiveCarryDeliveryComponent | 24 |

## `entities` · 0x65AC9C45（176 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 32 | ComponentIndexData | 16 |
| +32 | 144 | 0x7F565E8B | 72 |

## `entities` · DestructibleComponentData（10000 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 9696 | ComponentIndexData | 16 |
| +9696 | 303 | DestructibleComponent | 1 |

## `entities` · CollisionEventComponentData（33728 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 16864 | ComponentIndexData | 16 |
| +16864 | 16864 | CollisionEventComponent | 32 |

## `entities` · EffectReferenceComponentData（2867288 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 23264 | ComponentIndexData | 16 |
| +23264 | 2844024 | EffectReferenceComponent | 3912 |

## `entities` · PhysicsImpactEffectComponentData（50456 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 11872 | ComponentIndexData | 16 |
| +11872 | 38584 | PhysicsImpactEffectComponent | 104 |

## `entities` · WarHologramComponentData（80 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 32 | ComponentIndexData | 16 |
| +32 | 44 | WarHologramComponent | 44 |

## `entities` · PowerSwitchComponentData（1872 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 1152 | ComponentIndexData | 16 |
| +1152 | 720 | PowerSwitchComponent | 20 |

## `entities` · PoweredDeathSequenceComponentData（17472 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 2912 | ComponentIndexData | 16 |
| +2912 | 14560 | PoweredDeathSequenceComponent | 160 |

## `entities` · WoundableComponentData（6440 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 3680 | ComponentIndexData | 16 |
| +3680 | 2760 | WoundableComponent | 24 |

## `entities` · WieldableComponentData（34816 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 17408 | ComponentIndexData | 16 |
| +17408 | 17408 | WieldableComponent | 32 |

## `entities` · RagdollSyncComponentData（136136 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 2464 | ComponentIndexData | 16 |
| +2464 | 133672 | RagdollSyncComponent | 1736 |

## `entities` · WeaponLinkerComponentData（280 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 160 | ComponentIndexData | 16 |
| +160 | 120 | WeaponLinkerComponent | 20 |

## `entities` · WeaponScreenComponentData（72 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 64 | ComponentIndexData | 16 |
| +64 | 8 | WeaponScreenComponent | 4 |

## `entities` · RemoteTriggerComponentData（40 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 32 | ComponentIndexData | 16 |
| +32 | 4 | RemoteTriggerComponent | 4 |

## `entities` · WeaponReloadComponentData（29424 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 8384 | ComponentIndexData | 16 |
| +8384 | 21040 | WeaponReloadComponent | 80 |

## `entities` · 0x3A242F14（48 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 32 | ComponentIndexData | 16 |
| +32 | 16 | 0x9FAEE1DA | 16 |

## `entities` · ProjectileClusterComponentData（96 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 64 | ComponentIndexData | 16 |
| +64 | 32 | ProjectileClusterComponent | 16 |

## `entities` · SpottableComponentData（75296 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 23168 | ComponentIndexData | 16 |
| +23168 | 52128 | SpottableComponent | 72 |

## `entities` · StanceComponentData（6256 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 736 | ComponentIndexData | 16 |
| +736 | 5520 | StanceComponent | 240 |

## `entities` · SquadTransportFormationComponentData（7280 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 2912 | ComponentIndexData | 16 |
| +2912 | 4368 | SquadTransportFormationComponent | 48 |

## `entities` · TransportComponentData（1008 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 448 | ComponentIndexData | 16 |
| +448 | 560 | TransportComponent | 40 |

## `entities` · TruthTransmitterFactionComponentData（416 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 32 | ComponentIndexData | 16 |
| +32 | 384 | TruthTransmitterFactionComponent | 384 |

## `entities` · TriggerAreaLogicComponentData（768 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 256 | ComponentIndexData | 16 |
| +256 | 512 | TriggerAreaLogicComponent | 64 |

## `entities` · SpawnLinkComponentData（2160 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 1152 | ComponentIndexData | 16 |
| +1152 | 1008 | SpawnLinkComponent | 28 |

## `entities` · TargetableFleetShipComponentData（120 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 96 | ComponentIndexData | 16 |
| +96 | 24 | TargetableFleetShipComponent | 8 |

## `entities` · StratagemFiresupportComponentData（616 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 544 | ComponentIndexData | 16 |
| +544 | 68 | StratagemFiresupportComponent | 4 |

## `entities` · StatusEffectVolumeComponentData（6176 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 256 | ComponentIndexData | 16 |
| +256 | 5920 | StatusEffectVolumeComponent | 740 |

## `entities` · TrampleComponentData（13992 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 5088 | ComponentIndexData | 16 |
| +5088 | 8904 | TrampleComponent | 56 |

## `entities` · ShipCustomizationTargetComponentData（504 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 160 | ComponentIndexData | 16 |
| +160 | 340 | ShipCustomizationTargetComponent | 68 |

## `entities` · VehicleShuttleComponentData（664 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 352 | ComponentIndexData | 16 |
| +352 | 308 | VehicleShuttleComponent | 28 |

## `entities` · 0xDE5E42AA（160 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 32 | ComponentIndexData | 16 |
| +32 | 128 | 0xAE329A70 | 64 |

## `entities` · ShieldControllerComponentData（40 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 32 | ComponentIndexData | 16 |
| +32 | 8 | ShieldControllerComponent | 8 |

## `entities` · SensorDangerComponentData（8536 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 6208 | ComponentIndexData | 16 |
| +6208 | 2328 | SensorDangerComponent | 12 |

## `entities` · ShowOnMapComponentData（2080 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 832 | ComponentIndexData | 16 |
| +832 | 1248 | ShowOnMapComponent | 48 |

## `entities` · TutorialTargetRangeComponentData（312 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 64 | ComponentIndexData | 16 |
| +64 | 248 | TutorialTargetRangeComponent | 124 |

## `entities` · ShipTeleporterComponentData（48 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 32 | ComponentIndexData | 16 |
| +32 | 12 | ShipTeleporterComponent | 12 |

## `entities` · ShipPropVisibilityComponentData（1496 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 704 | ComponentIndexData | 16 |
| +704 | 792 | ShipPropVisibilityComponent | 36 |

## `entities` · 0xCE728CA9（256 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 64 | ComponentIndexData | 16 |
| +64 | 192 | 0x298BBCEF | 96 |

## `entities` · FakeGravityMotionComponentData（360 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 192 | ComponentIndexData | 16 |
| +192 | 168 | FakeGravityMotionComponent | 28 |

## `entities` · ExtractionZoneComponentData（104 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 96 | ComponentIndexData | 16 |
| +96 | 6 | ExtractionZoneComponent | 2 |

## `entities` · FireSourceComponentData（104 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 64 | ComponentIndexData | 16 |
| +64 | 40 | FireSourceComponent | 20 |

## `entities` · GameEventShipComponentData（7976 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 32 | ComponentIndexData | 16 |
| +32 | 7944 | GameEventShipComponent | 7944 |

## `entities` · AttackPatternComponentData（2208 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 32 | ComponentIndexData | 16 |
| +32 | 2176 | AttackPatternComponent | 2176 |

## `entities` · FogMachineComponentData（1584 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 704 | ComponentIndexData | 16 |
| +704 | 880 | FogMachineComponent | 40 |

## `entities` · MinigameStratagemArcadeComponentData（80 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 32 | ComponentIndexData | 16 |
| +32 | 44 | MinigameStratagemArcadeComponent | 44 |

## `entities` · MinigameWaitComponentData（7200 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 1920 | ComponentIndexData | 16 |
| +1920 | 5280 | MinigameWaitComponent | 88 |

## `entities` · AiSpawnerComponentData（7528 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 1056 | ComponentIndexData | 16 |
| +1056 | 6468 | AiSpawnerComponent | 196 |

## `entities` · DynamicLightComponentData（488 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 352 | ComponentIndexData | 16 |
| +352 | 132 | DynamicLightComponent | 12 |

## `entities` · MinigameExternalSwitchesComponentData（2992 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 704 | ComponentIndexData | 16 |
| +704 | 2288 | MinigameExternalSwitchesComponent | 104 |

## `entities` · MaterialVariablesComponentData（238144 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 3904 | ComponentIndexData | 16 |
| +3904 | 234240 | MaterialVariablesComponent | 1920 |

## `entities` · HellpodRackComponentData（44968 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 2368 | ComponentIndexData | 16 |
| +2368 | 42600 | HellpodRackComponent | 568 |

## `entities` · HellpodPayloadComponentData（5248 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 3808 | ComponentIndexData | 16 |
| +3808 | 1440 | HellpodPayloadComponent | 12 |

## `entities` · LaserDesignatorComponentData（384 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 128 | ComponentIndexData | 16 |
| +128 | 256 | LaserDesignatorComponent | 64 |

## `entities` · InteractableStateSwitchComponentData（12432 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 1344 | ComponentIndexData | 16 |
| +1344 | 11088 | InteractableStateSwitchComponent | 264 |

## `entities` · HitReactComponentData（968736 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 6368 | ComponentIndexData | 16 |
| +6368 | 962364 | HitReactComponent | 4836 |

## `entities` · HintTriggerComponentData（9288 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 4128 | ComponentIndexData | 16 |
| +4128 | 5160 | HintTriggerComponent | 40 |

## `entities` · LootContainerComponentData（112 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 96 | ComponentIndexData | 16 |
| +96 | 12 | LootContainerComponent | 4 |

## `entities` · LootDropComponentData（1728 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 864 | ComponentIndexData | 16 |
| +864 | 864 | LootDropComponent | 32 |

## `entities` · GibEntityComponentData（1264 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 480 | ComponentIndexData | 16 |
| +480 | 780 | GibEntityComponent | 52 |

## `entities` · AnimationComponentData（116064 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 25792 | ComponentIndexData | 16 |
| +25792 | 90272 | AnimationComponent | 112 |

## `entities` · DangerWarningComponentData（1496 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 1088 | ComponentIndexData | 16 |
| +1088 | 408 | DangerWarningComponent | 12 |

## `entities` · ObjectiveSecureAreaComponentData（472 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 128 | ComponentIndexData | 16 |
| +128 | 340 | ObjectiveSecureAreaComponent | 68 |

## `entities` · ObjectiveShellComponentData（512 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 256 | ComponentIndexData | 16 |
| +256 | 256 | ObjectiveShellComponent | 32 |

## `entities` · ObjectiveRescuePointComponentData（160 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 32 | ComponentIndexData | 16 |
| +32 | 128 | ObjectiveRescuePointComponent | 128 |

## `entities` · ObjectivePreventInvasionComponentData（376 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 32 | ComponentIndexData | 16 |
| +32 | 344 | ObjectivePreventInvasionComponent | 344 |

## `entities` · 0x430CA328（48 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 32 | ComponentIndexData | 16 |
| +32 | 16 | 0x29786BEE | 16 |

## `entities` · DepositComponentData（5672 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 960 | ComponentIndexData | 16 |
| +960 | 4712 | DepositComponent | 152 |

## `entities` · ObstacleComponentData（800 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 256 | ComponentIndexData | 16 |
| +256 | 544 | ObstacleComponent | 68 |

## `entities` · CarryEffectComponentData（264 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 160 | ComponentIndexData | 16 |
| +160 | 100 | CarryEffectComponent | 20 |

## `entities` · ObjectiveShellRackComponentData（48 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 32 | ComponentIndexData | 16 |
| +32 | 12 | ObjectiveShellRackComponent | 12 |

## `entities` · ObjectiveShuttleControllerComponentData（480 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 160 | ComponentIndexData | 16 |
| +160 | 320 | ObjectiveShuttleControllerComponent | 64 |

## `entities` · ObjectiveOilRigComponentData（256 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 128 | ComponentIndexData | 16 |
| +128 | 128 | ObjectiveOilRigComponent | 32 |

## `entities` · NetworkPhysicsComponentData（14400 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 9600 | ComponentIndexData | 16 |
| +9600 | 4800 | NetworkPhysicsComponent | 16 |

## `entities` · 0x88630F9F（56 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 32 | ComponentIndexData | 16 |
| +32 | 24 | 0x3C3534E5 | 12 |

## `entities` · BurrowerComponentData（168 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 96 | ComponentIndexData | 16 |
| +96 | 72 | BurrowerComponent | 24 |

## `entities` · ObjectiveEncounterTriggerComponentData（816 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 224 | ComponentIndexData | 16 |
| +224 | 588 | ObjectiveEncounterTriggerComponent | 84 |

## `entities` · 0xF57457DA（107744 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 416 | ComponentIndexData | 16 |
| +416 | 107328 | 0x32AD97A0 | 8256 |

## `entities` · ObjectiveDynamicLinkComponentData（2288 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 1664 | ComponentIndexData | 16 |
| +1664 | 624 | ObjectiveDynamicLinkComponent | 12 |

## `entities` · ObjectiveCarryComponentData（7360 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 1280 | ComponentIndexData | 16 |
| +1280 | 6080 | ObjectiveCarryComponent | 152 |

## `entities` · ObjectiveCollectResourcesComponentData（96 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 64 | ComponentIndexData | 16 |
| +64 | 32 | ObjectiveCollectResourcesComponent | 16 |

## `entities` · 0xF087811C（160 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 64 | ComponentIndexData | 16 |
| +64 | 96 | 0x666A6FE2 | 48 |

## `entities` · EncounterComponentData（64 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 32 | ComponentIndexData | 16 |
| +32 | 32 | EncounterComponent | 32 |

## `entities` · BugholeComponentData（144 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 64 | ComponentIndexData | 16 |
| +64 | 80 | BugholeComponent | 40 |

## `entities` · SeekingMissileComponentData（10032 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 1056 | ComponentIndexData | 16 |
| +1056 | 8976 | SeekingMissileComponent | 272 |

## `entities` · BombardmentComponentData（6168 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 768 | ComponentIndexData | 16 |
| +768 | 5400 | BombardmentComponent | 216 |

## `entities` · SensorEyeComponentData（24440 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 10272 | ComponentIndexData | 16 |
| +10272 | 14168 | SensorEyeComponent | 44 |

## `entities` · SensorProximityComponentData（184 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 160 | ComponentIndexData | 16 |
| +160 | 20 | SensorProximityComponent | 4 |

## `entities` · SensorEarComponentData（9072 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 6048 | ComponentIndexData | 16 |
| +6048 | 3024 | SensorEarComponent | 16 |

## `entities` · VisibilityMaskComponentData（185472 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 8832 | ComponentIndexData | 16 |
| +8832 | 176640 | VisibilityMaskComponent | 640 |

## `entities` · CharacterTemplateComponentData（1928 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 1184 | ComponentIndexData | 16 |
| +1184 | 740 | CharacterTemplateComponent | 20 |

## `entities` · DecorationComponentData（672 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 32 | ComponentIndexData | 16 |
| +32 | 640 | DecorationComponent | 640 |

## `entities` · 0xE3F485C7（144 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 32 | ComponentIndexData | 16 |
| +32 | 112 | 0xE371D70D | 112 |

## `entities` · LandingZoneBeaconComponentData（104 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 96 | ComponentIndexData | 16 |
| +96 | 3 | LandingZoneBeaconComponent | 1 |

## `entities` · WeaponFlashlightComponentData（592 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 224 | ComponentIndexData | 16 |
| +224 | 364 | WeaponFlashlightComponent | 52 |

## `entities` · WeaponChargeComponentData（2696 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 320 | ComponentIndexData | 16 |
| +320 | 2376 | WeaponChargeComponent | 216 |

## `entities` · InteractableObjectiveTerminalComponentData（9904 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 2400 | ComponentIndexData | 16 |
| +2400 | 7500 | InteractableObjectiveTerminalComponent | 100 |

## `entities` · ShieldHitFilterComponentData（40 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 32 | ComponentIndexData | 16 |
| +32 | 4 | ShieldHitFilterComponent | 4 |

## `entities` · UnitCustomizationComponentData（110056 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 3136 | ComponentIndexData | 16 |
| +3136 | 106920 | UnitCustomizationComponent | 1080 |

## `entities` · GroundCheckComponentData（13056 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 8032 | ComponentIndexData | 16 |
| +8032 | 5020 | GroundCheckComponent | 20 |

## `entities` · MinefieldComponentData（1032 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 416 | ComponentIndexData | 16 |
| +416 | 616 | MinefieldComponent | 44 |

## `entities` · MineSpawnerComponentData（512 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 256 | ComponentIndexData | 16 |
| +256 | 256 | MineSpawnerComponent | 32 |

## `entities` · FoleySoundComponentData（647064 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 6336 | ComponentIndexData | 16 |
| +6336 | 640728 | FoleySoundComponent | 3236 |

## `entities` · OverlapDamageComponentData（118200 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 2400 | ComponentIndexData | 16 |
| +2400 | 115800 | OverlapDamageComponent | 1544 |

## `entities` · HealthComponentData（11604568 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 16768 | ComponentIndexData | 16 |
| +16768 | 11587800 | HealthComponent | 22072 |

## `entities` · VehicleMotionComponentData（6832 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 448 | ComponentIndexData | 16 |
| +448 | 6384 | VehicleMotionComponent | 456 |

## `entities` · DamageZoneShieldComponentData（35136 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 192 | ComponentIndexData | 16 |
| +192 | 34944 | DamageZoneShieldComponent | 4992 |

## `entities` · GoreComponentData（7139760 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 6816 | ComponentIndexData | 16 |
| +6816 | 7132944 | GoreComponent | 33488 |

## `entities` · MeleeShieldComponentData（176 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 64 | ComponentIndexData | 16 |
| +64 | 108 | MeleeShieldComponent | 36 |

## `entities` · VehicleElectricsComponentData（34112 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 416 | ComponentIndexData | 16 |
| +416 | 33696 | VehicleElectricsComponent | 2592 |

## `entities` · AvatarComponentData（2624 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 64 | ComponentIndexData | 16 |
| +64 | 2556 | AvatarComponent | 852 |

## `entities` · EquipmentComponentData（95536 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 11552 | ComponentIndexData | 16 |
| +11552 | 83984 | EquipmentComponent | 232 |

## `entities` · TargetingComponentData（28704 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 9568 | ComponentIndexData | 16 |
| +9568 | 19136 | TargetingComponent | 64 |

## `entities` · WeaponWielderComponentData（16048 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 7552 | ComponentIndexData | 16 |
| +7552 | 8496 | WeaponWielderComponent | 36 |

## `entities` · WeaponDataComponentData（517656 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 12672 | ComponentIndexData | 16 |
| +12672 | 504984 | WeaponDataComponent | 1272 |

## `entities` · InventoryComponentData（15456 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 2784 | ComponentIndexData | 16 |
| +2784 | 12672 | InventoryComponent | 144 |

## `entities` · MultiTargetComponentData（22016 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 1024 | ComponentIndexData | 16 |
| +1024 | 20988 | MultiTargetComponent | 636 |

## `entities` · InteractorComponentData（136 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 64 | ComponentIndexData | 16 |
| +64 | 72 | InteractorComponent | 24 |

## `entities` · InteractableComponentData（689120 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 18880 | ComponentIndexData | 16 |
| +18880 | 670240 | InteractableComponent | 1136 |

## `entities` · RotationSoundPlayerComponentData（832 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 288 | ComponentIndexData | 16 |
| +288 | 540 | RotationSoundPlayerComponent | 60 |

## `entities` · WeaponLinkedAmmoComponentData（584 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 192 | ComponentIndexData | 16 |
| +192 | 392 | WeaponLinkedAmmoComponent | 56 |

## `entities` · TurretComponentData（8072 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 2368 | ComponentIndexData | 16 |
| +2368 | 5700 | TurretComponent | 76 |

## `entities` · StratagemBallComponentData（248 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 32 | ComponentIndexData | 16 |
| +32 | 216 | StratagemBallComponent | 216 |

## `entities` · StickyComponentData（2056 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 608 | ComponentIndexData | 16 |
| +608 | 1444 | StickyComponent | 76 |

## `entities` · ShipInventoryComponentData（40 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 32 | ComponentIndexData | 16 |
| +32 | 8 | ShipInventoryComponent | 8 |

## `entities` · TwoPointChainAttachTargetComponentData（120 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 96 | ComponentIndexData | 16 |
| +96 | 24 | TwoPointChainAttachTargetComponent | 8 |

## `entities` · TwoPointChainComponentData（504 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 96 | ComponentIndexData | 16 |
| +96 | 408 | TwoPointChainComponent | 136 |

## `entities` · UploadDiscoveryComponentData（880 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 352 | ComponentIndexData | 16 |
| +352 | 528 | UploadDiscoveryComponent | 48 |

## `entities` · CharacterNameComponentData（4464 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 2976 | ComponentIndexData | 16 |
| +2976 | 1488 | CharacterNameComponent | 16 |

## `entities` · ThrowerComponentData（4672 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 160 | ComponentIndexData | 16 |
| +160 | 4512 | ThrowerComponent | 752 |

## `entities` · ThrowableComponentData（20736 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 1536 | ComponentIndexData | 16 |
| +1536 | 19200 | ThrowableComponent | 400 |

## `entities` · ExplosiveComponentData（29760 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 2400 | ComponentIndexData | 16 |
| +2400 | 27360 | ExplosiveComponent | 360 |

## `entities` · WeatheringComponentData（2656 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 544 | ComponentIndexData | 16 |
| +544 | 2108 | WeatheringComponent | 124 |

## `entities` · AttachableComponentData（80832 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 26944 | ComponentIndexData | 16 |
| +26944 | 53888 | AttachableComponent | 64 |

## `entities` · FriendlyNpcComponentData（77760 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 864 | ComponentIndexData | 16 |
| +864 | 76896 | FriendlyNpcComponent | 2848 |

## `entities` · InteractableMenuScreenComponentData（1120 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 448 | ComponentIndexData | 16 |
| +448 | 672 | InteractableMenuScreenComponent | 48 |

## `entities` · AbilityWeaponComponentData（1200 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 320 | ComponentIndexData | 16 |
| +320 | 880 | AbilityWeaponComponent | 88 |

## `entities` · JumppackComponentData（1216 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 96 | ComponentIndexData | 16 |
| +96 | 1120 | JumppackComponent | 280 |

## `entities` · MeleeWeaponComponentData（3072 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 384 | ComponentIndexData | 16 |
| +384 | 2688 | MeleeWeaponComponent | 224 |

## `entities` · WeaponHeatComponentData（20560 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 1024 | ComponentIndexData | 16 |
| +1024 | 19536 | WeaponHeatComponent | 592 |

## `entities` · ArcWeaponComponentData（1200 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 320 | ComponentIndexData | 16 |
| +320 | 880 | ArcWeaponComponent | 80 |

## `entities` · PhysicsWeaponComponentData（40 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 32 | ComponentIndexData | 16 |
| +32 | 8 | PhysicsWeaponComponent | 4 |

## `entities` · BeamWeaponComponentData（4072 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 832 | ComponentIndexData | 16 |
| +832 | 3240 | BeamWeaponComponent | 120 |

## `entities` · SearchlightEnemyComponentData（288 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 96 | ComponentIndexData | 16 |
| +96 | 192 | SearchlightEnemyComponent | 64 |

## `entities` · MovingHazardComponentData（384 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 192 | ComponentIndexData | 16 |
| +192 | 192 | MovingHazardComponent | 32 |

## `entities` · AiCoverComponentData（496 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 480 | ComponentIndexData | 16 |
| +480 | 15 | AiCoverComponent | 1 |

## `entities` · GuidanceTargetComponentData（1688 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 320 | ComponentIndexData | 16 |
| +320 | 1364 | GuidanceTargetComponent | 124 |

## `entities` · CurveNavigationComponentData（784 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 32 | ComponentIndexData | 16 |
| +32 | 752 | CurveNavigationComponent | 752 |

## `entities` · VehicleCollisionDamageComponentData（3360 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 448 | ComponentIndexData | 16 |
| +448 | 2912 | VehicleCollisionDamageComponent | 208 |

## `entities` · ExpandableCoverComponentData（392 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 64 | ComponentIndexData | 16 |
| +64 | 328 | ExpandableCoverComponent | 164 |

## `entities` · FootstepEventComponentData（692520 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 6368 | ComponentIndexData | 16 |
| +6368 | 686152 | FootstepEventComponent | 3448 |

## `entities` · DetectorComponentData（18424 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 10528 | ComponentIndexData | 16 |
| +10528 | 7896 | DetectorComponent | 24 |

## `entities` · MountComponentData（28448 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 5664 | ComponentIndexData | 16 |
| +5664 | 22784 | MountComponent | 128 |

## `entities` · BehaviorComponentData（45024 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 32736 | ComponentIndexData | 16 |
| +32736 | 12288 | BehaviorComponent | 12 |

## `entities` · RouteNavigationComponentData（864 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 768 | ComponentIndexData | 16 |
| +768 | 96 | RouteNavigationComponent | 4 |

## `entities` · SeatCollectionComponentData（32832 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 2304 | ComponentIndexData | 16 |
| +2304 | 30528 | SeatCollectionComponent | 424 |

## `entities` · IdleAbilityComponentData（13568 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 3392 | ComponentIndexData | 16 |
| +3392 | 10176 | IdleAbilityComponent | 96 |

## `entities` · LoopingSurfaceEffectsComponentData（432 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 384 | ComponentIndexData | 16 |
| +384 | 48 | LoopingSurfaceEffectsComponent | 4 |

## `entities` · AbilityComponentData（65664 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 32832 | ComponentIndexData | 16 |
| +32832 | 32832 | AbilityComponent | 32 |

## `entities` · CommanderComponentData（136 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 128 | ComponentIndexData | 16 |
| +128 | 4 | CommanderComponent | 1 |

## `entities` · ShipHellpodComponentData（72 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 64 | ComponentIndexData | 16 |
| +64 | 8 | ShipHellpodComponent | 4 |

## `entities` · HiveLordComponentData（40 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 32 | ComponentIndexData | 16 |
| +32 | 8 | HiveLordComponent | 8 |

## `entities` · ShipComponentData（40 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 32 | ComponentIndexData | 16 |
| +32 | 8 | ShipComponent | 8 |

## `entities` · StoryInteractableComponentData（5280 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 1920 | ComponentIndexData | 16 |
| +1920 | 3360 | StoryInteractableComponent | 56 |

## `entities` · LootComponentData（6864 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 1248 | ComponentIndexData | 16 |
| +1248 | 5616 | LootComponent | 144 |

## `entities` · BoidsComponentData（4416 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 768 | ComponentIndexData | 16 |
| +768 | 3648 | BoidsComponent | 152 |

## `entities` · ThrusterGroupComponentData（11520 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 960 | ComponentIndexData | 16 |
| +960 | 10560 | ThrusterGroupComponent | 352 |

## `entities` · VehicleCrashComponentData（33440 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 608 | ComponentIndexData | 16 |
| +608 | 32832 | VehicleCrashComponent | 1728 |

## `entities` · AiEnemyComponentData（124936 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 5152 | ComponentIndexData | 16 |
| +5152 | 119784 | AiEnemyComponent | 744 |

## `entities` · HoverComponentData（960 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 256 | ComponentIndexData | 16 |
| +256 | 704 | HoverComponent | 88 |

## `entities` · AiCharacterComponentData（22624 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 6464 | ComponentIndexData | 16 |
| +6464 | 16160 | AiCharacterComponent | 80 |

## `entities` · AiSquadComponentData（3168 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 704 | ComponentIndexData | 16 |
| +704 | 2464 | AiSquadComponent | 112 |

## `entities` · AiSquadBehaviorComponentData（792 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 704 | ComponentIndexData | 16 |
| +704 | 88 | AiSquadBehaviorComponent | 4 |

## `entities` · DisplacementComponentData（1296 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 32 | ComponentIndexData | 16 |
| +32 | 1264 | DisplacementComponent | 632 |

## `entities` · AirborneNavigationComponentData（176 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 32 | ComponentIndexData | 16 |
| +32 | 140 | AirborneNavigationComponent | 140 |

## `entities` · StatusEffectReceiverComponentData（15668320 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 10720 | ComponentIndexData | 16 |
| +10720 | 15657600 | StatusEffectReceiverComponent | 46600 |

## `entities` · OrbitalAbilityComponentData（2368 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 96 | ComponentIndexData | 16 |
| +96 | 2272 | OrbitalAbilityComponent | 568 |

## `entities` · DrownableComponentData（6048 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 2016 | ComponentIndexData | 16 |
| +2016 | 4032 | DrownableComponent | 64 |

## `entities` · RotationComponentData（79664 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 7296 | ComponentIndexData | 16 |
| +7296 | 72364 | RotationComponent | 316 |

## `entities` · LocomotionComponentData（973912 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 6656 | ComponentIndexData | 16 |
| +6656 | 967252 | LocomotionComponent | 4628 |

## `entities` · FakeTankVehicleComponentData（224 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 160 | ComponentIndexData | 16 |
| +160 | 60 | FakeTankVehicleComponent | 12 |

## `entities` · VehicleLocomotionComponentData（360 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 192 | ComponentIndexData | 16 |
| +192 | 168 | VehicleLocomotionComponent | 28 |

## `entities` · HellpodComponentData（1088 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 256 | ComponentIndexData | 16 |
| +256 | 832 | HellpodComponent | 104 |

## `entities` · SprayWeaponComponentData（6112 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 736 | ComponentIndexData | 16 |
| +736 | 5376 | SprayWeaponComponent | 224 |

## `entities` · 0x6A773559（256 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 64 | ComponentIndexData | 16 |
| +64 | 192 | 0xE7B78D9F | 96 |

## `entities` · VehicleTracksComponentData（3912 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 96 | ComponentIndexData | 16 |
| +96 | 3816 | VehicleTracksComponent | 1272 |

## `entities` · MotionComponentData（23136 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 7712 | ComponentIndexData | 16 |
| +7712 | 15424 | MotionComponent | 64 |

## `entities` · EagleComponentData（8064 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 672 | ComponentIndexData | 16 |
| +672 | 7392 | EagleComponent | 336 |

## `entities` · ProjectileWeaponComponentData（192424 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 9472 | ComponentIndexData | 16 |
| +9472 | 182952 | ProjectileWeaponComponent | 616 |

## `entities` · WeaponRoundsComponentData（4504 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 832 | ComponentIndexData | 16 |
| +832 | 3672 | WeaponRoundsComponent | 136 |

## `entities` · TargetAimConstraintComponentData（31416 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 7392 | ComponentIndexData | 16 |
| +7392 | 24024 | TargetAimConstraintComponent | 104 |

## `entities` · WeaponLaserComponentData（560 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 320 | ComponentIndexData | 16 |
| +320 | 240 | WeaponLaserComponent | 24 |

## `entities` · WeaponCustomizationComponentData（985672 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 6400 | ComponentIndexData | 16 |
| +6400 | 979272 | WeaponCustomizationComponent | 4872 |

## `entity_deltas` · ComponentEntityDeltaStorage（80 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 16 | EntityDeltaTypeData | 16 |
| +16 | 16 | EntityDeltaSettings | 8 |
| +32 | 16 | ComponentDeltaSettings | 12 |
| +48 | 16 | ComponentModificationDelta | 12 |
| +64 | 16 | primitive |  |

## `environment_settings` · EnvironmentSettings（576 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 4 | PlanetType |  |
| +8 | 8 | primitive |  |
| +16 | 4 | primitive |  |
| +24 | 8 | primitive |  |
| +32 | 4 | primitive |  |
| +36 | 4 | primitive |  |
| +40 | 8 | primitive |  |
| +48 | 8 | primitive |  |
| +56 | 8 | primitive |  |
| +64 | 8 | primitive |  |
| +72 | 8 | primitive |  |
| +80 | 12 | CApiVector3 | 12 |
| +92 | 4 | primitive |  |
| +96 | 12 | CApiVector3 | 12 |
| +108 | 12 | CApiVector3 | 12 |
| +120 | 12 | CApiVector3 | 12 |
| +136 | 8 | primitive |  |
| +144 | 360 | LevelGenerationPathSettings | 72 |
| +504 | 16 | primitive |  |
| +520 | 4 | primitive |  |
| +528 | 8 | primitive |  |
| +536 | 8 | primitive |  |
| +544 | 4 | primitive |  |
| +548 | 4 | primitive |  |
| +552 | 4 | primitive |  |
| +556 | 4 | primitive |  |
| +560 | 8 | primitive |  |
| +568 | 4 | primitive |  |

## `explosion_settings` · ExplosionInfo（152 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 4 | ExplosionType |  |
| +4 | 4 | DamageInfoType |  |
| +8 | 4 | primitive |  |
| +12 | 1 | primitive |  |
| +16 | 4 | primitive |  |
| +20 | 4 | primitive |  |
| +24 | 4 | primitive |  |
| +28 | 4 | primitive |  |
| +32 | 4 | primitive |  |
| +40 | 16 | primitive |  |
| +56 | 8 | primitive |  |
| +64 | 4 | primitive |  |
| +68 | 1 | TerrainDeformationType |  |
| +72 | 4 | SurfaceImpactType |  |
| +76 | 4 | HitEffectDamageType |  |
| +80 | 4 | primitive |  |
| +84 | 4 | ProjectileType |  |
| +88 | 1 | NoiseTemplate |  |
| +92 | 4 | WindEffectTemplate |  |
| +96 | 4 | FireTemplate |  |
| +100 | 4 | StatusEffectTemplateType |  |
| +104 | 4 | primitive |  |
| +108 | 4 | primitive |  |
| +112 | 4 | primitive |  |
| +116 | 1 | primitive |  |
| +116 | 1 | primitive |  |
| +116 | 1 | primitive |  |
| +116 | 1 | primitive |  |
| +116 | 1 | primitive |  |
| +116 | 1 | primitive |  |
| +120 | 4 | ArcType |  |
| +124 | 1 | primitive |  |
| +124 | 1 | primitive |  |
| +128 | 4 | primitive |  |
| +132 | 1 | primitive |  |
| +132 | 1 | primitive |  |
| +136 | 4 | primitive |  |
| +140 | 1 | primitive |  |
| +140 | 1 | primitive |  |
| +144 | 4 | 0x22C3CE6D |  |
| +148 | 4 | 0x71CE95A3 |  |

## `font_lookup` · FontLookup（24 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 8 | primitive |  |
| +8 | 16 | FontLookupEntry | 24 |

## `font_settings` · FontSettings（112 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 8 | primitive |  |
| +8 | 16 | primitive |  |
| +24 | 8 | primitive |  |
| +32 | 16 | primitive |  |
| +48 | 16 | primitive |  |
| +64 | 16 | UiFontSettingsEntry | 72 |
| +80 | 16 | UiHudFontStyleEntry | 16 |
| +96 | 16 | UiMenuFontStyleEntry | 16 |

## `galactic_presence_settings` · 0xF8F9EC3E（1000 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 8 | primitive |  |
| +8 | 8 | primitive |  |
| +16 | 1 | primitive |  |
| +16 | 1 | primitive |  |
| +20 | 4 | 0x8BCB853B |  |
| +24 | 1 | primitive |  |
| +28 | 4 | RaceType |  |
| +32 | 4 | primitive |  |
| +36 | 4 | primitive |  |
| +40 | 8 | primitive |  |
| +48 | 1 | primitive |  |
| +52 | 4 | primitive |  |
| +56 | 8 | primitive |  |
| +64 | 4 | primitive |  |
| +68 | 4 | 0x1C8FF028 |  |
| +72 | 4 | primitive |  |
| +76 | 1 | primitive |  |
| +76 | 1 | primitive |  |
| +76 | 1 | primitive |  |
| +80 | 16 | VoTag |  |
| +96 | 16 | OperationTag |  |
| +112 | 4 | 0x735440CC |  |
| +120 | 8 | primitive |  |
| +128 | 4 | primitive |  |
| +136 | 8 | primitive |  |
| +144 | 8 | primitive |  |
| +152 | 4 | 0xCBDB4E2A |  |
| +156 | 12 | CApiVector3 | 12 |
| +168 | 1 | primitive |  |
| +172 | 4 | primitive |  |
| +176 | 8 | primitive |  |
| +184 | 1 | primitive |  |
| +184 | 1 | primitive |  |
| +188 | 4 | primitive |  |
| +192 | 8 | primitive |  |
| +200 | 4 | primitive |  |
| +204 | 4 | primitive |  |
| +208 | 16 | MaterialVariableSetting | 32 |
| +224 | 4 | 0x68F0ABB4 |  |
| +228 | 4 | primitive |  |
| +232 | 4 | primitive |  |
| +240 | 16 | ResourceOverride | 24 |
| +256 | 4 | primitive |  |
| +260 | 4 | primitive |  |
| +264 | 4 | primitive |  |
| +268 | 4 | 0x4EA41426 |  |
| +272 | 1 | primitive |  |
| +276 | 4 | PlanetSelectableType |  |
| +280 | 16 | DistantWarEffectPoolType |  |
| +296 | 1 | primitive |  |
| +296 | 1 | primitive |  |
| +296 | 1 | primitive |  |
| +296 | 1 | primitive |  |
| +296 | 1 | primitive |  |
| +296 | 1 | primitive |  |
| +300 | 12 | CApiVector3 | 12 |
| +312 | 4 | primitive |  |
| +316 | 1 | primitive |  |
| +320 | 4 | primitive |  |
| +324 | 4 | primitive |  |
| +328 | 1 | primitive |  |
| +332 | 12 | CApiVector3 | 12 |
| +344 | 1 | primitive |  |
| +348 | 12 | CApiVector3 | 12 |
| +360 | 12 | CApiVector3 | 12 |
| +372 | 12 | CApiVector3 | 12 |
| +384 | 16 | MaterialVariableSetting | 32 |
| +400 | 8 | primitive |  |
| +408 | 8 | primitive |  |
| +416 | 8 | primitive |  |
| +424 | 8 | primitive |  |
| +432 | 4 | primitive |  |
| +440 | 16 | WeatherType |  |
| +456 | 8 | primitive |  |
| +464 | 16 | 0x5C708081 | 16 |
| +480 | 16 | primitive |  |
| +496 | 8 | primitive |  |
| +504 | 16 | primitive |  |
| +520 | 8 | primitive |  |
| +528 | 16 | primitive |  |
| +544 | 1 | primitive |  |
| +548 | 4 | primitive |  |
| +552 | 12 | CApiVector3 | 12 |
| +564 | 12 | CApiVector3 | 12 |
| +576 | 1 | primitive |  |
| +580 | 4 | primitive |  |
| +584 | 4 | primitive |  |
| +588 | 4 | primitive |  |
| +592 | 4 | primitive |  |
| +596 | 4 | primitive |  |
| +600 | 4 | primitive |  |
| +604 | 4 | primitive |  |
| +608 | 4 | primitive |  |
| +612 | 4 | primitive |  |
| +616 | 16 | primitive |  |
| +632 | 1 | primitive |  |
| +632 | 1 | primitive |  |
| +640 | 16 | SubRegionSettingsOverride | 32 |
| +656 | 16 | 0x645E23F8 | 32 |
| +672 | 16 | 0xB1185137 |  |
| +688 | 16 | primitive |  |
| +704 | 16 | primitive |  |
| +720 | 16 | primitive |  |
| +736 | 4 | primitive |  |
| +740 | 4 | primitive |  |
| +744 | 8 | primitive |  |
| +752 | 104 | 0x8BD8F3DE | 104 |
| +856 | 60 | 0x69413FE8 | 60 |
| +920 | 8 | primitive |  |
| +928 | 8 | primitive |  |
| +936 | 8 | primitive |  |
| +944 | 8 | primitive |  |
| +952 | 8 | primitive |  |
| +960 | 8 | primitive |  |
| +968 | 8 | primitive |  |
| +976 | 4 | primitive |  |
| +984 | 16 | 0x9B4E7037 | 60 |

## `generation_settings` · LevelGenerationSettings（472 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 4 | primitive |  |
| +4 | 4 | primitive |  |
| +8 | 4 | primitive |  |
| +12 | 4 | primitive |  |
| +16 | 4 | primitive |  |
| +20 | 4 | primitive |  |
| +24 | 4 | primitive |  |
| +28 | 4 | primitive |  |
| +32 | 4 | primitive |  |
| +36 | 4 | primitive |  |
| +40 | 4 | primitive |  |
| +44 | 4 | primitive |  |
| +48 | 4 | primitive |  |
| +52 | 4 | primitive |  |
| +56 | 4 | primitive |  |
| +60 | 4 | primitive |  |
| +64 | 4 | primitive |  |
| +68 | 4 | primitive |  |
| +72 | 4 | primitive |  |
| +76 | 4 | primitive |  |
| +80 | 4 | primitive |  |
| +84 | 4 | primitive |  |
| +88 | 8 | primitive |  |
| +96 | 1 | primitive |  |
| +104 | 40 | ExplorationSettings | 40 |
| +144 | 16 | CacheLootTable | 40 |
| +160 | 96 | LocationFlagSettings | 16 |
| +256 | 96 | RegionLightingSettings | 16 |
| +352 | 16 | CityLayoutTemplate | 88 |
| +368 | 16 | 0xB1814DA3 | 56 |
| +384 | 16 | PlanetAffiliationTemplate | 4 |
| +400 | 16 | CityLayoutTemplate | 88 |
| +416 | 4 | SubRegionType |  |
| +420 | 4 | SubRegionType |  |
| +424 | 16 | 0x29A36DB0 | 280 |
| +440 | 16 | 0x8D0A3882 | 32 |
| +456 | 16 | 0xED8AA652 | 16 |

## `hit_effect_settings` · HitEffectInfo（48 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 4 | HitEffectDamageType |  |
| +4 | 4 | HitEffectReceiverType |  |
| +8 | 4 | HitEffectLevel |  |
| +16 | 8 | primitive |  |
| +24 | 8 | primitive |  |
| +32 | 4 | primitive |  |
| +36 | 4 | primitive |  |
| +40 | 4 | primitive |  |
| +44 | 4 | primitive |  |

## `language_settings` · LanguageListEntry（208 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 4 | primitive |  |
| +4 | 4 | primitive |  |
| +8 | 8 | primitive |  |
| +16 | 8 | primitive |  |
| +24 | 4 | primitive |  |
| +32 | 8 | primitive |  |
| +40 | 4 | primitive |  |
| +44 | 1 | primitive |  |
| +46 | 2 | primitive |  |
| +48 | 8 | primitive |  |
| +56 | 8 | primitive |  |
| +64 | 64 | LanguageLocaleInfo | 64 |
| +128 | 72 | LanguageListSettingsInfo | 72 |
| +200 | 8 | primitive |  |

## `layer_package_indirection_settings` · PackageLayerTagIndirection（16 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 16 | PackageLayerTagIndirectionPair | 8 |

## `location_groups` · LevelGenerationLocation（56 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 4 | primitive |  |
| +4 | 4 | primitive |  |
| +8 | 4 | primitive |  |
| +12 | 4 | primitive |  |
| +16 | 4 | primitive |  |
| +20 | 4 | primitive |  |
| +24 | 4 | primitive |  |
| +28 | 4 | primitive |  |
| +32 | 1 | LocationFlags | 1 |
| +40 | 16 | LevelGenerationLocationGroup | 24 |

## `minigames_settings` · 0x06625D62（24 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 4 | primitive |  |
| +8 | 16 | InteractableMinigameInfo | 848 |

## `modifier_settings` · Modifier（24 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 4 | primitive |  |
| +4 | 1 | primitive |  |
| +8 | 16 | ModifierGroup | 32 |

## `planet_color_set_settings` · 0x80EB67CF（64 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 4 | primitive |  |
| +4 | 12 | CApiVector3 | 12 |
| +16 | 12 | CApiVector3 | 12 |
| +28 | 12 | CApiVector3 | 12 |
| +40 | 12 | CApiVector3 | 12 |
| +52 | 12 | CApiVector3 | 12 |

## `planet_data` · LevelGenerationPlanetData（632 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 8 | primitive |  |
| +8 | 4 | primitive |  |
| +12 | 4 | primitive |  |
| +16 | 4 | primitive |  |
| +20 | 4 | primitive |  |
| +24 | 4 | primitive |  |
| +32 | 8 | primitive |  |
| +40 | 8 | primitive |  |
| +48 | 8 | primitive |  |
| +56 | 16 | OperationTag |  |
| +72 | 16 | ResourceOverride | 24 |
| +88 | 8 | primitive |  |
| +96 | 40 | LevelGenerationRegion | 40 |
| +136 | 40 | LevelGenerationRegion | 40 |
| +176 | 112 | LevelGenerationPaletteGroup | 112 |
| +288 | 112 | LevelGenerationPaletteGroup | 112 |
| +400 | 8 | primitive |  |
| +408 | 8 | primitive |  |
| +416 | 1 | 0x12FDF387 |  |
| +424 | 16 | primitive |  |
| +440 | 4 | PlanetType |  |
| +444 | 4 | primitive |  |
| +448 | 16 | NatureLocationTag |  |
| +464 | 4 | primitive |  |
| +472 | 8 | primitive |  |
| +480 | 8 | primitive |  |
| +488 | 8 | primitive |  |
| +496 | 8 | primitive |  |
| +504 | 8 | primitive |  |
| +512 | 16 | primitive |  |
| +528 | 16 | SampleType |  |
| +544 | 4 | primitive |  |
| +548 | 4 | primitive |  |
| +552 | 8 | primitive |  |
| +560 | 8 | primitive |  |
| +568 | 16 | 0x62FECBF9 | 8 |
| +584 | 8 | primitive |  |
| +592 | 8 | primitive |  |
| +600 | 8 | primitive |  |
| +608 | 8 | primitive |  |
| +616 | 8 | primitive |  |
| +624 | 4 | primitive |  |

## `planet_override_settings` · PlanetOverrides（40 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 8 | primitive |  |
| +8 | 4 | primitive |  |
| +16 | 8 | primitive |  |
| +24 | 16 | ResourceOverride | 24 |

## `planet_region_settings` · PlanetRegionSettings（128 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 8 | primitive |  |
| +8 | 4 | primitive |  |
| +12 | 4 | primitive |  |
| +16 | 8 | primitive |  |
| +24 | 4 | RaceType |  |
| +32 | 16 | OperationTag |  |
| +48 | 4 | primitive |  |
| +52 | 4 | primitive |  |
| +56 | 4 | OperationType |  |
| +64 | 16 | primitive |  |
| +80 | 4 | 0xA1CDD14D |  |
| +88 | 16 | primitive |  |
| +104 | 16 | 0xB1185137 |  |
| +120 | 4 | primitive |  |

## `planet_territory_graphs` · SavedPlanetTerritoryGraph（56 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 4 | primitive |  |
| +8 | 16 | TerritoryCell | 136 |
| +24 | 4 | primitive |  |
| +32 | 16 | TerritoryEdge | 48 |
| +48 | 4 | primitive |  |

## `planet_types_settings` · SolarSystemObjectType（24 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 8 | primitive |  |
| +8 | 16 | SolarSystemObjectTypeSettings | 96 |

## `policy_settings` · PolicySettings（32 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 16 | PolicySetting | 16 |
| +16 | 16 | PolicyUnlockedWeaponList | 24 |

## `projectile_settings` · ProjectileInfo（272 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 4 | ProjectileType |  |
| +4 | 4 | primitive |  |
| +8 | 4 | primitive |  |
| +12 | 4 | primitive |  |
| +16 | 8 | primitive |  |
| +24 | 4 | primitive |  |
| +28 | 4 | primitive |  |
| +32 | 4 | primitive |  |
| +36 | 4 | primitive |  |
| +40 | 4 | primitive |  |
| +44 | 4 | primitive |  |
| +48 | 4 | primitive |  |
| +52 | 4 | primitive |  |
| +56 | 4 | primitive |  |
| +60 | 4 | DamageInfoType |  |
| +64 | 4 | primitive |  |
| +68 | 4 | primitive |  |
| +72 | 8 | primitive |  |
| +80 | 8 | primitive |  |
| +88 | 4 | primitive |  |
| +96 | 8 | primitive |  |
| +104 | 8 | primitive |  |
| +112 | 8 | primitive |  |
| +120 | 8 | primitive |  |
| +128 | 8 | primitive |  |
| +136 | 4 | primitive |  |
| +140 | 1 | primitive |  |
| +144 | 4 | ExplosionType |  |
| +148 | 4 | primitive |  |
| +152 | 4 | primitive |  |
| +156 | 4 | ExplosionType |  |
| +160 | 4 | primitive |  |
| +164 | 4 | primitive |  |
| +168 | 4 | primitive |  |
| +172 | 4 | SurfaceImpactType |  |
| +176 | 4 | SurfaceImpactType |  |
| +180 | 4 | primitive |  |
| +184 | 4 | primitive |  |
| +188 | 4 | primitive |  |
| +192 | 4 | primitive |  |
| +196 | 4 | primitive |  |
| +200 | 4 | primitive |  |
| +204 | 4 | primitive |  |
| +208 | 4 | primitive |  |
| +212 | 4 | primitive |  |
| +216 | 4 | primitive |  |
| +220 | 4 | primitive |  |
| +224 | 4 | primitive |  |
| +228 | 1 | primitive |  |
| +232 | 4 | ProjectileStatusEffectVolumeTemplate |  |
| +236 | 4 | HitEffectDamageType |  |
| +240 | 4 | FireTemplate |  |
| +244 | 2 | primitive |  |
| +244 | 2 | primitive |  |
| +244 | 2 | primitive |  |
| +244 | 2 | primitive |  |
| +244 | 2 | primitive |  |
| +244 | 2 | primitive |  |
| +244 | 2 | primitive |  |
| +244 | 2 | primitive |  |
| +244 | 2 | primitive |  |
| +244 | 2 | primitive |  |
| +244 | 2 | primitive |  |
| +244 | 2 | primitive |  |
| +244 | 2 | primitive |  |
| +244 | 2 | primitive |  |
| +248 | 4 | RaycastTemplate |  |
| +252 | 4 | primitive |  |
| +256 | 1 | primitive |  |
| +256 | 1 | primitive |  |
| +260 | 12 | CApiVector3 | 12 |

## `region_settings` · GenerationRegionSettings（45264 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 8 | primitive |  |
| +8 | 4 | EnvironmentalEffectType |  |
| +12 | 4 | primitive |  |
| +16 | 4 | primitive |  |
| +20 | 4 | primitive |  |
| +24 | 4 | primitive |  |
| +28 | 4 | primitive |  |
| +32 | 4 | primitive |  |
| +36 | 1 | primitive |  |
| +40 | 4 | primitive |  |
| +44 | 1 | primitive |  |
| +45 | 1 | 0x39B11431 |  |
| +46 | 1 | primitive |  |
| +48 | 4 | primitive |  |
| +52 | 4 | primitive |  |
| +56 | 4 | primitive |  |
| +60 | 4 | primitive |  |
| +64 | 4 | primitive |  |
| +68 | 4 | primitive |  |
| +72 | 4 | primitive |  |
| +76 | 4 | primitive |  |
| +80 | 4 | primitive |  |
| +84 | 4 | primitive |  |
| +88 | 4 | primitive |  |
| +92 | 4 | primitive |  |
| +96 | 4 | primitive |  |
| +100 | 1 | primitive |  |
| +100 | 1 | primitive |  |
| +104 | 36 | primitive |  |
| +140 | 224 | LevelGenerationSubRegionSpecialSettings | 28 |
| +368 | 216 | RouteSettingReference | 24 |
| +584 | 1728 | SubRegionSettings | 72 |
| +2312 | 4 | primitive |  |
| +2316 | 4 | primitive |  |
| +2320 | 684 | 0x4D699EB3 | 684 |
| +3004 | 4 | primitive |  |
| +3008 | 4 | primitive |  |
| +3016 | 41200 | 0xC4158B6A | 4120 |
| +44216 | 1 | GenerationVariationType |  |
| +44220 | 1024 | SubRegionSettingsOverride | 32 |
| +45244 | 4 | primitive |  |
| +45248 | 1 | primitive |  |
| +45249 | 1 | primitive |  |
| +45250 | 1 | primitive |  |
| +45252 | 4 | primitive |  |
| +45256 | 4 | primitive |  |
| +45260 | 4 | primitive |  |

## `region_settings` · GenerationRegionGroup（64 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 8 | primitive |  |
| +8 | 4 | primitive |  |
| +16 | 8 | primitive |  |
| +24 | 8 | primitive |  |
| +32 | 4 | primitive |  |
| +36 | 12 | CApiVector3 | 12 |
| +48 | 16 | GenerationRegionVariantList | 48 |

## `route_settings` · RouteSettings（112 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 4 | primitive |  |
| +8 | 104 | StampGroup | 104 |

## `satellite_groups` · LevelGenerationSatelliteGroup（24 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 4 | primitive |  |
| +8 | 16 | LevelGenerationSatellite | 488 |

## `scenario_settings` · ScenarioSettings（48 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 8 | primitive |  |
| +8 | 8 | primitive |  |
| +16 | 8 | primitive |  |
| +24 | 8 | primitive |  |
| +32 | 16 | ScenarioSetting | 48 |

## `sky_settings` · SkySettings（24 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 8 | primitive |  |
| +8 | 16 | SkySetting | 264 |

## `solar_system_settings` · SolarSystemSettings（24 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 8 | primitive |  |
| +8 | 16 | SolarSystemSetting | 280 |

## `stamp_settings` · StampHashEntry（112 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 8 | primitive |  |
| +8 | 104 | Stamp | 104 |

## `status_effect_settings` · StatusEffectInfo（160 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 4 | StatusEffectType |  |
| +8 | 8 | primitive |  |
| +16 | 4 | StatusEffectShaderVariablePreset |  |
| +24 | 8 | primitive |  |
| +32 | 4 | primitive |  |
| +36 | 4 | primitive |  |
| +40 | 4 | primitive |  |
| +44 | 4 | DamageInfoType |  |
| +48 | 1 | primitive |  |
| +56 | 8 | primitive |  |
| +64 | 4 | primitive |  |
| +68 | 4 | primitive |  |
| +72 | 4 | primitive |  |
| +76 | 4 | primitive |  |
| +80 | 4 | primitive |  |
| +84 | 4 | primitive |  |
| +88 | 4 | primitive |  |
| +92 | 4 | primitive |  |
| +96 | 4 | primitive |  |
| +100 | 4 | primitive |  |
| +104 | 1 | primitive |  |
| +104 | 1 | primitive |  |
| +104 | 1 | primitive |  |
| +104 | 1 | primitive |  |
| +112 | 16 | 0x17B9083A | 8 |
| +128 | 4 | primitive |  |
| +132 | 4 | primitive |  |
| +136 | 1 | primitive |  |
| +140 | 4 | primitive |  |
| +144 | 16 | 0x9DDD1BE2 | 24 |

## `status_effect_settings` · StatusEffectTemplate（40 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 4 | StatusEffectTemplateType |  |
| +4 | 32 | StatusEffectContinuousEffect | 8 |
| +36 | 1 | primitive |  |

## `stratagem_settings` · StratagemInfo（392 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 4 | StratagemType |  |
| +4 | 4 | primitive |  |
| +8 | 4 | primitive |  |
| +16 | 8 | primitive |  |
| +24 | 4 | primitive |  |
| +28 | 4 | primitive |  |
| +32 | 4 | primitive |  |
| +36 | 4 | primitive |  |
| +40 | 4 | primitive |  |
| +44 | 4 | StratagemCategoryType |  |
| +48 | 16 | StratagemButtonDirection |  |
| +64 | 4 | primitive |  |
| +68 | 4 | primitive |  |
| +72 | 4 | primitive |  |
| +76 | 4 | primitive |  |
| +80 | 4 | primitive |  |
| +84 | 4 | primitive |  |
| +88 | 4 | primitive |  |
| +92 | 4 | primitive |  |
| +96 | 4 | StratagemOriginType |  |
| +100 | 4 | StratagemCallInType |  |
| +104 | 2 | StratagemCallInLogic | 2 |
| +108 | 4 | StratagemObjectiveDropRequirement |  |
| +112 | 1 | primitive |  |
| +112 | 1 | primitive |  |
| +120 | 8 | primitive |  |
| +128 | 1 | primitive |  |
| +132 | 4 | StratagemCooldownType |  |
| +136 | 16 | primitive |  |
| +152 | 8 | primitive |  |
| +160 | 8 | primitive |  |
| +168 | 4 | StratagemHUDType |  |
| +172 | 4 | primitive |  |
| +176 | 1 | primitive |  |
| +180 | 4 | StratagemType |  |
| +184 | 4 | StratagemType |  |
| +188 | 4 | primitive |  |
| +192 | 1 | primitive |  |
| +196 | 4 | StratagemBeaconColor |  |
| +200 | 1 | primitive |  |
| +204 | 4 | primitive |  |
| +208 | 4 | primitive |  |
| +212 | 4 | primitive |  |
| +216 | 4 | primitive |  |
| +224 | 8 | primitive |  |
| +232 | 4 | primitive |  |
| +236 | 4 | primitive |  |
| +240 | 1 | primitive |  |
| +248 | 8 | StratagemInfoFlag | 8 |
| +256 | 4 | primitive |  |
| +260 | 4 | StratagemType |  |
| +264 | 1 | StratagemCustomizationTypeInfo | 1 |
| +272 | 16 | 0xB6CAFF2E | 32 |
| +288 | 1 | primitive |  |
| +288 | 1 | primitive |  |
| +292 | 4 | primitive |  |
| +296 | 16 | CApiVector3 | 12 |
| +312 | 16 | primitive |  |
| +328 | 16 | primitive |  |
| +344 | 16 | primitive |  |
| +360 | 1 | primitive |  |
| +360 | 1 | primitive |  |
| +364 | 4 | UnitCustomizationCollectionType |  |
| +368 | 16 | 0xB24E0C4B | 16 |
| +384 | 4 | 0x6011FA2B |  |

## `stratagem_upgrade_settings` · StratagemCustomizationInfo（64 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 8 | primitive |  |
| +8 | 4 | primitive |  |
| +12 | 4 | primitive |  |
| +16 | 4 | primitive |  |
| +20 | 4 | primitive |  |
| +24 | 8 | primitive |  |
| +32 | 4 | StratagemCustomizationType |  |
| +36 | 4 | primitive |  |
| +40 | 4 | primitive |  |
| +44 | 4 | primitive |  |
| +48 | 4 | primitive |  |
| +56 | 8 | primitive |  |

## `surface_effect_settings` · SurfaceEffectInfo（40 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 4 | SurfaceMaterialType |  |
| +4 | 4 | SurfaceImpactType |  |
| +8 | 8 | primitive |  |
| +16 | 8 | primitive |  |
| +24 | 4 | primitive |  |
| +28 | 4 | primitive |  |
| +32 | 1 | primitive |  |
| +32 | 1 | primitive |  |

## `unit_customization_settings` · UnitCustomizationSettings（64 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 4 | primitive |  |
| +4 | 4 | UnitCustomizationCollectionType |  |
| +8 | 4 | UnitCustomizationCollectionType |  |
| +12 | 4 | primitive |  |
| +16 | 4 | primitive |  |
| +20 | 4 | UnitCustomizationCollectionCategoryType |  |
| +24 | 16 | UnitCustomizationSetting | 56 |
| +40 | 12 | CApiVector3 | 12 |
| +52 | 12 | CApiVector3 | 12 |

## `unit_effect_settings` · UnitEffectSetting（112 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 8 | primitive |  |
| +8 | 4 | UnitEffectOrphanStrategy |  |
| +16 | 16 | EffectSetting | 48 |
| +32 | 16 | UnitSound | 8 |
| +48 | 16 | UnitNodeScale | 16 |
| +64 | 16 | UnitSound | 8 |
| +80 | 16 | UnitSound | 8 |
| +96 | 16 | WeightedEffectSetting | 56 |

## `video_flow_settings` · VideoFlowSettings（32 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 16 | VideoSegment | 112 |
| +16 | 16 | VideoSegment | 112 |

## `video_ui_settings` · VideoUIElement（120 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 4 | primitive |  |
| +4 | 4 | primitive |  |
| +8 | 4 | FontType |  |
| +12 | 4 | primitive |  |
| +16 | 12 | CApiVector3 | 12 |
| +28 | 4 | primitive |  |
| +32 | 4 | primitive |  |
| +40 | 8 | primitive |  |
| +48 | 4 | primitive |  |
| +52 | 4 | primitive |  |
| +56 | 4 | primitive |  |
| +60 | 4 | primitive |  |
| +64 | 4 | primitive |  |
| +68 | 4 | primitive |  |
| +72 | 4 | primitive |  |
| +76 | 4 | primitive |  |
| +80 | 4 | primitive |  |
| +84 | 4 | primitive |  |
| +88 | 4 | primitive |  |
| +92 | 4 | primitive |  |
| +96 | 4 | primitive |  |
| +100 | 4 | primitive |  |
| +104 | 4 | primitive |  |
| +108 | 4 | primitive |  |
| +112 | 4 | primitive |  |
| +116 | 4 | primitive |  |

## `weapon_customization_settings` · WeaponCustomizableItem（88 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 8 | primitive |  |
| +8 | 4 | primitive |  |
| +12 | 4 | primitive |  |
| +16 | 4 | primitive |  |
| +20 | 4 | primitive |  |
| +24 | 4 | primitive |  |
| +32 | 8 | primitive |  |
| +40 | 8 | primitive |  |
| +48 | 16 | WeaponCustomizationSlot |  |
| +64 | 16 | CApiVector3 | 12 |
| +80 | 4 | WeaponCustomizationSortGroups |  |

## `weather_color_set_settings` · WeatherColorSet（196 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 4 | primitive |  |
| +4 | 12 | CApiVector3 | 12 |
| +16 | 12 | CApiVector3 | 12 |
| +28 | 12 | CApiVector3 | 12 |
| +40 | 12 | CApiVector3 | 12 |
| +52 | 12 | CApiVector3 | 12 |
| +64 | 12 | CApiVector3 | 12 |
| +76 | 12 | CApiVector3 | 12 |
| +88 | 12 | CApiVector3 | 12 |
| +100 | 12 | CApiVector3 | 12 |
| +112 | 12 | CApiVector3 | 12 |
| +124 | 12 | CApiVector3 | 12 |
| +136 | 12 | CApiVector3 | 12 |
| +148 | 12 | CApiVector3 | 12 |
| +160 | 12 | CApiVector3 | 12 |
| +172 | 12 | CApiVector3 | 12 |
| +184 | 12 | CApiVector3 | 12 |

## `weather_settings` · WeatherSettings（656 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 8 | primitive |  |
| +8 | 8 | primitive |  |
| +16 | 1 | primitive |  |
| +20 | 4 | WeatherType |  |
| +24 | 4 | EnvironmentalEffectType |  |
| +28 | 1 | primitive |  |
| +29 | 1 | primitive |  |
| +32 | 8 | primitive |  |
| +40 | 4 | primitive |  |
| +44 | 4 | primitive |  |
| +48 | 4 | primitive |  |
| +52 | 4 | primitive |  |
| +56 | 4 | primitive |  |
| +60 | 4 | primitive |  |
| +64 | 8 | CApiVector2 | 8 |
| +72 | 4 | primitive |  |
| +76 | 4 | primitive |  |
| +80 | 4 | primitive |  |
| +84 | 4 | primitive |  |
| +88 | 4 | primitive |  |
| +96 | 8 | primitive |  |
| +104 | 4 | primitive |  |
| +112 | 8 | primitive |  |
| +120 | 4 | primitive |  |
| +124 | 8 | CApiVector2 | 8 |
| +132 | 4 | primitive |  |
| +136 | 4 | primitive |  |
| +140 | 4 | primitive |  |
| +144 | 4 | primitive |  |
| +148 | 4 | primitive |  |
| +152 | 4 | primitive |  |
| +156 | 4 | primitive |  |
| +160 | 4 | primitive |  |
| +164 | 4 | primitive |  |
| +168 | 4 | primitive |  |
| +172 | 4 | primitive |  |
| +176 | 4 | primitive |  |
| +180 | 4 | primitive |  |
| +184 | 4 | primitive |  |
| +188 | 4 | primitive |  |
| +192 | 4 | primitive |  |
| +196 | 4 | primitive |  |
| +200 | 4 | primitive |  |
| +204 | 4 | primitive |  |
| +208 | 4 | primitive |  |
| +212 | 4 | primitive |  |
| +216 | 4 | primitive |  |
| +220 | 4 | primitive |  |
| +224 | 4 | primitive |  |
| +228 | 4 | primitive |  |
| +232 | 4 | primitive |  |
| +236 | 4 | primitive |  |
| +240 | 2 | primitive |  |
| +244 | 4 | primitive |  |
| +248 | 4 | primitive |  |
| +252 | 4 | primitive |  |
| +256 | 4 | primitive |  |
| +260 | 4 | primitive |  |
| +264 | 4 | primitive |  |
| +268 | 4 | primitive |  |
| +272 | 4 | primitive |  |
| +276 | 4 | primitive |  |
| +280 | 4 | primitive |  |
| +284 | 4 | primitive |  |
| +288 | 4 | primitive |  |
| +292 | 4 | primitive |  |
| +296 | 4 | primitive |  |
| +300 | 4 | primitive |  |
| +304 | 4 | primitive |  |
| +308 | 4 | primitive |  |
| +312 | 4 | primitive |  |
| +316 | 4 | primitive |  |
| +320 | 4 | primitive |  |
| +328 | 16 | CameraEffect | 80 |
| +344 | 16 | DistantWeatherEffects | 16 |
| +360 | 4 | primitive |  |
| +364 | 8 | CApiVector2 | 8 |
| +372 | 12 | CApiVector3 | 12 |
| +384 | 4 | primitive |  |
| +388 | 8 | CApiVector2 | 8 |
| +396 | 4 | primitive |  |
| +400 | 1 | BanterEventType |  |
| +404 | 4 | primitive |  |
| +408 | 4 | primitive |  |
| +416 | 16 | 0x34F2F276 | 24 |
| +432 | 4 | primitive |  |
| +436 | 4 | primitive |  |
| +440 | 4 | primitive |  |
| +444 | 4 | primitive |  |
| +448 | 196 | WeatherColorSet | 196 |
| +644 | 4 | StatusEffectTemplateType |  |
| +648 | 1 | primitive |  |
| +648 | 1 | primitive |  |
| +652 | 4 | DangerWarningType |  |

## `zone_data` · ZoneSettings（1064 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 16 | ZoneTag |  |
| +16 | 16 | StampGroup | 104 |
| +32 | 16 | ShaderProperties | 24 |
| +48 | 16 | ShaderProperties | 24 |
| +64 | 16 | FogVolumeShaderProperties | 24 |
| +80 | 16 | ShaderProperties | 24 |
| +96 | 16 | ShaderProperties | 24 |
| +112 | 16 | ShaderProperties | 24 |
| +128 | 16 | ShaderProperties | 24 |
| +144 | 4 | primitive |  |
| +148 | 12 | CApiVector3 | 12 |
| +160 | 1 | MinimapTerrainType |  |
| +168 | 8 | primitive |  |
| +176 | 16 | 0x0089AB61 | 8 |
| +192 | 16 | CameraEffect | 80 |
| +208 | 8 | WindNoiseSettings | 8 |
| +216 | 8 | primitive |  |
| +224 | 4 | primitive |  |
| +228 | 4 | primitive |  |
| +232 | 4 | primitive |  |
| +236 | 4 | primitive |  |
| +240 | 16 | primitive |  |
| +256 | 4 | primitive |  |
| +264 | 8 | primitive |  |
| +272 | 4 | primitive |  |
| +280 | 24 | QuakeEffectSettings | 24 |
| +304 | 1 | ZoneMusicType |  |
| +305 | 1 | BanterEventType |  |
| +308 | 4 | primitive |  |
| +312 | 40 | MinimapScatterSet | 40 |
| +352 | 4 | primitive |  |
| +356 | 4 | primitive |  |
| +360 | 4 | primitive |  |
| +364 | 4 | primitive |  |
| +368 | 1 | primitive |  |
| +368 | 1 | primitive |  |
| +368 | 1 | primitive |  |
| +368 | 1 | primitive |  |
| +368 | 1 | primitive |  |
| +368 | 1 | primitive |  |
| +372 | 4 | PatrolSetting |  |
| +376 | 4 | primitive |  |
| +380 | 4 | primitive |  |
| +384 | 4 | primitive |  |
| +388 | 4 | primitive |  |
| +392 | 4 | primitive |  |
| +396 | 4 | primitive |  |
| +400 | 4 | primitive |  |
| +404 | 4 | primitive |  |
| +408 | 4 | primitive |  |
| +412 | 4 | primitive |  |
| +416 | 4 | primitive |  |
| +420 | 1 | primitive |  |
| +421 | 1 | primitive |  |
| +424 | 4 | CityPlacementHeuristic |  |
| +428 | 4 | 0xBAC19D46 |  |
| +432 | 4 | primitive |  |
| +436 | 4 | primitive |  |
| +440 | 4 | primitive |  |
| +444 | 24 | CApiVector2 | 8 |
| +468 | 24 | CApiVector2 | 8 |
| +492 | 24 | CApiVector2 | 8 |
| +516 | 4 | primitive |  |
| +520 | 4 | primitive |  |
| +524 | 4 | primitive |  |
| +528 | 4 | primitive |  |
| +532 | 4 | LocationFlag |  |
| +536 | 8 | primitive |  |
| +544 | 8 | primitive |  |
| +552 | 4 | primitive |  |
| +556 | 4 | primitive |  |
| +560 | 4 | primitive |  |
| +568 | 8 | primitive |  |
| +576 | 8 | primitive |  |
| +584 | 8 | primitive |  |
| +592 | 8 | primitive |  |
| +600 | 4 | primitive |  |
| +604 | 4 | primitive |  |
| +608 | 4 | primitive |  |
| +612 | 4 | primitive |  |
| +616 | 4 | primitive |  |
| +620 | 4 | primitive |  |
| +624 | 8 | primitive |  |
| +632 | 4 | primitive |  |
| +636 | 4 | primitive |  |
| +640 | 4 | primitive |  |
| +648 | 8 | primitive |  |
| +656 | 4 | primitive |  |
| +660 | 4 | primitive |  |
| +664 | 4 | primitive |  |
| +668 | 4 | primitive |  |
| +672 | 4 | primitive |  |
| +676 | 4 | primitive |  |
| +680 | 4 | primitive |  |
| +684 | 4 | primitive |  |
| +688 | 4 | primitive |  |
| +696 | 8 | primitive |  |
| +704 | 8 | primitive |  |
| +712 | 4 | primitive |  |
| +716 | 4 | primitive |  |
| +720 | 184 | BoundaryWallSettings | 184 |
| +904 | 120 | 0x46B8CBC2 | 120 |
| +1024 | 4 | LevelGenerationTag |  |
| +1028 | 4 | primitive |  |
| +1032 | 1 | primitive |  |
| +1032 | 1 | primitive |  |
| +1040 | 8 | primitive |  |
| +1048 | 8 | primitive |  |
| +1056 | 4 | primitive |  |

# `generated_entities` 的组件块（277 个）

> 块名 → 行内元素类型。**行步长变了就说明字段偏移要重取**，逐组件跨 build 的步长差分见 `refs/component-geometry-diff.json`。

## 0x295933BE → 0xE2582184（32 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 32 | primitive |  |

## 0x2CDEC6D5 → 0xF579C11B（100 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 4 | primitive |  |
| +4 | 96 | 0xA37022D5 | 12 |

## 0x3A242F14 → 0x9FAEE1DA（16 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 4 | ProjectileType |  |
| +4 | 4 | AbilityId |  |
| +8 | 4 | 0xAA3D4C78 |  |
| +12 | 4 | primitive |  |

## 0x430CA328 → 0x29786BEE（16 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 8 | primitive |  |
| +8 | 4 | primitive |  |

## 0x5977FCD0 → 0xEF293196（88 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 4 | primitive |  |
| +4 | 4 | primitive |  |
| +8 | 40 | primitive |  |
| +48 | 8 | CApiVector2 | 8 |
| +56 | 8 | CApiVector2 | 8 |
| +64 | 4 | primitive |  |
| +68 | 4 | primitive |  |
| +72 | 1 | primitive |  |
| +73 | 1 | primitive |  |
| +76 | 4 | primitive |  |
| +80 | 8 | primitive |  |

## 0x65AC9C45 → 0x7F565E8B（72 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 40 | primitive |  |
| +40 | 8 | primitive |  |
| +48 | 4 | primitive |  |
| +52 | 4 | primitive |  |
| +56 | 4 | primitive |  |
| +60 | 4 | primitive |  |
| +64 | 4 | primitive |  |

## 0x6A773559 → 0xE7B78D9F（96 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 44 | 0xE2A81368 | 44 |
| +44 | 8 | 0xA016D925 | 8 |
| +52 | 40 | primitive |  |
| +92 | 4 | primitive |  |

## 0x88630F9F → 0x3C3534E5（12 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 4 | primitive |  |
| +4 | 1 | primitive |  |
| +8 | 4 | primitive |  |

## 0xA43A4273 → 0x7FDC1DB9（4 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 4 | primitive |  |

## 0xCE728CA9 → 0x298BBCEF（96 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 4 | primitive |  |
| +4 | 4 | primitive |  |
| +8 | 1 | primitive |  |
| +12 | 4 | primitive |  |
| +16 | 4 | primitive |  |
| +20 | 4 | primitive |  |
| +24 | 12 | CApiVector3 | 12 |
| +40 | 8 | primitive |  |
| +48 | 8 | primitive |  |
| +56 | 8 | primitive |  |
| +64 | 8 | primitive |  |
| +72 | 4 | primitive |  |
| +76 | 1 | primitive |  |
| +80 | 4 | primitive |  |
| +84 | 1 | primitive |  |
| +88 | 4 | primitive |  |

## 0xD74E6E1A → 0x08768DE0（96 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 20 | primitive |  |
| +20 | 20 | primitive |  |
| +40 | 8 | primitive |  |
| +48 | 8 | primitive |  |
| +56 | 8 | primitive |  |
| +64 | 8 | primitive |  |
| +72 | 8 | primitive |  |
| +80 | 8 | primitive |  |
| +88 | 8 | primitive |  |

## 0xDE5E42AA → 0xAE329A70（64 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 64 | primitive |  |

## 0xE3F485C7 → 0xE371D70D（112 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 4 | primitive |  |
| +4 | 4 | primitive |  |
| +8 | 4 | primitive |  |
| +12 | 4 | primitive |  |
| +16 | 40 | primitive |  |
| +56 | 40 | primitive |  |
| +96 | 1 | primitive |  |
| +100 | 4 | primitive |  |
| +104 | 8 | primitive |  |

## 0xF087811C → 0x666A6FE2（48 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 4 | primitive |  |
| +4 | 4 | primitive |  |
| +8 | 40 | primitive |  |

## 0xF34610E9 → 0x12C7212F（4 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 4 | 0x08DE3ACE |  |

## 0xF57457DA → 0x32AD97A0（8256 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 8256 | 0x11B3BF52 | 1032 |

## AbilityComponentData → AbilityComponent（32 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 32 | SpawnAbility | 8 |

## AbilityWeaponComponentData → AbilityWeaponComponent（88 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 80 | AbilitySettings | 40 |
| +80 | 4 | primitive |  |
| +84 | 4 | AbilityId |  |

## AiCharacterComponentData → AiCharacterComponent（80 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 4 | primitive |  |
| +4 | 4 | primitive |  |
| +8 | 4 | primitive |  |
| +12 | 4 | primitive |  |
| +16 | 4 | primitive |  |
| +20 | 4 | primitive |  |
| +24 | 1 | primitive |  |
| +25 | 1 | primitive |  |
| +26 | 1 | primitive |  |
| +28 | 32 | AiSteeringProperties | 32 |
| +60 | 12 | AiSensorAABB | 12 |
| +72 | 4 | AiCharacterMode |  |
| +76 | 1 | primitive |  |

## AiCoverComponentData → AiCoverComponent（1 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 1 | primitive |  |

## AiEnemyComponentData → AiEnemyComponent（744 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 36 | AiEnemyGuardSettings | 36 |
| +36 | 24 | AiEnemyPatrolSettings | 24 |
| +60 | 40 | AiEnemyInvestigateSettings | 40 |
| +100 | 144 | AiEnemyCombatSettings | 144 |
| +244 | 32 | AiEnemyRetreatSettings | 32 |
| +276 | 44 | AiEnemyChargeSettings | 44 |
| +320 | 52 | AiEnemyFollowCurveSettings | 52 |
| +372 | 16 | 0x4363C737 | 16 |
| +388 | 4 | AbilityId |  |
| +392 | 4 | AbilityId |  |
| +396 | 4 | AbilityId |  |
| +400 | 4 | AbilityId |  |
| +404 | 64 | AiEnemyBarks | 64 |
| +468 | 16 | AiEnemyFlankSettings | 16 |
| +484 | 8 | AiEnemyPlantedSettings | 8 |
| +492 | 20 | AiEnemyCloakSettings | 20 |
| +512 | 24 | AiEnemyObstacleAbilities | 24 |
| +536 | 4 | primitive |  |
| +540 | 76 | AiEnemyVOIdleSettings | 76 |
| +616 | 4 | primitive |  |
| +620 | 4 | 0xCF100772 |  |
| +624 | 4 | primitive |  |
| +628 | 4 | primitive |  |
| +632 | 4 | primitive |  |
| +636 | 4 | primitive |  |
| +640 | 4 | primitive |  |
| +644 | 4 | primitive |  |
| +648 | 4 | primitive |  |
| +652 | 4 | primitive |  |
| +656 | 4 | primitive |  |
| +660 | 4 | primitive |  |
| +664 | 4 | primitive |  |
| +668 | 4 | primitive |  |
| +672 | 1 | primitive |  |
| +673 | 1 | primitive |  |
| +674 | 1 | primitive |  |
| +675 | 1 | primitive |  |
| +676 | 1 | primitive |  |
| +677 | 1 | primitive |  |
| +680 | 4 | primitive |  |
| +684 | 4 | primitive |  |
| +688 | 4 | primitive |  |
| +692 | 1 | primitive |  |
| +696 | 4 | primitive |  |
| +700 | 4 | primitive |  |
| +704 | 4 | primitive |  |
| +708 | 4 | primitive |  |
| +712 | 1 | primitive |  |
| +713 | 1 | primitive |  |
| +714 | 1 | primitive |  |
| +716 | 4 | primitive |  |
| +720 | 4 | primitive |  |
| +724 | 4 | GroupSoundType |  |
| +728 | 1 | primitive |  |
| +732 | 4 | primitive |  |
| +736 | 4 | primitive |  |
| +740 | 4 | primitive |  |

## AiSpawnerComponentData → AiSpawnerComponent（196 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 4 | primitive |  |
| +4 | 4 | primitive |  |
| +8 | 4 | AiEnemyFlag |  |
| +12 | 4 | AbilityId |  |
| +16 | 4 | AbilityId |  |
| +20 | 4 | AbilityId |  |
| +24 | 4 | AbilityId |  |
| +28 | 4 | primitive |  |
| +32 | 4 | primitive |  |
| +36 | 80 | SpawnLane | 20 |
| +116 | 4 | primitive |  |
| +120 | 4 | primitive |  |
| +124 | 4 | primitive |  |
| +128 | 4 | primitive |  |
| +132 | 4 | primitive |  |
| +136 | 4 | primitive |  |
| +140 | 4 | primitive |  |
| +144 | 4 | primitive |  |
| +148 | 4 | primitive |  |
| +152 | 4 | primitive |  |
| +156 | 4 | primitive |  |
| +160 | 4 | primitive |  |
| +164 | 1 | primitive |  |
| +165 | 1 | primitive |  |
| +166 | 1 | primitive |  |
| +167 | 1 | primitive |  |
| +168 | 1 | primitive |  |
| +169 | 1 | primitive |  |
| +170 | 1 | primitive |  |
| +172 | 4 | AiJob |  |
| +176 | 12 | CApiVector3 | 12 |
| +188 | 4 | primitive |  |
| +192 | 1 | primitive |  |

## AiSquadBehaviorComponentData → AiSquadBehaviorComponent（4 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 4 | primitive |  |

## AiSquadComponentData → AiSquadComponent（112 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 1 | primitive |  |
| +4 | 4 | primitive |  |
| +8 | 4 | SquadType |  |
| +16 | 96 | AiSquadMembers | 16 |

## AiSquadMemberComponentData → AiSquadMemberComponent（12 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 4 | primitive |  |
| +4 | 4 | primitive |  |
| +8 | 1 | primitive |  |

## AirborneNavigationComponentData → AirborneNavigationComponent（140 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 24 | 0x06B82446 | 24 |
| +24 | 56 | 0x89793DA3 | 56 |
| +80 | 28 | 0x50871B8A | 28 |
| +108 | 32 | 0x9D77DC0B | 32 |

## AnimationComponentData → AnimationComponent（112 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 12 | AnimationMergeOptions | 12 |
| +12 | 96 | AnimationVariable | 12 |
| +108 | 1 | primitive |  |
| +109 | 1 | primitive |  |
| +110 | 1 | primitive |  |

## ArcWeaponComponentData → ArcWeaponComponent（80 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 4 | ArcType |  |
| +4 | 4 | primitive |  |
| +8 | 1 | primitive |  |
| +9 | 1 | primitive |  |
| +12 | 4 | primitive |  |
| +16 | 4 | primitive |  |
| +20 | 4 | primitive |  |
| +24 | 4 | primitive |  |
| +32 | 32 | WeaponCameraShakeInfo | 32 |
| +64 | 8 | primitive |  |
| +72 | 8 | primitive |  |

## AttachableComponentData → AttachableComponent（64 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 4 | primitive |  |
| +4 | 4 | primitive |  |
| +8 | 1 | primitive |  |
| +12 | 12 | CApiVector3 | 12 |
| +24 | 12 | CApiVector3 | 12 |
| +36 | 4 | primitive |  |
| +40 | 4 | primitive |  |
| +44 | 4 | primitive |  |
| +48 | 4 | primitive |  |
| +52 | 4 | primitive |  |
| +56 | 1 | primitive |  |
| +57 | 1 | primitive |  |
| +58 | 1 | primitive |  |
| +59 | 1 | primitive |  |
| +60 | 1 | primitive |  |
| +61 | 1 | primitive |  |

## AttackPatternComponentData → AttackPatternComponent（2176 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 2176 | AttackPatternSettings | 272 |

## AvatarComponentData → AvatarComponent（852 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 4 | AvatarInputSettings | 4 |
| +4 | 148 | MoveInfo | 148 |
| +152 | 56 | SteepSlopeMovementInfo | 56 |
| +208 | 24 | ActionSlideMovementInfo | 24 |
| +232 | 60 | ClimbInfo | 60 |
| +292 | 8 | ThrowInfo | 8 |
| +300 | 8 | ThrowInfo | 8 |
| +308 | 12 | DetectionInfo | 12 |
| +320 | 20 | AvatarWeatheringSettings | 20 |
| +340 | 416 | ExertionLevelInfo | 52 |
| +756 | 28 | ExertionVoParams | 28 |
| +784 | 4 | primitive |  |
| +788 | 4 | primitive |  |
| +792 | 4 | primitive |  |
| +796 | 4 | primitive |  |
| +800 | 4 | primitive |  |
| +804 | 4 | primitive |  |
| +808 | 4 | primitive |  |
| +812 | 4 | primitive |  |
| +816 | 4 | primitive |  |
| +820 | 4 | primitive |  |
| +824 | 4 | primitive |  |
| +828 | 4 | primitive |  |
| +832 | 4 | primitive |  |
| +836 | 4 | primitive |  |
| +840 | 4 | primitive |  |
| +844 | 4 | primitive |  |
| +848 | 4 | primitive |  |

## BackblastComponentData → BackblastComponent（64 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 4 | primitive |  |
| +4 | 4 | primitive |  |
| +8 | 4 | ExplosionType |  |
| +12 | 4 | SurfaceImpactType |  |
| +16 | 48 | EffectSetting | 48 |

## BackpackComponentData → BackpackComponent（1 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 1 | primitive |  |

## BeamWeaponComponentData → BeamWeaponComponent（120 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 4 | BeamType |  |
| +4 | 8 | CApiVector2 | 8 |
| +12 | 4 | primitive |  |
| +16 | 16 | WeaponHeatBuildup | 16 |
| +32 | 1 | primitive |  |
| +36 | 8 | CApiVector2 | 8 |
| +44 | 4 | primitive |  |
| +48 | 4 | primitive |  |
| +52 | 4 | primitive |  |
| +56 | 4 | primitive |  |
| +60 | 4 | primitive |  |
| +64 | 8 | primitive |  |
| +72 | 4 | primitive |  |
| +76 | 4 | primitive |  |
| +80 | 4 | primitive |  |
| +84 | 4 | primitive |  |
| +88 | 4 | primitive |  |
| +92 | 4 | primitive |  |
| +96 | 4 | primitive |  |
| +100 | 4 | BeamFireMode |  |
| +104 | 4 | primitive |  |
| +108 | 4 | primitive |  |
| +112 | 4 | primitive |  |
| +116 | 4 | primitive |  |

## BehaviorComponentData → BehaviorComponent（12 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 4 | BehaviorId |  |
| +4 | 4 | primitive |  |
| +8 | 4 | TaskUser |  |

## BoidsComponentData → BoidsComponent（152 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 4 | primitive |  |
| +4 | 4 | primitive |  |
| +8 | 4 | primitive |  |
| +12 | 4 | primitive |  |
| +16 | 4 | primitive |  |
| +20 | 4 | primitive |  |
| +24 | 4 | primitive |  |
| +28 | 4 | primitive |  |
| +32 | 4 | primitive |  |
| +36 | 4 | primitive |  |
| +40 | 4 | primitive |  |
| +44 | 4 | primitive |  |
| +48 | 4 | primitive |  |
| +52 | 4 | primitive |  |
| +56 | 4 | primitive |  |
| +60 | 4 | primitive |  |
| +64 | 4 | primitive |  |
| +68 | 4 | primitive |  |
| +72 | 4 | primitive |  |
| +76 | 4 | primitive |  |
| +80 | 4 | primitive |  |
| +84 | 4 | primitive |  |
| +88 | 4 | primitive |  |
| +92 | 4 | primitive |  |
| +96 | 1 | primitive |  |
| +97 | 1 | primitive |  |
| +98 | 1 | primitive |  |
| +99 | 1 | primitive |  |
| +100 | 1 | primitive |  |
| +101 | 1 | primitive |  |
| +104 | 4 | primitive |  |
| +108 | 4 | primitive |  |
| +112 | 4 | primitive |  |
| +116 | 4 | primitive |  |
| +120 | 4 | primitive |  |
| +124 | 1 | primitive |  |
| +125 | 1 | primitive |  |
| +128 | 4 | primitive |  |
| +132 | 4 | primitive |  |
| +136 | 4 | primitive |  |
| +140 | 1 | primitive |  |
| +144 | 4 | primitive |  |
| +148 | 4 | primitive |  |

## BombardmentComponentData → BombardmentComponent（216 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 4 | primitive |  |
| +4 | 4 | primitive |  |
| +8 | 4 | primitive |  |
| +12 | 4 | primitive |  |
| +16 | 4 | primitive |  |
| +20 | 4 | primitive |  |
| +24 | 4 | primitive |  |
| +28 | 4 | primitive |  |
| +32 | 4 | primitive |  |
| +36 | 4 | primitive |  |
| +40 | 4 | primitive |  |
| +44 | 4 | primitive |  |
| +48 | 12 | CApiVector3 | 12 |
| +60 | 1 | primitive |  |
| +61 | 1 | primitive |  |
| +64 | 32 | ProjectileType |  |
| +96 | 4 | primitive |  |
| +104 | 8 | primitive |  |
| +112 | 8 | primitive |  |
| +120 | 4 | primitive |  |
| +124 | 1 | primitive |  |
| +128 | 4 | primitive |  |
| +132 | 4 | primitive |  |
| +136 | 4 | primitive |  |
| +140 | 4 | primitive |  |
| +144 | 4 | primitive |  |
| +148 | 4 | primitive |  |
| +152 | 4 | primitive |  |
| +160 | 16 | Tag |  |
| +176 | 4 | primitive |  |
| +180 | 4 | primitive |  |
| +184 | 4 | primitive |  |
| +188 | 4 | primitive |  |
| +192 | 4 | primitive |  |
| +196 | 4 | primitive |  |
| +200 | 16 | 0x4BBF8889 | 16 |

## BugholeComponentData → BugholeComponent（40 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 12 | CApiVector3 | 12 |
| +12 | 4 | primitive |  |
| +16 | 4 | primitive |  |
| +20 | 4 | primitive |  |
| +24 | 4 | primitive |  |
| +28 | 4 | primitive |  |
| +32 | 8 | primitive |  |

## BuoyancyComponentData → BuoyancyComponent（232 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 4 | primitive |  |
| +4 | 4 | primitive |  |
| +8 | 224 | BuoyancySphereInfo | 28 |

## BurrowerComponentData → BurrowerComponent（24 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 16 | primitive |  |
| +16 | 1 | primitive |  |
| +20 | 4 | primitive |  |

## CarryEffectComponentData → CarryEffectComponent（20 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 4 | AbilityId |  |
| +4 | 4 | AbilityId |  |
| +8 | 4 | AbilityId |  |
| +12 | 4 | primitive |  |
| +16 | 4 | primitive |  |

## CharacterNameComponentData → CharacterNameComponent（16 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 4 | RaceType |  |
| +4 | 4 | primitive |  |
| +8 | 4 | primitive |  |
| +12 | 1 | primitive |  |

## CharacterTemplateComponentData → CharacterTemplateComponent（20 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 4 | CharacterTemplateType |  |
| +4 | 1 | primitive |  |
| +8 | 4 | primitive |  |
| +12 | 4 | primitive |  |
| +16 | 4 | primitive |  |

## CharacterVoiceComponentData → CharacterVoiceComponent（4 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 4 | CharacterVoicePrefix |  |

## CollisionEventComponentData → CollisionEventComponent（32 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 32 | primitive |  |

## CommanderComponentData → CommanderComponent（1 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 1 | primitive |  |

## ConvoyComponentData → ConvoyComponent（12 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 4 | primitive |  |
| +4 | 4 | primitive |  |
| +8 | 4 | primitive |  |

## CorpseDecayerComponentData → CorpseDecayerComponent（8 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 4 | primitive |  |
| +4 | 4 | primitive |  |

## CurveNavigationComponentData → CurveNavigationComponent（752 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 4 | primitive |  |
| +4 | 4 | primitive |  |
| +8 | 4 | primitive |  |
| +12 | 4 | primitive |  |
| +16 | 4 | primitive |  |
| +20 | 4 | primitive |  |
| +24 | 4 | primitive |  |
| +28 | 4 | primitive |  |
| +32 | 4 | primitive |  |
| +36 | 4 | primitive |  |
| +40 | 4 | primitive |  |
| +44 | 4 | primitive |  |
| +48 | 4 | primitive |  |
| +52 | 4 | primitive |  |
| +56 | 4 | primitive |  |
| +60 | 4 | primitive |  |
| +64 | 4 | primitive |  |
| +68 | 4 | primitive |  |
| +72 | 4 | primitive |  |
| +76 | 4 | primitive |  |
| +80 | 4 | primitive |  |
| +84 | 1 | primitive |  |
| +88 | 640 | BodySectionSettings | 80 |
| +728 | 4 | primitive |  |
| +732 | 1 | primitive |  |
| +733 | 1 | primitive |  |
| +734 | 1 | primitive |  |
| +736 | 4 | primitive |  |
| +740 | 4 | primitive |  |
| +744 | 4 | primitive |  |
| +748 | 4 | primitive |  |

## DamagePropagatorComponentData → DamagePropagatorComponent（4 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 4 | DamagePropagationStrategy |  |

## DamageZoneShieldComponentData → DamageZoneShieldComponent（4992 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 1 | primitive |  |
| +4 | 4 | primitive |  |
| +8 | 4864 | 0x6056C915 | 128 |
| +4872 | 4 | primitive |  |
| +4876 | 4 | primitive |  |
| +4880 | 4 | primitive |  |
| +4884 | 4 | primitive |  |
| +4888 | 4 | primitive |  |
| +4892 | 4 | HitEffectReceiverType |  |
| +4896 | 1 | primitive |  |
| +4900 | 4 | ShieldBlockMeleeType |  |
| +4904 | 4 | DamageInfoType |  |
| +4908 | 80 | HealthEventTrigger | 20 |
| +4988 | 4 | primitive |  |

## DangerWarningComponentData → DangerWarningComponent（12 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 4 | DangerWarningType |  |
| +4 | 4 | primitive |  |
| +8 | 1 | primitive |  |

## DecorationComponentData → DecorationComponent（640 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 640 | DecorationSlot | 32 |

## DepositComponentData → DepositComponent（152 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 4 | primitive |  |
| +4 | 4 | primitive |  |
| +8 | 4 | primitive |  |
| +12 | 4 | primitive |  |
| +16 | 4 | primitive |  |
| +24 | 8 | primitive |  |
| +32 | 4 | AbilityId |  |
| +36 | 4 | AbilityId |  |
| +40 | 1 | primitive |  |
| +44 | 80 | primitive |  |
| +124 | 4 | primitive |  |
| +128 | 4 | DepositRefill |  |
| +136 | 8 | primitive |  |
| +144 | 4 | primitive |  |
| +148 | 1 | primitive |  |

## DestructibleComponentData → DestructibleComponent（1 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 1 | primitive |  |

## DetectorComponentData → DetectorComponent（24 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 4 | primitive |  |
| +4 | 4 | primitive |  |
| +8 | 4 | primitive |  |
| +12 | 4 | primitive |  |
| +16 | 4 | primitive |  |
| +20 | 1 | primitive |  |
| +21 | 1 | primitive |  |

## DisplacementComponentData → DisplacementComponent（632 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 4 | primitive |  |
| +4 | 4 | primitive |  |
| +8 | 4 | primitive |  |
| +12 | 12 | CApiVector3 | 12 |
| +24 | 8 | primitive |  |
| +32 | 4 | primitive |  |
| +36 | 4 | primitive |  |
| +40 | 8 | primitive |  |
| +48 | 4 | primitive |  |
| +52 | 4 | primitive |  |
| +56 | 4 | ExplosionType |  |
| +64 | 8 | primitive |  |
| +72 | 4 | UnitSize |  |
| +76 | 4 | primitive |  |
| +80 | 4 | primitive |  |
| +84 | 4 | primitive |  |
| +88 | 4 | primitive |  |
| +92 | 12 | CApiVector3 | 12 |
| +104 | 12 | CApiVector3 | 12 |
| +116 | 4 | primitive |  |
| +120 | 4 | primitive |  |
| +124 | 4 | primitive |  |
| +128 | 4 | primitive |  |
| +132 | 4 | primitive |  |
| +136 | 1 | primitive |  |
| +137 | 1 | primitive |  |
| +140 | 4 | primitive |  |
| +144 | 4 | primitive |  |
| +148 | 4 | primitive |  |
| +152 | 4 | primitive |  |
| +160 | 288 | HeatInjuryInfo | 24 |
| +448 | 156 | HeatEffectSet | 52 |
| +604 | 4 | primitive |  |
| +608 | 4 | primitive |  |
| +612 | 4 | primitive |  |
| +616 | 4 | primitive |  |
| +620 | 4 | primitive |  |
| +624 | 4 | primitive |  |
| +628 | 4 | primitive |  |

## DormancyComponentData → DormancyComponent（12 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 4 | DormancyCriteria |  |
| +4 | 4 | primitive |  |
| +8 | 4 | primitive |  |

## DrownableComponentData → DrownableComponent（64 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 4 | primitive |  |
| +4 | 4 | primitive |  |
| +8 | 4 | primitive |  |
| +12 | 4 | primitive |  |
| +16 | 4 | primitive |  |
| +20 | 4 | primitive |  |
| +24 | 1 | primitive |  |
| +25 | 1 | primitive |  |
| +26 | 1 | primitive |  |
| +28 | 4 | primitive |  |
| +32 | 4 | primitive |  |
| +36 | 4 | primitive |  |
| +40 | 4 | primitive |  |
| +44 | 16 | primitive |  |
| +60 | 1 | primitive |  |

## DynamicLightComponentData → DynamicLightComponent（12 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 4 | primitive |  |
| +4 | 4 | primitive |  |
| +8 | 4 | primitive |  |

## EagleComponentData → EagleComponent（336 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 4 | primitive |  |
| +4 | 4 | primitive |  |
| +8 | 4 | primitive |  |
| +12 | 4 | primitive |  |
| +16 | 4 | EaglePayload |  |
| +20 | 4 | EagleAirstrikePattern |  |
| +24 | 4 | ProjectileType |  |
| +32 | 8 | primitive |  |
| +40 | 4 | primitive |  |
| +44 | 1 | primitive |  |
| +48 | 4 | primitive |  |
| +52 | 4 | primitive |  |
| +56 | 4 | primitive |  |
| +60 | 4 | primitive |  |
| +64 | 4 | primitive |  |
| +68 | 4 | primitive |  |
| +72 | 4 | primitive |  |
| +76 | 4 | primitive |  |
| +80 | 4 | primitive |  |
| +84 | 4 | primitive |  |
| +88 | 4 | primitive |  |
| +92 | 4 | primitive |  |
| +96 | 4 | primitive |  |
| +100 | 4 | primitive |  |
| +104 | 4 | primitive |  |
| +108 | 4 | primitive |  |
| +112 | 4 | primitive |  |
| +116 | 4 | primitive |  |
| +120 | 4 | primitive |  |
| +124 | 4 | primitive |  |
| +128 | 4 | primitive |  |
| +132 | 4 | primitive |  |
| +136 | 4 | primitive |  |
| +140 | 28 | 0x19CCA20E | 28 |
| +168 | 84 | 0x2308DBEC | 84 |
| +252 | 40 | 0x2C2D1CF9 | 40 |
| +292 | 4 | primitive |  |
| +296 | 4 | primitive |  |
| +300 | 4 | primitive |  |
| +304 | 4 | primitive |  |
| +312 | 8 | primitive |  |
| +320 | 4 | primitive |  |
| +324 | 4 | primitive |  |
| +328 | 4 | primitive |  |
| +332 | 1 | primitive |  |
| +333 | 1 | primitive |  |
| +334 | 1 | primitive |  |

## EagleSpawnerComponentData → EagleSpawnerComponent（24 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 4 | primitive |  |
| +4 | 4 | primitive |  |
| +8 | 4 | primitive |  |
| +12 | 4 | primitive |  |
| +16 | 4 | primitive |  |
| +20 | 4 | StratagemType |  |

## EffectReferenceComponentData → EffectReferenceComponent（3912 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 1 | primitive |  |
| +8 | 2560 | ParticleEffectSetting | 80 |
| +2568 | 1088 | SpawnUnitEffectSettings | 136 |
| +3656 | 256 | CameraShakeSettings | 64 |

## EffectSwitcherComponentData → EffectSwitcherComponent（128 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 120 | 0x5FE0AB63 | 12 |
| +120 | 4 | primitive |  |
| +124 | 4 | primitive |  |

## EncounterComponentData → EncounterComponent（32 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 8 | primitive |  |
| +8 | 4 | primitive |  |
| +12 | 4 | primitive |  |
| +16 | 4 | primitive |  |
| +20 | 4 | primitive |  |
| +24 | 4 | primitive |  |

## EncyclopediaEntryComponentData → EncyclopediaEntryComponent（56 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 4 | primitive |  |
| +4 | 4 | primitive |  |
| +8 | 4 | primitive |  |
| +12 | 4 | primitive |  |
| +16 | 4 | primitive |  |
| +20 | 4 | primitive |  |
| +24 | 4 | primitive |  |
| +28 | 4 | primitive |  |
| +32 | 4 | primitive |  |
| +36 | 4 | primitive |  |
| +40 | 4 | primitive |  |
| +48 | 8 | primitive |  |

## EnemyPackageComponentData → EnemyPackageComponent（32 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 4 | primitive |  |
| +8 | 8 | primitive |  |
| +16 | 8 | primitive |  |
| +24 | 8 | primitive |  |

## EntityBindComponentData → EntityBindComponent（4 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 4 | DynamicLinkDirection |  |

## EnvironmentalEffectTagComponentData → EnvironmentalEffectTagComponent（8 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 4 | EnvironmentalEffectType |  |
| +4 | 4 | StatusEffectType |  |

## EnvironmentalHazardComponentData → EnvironmentalHazardComponent（20 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 4 | primitive |  |
| +4 | 4 | primitive |  |
| +8 | 4 | AbilityId |  |
| +12 | 1 | primitive |  |
| +16 | 4 | primitive |  |

## EquipmentComponentData → EquipmentComponent（232 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 4 | primitive |  |
| +4 | 12 | CApiVector3 | 12 |
| +16 | 12 | CApiVector3 | 12 |
| +28 | 4 | primitive |  |
| +32 | 12 | CApiVector3 | 12 |
| +44 | 12 | CApiVector3 | 12 |
| +56 | 4 | primitive |  |
| +60 | 4 | primitive |  |
| +64 | 4 | primitive |  |
| +68 | 4 | primitive |  |
| +72 | 4 | primitive |  |
| +76 | 4 | primitive |  |
| +80 | 4 | primitive |  |
| +84 | 4 | primitive |  |
| +88 | 4 | primitive |  |
| +92 | 1 | primitive |  |
| +93 | 1 | primitive |  |
| +96 | 4 | primitive |  |
| +100 | 4 | primitive |  |
| +104 | 4 | primitive |  |
| +108 | 4 | primitive |  |
| +112 | 4 | primitive |  |
| +116 | 4 | primitive |  |
| +120 | 4 | primitive |  |
| +124 | 4 | primitive |  |
| +128 | 4 | EquipmentType |  |
| +132 | 1 | primitive |  |
| +136 | 4 | EquipmentDropMode |  |
| +140 | 4 | primitive |  |
| +144 | 4 | primitive |  |
| +152 | 8 | primitive |  |
| +160 | 4 | primitive |  |
| +164 | 4 | primitive |  |
| +168 | 4 | primitive |  |
| +172 | 4 | primitive |  |
| +176 | 4 | primitive |  |
| +180 | 4 | primitive |  |
| +184 | 4 | AbilityId |  |
| +188 | 4 | AbilityId |  |
| +192 | 4 | WeaponGripType |  |
| +196 | 1 | primitive |  |
| +197 | 1 | primitive |  |
| +198 | 1 | primitive |  |
| +200 | 8 | primitive |  |
| +208 | 4 | primitive |  |
| +212 | 4 | primitive |  |
| +216 | 4 | EquipmentWwiseIndex |  |
| +220 | 4 | BackpackWwiseIndex |  |
| +224 | 1 | primitive |  |
| +228 | 4 | primitive |  |

## EquipmentShowcaseComponentData → EquipmentShowcaseComponent（88 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 4 | primitive |  |
| +4 | 4 | primitive |  |
| +8 | 12 | CApiVector3 | 12 |
| +20 | 12 | CApiVector3 | 12 |
| +32 | 12 | CApiVector3 | 12 |
| +44 | 4 | primitive |  |
| +48 | 1 | primitive |  |
| +52 | 12 | CApiVector3 | 12 |
| +64 | 12 | CApiVector3 | 12 |
| +76 | 12 | CApiVector3 | 12 |

## ExpandableCoverComponentData → ExpandableCoverComponent（164 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 4 | primitive |  |
| +4 | 160 | ExpandableCoverWallInfo | 40 |

## ExplorationRewardComponentData → ExplorationRewardComponent（24 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 4 | AbilityId |  |
| +4 | 4 | primitive |  |
| +8 | 4 | primitive |  |
| +12 | 4 | AbilityId |  |
| +16 | 1 | primitive |  |
| +20 | 4 | ExplorationRewardType |  |

## ExplosiveComponentData → ExplosiveComponent（360 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 4 | ExplosiveMode |  |
| +4 | 4 | RaycastTemplate |  |
| +8 | 4 | primitive |  |
| +12 | 4 | primitive |  |
| +16 | 4 | primitive |  |
| +20 | 1 | primitive |  |
| +21 | 1 | primitive |  |
| +22 | 1 | primitive |  |
| +23 | 1 | primitive |  |
| +24 | 1 | primitive |  |
| +28 | 4 | primitive |  |
| +32 | 4 | primitive |  |
| +36 | 4 | ExplosionType |  |
| +40 | 4 | ExplosionType |  |
| +44 | 4 | primitive |  |
| +48 | 4 | primitive |  |
| +56 | 48 | EffectSetting | 48 |
| +104 | 48 | EffectSetting | 48 |
| +152 | 48 | EffectSetting | 48 |
| +200 | 48 | EffectSetting | 48 |
| +248 | 4 | primitive |  |
| +252 | 56 | StatusEffectTimedSphericalTemplate | 56 |
| +308 | 4 | primitive |  |
| +312 | 4 | primitive |  |
| +316 | 1 | primitive |  |
| +320 | 8 | CApiVector2 | 8 |
| +328 | 4 | AbilityId |  |
| +332 | 4 | AbilityId |  |
| +336 | 4 | primitive |  |
| +340 | 4 | primitive |  |
| +344 | 1 | primitive |  |
| +348 | 4 | UnitSize |  |
| +352 | 4 | AbilityId |  |
| +356 | 4 | AbilityId |  |

## ExtractionZoneComponentData → ExtractionZoneComponent（2 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 1 | primitive |  |
| +1 | 1 | primitive |  |

## FactionComponentData → FactionComponent（152 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 12 | FactionInfo | 4 |
| +12 | 4 | primitive |  |
| +16 | 48 | primitive |  |
| +64 | 4 | primitive |  |
| +68 | 4 | primitive |  |
| +72 | 4 | primitive |  |
| +76 | 4 | primitive |  |
| +80 | 4 | primitive |  |
| +84 | 64 | primitive |  |
| +148 | 1 | primitive |  |

## FakeGravityMotionComponentData → FakeGravityMotionComponent（28 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 4 | AbilityId |  |
| +4 | 4 | primitive |  |
| +8 | 12 | CApiVector3 | 12 |
| +20 | 1 | primitive |  |
| +24 | 4 | primitive |  |

## FakeTankVehicleComponentData → FakeTankVehicleComponent（12 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 4 | primitive |  |
| +4 | 4 | primitive |  |
| +8 | 4 | primitive |  |

## FireSourceComponentData → FireSourceComponent（20 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 4 | primitive |  |
| +4 | 4 | primitive |  |
| +8 | 4 | primitive |  |
| +12 | 1 | primitive |  |
| +13 | 1 | primitive |  |
| +16 | 4 | FireTemplate |  |

## FogMachineComponentData → FogMachineComponent（40 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 4 | primitive |  |
| +4 | 4 | primitive |  |
| +8 | 4 | primitive |  |
| +12 | 4 | primitive |  |
| +16 | 4 | primitive |  |
| +20 | 4 | primitive |  |
| +24 | 12 | CApiVector3 | 12 |
| +36 | 4 | primitive |  |

## FoleySoundComponentData → FoleySoundComponent（3236 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 3072 | FoleySetInfo | 512 |
| +3072 | 160 | 0x510768D6 | 40 |
| +3232 | 1 | primitive |  |
| +3233 | 1 | primitive |  |

## FootstepEventComponentData → FootstepEventComponent（3448 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 3440 | FootstepSetInfo | 344 |
| +3440 | 4 | primitive |  |
| +3444 | 1 | primitive |  |
| +3445 | 1 | primitive |  |

## FriendlyNpcComponentData → FriendlyNpcComponent（2848 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 2368 | 0x6F1A9C9E | 148 |
| +2368 | 128 | primitive |  |
| +2496 | 128 | primitive |  |
| +2624 | 128 | primitive |  |
| +2752 | 1 | primitive |  |
| +2753 | 1 | primitive |  |
| +2754 | 1 | primitive |  |
| +2755 | 1 | primitive |  |
| +2756 | 1 | primitive |  |
| +2757 | 1 | primitive |  |
| +2758 | 1 | primitive |  |
| +2759 | 1 | primitive |  |
| +2760 | 4 | primitive |  |
| +2764 | 4 | primitive |  |
| +2768 | 4 | primitive |  |
| +2772 | 4 | primitive |  |
| +2776 | 4 | primitive |  |
| +2780 | 4 | primitive |  |
| +2784 | 4 | primitive |  |
| +2788 | 4 | primitive |  |
| +2792 | 4 | primitive |  |
| +2796 | 4 | primitive |  |
| +2800 | 4 | primitive |  |
| +2804 | 4 | primitive |  |
| +2808 | 4 | primitive |  |
| +2812 | 4 | primitive |  |
| +2816 | 4 | primitive |  |
| +2820 | 4 | primitive |  |
| +2824 | 4 | primitive |  |
| +2828 | 4 | primitive |  |
| +2832 | 4 | primitive |  |
| +2836 | 4 | primitive |  |
| +2840 | 4 | AbilityId |  |
| +2844 | 4 | AbilityId |  |

## GameEventShipComponentData → GameEventShipComponent（7944 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 4 | primitive |  |
| +8 | 512 | ShipAttackEvent | 32 |
| +520 | 7424 | ShipLightSetting | 232 |

## GameModeComponentData → GameModeComponent（76 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 4 | primitive |  |
| +4 | 4 | primitive |  |
| +8 | 1 | primitive |  |
| +12 | 4 | primitive |  |
| +16 | 4 | primitive |  |
| +20 | 4 | primitive |  |
| +24 | 4 | primitive |  |
| +28 | 4 | primitive |  |
| +32 | 1 | primitive |  |
| +33 | 1 | primitive |  |
| +34 | 1 | primitive |  |
| +35 | 1 | primitive |  |
| +36 | 1 | primitive |  |
| +40 | 4 | primitive |  |
| +44 | 1 | primitive |  |
| +45 | 1 | primitive |  |
| +48 | 4 | primitive |  |
| +52 | 4 | primitive |  |
| +56 | 20 | 0xE76D0582 | 20 |

## GameModeMissionComponentData → GameModeMissionComponent（6 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 1 | primitive |  |
| +1 | 1 | primitive |  |
| +2 | 1 | primitive |  |
| +3 | 1 | primitive |  |
| +4 | 1 | primitive |  |
| +5 | 1 | primitive |  |

## GibEntityComponentData → GibEntityComponent（52 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 4 | primitive |  |
| +4 | 4 | primitive |  |
| +8 | 4 | primitive |  |
| +12 | 4 | primitive |  |
| +16 | 4 | primitive |  |
| +20 | 4 | primitive |  |
| +24 | 16 | 0xA9672BFE | 16 |
| +40 | 4 | primitive |  |
| +44 | 4 | primitive |  |
| +48 | 1 | primitive |  |

## GoreComponentData → GoreComponent（33488 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 33136 | GoreGroupInfo | 872 |
| +33136 | 304 | ActorGoreOverride | 8 |
| +33440 | 16 | GoreEffect | 16 |
| +33456 | 16 | GoreEffect | 16 |
| +33472 | 4 | primitive |  |
| +33476 | 4 | primitive |  |
| +33480 | 1 | primitive |  |
| +33484 | 4 | primitive |  |

## GroundCheckComponentData → GroundCheckComponent（20 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 4 | primitive |  |
| +4 | 4 | primitive |  |
| +8 | 1 | primitive |  |
| +12 | 4 | RaycastTemplate |  |
| +16 | 1 | primitive |  |

## GuardForceComponentData → GuardForceComponent（16 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 4 | primitive |  |
| +4 | 4 | primitive |  |
| +8 | 4 | RaceType |  |
| +12 | 4 | NpcType |  |

## GuidanceTargetComponentData → GuidanceTargetComponent（124 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 1 | primitive |  |
| +1 | 1 | primitive |  |
| +4 | 4 | primitive |  |
| +8 | 4 | primitive |  |
| +12 | 4 | primitive |  |
| +16 | 4 | primitive |  |
| +20 | 4 | primitive |  |
| +24 | 4 | primitive |  |
| +28 | 1 | primitive |  |
| +32 | 4 | primitive |  |
| +36 | 4 | primitive |  |
| +40 | 1 | primitive |  |
| +44 | 4 | primitive |  |
| +48 | 4 | primitive |  |
| +52 | 4 | primitive |  |
| +56 | 4 | primitive |  |
| +60 | 12 | 0x15CF74D6 | 12 |
| +72 | 4 | WeaponFunctionType |  |
| +76 | 48 | 0x15CF74D6 | 12 |

## HealthComponentData → HealthComponent（22072 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 4 | primitive |  |
| +4 | 4 | primitive |  |
| +8 | 4 | primitive |  |
| +12 | 4 | primitive |  |
| +16 | 4 | primitive |  |
| +20 | 4 | primitive |  |
| +24 | 4 | primitive |  |
| +28 | 4 | primitive |  |
| +32 | 4 | UnitSize |  |
| +36 | 4 | primitive |  |
| +40 | 4 | primitive |  |
| +44 | 8 | WoundedState | 8 |
| +52 | 1 | primitive |  |
| +53 | 1 | primitive |  |
| +54 | 1 | primitive |  |
| +55 | 1 | primitive |  |
| +56 | 456 | DamageableZoneInfo | 456 |
| +512 | 20976 | DamageableZone | 552 |
| +21488 | 32 | ElementDamage | 8 |
| +21520 | 24 | DecaySettings | 24 |
| +21544 | 40 | primitive |  |
| +21584 | 48 | EffectSetting | 48 |
| +21632 | 112 | ActiveEffectSettings | 56 |
| +21744 | 48 | EffectSetting | 48 |
| +21792 | 48 | EffectSetting | 48 |
| +21840 | 48 | EffectSetting | 48 |
| +21888 | 4 | primitive |  |
| +21892 | 4 | primitive |  |
| +21896 | 4 | primitive |  |
| +21900 | 4 | primitive |  |
| +21904 | 4 | primitive |  |
| +21908 | 4 | primitive |  |
| +21912 | 4 | primitive |  |
| +21916 | 4 | primitive |  |
| +21920 | 4 | primitive |  |
| +21924 | 4 | primitive |  |
| +21928 | 16 | primitive |  |
| +21944 | 16 | primitive |  |
| +21960 | 4 | primitive |  |
| +21964 | 4 | DestructionTemplateType |  |
| +21968 | 4 | DeathPropagation |  |
| +21972 | 16 | primitive |  |
| +21988 | 4 | primitive |  |
| +21992 | 64 | DeathAnimationSound | 8 |
| +22056 | 4 | primitive |  |
| +22060 | 1 | primitive |  |
| +22061 | 1 | primitive |  |
| +22062 | 1 | primitive |  |
| +22063 | 1 | primitive |  |
| +22064 | 1 | primitive |  |
| +22065 | 1 | primitive |  |

## HellpodComponentData → HellpodComponent（104 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 4 | HellpodVariant |  |
| +4 | 1 | primitive |  |
| +8 | 4 | primitive |  |
| +12 | 8 | CApiVector2 | 8 |
| +20 | 4 | primitive |  |
| +24 | 4 | primitive |  |
| +28 | 4 | primitive |  |
| +32 | 4 | primitive |  |
| +36 | 1 | primitive |  |
| +40 | 4 | primitive |  |
| +44 | 4 | primitive |  |
| +48 | 4 | primitive |  |
| +52 | 4 | primitive |  |
| +56 | 4 | primitive |  |
| +60 | 4 | primitive |  |
| +64 | 4 | primitive |  |
| +68 | 4 | primitive |  |
| +72 | 4 | primitive |  |
| +76 | 4 | primitive |  |
| +80 | 4 | primitive |  |
| +84 | 4 | primitive |  |
| +88 | 4 | primitive |  |
| +92 | 4 | primitive |  |
| +96 | 4 | primitive |  |
| +100 | 1 | primitive |  |

## HellpodPayloadComponentData → HellpodPayloadComponent（12 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 4 | primitive |  |
| +4 | 4 | primitive |  |
| +8 | 4 | AbilityId |  |

## HellpodRackComponentData → HellpodRackComponent（568 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 512 | RackAttach | 64 |
| +512 | 4 | primitive |  |
| +516 | 1 | primitive |  |
| +520 | 8 | primitive |  |
| +528 | 4 | primitive |  |
| +532 | 4 | primitive |  |
| +536 | 4 | primitive |  |
| +540 | 4 | primitive |  |
| +544 | 4 | AbilityId |  |
| +548 | 4 | AbilityId |  |
| +552 | 4 | primitive |  |
| +556 | 4 | primitive |  |
| +560 | 1 | primitive |  |

## HintTriggerComponentData → HintTriggerComponent（40 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 4 | primitive |  |
| +4 | 4 | primitive |  |
| +8 | 4 | primitive |  |
| +12 | 12 | CApiVector3 | 12 |
| +24 | 4 | primitive |  |
| +28 | 1 | primitive |  |
| +32 | 4 | primitive |  |
| +36 | 1 | primitive |  |
| +37 | 1 | primitive |  |
| +38 | 1 | primitive |  |

## HitEffectComponentData → HitEffectComponent（48 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 4 | HitEffectReceiverType |  |
| +4 | 4 | primitive |  |
| +8 | 4 | primitive |  |
| +12 | 4 | primitive |  |
| +16 | 32 | HitEffectPainOverride | 8 |

## HitReactComponentData → HitReactComponent（4836 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 4 | 0x5BBC097F |  |
| +4 | 216 | HitReactSet | 36 |
| +220 | 216 | HitReactSet | 36 |
| +436 | 4224 | 0xD6AB4E79 | 264 |
| +4660 | 128 | HitReactAbility | 16 |
| +4788 | 16 | primitive |  |
| +4804 | 1 | primitive |  |
| +4805 | 1 | primitive |  |
| +4808 | 4 | primitive |  |
| +4812 | 4 | primitive |  |
| +4816 | 4 | primitive |  |
| +4820 | 4 | primitive |  |
| +4824 | 1 | primitive |  |
| +4825 | 1 | primitive |  |
| +4828 | 4 | primitive |  |
| +4832 | 1 | primitive |  |
| +4833 | 1 | primitive |  |

## HiveLordComponentData → HiveLordComponent（8 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 8 | primitive |  |

## HiveMindComponentData → HiveMindComponent（1084 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 4 | FactionType |  |
| +4 | 4 | primitive |  |
| +8 | 4 | primitive |  |
| +12 | 8 | TravelerSettings | 8 |
| +20 | 16 | PatrolSpottingSettings | 16 |
| +36 | 20 | 0x862D83AA | 20 |
| +56 | 60 | 0x5F3EA0BF | 60 |
| +116 | 4 | primitive |  |
| +120 | 4 | primitive |  |
| +124 | 4 | primitive |  |
| +128 | 4 | primitive |  |
| +132 | 4 | primitive |  |
| +136 | 940 | MissionDifficultySettings | 940 |
| +1076 | 1 | primitive |  |
| +1077 | 1 | primitive |  |
| +1078 | 1 | primitive |  |
| +1079 | 1 | primitive |  |
| +1080 | 4 | primitive |  |

## HoverComponentData → HoverComponent（88 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 4 | primitive |  |
| +4 | 4 | primitive |  |
| +8 | 4 | primitive |  |
| +12 | 4 | primitive |  |
| +16 | 4 | primitive |  |
| +20 | 4 | primitive |  |
| +24 | 4 | primitive |  |
| +28 | 4 | primitive |  |
| +32 | 4 | primitive |  |
| +36 | 4 | primitive |  |
| +40 | 4 | primitive |  |
| +44 | 4 | primitive |  |
| +48 | 4 | primitive |  |
| +52 | 4 | primitive |  |
| +56 | 4 | primitive |  |
| +60 | 4 | primitive |  |
| +64 | 1 | primitive |  |
| +68 | 4 | primitive |  |
| +72 | 1 | primitive |  |
| +76 | 12 | CApiVector3 | 12 |

## IdleAbilityComponentData → IdleAbilityComponent（96 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 96 | IdleAbilityInfo | 12 |

## InteractableComponentData → InteractableComponent（1136 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 1 | primitive |  |
| +1 | 1 | primitive |  |
| +2 | 1 | primitive |  |
| +3 | 1 | primitive |  |
| +4 | 4 | InteractableMode |  |
| +8 | 1120 | InteractZoneInfo | 140 |
| +1128 | 4 | primitive |  |
| +1132 | 4 | primitive |  |

## InteractableMenuScreenComponentData → InteractableMenuScreenComponent（48 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 4 | InteractableMenuScreenType |  |
| +4 | 1 | primitive |  |
| +8 | 8 | primitive |  |
| +16 | 4 | primitive |  |
| +20 | 12 | CApiVector3 | 12 |
| +32 | 1 | primitive |  |
| +36 | 4 | primitive |  |
| +40 | 4 | primitive |  |

## InteractableMinigameComponentData → InteractableMinigameComponent（14064 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 13568 | InteractableMinigameInfo | 848 |
| +13568 | 4 | primitive |  |
| +13572 | 4 | primitive |  |
| +13576 | 1 | primitive |  |
| +13580 | 128 | ObjectiveError | 8 |
| +13708 | 352 | AudioEvents | 352 |
| +14060 | 4 | primitive |  |

## InteractableObjectiveTerminalComponentData → InteractableObjectiveTerminalComponent（100 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 4 | primitive |  |
| +4 | 4 | primitive |  |
| +8 | 1 | primitive |  |
| +12 | 4 | InteractableObjectiveTerminalScreenType |  |
| +16 | 4 | InteractableObjectiveTerminalNoiseType |  |
| +20 | 1 | NoiseTemplate |  |
| +24 | 4 | primitive |  |
| +28 | 4 | primitive |  |
| +32 | 4 | primitive |  |
| +36 | 1 | primitive |  |
| +40 | 4 | InteractableObjectiveTerminalTheme |  |
| +44 | 4 | primitive |  |
| +48 | 1 | primitive |  |
| +52 | 4 | primitive |  |
| +56 | 1 | primitive |  |
| +57 | 1 | primitive |  |
| +58 | 1 | primitive |  |
| +60 | 4 | primitive |  |
| +64 | 1 | primitive |  |
| +65 | 1 | primitive |  |
| +68 | 4 | AbilityId |  |
| +72 | 4 | AbilityId |  |
| +76 | 1 | primitive |  |
| +80 | 16 | CApiVector4 | 16 |
| +96 | 1 | primitive |  |

## InteractableStateSwitchComponentData → InteractableStateSwitchComponent（264 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 4 | primitive |  |
| +4 | 1 | primitive |  |
| +5 | 1 | primitive |  |
| +8 | 4 | InteractStateTransitionType |  |
| +12 | 4 | primitive |  |
| +16 | 4 | primitive |  |
| +20 | 4 | primitive |  |
| +24 | 160 | StateSwitchSettings | 40 |
| +184 | 1 | primitive |  |
| +188 | 16 | StateSwitchAnimationSettings | 16 |
| +204 | 4 | primitive |  |
| +208 | 12 | StateSwitchAction | 12 |
| +220 | 12 | StateSwitchAction | 12 |
| +232 | 12 | StateSwitchAction | 12 |
| +244 | 1 | primitive |  |
| +245 | 1 | primitive |  |
| +248 | 4 | primitive |  |
| +252 | 4 | primitive |  |
| +256 | 4 | primitive |  |
| +260 | 4 | primitive |  |

## InteractorComponentData → InteractorComponent（24 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 4 | primitive |  |
| +4 | 4 | primitive |  |
| +8 | 12 | CApiVector3 | 12 |
| +20 | 4 | primitive |  |

## InventoryComponentData → InventoryComponent（144 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 8 | primitive |  |
| +8 | 8 | primitive |  |
| +16 | 8 | primitive |  |
| +24 | 8 | primitive |  |
| +32 | 8 | primitive |  |
| +40 | 8 | primitive |  |
| +48 | 4 | primitive |  |
| +52 | 4 | primitive |  |
| +56 | 4 | primitive |  |
| +60 | 1 | primitive |  |
| +64 | 80 | primitive |  |

## JumppackComponentData → JumppackComponent（280 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 4 | primitive |  |
| +4 | 4 | primitive |  |
| +8 | 12 | CApiVector3 | 12 |
| +20 | 4 | primitive |  |
| +24 | 4 | primitive |  |
| +28 | 4 | primitive |  |
| +32 | 4 | primitive |  |
| +36 | 4 | primitive |  |
| +40 | 4 | primitive |  |
| +44 | 4 | primitive |  |
| +48 | 4 | primitive |  |
| +52 | 4 | primitive |  |
| +56 | 4 | primitive |  |
| +60 | 4 | primitive |  |
| +64 | 1 | primitive |  |
| +68 | 4 | SurfaceImpactType |  |
| +72 | 4 | AbilityId |  |
| +76 | 4 | AbilityId |  |
| +80 | 4 | AbilityId |  |
| +84 | 4 | AbilityId |  |
| +88 | 4 | primitive |  |
| +92 | 4 | AbilityId |  |
| +96 | 4 | AbilityId |  |
| +100 | 8 | AbilityId |  |
| +108 | 8 | AbilityId |  |
| +116 | 4 | primitive |  |
| +120 | 12 | CApiVector3 | 12 |
| +132 | 12 | CApiVector3 | 12 |
| +144 | 1 | primitive |  |
| +145 | 1 | primitive |  |
| +148 | 4 | primitive |  |
| +152 | 1 | primitive |  |
| +153 | 1 | primitive |  |
| +154 | 1 | primitive |  |
| +155 | 1 | primitive |  |
| +156 | 4 | primitive |  |
| +160 | 16 | CApiVector2 | 8 |
| +176 | 8 | CApiVector2 | 8 |
| +184 | 16 | CApiVector2 | 8 |
| +200 | 8 | CApiVector2 | 8 |
| +208 | 4 | primitive |  |
| +212 | 4 | primitive |  |
| +216 | 4 | primitive |  |
| +220 | 12 | CApiVector3 | 12 |
| +232 | 4 | primitive |  |
| +236 | 4 | primitive |  |
| +240 | 4 | primitive |  |
| +244 | 4 | primitive |  |
| +248 | 4 | primitive |  |
| +252 | 4 | primitive |  |
| +256 | 4 | primitive |  |
| +260 | 12 | CApiVector3 | 12 |
| +272 | 8 | CApiVector2 | 8 |

## KeypadCodeRevealComponentData → KeypadCodeRevealComponent（4 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 4 | primitive |  |

## KillStreakComponentData → KillStreakComponent（136 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 4 | primitive |  |
| +4 | 4 | primitive |  |
| +8 | 128 | primitive |  |

## LandingZoneBeaconComponentData → LandingZoneBeaconComponent（1 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 1 | primitive |  |

## LaserDesignatorComponentData → LaserDesignatorComponent（64 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 4 | primitive |  |
| +4 | 4 | primitive |  |
| +8 | 4 | primitive |  |
| +12 | 4 | primitive |  |
| +16 | 4 | primitive |  |
| +20 | 4 | primitive |  |
| +24 | 1 | primitive |  |
| +32 | 8 | primitive |  |
| +40 | 8 | primitive |  |
| +48 | 4 | primitive |  |
| +52 | 4 | primitive |  |
| +56 | 4 | primitive |  |

## LevitationAreaComponentData → LevitationAreaComponent（16 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 12 | CApiVector3 | 12 |
| +12 | 4 | primitive |  |

## LoadoutEntryComponentData → LoadoutEntryComponent（32 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 4 | primitive |  |
| +4 | 4 | LoadoutItemType |  |
| +8 | 4 | primitive |  |
| +12 | 20 | primitive |  |

## LoadoutPackageComponentData → LoadoutPackageComponent（32 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 4 | primitive |  |
| +8 | 8 | primitive |  |
| +16 | 8 | primitive |  |
| +24 | 1 | primitive |  |
| +25 | 1 | primitive |  |

## LocalUnitComponentData → LocalUnitComponent（16 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 8 | primitive |  |
| +8 | 4 | primitive |  |

## LocomotionComponentData → LocomotionComponent（4628 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 4448 | LocomotionSet | 556 |
| +4448 | 16 | MoveSpeedModulation | 16 |
| +4464 | 4 | primitive |  |
| +4468 | 4 | primitive |  |
| +4472 | 4 | primitive |  |
| +4476 | 4 | primitive |  |
| +4480 | 4 | primitive |  |
| +4484 | 4 | primitive |  |
| +4488 | 4 | primitive |  |
| +4492 | 4 | primitive |  |
| +4496 | 4 | primitive |  |
| +4500 | 4 | primitive |  |
| +4504 | 4 | primitive |  |
| +4508 | 4 | primitive |  |
| +4512 | 4 | primitive |  |
| +4516 | 4 | primitive |  |
| +4520 | 1 | primitive |  |
| +4521 | 1 | primitive |  |
| +4522 | 1 | primitive |  |
| +4523 | 1 | primitive |  |
| +4524 | 1 | primitive |  |
| +4528 | 8 | CApiVector2 | 8 |
| +4536 | 1 | primitive |  |
| +4540 | 4 | primitive |  |
| +4544 | 1 | primitive |  |
| +4545 | 1 | primitive |  |
| +4546 | 1 | primitive |  |
| +4548 | 32 | primitive |  |
| +4580 | 32 | primitive |  |
| +4612 | 4 | primitive |  |
| +4616 | 4 | primitive |  |
| +4620 | 4 | primitive |  |
| +4624 | 1 | primitive |  |
| +4625 | 1 | primitive |  |
| +4626 | 1 | primitive |  |

## LoopingSurfaceEffectsComponentData → LoopingSurfaceEffectsComponent（4 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 4 | primitive |  |

## LootComponentData → LootComponent（144 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 16 | LootInfo | 16 |
| +16 | 1 | primitive |  |
| +20 | 4 | primitive |  |
| +24 | 4 | AbilityId |  |
| +28 | 64 | OnDestroyedInfo | 64 |
| +96 | 8 | primitive |  |
| +104 | 8 | primitive |  |
| +112 | 4 | primitive |  |
| +116 | 4 | primitive |  |
| +120 | 4 | AbilityId |  |
| +124 | 4 | AbilityId |  |
| +128 | 4 | AbilityId |  |
| +132 | 4 | AbilityId |  |
| +136 | 4 | primitive |  |

## LootContainerComponentData → LootContainerComponent（4 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 4 | primitive |  |

## LootDropComponentData → LootDropComponent（32 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 32 | 0x50F9FA5F | 16 |

## MaterialSwapComponentData → MaterialSwapComponent（1888 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 1088 | MaterialSwapSlot | 136 |
| +1088 | 32 | primitive |  |
| +1120 | 64 | EnemyTagSwap | 8 |
| +1184 | 704 | CamouflageSwap | 44 |

## MaterialVariablesComponentData → MaterialVariablesComponent（1920 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 1920 | MaterialVariable | 240 |

## MeleeAttackComponentData → MeleeAttackComponent（16 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 4 | AbilityId |  |
| +4 | 4 | primitive |  |
| +8 | 4 | AbilityId |  |
| +12 | 4 | primitive |  |

## MeleeShieldComponentData → MeleeShieldComponent（36 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 4 | HitEffectReceiverType |  |
| +4 | 4 | ShieldBlockMeleeType |  |
| +8 | 4 | primitive |  |
| +12 | 4 | primitive |  |
| +16 | 1 | primitive |  |
| +17 | 1 | primitive |  |
| +18 | 1 | primitive |  |
| +20 | 4 | primitive |  |
| +24 | 4 | primitive |  |
| +28 | 8 | primitive |  |

## MeleeWeaponComponentData → MeleeWeaponComponent（224 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 1 | primitive |  |
| +4 | 4 | 0x8D8816B3 |  |
| +8 | 4 | primitive |  |
| +12 | 4 | DamageInfoType |  |
| +16 | 144 | 0xAE76DD5D | 36 |
| +160 | 32 | 0xCDD41459 | 16 |
| +192 | 32 | AbilityId |  |

## MineSpawnerComponentData → MineSpawnerComponent（32 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 8 | primitive |  |
| +8 | 4 | primitive |  |
| +12 | 4 | primitive |  |
| +16 | 4 | primitive |  |
| +20 | 4 | primitive |  |
| +24 | 4 | primitive |  |
| +28 | 1 | primitive |  |

## MinefieldComponentData → MinefieldComponent（44 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 4 | primitive |  |
| +4 | 4 | primitive |  |
| +8 | 4 | primitive |  |
| +12 | 4 | primitive |  |
| +16 | 4 | primitive |  |
| +20 | 4 | primitive |  |
| +24 | 4 | ExplosionType |  |
| +28 | 4 | primitive |  |
| +32 | 1 | primitive |  |
| +36 | 4 | UnitSize |  |
| +40 | 1 | primitive |  |

## MinigameExternalSwitchesComponentData → MinigameExternalSwitchesComponent（104 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 4 | primitive |  |
| +4 | 4 | primitive |  |
| +8 | 64 | 0x22FA9C69 | 64 |
| +72 | 4 | primitive |  |
| +76 | 1 | primitive |  |
| +80 | 24 | MinigameStrings | 24 |

## MinigameStratagemArcadeComponentData → MinigameStratagemArcadeComponent（44 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 4 | primitive |  |
| +4 | 4 | primitive |  |
| +8 | 4 | primitive |  |
| +12 | 4 | primitive |  |
| +16 | 4 | primitive |  |
| +20 | 4 | primitive |  |
| +24 | 4 | primitive |  |
| +28 | 4 | primitive |  |
| +32 | 4 | primitive |  |
| +36 | 4 | primitive |  |
| +40 | 4 | primitive |  |

## MinigameWaitComponentData → MinigameWaitComponent（88 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 8 | primitive |  |
| +8 | 4 | MinigameWaitType |  |
| +12 | 72 | 0x13FBE3F1 | 72 |

## MotionComponentData → MotionComponent（64 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 1 | primitive |  |
| +1 | 1 | primitive |  |
| +2 | 1 | primitive |  |
| +3 | 1 | primitive |  |
| +4 | 1 | primitive |  |
| +8 | 4 | primitive |  |
| +12 | 4 | MotionMode |  |
| +16 | 4 | primitive |  |
| +20 | 4 | primitive |  |
| +24 | 8 | CApiVector2 | 8 |
| +32 | 4 | primitive |  |
| +36 | 4 | primitive |  |
| +40 | 4 | primitive |  |
| +44 | 1 | primitive |  |
| +48 | 4 | primitive |  |
| +52 | 4 | primitive |  |
| +56 | 1 | primitive |  |
| +60 | 4 | primitive |  |

## MountComponentData → MountComponent（128 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 120 | MountInfo | 24 |
| +120 | 1 | primitive |  |

## MovingHazardComponentData → MovingHazardComponent（32 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 4 | primitive |  |
| +4 | 4 | primitive |  |
| +8 | 8 | CApiVector2 | 8 |
| +16 | 8 | CApiVector2 | 8 |
| +24 | 4 | primitive |  |
| +28 | 4 | primitive |  |

## MultiTargetComponentData → MultiTargetComponent（636 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 408 | MultiTargetVariableSet | 68 |
| +408 | 192 | MultiTargetInfo | 48 |
| +600 | 4 | primitive |  |
| +604 | 4 | primitive |  |
| +608 | 4 | primitive |  |
| +612 | 4 | primitive |  |
| +616 | 4 | primitive |  |
| +620 | 4 | primitive |  |
| +624 | 4 | primitive |  |
| +628 | 4 | primitive |  |
| +632 | 4 | primitive |  |

## MusicIntensifierComponentData → MusicIntensifierComponent（24 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 4 | primitive |  |
| +4 | 4 | primitive |  |
| +8 | 4 | primitive |  |
| +12 | 4 | primitive |  |
| +16 | 4 | primitive |  |
| +20 | 1 | primitive |  |

## NavigationComponentData → NavigationComponent（12 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 4 | primitive |  |
| +4 | 4 | primitive |  |
| +8 | 4 | primitive |  |

## NetworkPhysicsComponentData → NetworkPhysicsComponent（16 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 1 | primitive |  |
| +1 | 1 | primitive |  |
| +4 | 4 | primitive |  |
| +8 | 4 | primitive |  |
| +12 | 1 | primitive |  |

## NoiseComponentData → NoiseComponent（8 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 4 | NoiseTemplate |  |
| +4 | 4 | primitive |  |

## NpcDialogueComponentData → NpcDialogueComponent（24 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 4 | primitive |  |
| +4 | 4 | primitive |  |
| +8 | 1 | primitive |  |
| +9 | 1 | primitive |  |
| +10 | 1 | primitive |  |
| +12 | 4 | primitive |  |
| +16 | 4 | primitive |  |
| +20 | 4 | primitive |  |

## ObjectiveCarryComponentData → ObjectiveCarryComponent（152 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 4 | primitive |  |
| +4 | 4 | primitive |  |
| +8 | 4 | primitive |  |
| +12 | 4 | primitive |  |
| +16 | 32 | primitive |  |
| +48 | 12 | CApiVector3 | 12 |
| +60 | 12 | CApiVector3 | 12 |
| +72 | 1 | primitive |  |
| +76 | 4 | primitive |  |
| +80 | 8 | primitive |  |
| +88 | 8 | primitive |  |
| +96 | 1 | primitive |  |
| +100 | 8 | CApiVector2 | 8 |
| +108 | 1 | primitive |  |
| +109 | 1 | primitive |  |
| +112 | 4 | ObjectiveCarryableCompleteType |  |
| +116 | 4 | primitive |  |
| +120 | 4 | AbilityId |  |
| +124 | 4 | AbilityId |  |
| +128 | 1 | primitive |  |
| +132 | 4 | primitive |  |
| +136 | 4 | primitive |  |
| +140 | 4 | ObjectiveCarryEntityType |  |
| +144 | 4 | primitive |  |
| +148 | 1 | primitive |  |
| +149 | 1 | primitive |  |

## ObjectiveCarryDeliveryComponentData → ObjectiveCarryDeliveryComponent（24 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 8 | primitive |  |
| +8 | 4 | ObjectiveCarryEntityType |  |
| +12 | 4 | primitive |  |
| +16 | 4 | ObjectiveCarryDeliveryLinkType |  |
| +20 | 1 | primitive |  |
| +21 | 1 | primitive |  |

## ObjectiveCarryDeployAreaComponentData → ObjectiveCarryDeployAreaComponent（12 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 4 | primitive |  |
| +4 | 4 | primitive |  |
| +8 | 1 | primitive |  |

## ObjectiveCollectResourcesComponentData → ObjectiveCollectResourcesComponent（16 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 4 | primitive |  |
| +8 | 8 | primitive |  |

## ObjectiveComponentData → ObjectiveComponent（2704 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 64 | ObjectiveStratagem | 16 |
| +64 | 4 | primitive |  |
| +68 | 4 | primitive |  |
| +72 | 1 | primitive |  |
| +80 | 2240 | ObjectiveStage | 280 |
| +2320 | 64 | ObjectiveError | 8 |
| +2384 | 4 | ObjectiveLinkEntityAreaType |  |
| +2392 | 192 | ObjectiveUnitType | 24 |
| +2584 | 4 | primitive |  |
| +2588 | 1 | primitive |  |
| +2592 | 4 | primitive |  |
| +2596 | 1 | primitive |  |
| +2600 | 4 | primitive |  |
| +2604 | 4 | primitive |  |
| +2608 | 4 | primitive |  |
| +2612 | 4 | primitive |  |
| +2616 | 4 | primitive |  |
| +2620 | 4 | primitive |  |
| +2624 | 4 | primitive |  |
| +2628 | 1 | primitive |  |
| +2629 | 1 | primitive |  |
| +2630 | 1 | primitive |  |
| +2632 | 40 | primitive |  |
| +2672 | 4 | primitive |  |
| +2676 | 4 | primitive |  |
| +2680 | 4 | primitive |  |
| +2684 | 1 | primitive |  |
| +2685 | 1 | primitive |  |
| +2686 | 1 | primitive |  |
| +2688 | 4 | ObjectiveImportanceType |  |
| +2692 | 1 | primitive |  |
| +2693 | 1 | primitive |  |
| +2696 | 4 | primitive |  |
| +2700 | 4 | primitive |  |

## ObjectiveConvoyComponentData → ObjectiveConvoyComponent（4 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 4 | ObjectiveConvoyMarkerType |  |

## ObjectiveDeliverableVehicleComponentData → ObjectiveDeliverableVehicleComponent（4 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 4 | primitive |  |

## ObjectiveDynamicLinkComponentData → ObjectiveDynamicLinkComponent（12 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 4 | StratagemObjectiveDropRequirement |  |
| +4 | 4 | 0x7741CD71 |  |
| +8 | 1 | primitive |  |

## ObjectiveEncounterTriggerComponentData → ObjectiveEncounterTriggerComponent（84 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 40 | primitive |  |
| +40 | 40 | primitive |  |
| +80 | 1 | primitive |  |
| +81 | 1 | primitive |  |

## ObjectiveOilRigComponentData → ObjectiveOilRigComponent（32 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 4 | 0xDF602BE5 |  |
| +8 | 8 | primitive |  |
| +16 | 8 | primitive |  |
| +24 | 4 | primitive |  |

## ObjectivePreventInvasionComponentData → ObjectivePreventInvasionComponent（344 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 8 | primitive |  |
| +8 | 12 | CApiVector3 | 12 |
| +20 | 40 | primitive |  |
| +60 | 40 | primitive |  |
| +100 | 40 | primitive |  |
| +140 | 4 | primitive |  |
| +144 | 4 | primitive |  |
| +148 | 40 | primitive |  |
| +188 | 40 | primitive |  |
| +228 | 40 | primitive |  |
| +268 | 8 | CApiVector2 | 8 |
| +276 | 4 | primitive |  |
| +280 | 4 | primitive |  |
| +284 | 4 | primitive |  |
| +288 | 4 | primitive |  |
| +292 | 40 | primitive |  |
| +332 | 4 | primitive |  |
| +336 | 4 | primitive |  |
| +340 | 4 | primitive |  |

## ObjectiveRescuePointComponentData → ObjectiveRescuePointComponent（128 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 128 | ObjectiveRescueTypeSetting | 16 |

## ObjectiveSecureAreaComponentData → ObjectiveSecureAreaComponent（68 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 4 | primitive |  |
| +4 | 4 | primitive |  |
| +8 | 4 | primitive |  |
| +12 | 1 | primitive |  |
| +13 | 1 | primitive |  |
| +16 | 4 | primitive |  |
| +20 | 4 | primitive |  |
| +24 | 4 | primitive |  |
| +28 | 1 | NoiseTemplate |  |
| +32 | 4 | primitive |  |
| +36 | 4 | primitive |  |
| +40 | 4 | primitive |  |
| +44 | 1 | primitive |  |
| +48 | 4 | primitive |  |
| +52 | 4 | primitive |  |
| +56 | 4 | primitive |  |
| +60 | 1 | primitive |  |
| +61 | 1 | primitive |  |
| +62 | 1 | primitive |  |
| +64 | 4 | primitive |  |

## ObjectiveShellComponentData → ObjectiveShellComponent（32 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 4 | ProjectileType |  |
| +4 | 12 | CApiVector3 | 12 |
| +16 | 4 | primitive |  |
| +24 | 8 | primitive |  |

## ObjectiveShellRackComponentData → ObjectiveShellRackComponent（12 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 4 | primitive |  |
| +4 | 4 | primitive |  |
| +8 | 1 | primitive |  |

## ObjectiveShuttleControllerComponentData → ObjectiveShuttleControllerComponent（64 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 12 | CApiVector3 | 12 |
| +12 | 12 | CApiVector3 | 12 |
| +24 | 8 | primitive |  |
| +32 | 4 | primitive |  |
| +36 | 4 | primitive |  |
| +40 | 4 | primitive |  |
| +44 | 4 | primitive |  |
| +48 | 4 | primitive |  |
| +52 | 4 | primitive |  |
| +56 | 4 | primitive |  |

## ObjectiveVehicleDeliveryComponentData → ObjectiveVehicleDeliveryComponent（8 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 4 | primitive |  |
| +4 | 4 | primitive |  |

## ObjectiveWidgetPriorityComponentData → ObjectiveWidgetPriorityComponent（4 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 4 | primitive |  |

## ObstacleComponentData → ObstacleComponent（68 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 64 | ObstacleInfo | 8 |
| +64 | 4 | primitive |  |

## OrbitalAbilityComponentData → OrbitalAbilityComponent（568 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 4 | primitive |  |
| +4 | 1 | primitive |  |
| +8 | 448 | CApiVector2 | 8 |
| +456 | 4 | primitive |  |
| +460 | 4 | primitive |  |
| +464 | 4 | primitive |  |
| +468 | 4 | primitive |  |
| +472 | 4 | primitive |  |
| +476 | 28 | DamageZoneInfo | 28 |
| +504 | 4 | SurfaceImpactType |  |
| +508 | 1 | NoiseTemplate |  |
| +512 | 8 | primitive |  |
| +520 | 1 | primitive |  |
| +524 | 4 | primitive |  |
| +528 | 4 | primitive |  |
| +532 | 4 | ProjectileType |  |
| +536 | 4 | primitive |  |
| +540 | 4 | primitive |  |
| +544 | 4 | primitive |  |
| +548 | 16 | FactionType |  |

## OrbitalShipComponentData → OrbitalShipComponent（1 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 1 | primitive |  |

## OrbitalTargetPriorityComponentData → OrbitalTargetPriorityComponent（4 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 4 | primitive |  |

## OverlapDamageComponentData → OverlapDamageComponent（1544 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 1536 | DamageDealerZoneInfo | 192 |
| +1536 | 4 | HitEffectDamageType |  |

## PhysicsImpactEffectComponentData → PhysicsImpactEffectComponent（104 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 96 | PhysicsImpactEffectInfo | 24 |
| +96 | 4 | primitive |  |
| +100 | 4 | primitive |  |

## PhysicsWeaponComponentData → PhysicsWeaponComponent（4 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 4 | primitive |  |

## PowerGeneratorComponentData → PowerGeneratorComponent（8 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 4 | primitive |  |
| +4 | 4 | primitive |  |

## PowerSwitchComponentData → PowerSwitchComponent（20 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 1 | primitive |  |
| +1 | 1 | primitive |  |
| +4 | 4 | primitive |  |
| +8 | 4 | primitive |  |
| +12 | 4 | primitive |  |
| +16 | 1 | primitive |  |
| +17 | 1 | primitive |  |

## PowerSwitchTargetComponentData → PowerSwitchTargetComponent（12 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 4 | AbilityId |  |
| +4 | 4 | AbilityId |  |
| +8 | 4 | AbilityId |  |

## PoweredDeathSequenceComponentData → PoweredDeathSequenceComponent（160 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 32 | primitive |  |
| +32 | 64 | CApiVector2 | 8 |
| +96 | 64 | DeathSequenceRepeatRandomness | 8 |

## PrespawnLocationComponentData → PrespawnLocationComponent（16 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 1 | primitive |  |
| +8 | 8 | B3 |  |

## ProjectileClusterComponentData → ProjectileClusterComponent（16 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 1 | primitive |  |
| +4 | 4 | ExplosionType |  |
| +8 | 4 | AbilityId |  |
| +12 | 1 | primitive |  |

## ProjectileWeaponComponentData → ProjectileWeaponComponent（616 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 4 | ProjectileType |  |
| +4 | 12 | CApiVector3 | 12 |
| +16 | 12 | CApiVector3 | 12 |
| +28 | 4 | primitive |  |
| +32 | 4 | primitive |  |
| +36 | 1 | primitive |  |
| +40 | 8 | primitive |  |
| +48 | 4 | primitive |  |
| +52 | 16 | WeaponHeatBuildup | 16 |
| +68 | 1 | primitive |  |
| +72 | 32 | WeaponCameraShakeInfo | 32 |
| +104 | 4 | primitive |  |
| +108 | 4 | primitive |  |
| +112 | 4 | primitive |  |
| +116 | 4 | primitive |  |
| +120 | 4 | WindEffectTemplate |  |
| +124 | 4 | primitive |  |
| +128 | 8 | HitZoneClassValues | 8 |
| +136 | 8 | HitZoneClassValues | 8 |
| +144 | 4 | primitive |  |
| +148 | 1 | primitive |  |
| +152 | 72 | WeaponCasingEffectInfo | 72 |
| +224 | 8 | primitive |  |
| +232 | 4 | SurfaceImpactType |  |
| +236 | 1 | primitive |  |
| +237 | 1 | primitive |  |
| +240 | 8 | CApiVector2 | 8 |
| +248 | 4 | primitive |  |
| +252 | 4 | primitive |  |
| +256 | 4 | primitive |  |
| +260 | 4 | primitive |  |
| +264 | 4 | primitive |  |
| +268 | 4 | primitive |  |
| +272 | 4 | primitive |  |
| +276 | 4 | primitive |  |
| +280 | 4 | primitive |  |
| +288 | 8 | primitive |  |
| +296 | 8 | CApiVector2 | 8 |
| +304 | 224 | 0x9D5EFA1C | 28 |
| +528 | 4 | primitive |  |
| +532 | 4 | primitive |  |
| +536 | 4 | primitive |  |
| +540 | 4 | primitive |  |
| +544 | 4 | primitive |  |
| +548 | 4 | primitive |  |
| +552 | 4 | primitive |  |
| +556 | 1 | primitive |  |
| +560 | 4 | ProjectileZeroingQuality |  |
| +564 | 1 | primitive |  |
| +568 | 4 | primitive |  |
| +572 | 4 | primitive |  |
| +576 | 4 | ProjectileType |  |
| +584 | 8 | primitive |  |
| +592 | 1 | primitive |  |
| +596 | 4 | 0xC60F6AF4 |  |
| +600 | 12 | primitive |  |
| +612 | 1 | primitive |  |

## RagdollSyncComponentData → RagdollSyncComponent（1736 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 1680 | CrashingActorInfo | 112 |
| +1680 | 4 | primitive |  |
| +1684 | 4 | primitive |  |
| +1688 | 4 | primitive |  |
| +1692 | 4 | primitive |  |
| +1696 | 1 | primitive |  |
| +1700 | 8 | CApiVector2 | 8 |
| +1708 | 4 | primitive |  |
| +1712 | 4 | primitive |  |
| +1716 | 1 | primitive |  |
| +1720 | 4 | primitive |  |
| +1724 | 4 | primitive |  |
| +1728 | 4 | primitive |  |
| +1732 | 1 | primitive |  |

## RandomSlotComponentData → RandomSlotComponent（8 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 4 | primitive |  |
| +4 | 4 | primitive |  |

## RaycastSchedulerComponentData → RaycastSchedulerComponent（320 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 320 | 0xFBBEBF88 | 40 |

## RechargeComponentData → RechargeComponent（4 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 4 | primitive |  |

## ReinforcementLocationComponentData → ReinforcementLocationComponent（4 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 4 | primitive |  |

## RemoteTriggerComponentData → RemoteTriggerComponent（4 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 4 | AbilityId |  |

## ResourceDependencyComponentData → ResourceDependencyComponent（88 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 80 | primitive |  |
| +80 | 8 | primitive |  |

## RotationComponentData → RotationComponent（316 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 4 | primitive |  |
| +4 | 4 | primitive |  |
| +8 | 4 | primitive |  |
| +12 | 4 | AlignStrategy |  |
| +16 | 4 | primitive |  |
| +20 | 4 | primitive |  |
| +24 | 4 | primitive |  |
| +28 | 4 | primitive |  |
| +32 | 4 | primitive |  |
| +36 | 4 | primitive |  |
| +40 | 4 | primitive |  |
| +44 | 112 | WalkerFootInfo | 28 |
| +156 | 112 | WalkerFootInfo | 28 |
| +268 | 4 | primitive |  |
| +272 | 4 | primitive |  |
| +276 | 4 | primitive |  |
| +280 | 4 | primitive |  |
| +284 | 1 | primitive |  |
| +285 | 1 | primitive |  |
| +288 | 16 | AlignmentLimits | 16 |
| +304 | 4 | primitive |  |
| +308 | 4 | primitive |  |
| +312 | 4 | primitive |  |

## RotationSoundPlayerComponentData → RotationSoundPlayerComponent（60 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 56 | SoundSourceEntry | 28 |
| +56 | 4 | primitive |  |

## RouteNavigationComponentData → RouteNavigationComponent（4 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 4 | primitive |  |

## SearchlightEnemyComponentData → SearchlightEnemyComponent（64 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 64 | SearchLightSettings | 32 |

## SeatCollectionComponentData → SeatCollectionComponent（424 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 4 | TransitionId |  |
| +8 | 256 | Passenger | 16 |
| +264 | 1 | primitive |  |
| +265 | 1 | primitive |  |
| +266 | 1 | primitive |  |
| +267 | 1 | primitive |  |
| +268 | 1 | primitive |  |
| +269 | 1 | primitive |  |
| +270 | 1 | primitive |  |
| +271 | 1 | primitive |  |
| +272 | 1 | primitive |  |
| +273 | 22 | primitive |  |
| +296 | 4 | primitive |  |
| +300 | 4 | primitive |  |
| +304 | 1 | primitive |  |
| +305 | 1 | primitive |  |
| +306 | 1 | primitive |  |
| +307 | 1 | primitive |  |
| +308 | 88 | ActiveAimConstraint | 4 |
| +396 | 22 | primitive |  |

## SeekingMissileComponentData → SeekingMissileComponent（272 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 4 | SeekingMissileTargetingMode |  |
| +4 | 4 | primitive |  |
| +8 | 1 | primitive |  |
| +12 | 4 | primitive |  |
| +16 | 4 | primitive |  |
| +20 | 4 | primitive |  |
| +24 | 4 | primitive |  |
| +28 | 4 | primitive |  |
| +32 | 4 | primitive |  |
| +36 | 4 | primitive |  |
| +40 | 4 | primitive |  |
| +44 | 4 | primitive |  |
| +48 | 4 | primitive |  |
| +52 | 4 | primitive |  |
| +56 | 4 | primitive |  |
| +60 | 4 | primitive |  |
| +64 | 4 | primitive |  |
| +68 | 4 | primitive |  |
| +72 | 4 | primitive |  |
| +76 | 4 | primitive |  |
| +80 | 4 | primitive |  |
| +84 | 4 | primitive |  |
| +88 | 4 | primitive |  |
| +92 | 4 | primitive |  |
| +96 | 4 | primitive |  |
| +100 | 4 | primitive |  |
| +104 | 4 | primitive |  |
| +108 | 4 | primitive |  |
| +112 | 48 | EffectSetting | 48 |
| +160 | 4 | primitive |  |
| +164 | 4 | primitive |  |
| +168 | 4 | primitive |  |
| +172 | 1 | primitive |  |
| +173 | 1 | primitive |  |
| +176 | 4 | ProjectileType |  |
| +180 | 68 | SeekingMissileDeviationSettings | 68 |
| +248 | 4 | primitive |  |
| +252 | 4 | primitive |  |
| +256 | 1 | primitive |  |
| +257 | 1 | primitive |  |
| +260 | 4 | primitive |  |
| +264 | 4 | primitive |  |

## SensorDangerComponentData → SensorDangerComponent（12 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 4 | primitive |  |
| +4 | 4 | primitive |  |
| +8 | 1 | primitive |  |

## SensorEarComponentData → SensorEarComponent（16 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 4 | primitive |  |
| +4 | 4 | primitive |  |
| +8 | 4 | primitive |  |
| +12 | 4 | NoiseTemplate |  |

## SensorEyeComponentData → SensorEyeComponent（44 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 4 | primitive |  |
| +4 | 4 | primitive |  |
| +8 | 4 | primitive |  |
| +12 | 4 | primitive |  |
| +16 | 4 | primitive |  |
| +20 | 4 | primitive |  |
| +24 | 1 | primitive |  |
| +28 | 4 | RaycastTemplate |  |
| +32 | 4 | EyeType |  |
| +36 | 4 | primitive |  |
| +40 | 4 | primitive |  |

## SensorProximityComponentData → SensorProximityComponent（4 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 4 | primitive |  |

## ShieldComponentData → ShieldComponent（296 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 4 | primitive |  |
| +4 | 4 | primitive |  |
| +8 | 4 | primitive |  |
| +12 | 4 | primitive |  |
| +16 | 4 | primitive |  |
| +20 | 1 | primitive |  |
| +24 | 4 | primitive |  |
| +28 | 4 | primitive |  |
| +32 | 4 | primitive |  |
| +36 | 4 | primitive |  |
| +40 | 4 | primitive |  |
| +44 | 4 | StatusEffectType |  |
| +48 | 4 | primitive |  |
| +56 | 8 | primitive |  |
| +64 | 8 | primitive |  |
| +72 | 4 | primitive |  |
| +76 | 4 | primitive |  |
| +80 | 4 | primitive |  |
| +84 | 4 | primitive |  |
| +88 | 4 | primitive |  |
| +92 | 4 | primitive |  |
| +96 | 4 | primitive |  |
| +100 | 4 | primitive |  |
| +104 | 4 | primitive |  |
| +108 | 1 | primitive |  |
| +109 | 1 | primitive |  |
| +112 | 4 | primitive |  |
| +116 | 1 | primitive |  |
| +120 | 4 | primitive |  |
| +124 | 4 | primitive |  |
| +128 | 4 | primitive |  |
| +132 | 4 | primitive |  |
| +136 | 4 | primitive |  |
| +140 | 4 | primitive |  |
| +144 | 4 | primitive |  |
| +148 | 4 | primitive |  |
| +152 | 4 | primitive |  |
| +156 | 4 | primitive |  |
| +160 | 4 | HitEffectReceiverType |  |
| +164 | 1 | primitive |  |
| +168 | 4 | ShieldBlockMeleeType |  |
| +172 | 4 | primitive |  |
| +176 | 4 | 0xAA1BEF3C |  |
| +180 | 1 | primitive |  |
| +184 | 4 | primitive |  |
| +188 | 1 | primitive |  |
| +192 | 80 | HealthEventTrigger | 20 |
| +272 | 4 | primitive |  |
| +280 | 8 | primitive |  |
| +288 | 1 | primitive |  |

## ShieldControllerComponentData → ShieldControllerComponent（8 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 8 | primitive |  |

## ShieldHitFilterComponentData → ShieldHitFilterComponent（4 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 4 | primitive |  |

## ShipComponentData → ShipComponent（8 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 4 | primitive |  |
| +4 | 4 | primitive |  |

## ShipCustomizationComponentData → ShipCustomizationComponent（12336 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 12336 | 0xAFA85A2A | 2056 |

## ShipCustomizationTargetComponentData → ShipCustomizationTargetComponent（68 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 24 | ShipCustomizationColorTargetInfo | 12 |
| +24 | 16 | ShipCustomizationMaterialTargetInfo | 8 |
| +40 | 24 | ShipCustomizationTextureTargetInfo | 12 |
| +64 | 4 | ShipCustomizationBannerStyle |  |

## ShipHellpodComponentData → ShipHellpodComponent（4 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 4 | primitive |  |

## ShipInventoryComponentData → ShipInventoryComponent（8 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 4 | primitive |  |
| +4 | 4 | primitive |  |

## ShipMasterComponentData → ShipMasterComponent（132 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 64 | primitive |  |
| +64 | 64 | primitive |  |
| +128 | 4 | primitive |  |

## ShipModulesSyncComponentData → ShipModulesSyncComponent（40 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 40 | primitive |  |

## ShipPropVisibilityComponentData → ShipPropVisibilityComponent（36 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 1 | primitive |  |
| +4 | 16 | primitive |  |
| +20 | 16 | primitive |  |

## ShipTeleporterComponentData → ShipTeleporterComponent（12 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 4 | primitive |  |
| +4 | 4 | primitive |  |
| +8 | 4 | primitive |  |

## ShowOnMapComponentData → ShowOnMapComponent（48 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 1 | primitive |  |
| +1 | 1 | primitive |  |
| +8 | 8 | primitive |  |
| +16 | 8 | primitive |  |
| +24 | 4 | primitive |  |
| +28 | 4 | primitive |  |
| +32 | 1 | primitive |  |
| +36 | 4 | primitive |  |
| +40 | 1 | primitive |  |
| +41 | 1 | primitive |  |
| +42 | 1 | primitive |  |
| +43 | 1 | primitive |  |

## SpawnLinkComponentData → SpawnLinkComponent（28 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 1 | primitive |  |
| +4 | 4 | primitive |  |
| +8 | 4 | primitive |  |
| +12 | 4 | primitive |  |
| +16 | 4 | primitive |  |
| +20 | 4 | primitive |  |
| +24 | 4 | primitive |  |

## SpawnOnPlayersComponentData → SpawnOnPlayersComponent（56 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 8 | CApiVector2 | 8 |
| +8 | 8 | CApiVector2 | 8 |
| +16 | 8 | primitive |  |
| +24 | 8 | CApiVector2 | 8 |
| +32 | 4 | primitive |  |
| +36 | 1 | primitive |  |
| +37 | 1 | primitive |  |
| +40 | 4 | primitive |  |
| +44 | 1 | primitive |  |
| +45 | 1 | primitive |  |
| +46 | 1 | primitive |  |
| +48 | 4 | primitive |  |

## SpottableComponentData → SpottableComponent（72 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 4 | primitive |  |
| +4 | 8 | CApiVector2 | 8 |
| +12 | 8 | CApiVector2 | 8 |
| +20 | 4 | HudMarkerType |  |
| +24 | 1 | primitive |  |
| +28 | 4 | primitive |  |
| +32 | 1 | primitive |  |
| +36 | 20 | HudMarkerTypeOverride | 20 |
| +56 | 8 | primitive |  |
| +64 | 4 | TextureType |  |

## SprayWeaponComponentData → SprayWeaponComponent（224 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 4 | primitive |  |
| +4 | 4 | primitive |  |
| +8 | 4 | primitive |  |
| +12 | 4 | primitive |  |
| +16 | 4 | primitive |  |
| +24 | 56 | SprayWeaponStateInfo | 56 |
| +80 | 56 | SprayWeaponStateInfo | 56 |
| +136 | 56 | SprayWeaponStateInfo | 56 |
| +192 | 4 | primitive |  |
| +196 | 4 | ProjectileType |  |
| +200 | 4 | DamageInfoType |  |
| +204 | 4 | HitEffectDamageType |  |
| +208 | 1 | primitive |  |
| +212 | 4 | primitive |  |
| +216 | 4 | primitive |  |
| +220 | 4 | FireTemplate |  |

## SquadTransportComponentData → SquadTransportComponent（168 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 4 | primitive |  |
| +4 | 4 | primitive |  |
| +8 | 4 | primitive |  |
| +12 | 4 | primitive |  |
| +16 | 1 | primitive |  |
| +17 | 1 | primitive |  |
| +20 | 4 | TransportFormationType |  |
| +24 | 1 | primitive |  |
| +32 | 96 | UnitConditionalSoundEffect | 16 |
| +128 | 1 | primitive |  |
| +129 | 1 | primitive |  |
| +132 | 32 | 0x346D1AF4 |  |

## SquadTransportFormationComponentData → SquadTransportFormationComponent（48 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 48 | TransportFormation | 24 |

## StanceComponentData → StanceComponent（240 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 80 | StanceInfo | 80 |
| +80 | 80 | StanceInfo | 80 |
| +160 | 80 | StanceInfo | 80 |

## StaticPositionComponentData → StaticPositionComponent（1 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 1 | primitive |  |

## StatusEffectReceiverComponentData → StatusEffectReceiverComponent（46600 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 46528 | StatusEffectZoneInfo | 5816 |
| +46528 | 4 | primitive |  |
| +46532 | 4 | primitive |  |
| +46536 | 64 | 0x9E685A2E | 8 |

## StatusEffectVolumeComponentData → StatusEffectVolumeComponent（740 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 1 | primitive |  |
| +4 | 736 | StatusEffectVolumeInfo | 92 |

## StickyComponentData → StickyComponent（76 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 4 | 0xD79FD938 |  |
| +4 | 1 | primitive |  |
| +5 | 1 | primitive |  |
| +6 | 1 | primitive |  |
| +8 | 12 | CApiVector3 | 12 |
| +20 | 12 | CApiVector3 | 12 |
| +32 | 1 | primitive |  |
| +33 | 1 | primitive |  |
| +34 | 1 | primitive |  |
| +36 | 4 | primitive |  |
| +40 | 4 | primitive |  |
| +44 | 4 | DamageInfoType |  |
| +48 | 4 | HitEffectDamageType |  |
| +52 | 4 | SurfaceImpactType |  |
| +56 | 4 | primitive |  |
| +60 | 4 | AbilityId |  |
| +64 | 4 | AbilityId |  |
| +68 | 1 | primitive |  |
| +72 | 4 | primitive |  |

## StoryInteractableComponentData → StoryInteractableComponent（56 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 8 | primitive |  |
| +8 | 4 | primitive |  |
| +12 | 4 | primitive |  |
| +16 | 4 | primitive |  |
| +20 | 4 | primitive |  |
| +24 | 32 | primitive |  |

## StratagemBallComponentData → StratagemBallComponent（216 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 4 | primitive |  |
| +4 | 4 | primitive |  |
| +8 | 8 | primitive |  |
| +16 | 4 | primitive |  |
| +20 | 4 | primitive |  |
| +24 | 4 | primitive |  |
| +28 | 4 | primitive |  |
| +32 | 4 | primitive |  |
| +36 | 4 | primitive |  |
| +40 | 4 | primitive |  |
| +44 | 4 | primitive |  |
| +48 | 4 | primitive |  |
| +56 | 48 | EffectSetting | 48 |
| +104 | 48 | EffectSetting | 48 |
| +152 | 48 | EffectSetting | 48 |
| +200 | 4 | primitive |  |
| +204 | 4 | primitive |  |
| +208 | 4 | primitive |  |
| +212 | 4 | primitive |  |

## StratagemBlockerComponentData → StratagemBlockerComponent（20 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 4 | StratagemCategoryType |  |
| +4 | 4 | 0x5F7852C8 |  |
| +8 | 4 | primitive |  |
| +12 | 4 | primitive |  |
| +16 | 1 | primitive |  |

## StratagemFiresupportComponentData → StratagemFiresupportComponent（4 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 4 | primitive |  |

## StratagemScramblerComponentData → StratagemScramblerComponent（28 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 4 | StratagemCategoryType |  |
| +4 | 4 | primitive |  |
| +8 | 1 | primitive |  |
| +12 | 4 | primitive |  |
| +16 | 4 | primitive |  |
| +20 | 1 | primitive |  |
| +21 | 1 | primitive |  |
| +24 | 4 | StatusEffectType |  |

## TagComponentData → TagComponent（544 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 512 | Tag |  |
| +512 | 32 | Tag |  |

## TargetAimConstraintComponentData → TargetAimConstraintComponent（104 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 4 | primitive |  |
| +4 | 28 | AimConstraintInfo | 28 |
| +32 | 28 | AimConstraintInfo | 28 |
| +60 | 28 | AimConstraintInfo | 28 |
| +88 | 4 | primitive |  |
| +92 | 4 | primitive |  |
| +96 | 4 | primitive |  |
| +100 | 1 | primitive |  |

## TargetableFleetShipComponentData → TargetableFleetShipComponent（8 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 8 | primitive |  |

## TargetingComponentData → TargetingComponent（64 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 4 | primitive |  |
| +4 | 4 | primitive |  |
| +8 | 4 | primitive |  |
| +12 | 4 | primitive |  |
| +16 | 4 | primitive |  |
| +20 | 4 | primitive |  |
| +24 | 1 | primitive |  |
| +25 | 1 | primitive |  |
| +26 | 1 | primitive |  |
| +28 | 4 | primitive |  |
| +32 | 1 | primitive |  |
| +36 | 4 | primitive |  |
| +40 | 4 | primitive |  |
| +44 | 4 | primitive |  |
| +48 | 12 | CApiVector3 | 12 |
| +60 | 1 | primitive |  |
| +61 | 1 | primitive |  |
| +62 | 1 | primitive |  |
| +63 | 1 | primitive |  |

## ThrowableComponentData → ThrowableComponent（400 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 4 | primitive |  |
| +4 | 4 | primitive |  |
| +8 | 4 | primitive |  |
| +12 | 4 | primitive |  |
| +16 | 4 | primitive |  |
| +20 | 1 | primitive |  |
| +21 | 1 | primitive |  |
| +24 | 12 | CApiVector3 | 12 |
| +36 | 12 | CApiVector3 | 12 |
| +48 | 4 | primitive |  |
| +52 | 4 | primitive |  |
| +56 | 4 | primitive |  |
| +60 | 4 | primitive |  |
| +64 | 4 | AbilityId |  |
| +68 | 4 | AbilityId |  |
| +72 | 4 | primitive |  |
| +76 | 4 | primitive |  |
| +80 | 4 | primitive |  |
| +84 | 4 | primitive |  |
| +88 | 1 | primitive |  |
| +92 | 4 | primitive |  |
| +96 | 1 | primitive |  |
| +97 | 1 | primitive |  |
| +98 | 1 | primitive |  |
| +100 | 4 | primitive |  |
| +104 | 4 | InteractType |  |
| +108 | 4 | primitive |  |
| +112 | 4 | primitive |  |
| +116 | 4 | primitive |  |
| +120 | 4 | primitive |  |
| +124 | 4 | primitive |  |
| +128 | 48 | EffectSetting | 48 |
| +176 | 1 | primitive |  |
| +180 | 4 | primitive |  |
| +184 | 8 | 0x62C74EDA | 8 |
| +192 | 144 | 0xD8C3E99B | 24 |
| +336 | 4 | primitive |  |
| +340 | 4 | primitive |  |
| +344 | 4 | primitive |  |
| +348 | 1 | primitive |  |
| +352 | 4 | 0xC60F6AF4 |  |
| +356 | 4 | primitive |  |
| +360 | 1 | primitive |  |
| +364 | 4 | primitive |  |
| +368 | 4 | primitive |  |
| +372 | 4 | primitive |  |
| +376 | 4 | primitive |  |
| +380 | 4 | primitive |  |
| +384 | 4 | primitive |  |
| +388 | 4 | primitive |  |
| +392 | 4 | primitive |  |
| +396 | 4 | primitive |  |

## ThrowerComponentData → ThrowerComponent（752 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 752 | FormationSettings | 376 |

## ThrusterGroupComponentData → ThrusterGroupComponent（352 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 304 | ThrusterInfo | 76 |
| +304 | 4 | primitive |  |
| +308 | 4 | primitive |  |
| +312 | 4 | primitive |  |
| +316 | 4 | primitive |  |
| +320 | 4 | primitive |  |
| +324 | 4 | primitive |  |
| +328 | 4 | primitive |  |
| +332 | 4 | primitive |  |
| +336 | 4 | primitive |  |
| +340 | 4 | primitive |  |
| +344 | 4 | primitive |  |
| +348 | 4 | primitive |  |

## TrampleComponentData → TrampleComponent（56 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 48 | TrampleFootInfo | 8 |
| +48 | 8 | TrampleFootInfo | 8 |

## TransportComponentData → TransportComponent（40 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 4 | primitive |  |
| +4 | 4 | primitive |  |
| +8 | 4 | primitive |  |
| +12 | 12 | CApiVector3 | 12 |
| +24 | 4 | primitive |  |
| +28 | 4 | primitive |  |
| +32 | 1 | primitive |  |
| +36 | 4 | primitive |  |

## TriggerAreaLogicComponentData → TriggerAreaLogicComponent（64 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 32 | primitive |  |
| +32 | 24 | FactionType |  |
| +56 | 1 | primitive |  |
| +57 | 1 | primitive |  |
| +60 | 4 | RelevantEntityType |  |

## TruthTransmitterFactionComponentData → TruthTransmitterFactionComponent（384 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 384 | UnitMaterialTuple | 48 |

## TurretComponentData → TurretComponent（76 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 4 | primitive |  |
| +4 | 4 | primitive |  |
| +8 | 4 | primitive |  |
| +12 | 4 | primitive |  |
| +16 | 4 | primitive |  |
| +20 | 4 | primitive |  |
| +24 | 4 | primitive |  |
| +28 | 4 | primitive |  |
| +32 | 4 | primitive |  |
| +36 | 4 | primitive |  |
| +40 | 4 | primitive |  |
| +44 | 4 | primitive |  |
| +48 | 4 | primitive |  |
| +52 | 4 | primitive |  |
| +56 | 4 | primitive |  |
| +60 | 4 | primitive |  |
| +64 | 4 | primitive |  |
| +68 | 4 | primitive |  |
| +72 | 4 | primitive |  |

## TutorialComponentData → TutorialComponent（260 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 256 | primitive |  |
| +256 | 4 | primitive |  |

## TutorialTargetRangeComponentData → TutorialTargetRangeComponent（124 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 112 | TutorialTargetRangeStage | 16 |
| +112 | 4 | primitive |  |
| +116 | 4 | primitive |  |
| +120 | 4 | primitive |  |

## TwoPointChainAttachTargetComponentData → TwoPointChainAttachTargetComponent（8 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 8 | Tag |  |

## TwoPointChainComponentData → TwoPointChainComponent（136 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 8 | primitive |  |
| +8 | 1 | primitive |  |
| +12 | 4 | primitive |  |
| +16 | 4 | primitive |  |
| +20 | 4 | primitive |  |
| +24 | 4 | primitive |  |
| +28 | 4 | primitive |  |
| +32 | 4 | primitive |  |
| +36 | 4 | primitive |  |
| +40 | 4 | primitive |  |
| +44 | 4 | primitive |  |
| +48 | 4 | primitive |  |
| +52 | 4 | primitive |  |
| +56 | 4 | primitive |  |
| +60 | 4 | primitive |  |
| +64 | 4 | primitive |  |
| +68 | 4 | primitive |  |
| +72 | 4 | primitive |  |
| +76 | 4 | InventorySlot |  |
| +80 | 4 | primitive |  |
| +84 | 4 | primitive |  |
| +88 | 12 | CApiVector3 | 12 |
| +100 | 4 | primitive |  |
| +104 | 4 | primitive |  |
| +108 | 4 | primitive |  |
| +112 | 4 | primitive |  |
| +116 | 12 | CApiVector3 | 12 |
| +128 | 4 | primitive |  |

## UnitComponentData → UnitComponent（136 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 8 | primitive |  |
| +8 | 4 | primitive |  |
| +12 | 4 | primitive |  |
| +16 | 4 | primitive |  |
| +20 | 80 | primitive |  |
| +100 | 32 | primitive |  |
| +132 | 4 | AbilityId |  |

## UnitCustomizationComponentData → UnitCustomizationComponent（1080 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 480 | UnitCustomizationMaterialOverrides | 40 |
| +480 | 200 | UnitCustomizationMaterialOverrides | 40 |
| +680 | 200 | UnitCustomizationMaterialOverrides | 40 |
| +880 | 200 | UnitCustomizationMaterialOverrides | 40 |

## UploadDiscoveryComponentData → UploadDiscoveryComponent（48 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 4 | primitive |  |
| +4 | 4 | primitive |  |
| +8 | 4 | primitive |  |
| +12 | 4 | primitive |  |
| +16 | 4 | primitive |  |
| +20 | 4 | primitive |  |
| +24 | 4 | primitive |  |
| +28 | 1 | primitive |  |
| +29 | 1 | primitive |  |
| +30 | 1 | primitive |  |
| +32 | 4 | primitive |  |
| +36 | 4 | primitive |  |
| +40 | 4 | primitive |  |
| +44 | 4 | primitive |  |

## VehicleCollisionDamageComponentData → VehicleCollisionDamageComponent（208 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 4 | primitive |  |
| +4 | 4 | primitive |  |
| +8 | 4 | primitive |  |
| +12 | 4 | primitive |  |
| +16 | 4 | primitive |  |
| +20 | 4 | primitive |  |
| +24 | 4 | primitive |  |
| +28 | 4 | primitive |  |
| +32 | 4 | primitive |  |
| +36 | 4 | primitive |  |
| +40 | 4 | primitive |  |
| +44 | 4 | primitive |  |
| +48 | 4 | primitive |  |
| +52 | 4 | primitive |  |
| +56 | 4 | primitive |  |
| +60 | 4 | primitive |  |
| +64 | 4 | primitive |  |
| +68 | 4 | primitive |  |
| +72 | 4 | HitEffectDamageType |  |
| +76 | 4 | primitive |  |
| +80 | 24 | PhysicsImpactEffectInfo | 24 |
| +104 | 4 | primitive |  |
| +108 | 4 | primitive |  |
| +112 | 4 | primitive |  |
| +116 | 4 | 0x3418DAB8 |  |
| +120 | 1 | primitive |  |
| +121 | 1 | primitive |  |
| +122 | 1 | primitive |  |
| +123 | 1 | primitive |  |
| +124 | 4 | primitive |  |
| +128 | 4 | primitive |  |
| +132 | 4 | primitive |  |
| +136 | 4 | primitive |  |
| +140 | 4 | primitive |  |
| +144 | 4 | primitive |  |
| +148 | 4 | primitive |  |
| +152 | 4 | primitive |  |
| +156 | 4 | primitive |  |
| +160 | 4 | primitive |  |
| +164 | 4 | primitive |  |
| +168 | 4 | primitive |  |
| +172 | 4 | primitive |  |
| +176 | 4 | primitive |  |
| +180 | 4 | primitive |  |
| +184 | 4 | primitive |  |
| +188 | 4 | primitive |  |
| +192 | 4 | primitive |  |
| +196 | 4 | primitive |  |
| +200 | 4 | primitive |  |
| +204 | 1 | primitive |  |
| +205 | 1 | primitive |  |
| +206 | 1 | primitive |  |

## VehicleCollisionInfoComponentData → VehicleCollisionInfoComponent（4 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 4 | VehicleCollisionInfoTemplate |  |

## VehicleComponentData → VehicleComponent（3712 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 4 | VehicleState |  |
| +4 | 4 | VehicleState |  |
| +8 | 2048 | WheelInfo | 64 |
| +2056 | 1 | primitive |  |
| +2060 | 4 | primitive |  |
| +2064 | 4 | primitive |  |
| +2068 | 4 | primitive |  |
| +2072 | 8 | primitive |  |
| +2080 | 8 | primitive |  |
| +2088 | 8 | primitive |  |
| +2096 | 4 | primitive |  |
| +2100 | 4 | primitive |  |
| +2104 | 4 | primitive |  |
| +2108 | 4 | primitive |  |
| +2112 | 4 | primitive |  |
| +2116 | 4 | primitive |  |
| +2120 | 4 | primitive |  |
| +2124 | 4 | primitive |  |
| +2128 | 16 | VehicleWeatheringSettings | 16 |
| +2144 | 8 | CApiVector2 | 8 |
| +2152 | 4 | primitive |  |
| +2156 | 4 | primitive |  |
| +2160 | 4 | primitive |  |
| +2164 | 4 | primitive |  |
| +2168 | 4 | primitive |  |
| +2172 | 4 | primitive |  |
| +2176 | 4 | primitive |  |
| +2180 | 4 | primitive |  |
| +2184 | 4 | primitive |  |
| +2192 | 1280 | VehicleSplashEffectInfo | 160 |
| +3472 | 28 | InventorySlot |  |
| +3500 | 4 | primitive |  |
| +3504 | 24 | SuspensionInfo | 24 |
| +3528 | 24 | SuspensionInfo | 24 |
| +3552 | 24 | SuspensionInfo | 24 |
| +3576 | 24 | SuspensionInfo | 24 |
| +3600 | 24 | SuspensionInfo | 24 |
| +3624 | 32 | StatusEffectType |  |
| +3656 | 4 | primitive |  |
| +3660 | 4 | SurfaceImpactType |  |
| +3664 | 4 | primitive |  |
| +3668 | 4 | primitive |  |
| +3672 | 4 | primitive |  |
| +3676 | 4 | primitive |  |
| +3680 | 1 | primitive |  |
| +3681 | 1 | primitive |  |
| +3684 | 4 | HudVehicleInfoType |  |
| +3688 | 4 | primitive |  |
| +3692 | 1 | primitive |  |
| +3696 | 4 | primitive |  |
| +3700 | 4 | primitive |  |
| +3704 | 4 | primitive |  |

## VehicleCrashComponentData → VehicleCrashComponent（1728 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 1680 | CrashingActorInfo | 112 |
| +1680 | 1 | primitive |  |
| +1684 | 4 | primitive |  |
| +1688 | 4 | primitive |  |
| +1692 | 4 | primitive |  |
| +1696 | 1 | primitive |  |
| +1700 | 4 | primitive |  |
| +1704 | 4 | primitive |  |
| +1708 | 4 | primitive |  |
| +1712 | 4 | primitive |  |
| +1716 | 1 | primitive |  |
| +1717 | 1 | primitive |  |
| +1720 | 4 | primitive |  |

## VehicleElectricsComponentData → VehicleElectricsComponent（2592 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 4 | primitive |  |
| +4 | 4 | primitive |  |
| +8 | 4 | primitive |  |
| +12 | 4 | primitive |  |
| +16 | 4 | primitive |  |
| +24 | 2560 | VehicleLightInfo | 80 |
| +2584 | 4 | primitive |  |
| +2588 | 4 | primitive |  |

## VehicleLocomotionComponentData → VehicleLocomotionComponent（28 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 4 | VehicleState |  |
| +4 | 4 | VehicleState |  |
| +8 | 4 | primitive |  |
| +12 | 4 | primitive |  |
| +16 | 4 | primitive |  |
| +20 | 4 | primitive |  |
| +24 | 4 | primitive |  |

## VehicleMotionComponentData → VehicleMotionComponent（456 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 4 | primitive |  |
| +4 | 4 | primitive |  |
| +8 | 4 | primitive |  |
| +12 | 4 | primitive |  |
| +16 | 128 | primitive |  |
| +144 | 4 | primitive |  |
| +148 | 128 | primitive |  |
| +276 | 16 | primitive |  |
| +292 | 1 | primitive |  |
| +293 | 1 | primitive |  |
| +296 | 4 | primitive |  |
| +300 | 4 | primitive |  |
| +304 | 4 | primitive |  |
| +308 | 4 | primitive |  |
| +312 | 4 | primitive |  |
| +316 | 4 | SurfaceImpactType |  |
| +320 | 4 | primitive |  |
| +324 | 4 | primitive |  |
| +328 | 8 | VehiclePedalResistance | 8 |
| +336 | 8 | VehiclePedalResistance | 8 |
| +344 | 4 | primitive |  |
| +348 | 4 | primitive |  |
| +352 | 4 | primitive |  |
| +356 | 4 | primitive |  |
| +360 | 4 | primitive |  |
| +364 | 4 | primitive |  |
| +368 | 4 | primitive |  |
| +372 | 4 | primitive |  |
| +376 | 4 | primitive |  |
| +380 | 4 | primitive |  |
| +384 | 12 | VehicleOffroadModeInfo | 12 |
| +396 | 32 | primitive |  |
| +428 | 1 | primitive |  |
| +429 | 1 | primitive |  |
| +430 | 1 | primitive |  |
| +432 | 4 | primitive |  |
| +436 | 4 | primitive |  |
| +440 | 4 | primitive |  |
| +444 | 4 | primitive |  |
| +448 | 4 | primitive |  |
| +452 | 1 | primitive |  |

## VehicleShuttleComponentData → VehicleShuttleComponent（28 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 1 | primitive |  |
| +1 | 1 | primitive |  |
| +4 | 4 | primitive |  |
| +8 | 4 | primitive |  |
| +12 | 4 | primitive |  |
| +16 | 4 | primitive |  |
| +20 | 4 | primitive |  |
| +24 | 4 | primitive |  |

## VehicleStorageComponentData → VehicleStorageComponent（128 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 128 | StorageSlot | 16 |

## VehicleTracksComponentData → VehicleTracksComponent（1272 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 24 | 0x7E3821F0 | 24 |
| +24 | 72 | 0x7475728B | 72 |
| +96 | 1152 | 0x7D00AA16 | 36 |
| +1248 | 4 | primitive |  |
| +1252 | 4 | primitive |  |
| +1256 | 4 | primitive |  |
| +1260 | 4 | primitive |  |
| +1264 | 4 | primitive |  |
| +1268 | 1 | primitive |  |

## VisibilityComponentData → VisibilityComponent（12 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 4 | primitive |  |
| +4 | 4 | primitive |  |
| +8 | 4 | primitive |  |

## VisibilityMaskComponentData → VisibilityMaskComponent（640 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 512 | VisibilityMaskInfo | 8 |
| +512 | 128 | VisibilityMaskRandomization | 32 |

## VistaEffectComponentData → VistaEffectComponent（4 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 4 | primitive |  |

## VistaShipPositionComponentData → VistaShipPositionComponent（16 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 8 | CApiVector2 | 8 |
| +8 | 8 | CApiVector2 | 8 |

## VoIntensityComponentData → VoIntensityComponent（124 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 120 | VoIntensityLevel | 40 |
| +120 | 4 | primitive |  |

## WarHologramComponentData → WarHologramComponent（44 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 4 | primitive |  |
| +4 | 4 | primitive |  |
| +8 | 4 | primitive |  |
| +12 | 4 | primitive |  |
| +16 | 4 | primitive |  |
| +20 | 4 | primitive |  |
| +24 | 4 | primitive |  |
| +28 | 4 | primitive |  |
| +32 | 4 | primitive |  |
| +36 | 4 | primitive |  |
| +40 | 4 | primitive |  |

## WeaponAssistedReloadComponentData → WeaponAssistedReloadComponent（104 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 4 | AbilityId |  |
| +4 | 4 | AbilityId |  |
| +8 | 4 | primitive |  |
| +12 | 1 | primitive |  |
| +16 | 4 | primitive |  |
| +20 | 4 | primitive |  |
| +24 | 12 | CApiVector3 | 12 |
| +36 | 12 | CApiVector3 | 12 |
| +48 | 4 | primitive |  |
| +52 | 12 | CApiVector3 | 12 |
| +64 | 12 | CApiVector3 | 12 |
| +76 | 12 | CApiVector3 | 12 |
| +88 | 12 | CApiVector3 | 12 |
| +100 | 4 | primitive |  |

## WeaponAttachmentComponentData → WeaponAttachmentComponent（4 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 4 | primitive |  |

## WeaponChargeComponentData → WeaponChargeComponent（216 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 72 | ChargeStateSetting | 24 |
| +72 | 48 | ProjectileMultipliers | 48 |
| +120 | 4 | primitive |  |
| +124 | 4 | primitive |  |
| +128 | 4 | primitive |  |
| +132 | 4 | primitive |  |
| +136 | 4 | primitive |  |
| +140 | 4 | primitive |  |
| +144 | 4 | primitive |  |
| +152 | 8 | primitive |  |
| +160 | 8 | primitive |  |
| +168 | 4 | primitive |  |
| +172 | 4 | primitive |  |
| +176 | 4 | primitive |  |
| +180 | 4 | primitive |  |
| +184 | 1 | primitive |  |
| +185 | 1 | primitive |  |
| +188 | 4 | primitive |  |
| +192 | 4 | primitive |  |
| +196 | 4 | primitive |  |
| +200 | 4 | ExplosionType |  |
| +204 | 8 | 0xE5073B6A | 8 |

## WeaponCustomizationComponentData → WeaponCustomizationComponent（4872 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 80 | WeaponDefaultAttachment | 8 |
| +80 | 40 | WeaponCustomizationSlot |  |
| +120 | 8 | primitive |  |
| +128 | 8 | primitive |  |
| +136 | 4 | primitive |  |
| +140 | 4 | primitive |  |
| +144 | 8 | primitive |  |
| +152 | 8 | primitive |  |
| +160 | 8 | primitive |  |
| +168 | 8 | CApiVector2 | 8 |
| +176 | 8 | primitive |  |
| +184 | 8 | primitive |  |
| +192 | 8 | primitive |  |
| +200 | 4480 | WeaponMaterialOverride | 4480 |
| +4680 | 52 | WeaponTriggerSettings | 52 |
| +4732 | 1 | primitive |  |
| +4736 | 96 | primitive |  |
| +4832 | 1 | primitive |  |
| +4836 | 4 | 0xC3C01430 |  |
| +4840 | 1 | primitive |  |
| +4844 | 4 | primitive |  |
| +4848 | 4 | primitive |  |
| +4852 | 4 | WeaponCustomizationIKAttach |  |
| +4856 | 4 | primitive |  |
| +4860 | 4 | primitive |  |
| +4864 | 4 | AbilityId |  |

## WeaponDataComponentData → WeaponDataComponent（1272 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 60 | RecoilInfo | 60 |
| +60 | 24 | RecoilModifiers | 24 |
| +84 | 12 | SpreadInfo | 12 |
| +96 | 8 | SpreadModifiers | 8 |
| +104 | 4 | primitive |  |
| +108 | 4 | primitive |  |
| +112 | 1 | primitive |  |
| +116 | 12 | CApiVector3 | 12 |
| +128 | 4 | primitive |  |
| +132 | 1 | NoiseTemplate |  |
| +136 | 4 | primitive |  |
| +140 | 4 | primitive |  |
| +144 | 4 | FireMode |  |
| +148 | 4 | FireMode |  |
| +152 | 4 | FireMode |  |
| +156 | 4 | FireMode |  |
| +160 | 24 | 0x81E38472 | 24 |
| +184 | 8 | WeaponFunctionInfo | 8 |
| +192 | 32 | 0xB8F71D14 | 8 |
| +224 | 8 | primitive |  |
| +232 | 1 | primitive |  |
| +236 | 96 | primitive |  |
| +332 | 4 | primitive |  |
| +336 | 1 | primitive |  |
| +340 | 8 | CApiVector2 | 8 |
| +348 | 12 | CApiVector3 | 12 |
| +360 | 8 | CApiVector2 | 8 |
| +368 | 1 | primitive |  |
| +372 | 12 | CApiVector3 | 12 |
| +384 | 1 | primitive |  |
| +388 | 4 | primitive |  |
| +392 | 4 | primitive |  |
| +396 | 1 | primitive |  |
| +400 | 8 | CApiVector2 | 8 |
| +408 | 8 | CApiVector2 | 8 |
| +416 | 1 | primitive |  |
| +417 | 1 | primitive |  |
| +418 | 1 | primitive |  |
| +419 | 1 | primitive |  |
| +420 | 1 | primitive |  |
| +424 | 4 | primitive |  |
| +428 | 4 | primitive |  |
| +432 | 4 | primitive |  |
| +436 | 1 | primitive |  |
| +440 | 4 | CrosshairWeaponType |  |
| +444 | 48 | 0x4C18DE6F | 12 |
| +492 | 4 | primitive |  |
| +496 | 4 | primitive |  |
| +500 | 4 | AbilityId |  |
| +504 | 1 | primitive |  |
| +508 | 4 | primitive |  |
| +512 | 4 | primitive |  |
| +516 | 4 | primitive |  |
| +520 | 4 | primitive |  |
| +524 | 4 | primitive |  |
| +528 | 4 | primitive |  |
| +532 | 4 | primitive |  |
| +536 | 4 | primitive |  |
| +540 | 4 | primitive |  |
| +544 | 384 | EffectSetting | 48 |
| +928 | 32 | UnitNodeScale | 16 |
| +960 | 4 | primitive |  |
| +964 | 4 | primitive |  |
| +968 | 4 | primitive |  |
| +972 | 4 | primitive |  |
| +976 | 4 | primitive |  |
| +980 | 4 | AbilityId |  |
| +984 | 4 | AbilityId |  |
| +988 | 4 | AbilityId |  |
| +992 | 1 | primitive |  |
| +996 | 64 | WeaponStatModifierSetting | 8 |
| +1064 | 8 | primitive |  |
| +1072 | 8 | primitive |  |
| +1080 | 160 | 0x2F79AD03 | 20 |
| +1240 | 4 | AbilityId |  |
| +1244 | 4 | primitive |  |
| +1248 | 4 | primitive |  |
| +1252 | 4 | primitive |  |
| +1256 | 4 | primitive |  |
| +1260 | 1 | primitive |  |
| +1264 | 4 | primitive |  |

## WeaponFlashlightComponentData → WeaponFlashlightComponent（52 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 4 | FlashlightMode |  |
| +4 | 4 | primitive |  |
| +8 | 4 | primitive |  |
| +12 | 4 | primitive |  |
| +16 | 4 | primitive |  |
| +20 | 32 | primitive |  |

## WeaponHeatComponentData → WeaponHeatComponent（592 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 72 | HeatLevelSetting | 24 |
| +72 | 4 | primitive |  |
| +76 | 4 | primitive |  |
| +80 | 1 | primitive |  |
| +84 | 4 | primitive |  |
| +88 | 4 | primitive |  |
| +92 | 4 | primitive |  |
| +96 | 4 | primitive |  |
| +100 | 4 | primitive |  |
| +104 | 4 | primitive |  |
| +108 | 4 | primitive |  |
| +112 | 4 | primitive |  |
| +116 | 4 | primitive |  |
| +120 | 4 | primitive |  |
| +124 | 4 | primitive |  |
| +128 | 4 | primitive |  |
| +132 | 4 | primitive |  |
| +136 | 4 | primitive |  |
| +140 | 4 | primitive |  |
| +144 | 1 | primitive |  |
| +148 | 4 | primitive |  |
| +152 | 4 | primitive |  |
| +156 | 4 | primitive |  |
| +160 | 1 | primitive |  |
| +161 | 1 | primitive |  |
| +164 | 4 | primitive |  |
| +168 | 4 | primitive |  |
| +172 | 4 | primitive |  |
| +176 | 4 | primitive |  |
| +180 | 4 | primitive |  |
| +184 | 4 | primitive |  |
| +188 | 4 | primitive |  |
| +192 | 1 | primitive |  |
| +196 | 288 | HeatMaterialSetting | 72 |
| +484 | 4 | primitive |  |
| +488 | 4 | primitive |  |
| +492 | 4 | primitive |  |
| +496 | 4 | primitive |  |
| +500 | 4 | primitive |  |
| +504 | 4 | primitive |  |
| +508 | 4 | primitive |  |
| +512 | 4 | primitive |  |
| +516 | 4 | primitive |  |
| +520 | 4 | primitive |  |
| +524 | 4 | primitive |  |
| +528 | 4 | primitive |  |
| +536 | 8 | primitive |  |
| +544 | 8 | primitive |  |
| +552 | 8 | primitive |  |
| +560 | 8 | primitive |  |
| +568 | 8 | primitive |  |
| +576 | 8 | primitive |  |
| +584 | 4 | AbilityId |  |
| +588 | 4 | primitive |  |

## WeaponLaserComponentData → WeaponLaserComponent（24 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 8 | primitive |  |
| +8 | 8 | primitive |  |
| +16 | 4 | primitive |  |
| +20 | 4 | primitive |  |

## WeaponLinkedAmmoComponentData → WeaponLinkedAmmoComponent（56 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 8 | Tag |  |
| +8 | 4 | WeaponLinkedAmmoMode |  |
| +12 | 4 | InventorySlot |  |
| +16 | 4 | primitive |  |
| +20 | 4 | primitive |  |
| +24 | 4 | primitive |  |
| +28 | 4 | primitive |  |
| +32 | 1 | primitive |  |
| +36 | 4 | Easing |  |
| +40 | 1 | primitive |  |
| +44 | 4 | primitive |  |
| +48 | 4 | primitive |  |

## WeaponLinkerComponentData → WeaponLinkerComponent（20 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 4 | WeaponLinkerAttach |  |
| +4 | 4 | primitive |  |
| +8 | 4 | primitive |  |
| +12 | 4 | AbilityId |  |
| +16 | 1 | primitive |  |
| +17 | 1 | primitive |  |

## WeaponMagazineComponentData → WeaponMagazineComponent（160 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 4 | MagazineType |  |
| +4 | 132 | MagazinePattern | 132 |
| +136 | 4 | primitive |  |
| +140 | 4 | primitive |  |
| +144 | 4 | primitive |  |
| +148 | 4 | primitive |  |
| +152 | 4 | primitive |  |
| +156 | 1 | primitive |  |
| +157 | 1 | primitive |  |

## WeaponReloadComponentData → WeaponReloadComponent（80 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 1 | primitive |  |
| +1 | 1 | primitive |  |
| +4 | 4 | AbilityId |  |
| +8 | 48 | WeaponMagazineAnimEvent | 12 |
| +56 | 4 | primitive |  |
| +60 | 1 | primitive |  |
| +64 | 4 | primitive |  |
| +68 | 4 | primitive |  |
| +72 | 4 | primitive |  |
| +76 | 4 | primitive |  |

## WeaponRoundsComponentData → WeaponRoundsComponent（136 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 64 | WeaponRoundsAmmoInfo | 64 |
| +64 | 8 | WeaponRoundsAmmoType | 8 |
| +72 | 8 | CApiVector2 | 8 |
| +80 | 4 | primitive |  |
| +84 | 4 | primitive |  |
| +88 | 4 | primitive |  |
| +92 | 4 | primitive |  |
| +96 | 8 | CApiVector2 | 8 |
| +104 | 1 | primitive |  |
| +108 | 4 | primitive |  |
| +112 | 4 | primitive |  |
| +116 | 4 | primitive |  |
| +120 | 4 | primitive |  |
| +124 | 4 | primitive |  |
| +128 | 4 | primitive |  |
| +132 | 1 | primitive |  |

## WeaponScreenComponentData → WeaponScreenComponent（4 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 4 | WeaponScreenType |  |

## WeaponWielderComponentData → WeaponWielderComponent（36 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 4 | primitive |  |
| +4 | 4 | primitive |  |
| +8 | 8 | CApiVector2 | 8 |
| +16 | 8 | CApiVector2 | 8 |
| +24 | 1 | primitive |  |
| +25 | 1 | primitive |  |
| +26 | 1 | primitive |  |
| +27 | 1 | primitive |  |
| +28 | 1 | primitive |  |
| +32 | 4 | primitive |  |

## WeaponWindUpComponentData → WeaponWindUpComponent（36 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 4 | primitive |  |
| +4 | 4 | primitive |  |
| +8 | 4 | primitive |  |
| +12 | 4 | primitive |  |
| +16 | 4 | primitive |  |
| +20 | 4 | primitive |  |
| +24 | 4 | primitive |  |
| +28 | 4 | primitive |  |
| +32 | 1 | primitive |  |

## WeatherControlComponentData → WeatherControlComponent（40 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 4 | primitive |  |
| +4 | 4 | primitive |  |
| +8 | 4 | primitive |  |
| +12 | 4 | primitive |  |
| +16 | 4 | primitive |  |
| +20 | 4 | primitive |  |
| +24 | 1 | primitive |  |
| +25 | 1 | primitive |  |
| +28 | 4 | primitive |  |
| +32 | 4 | primitive |  |
| +36 | 4 | primitive |  |

## WeatheringComponentData → WeatheringComponent（124 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 4 | primitive |  |
| +4 | 4 | primitive |  |
| +8 | 1 | primitive |  |
| +12 | 4 | primitive |  |
| +16 | 4 | primitive |  |
| +20 | 4 | primitive |  |
| +24 | 4 | primitive |  |
| +28 | 4 | primitive |  |
| +32 | 4 | primitive |  |
| +36 | 4 | primitive |  |
| +40 | 4 | primitive |  |
| +44 | 4 | primitive |  |
| +48 | 4 | primitive |  |
| +52 | 4 | primitive |  |
| +56 | 4 | primitive |  |
| +60 | 4 | primitive |  |
| +64 | 4 | primitive |  |
| +68 | 4 | primitive |  |
| +72 | 4 | primitive |  |
| +76 | 4 | primitive |  |
| +80 | 4 | primitive |  |
| +84 | 4 | primitive |  |
| +88 | 4 | primitive |  |
| +92 | 4 | primitive |  |
| +96 | 4 | primitive |  |
| +100 | 12 | CApiVector3 | 12 |
| +112 | 4 | primitive |  |
| +116 | 4 | primitive |  |
| +120 | 4 | primitive |  |

## WieldableComponentData → WieldableComponent（32 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 1 | primitive |  |
| +4 | 4 | primitive |  |
| +8 | 4 | primitive |  |
| +12 | 4 | primitive |  |
| +16 | 4 | primitive |  |
| +20 | 4 | primitive |  |
| +24 | 4 | primitive |  |
| +28 | 1 | primitive |  |

## WorldLootManagerComponentData → WorldLootManagerComponent（1548 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 40 | primitive |  |
| +40 | 40 | primitive |  |
| +80 | 40 | primitive |  |
| +120 | 40 | primitive |  |
| +160 | 40 | primitive |  |
| +200 | 40 | primitive |  |
| +240 | 40 | primitive |  |
| +280 | 40 | primitive |  |
| +320 | 40 | primitive |  |
| +360 | 1184 | WorldLootSampleSpawnGroup | 148 |
| +1544 | 4 | primitive |  |

## WoundableComponentData → WoundableComponent（24 B）

| 偏移 | 大小 | 类型 | 类型字节 |
|---:|---:|---|---:|
| +0 | 8 | WoundLUT |  |
| +8 | 4 | primitive |  |
| +12 | 4 | primitive |  |
| +16 | 4 | primitive |  |

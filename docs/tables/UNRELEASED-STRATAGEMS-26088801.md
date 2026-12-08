# 未发布战备候选名单（build 26088801 · 额外战备路线）

<!-- BUILD-REFRESH:26926980 -->
> **build `26926980` 复核块** · 自动生成（`tools/doc_refresh.py`），改数值请改正文不要改这里
>
> 本文数值取自 **26088801**。下面这些是它依赖的表，在当前 build 上的实测状态：
>
> | 表 | 明文字节 | 当前几何 | 与上一 build |
> |---|---:|---|---|
> | `generated_entities` | 48,884,826 | 279 个组件块 | ✓ 整表变了，但本文提到的组件 stride 未变 |
> | `generated_stratagem_settings` | 78,312 | 14 组 · 167 行 × 392 B · 尾块 12,284 B | ◆ (82,376 → 78,312) |
>
> **有 1 张依赖表已变** ⇒ 引用这些表的几何 / 行号 / 行 id 必须按新 build 重取；其余结论不受影响。
>
> 全库几何口径见 [`TABLE-GEOMETRY-26926980`](TABLE-GEOMETRY-26926980.md)；逐篇状态见 [`BUILD-26926980-REFRESH`](BUILD-26926980-REFRESH.md)
<!-- /BUILD-REFRESH -->

> **一句话**：本 build 的战备表 **153 行**里，**85 行**是常规已发布、**41 行**是任务/子项、**2 行**自带
> `(NOT USED)` 标记、**9 行**是载具、剩下一小撮是**事件/彩蛋/未开放**。能当「额外战备」带进任务且
> **已经实机验证可用**的是 **M-104 Incinerator FRV（id 138）**；本页把剩下值得试的挑出来排好序。
>
> 机制与配方：[RECON-SHODAN-EXTRA-STRATAGEM](../cases/RECON-SHODAN-EXTRA-STRATAGEM-26088801.md)（`+0xC8`，不占配装位、跟链、成环崩）
>
> **2026-10-28 补**：本页只看「战备表内部名」。把 **SHODAN 4.1.0 名称表 + 本地 wiki 镜像的 `source` 字段**
> 叠进来做全量盘点后，结论修正见 [`UNRELEASED-INVENTORY-26088801`](UNRELEASED-INVENTORY-26088801.md)：
> 玩家向未发布战备共 **10 行**（本页 T1 的 8 条里 7 条已实机、加上本页漏掉的 **id 80 / 93 / 20** 三条未测）；
> 另外本页 §2 说的「无名行」实际是 **8 行 `name_id` 与 `upper_id` 双缺失**（id 36 / 114 / 135 / 89 / 119 / 48 / 98 / 62），
> 不是解析链漏了；且新增 **4 件未发布装备**（不属于战备路线）。
>
> **2026-10-28 实机**：那三条漏掉的 **id 80 / 93 / 20 一局验完，全部可用**（§3.1）⇒
> 本 build 的**玩家向未发布战备 10/10 全部实机验证通过**。

## 1 判据（三条，全部可离线复核）

| # | 判据 | 数据位置 |
|---|---|---|
| A | **内部名**直接从行里读：`+0x10`/`+0x14` 是组内字符串指针；名字里带 `(NOT USED)` = 原版自己标记未使用 | 行 `+0x10/+0x14` |
| B | **分类前缀**：`MISSIONS.*` / `MISSIONS CLAN STATION.*` / `[TUTORIAL]` / `TANK.*` / `SEAF Squad` = 任务脚本或子项，默认不进配装 | 内部名 |
| C | **能不能当呼叫用**（结构判据）：`+0x50` 使用次数、`+0x68` 冷却、`+0x3C` 投放方式、`+0x98/+0xA0` 载荷实体数组 | 行字段 |

统计（153 行）：

| 类别 | 行数 |
|---|---:|
| 已发布常规战备（含支援武器/背包/哨戒/轨道/飞鹰/载具已发售款） | **85** |
| 任务脚本 / 子项（判据 B） | **41** |
| 载具（VEHICLES.，其中 M-104 未发布） | **9** |
| 原版标记 `(NOT USED)` | **2** |
| 事件 / 彩蛋 / 未开放（非任务、无 wiki 页、结构像呼叫） | 若干（见 T1） |

## 2 T1 · 最值得试的候选（未发布 / 未使用 / 彩蛋）

| id | 内部名 | 显示名 | 使用次数 | 冷却 | 投放 | 载荷实体 | 备注 |
|---:|---|---|---:|---:|---:|---|---|
| **138** | `VEHICLES. FAST RECON VEHICLE (Ramming Flamethrower)` | 炽灼型快速侦察载具 | ∞ | 480 s | 3 | `2d85bfe3d8717fe5`（`frv_flamer`）+ shuttle | **✓ 实机：能带能叫**（本名单唯一已验证） |
| **36** | `EAGLE. (NOT USED) ADDITIONAL STRAFING RUNS` | （无名，**借 Eagle Strafing Run 的图标**） | 3 | 15 s | 0 | `23a60681dd4383ec` | **✓ 实机：能带能叫、效果 = Eagle Strafing Run；只有 4 次、用完不可用，Eagle Rearm 补不了它** |
| **150** | `EAGLE. (NOT USED) AIR-TO-AIR MISSLES` | Eagle Air-to-Air Missiles | 2 | 15 s | 0 | `dfbb9a0d8fa27d85` | **✓ 实机：有名字有图标、能用**；⚠ **会锁地面目标**（目标筛选未完成）|
| **64** | `ORBITAL. WALKING BARRAGE SMOKE` | Orbital Walking Barrage Smoke | ∞ | 120 s | 5 | `08d58cb1bf65f7a9` | **✓ 实机：有名字有图标、能用**（行走弹幕的烟雾版）|
| **145** | `ORBITAL CONFETTI` | Orbital Confetti | ∞ | 80 s | 1 | `aedc4a073fb4b925` | **✓ 实机：有名字有图标、能用**（纸屑轨道打击彩蛋）|
| **50** | `EAGLE FLY BY` | Eagle Fly By | 5 | 15 s | 0 | `2a275bb78bb20148` | **✓ 实机：有名字有图标、能用**（飞鹰掠过，纯演出）|
| **5** | `MISSIONS. ORBITAL ILLUMINATION FLARE` | Orbital Illumination Flare | ∞ | 30 s | 1 | 1 个实体 | **✓ 实机：有名字有图标、能用**（轨道照明弹）—— `MISSIONS.` 前缀的反例 |
| **119** | `SEAF Squad` | （无名） | ∞ | 120 s | 6 | `75f7e96af7dcd303` + `3ec790806d0b0540` | 投放类型 6（与载具/常规不同）；**✓ 实机：能带、能叫，但运输机投下空无一物** ⇒ 半成品行（有呼叫流程、无载荷生成） |

> 说明：`+0x3C` 投放方式：0=飞鹰空投、1=轨道、2=投掷/空投、3=载具空投、4=信标、5=行走弹幕、6=？（SEAF Squad 独有）。
>
> ★ **判据 B 的修正**：`MISSIONS.` 前缀**不等于**不能带 —— `id 5 ORBITAL ILLUMINATION FLARE` 就带着 `MISSIONS.` 前缀、实机却能正常呼叫（照明弹落地）。所以前缀只能当「优先级提示」，「能不能用」要实测。

### 2.1 ✓ 已验证可用（2026-10-25 一天内全部实机）

| id | 名字 | 实测现象 |
|---:|---|---|
| 138 | Incinerator FRV | 车辆正常投放、能开 |
| 36 | （无名）额外扫射 | 图标借 Eagle Strafing Run、效果同它；**只有 4 次充能**、Rearm 不补 |
| 150 | Eagle Air-to-Air Missiles | 有名字有图标、能打；⚠ **会锁地面目标**（目标筛选未完成） |
| 64 | Orbital Walking Barrage Smoke | 有名字有图标、能打（烟幕行走弹幕） |
| 145 | Orbital Confetti | 有名字有图标、能打（纸屑彩蛋） |
| 50 | Eagle Fly By | 有名字有图标、能用（飞鹰掠过，纯演出） |
| **5** | Orbital Illumination Flare | 有名字有图标、能用（**`MISSIONS.` 前缀也能带**） |

结论：**未发布战备的图标/名字大多在包里**（只有 36 / 119 这种真没 locid 的回退到占位或同族图标）；
所以「额外战备」是**把未发布内容带进正式任务**的稳定入口。

## 3 T2 · 任务 / 子项行（能带，但基本没意义；个别可能有惊喜）

| 组 | id |
|---|---|
| 任务物件（空投舱/钻机/旗帜/终端…） | 5, 7, 11, 17, 19, 29, 30, 37, 41, 43, 49, 67, 73, 74, 75, 79, 81, 82, 87, 88, 89, 97, 101, 105, 111, 114, 125, 126, 127, 131, 132, 135, 141, 149, 152 |
| 坦克换弹子项（无载荷、6 s 冷却） | 48, 98, 62 |
| 特殊 | 106（CLAN STATION 地毯轰炸）、50（Eagle Fly By）、145（Confetti） |

⚠ 任务行里 `MISSIONS. REINFORCEMENT BEACON`(127)、`MISSIONS CLAN STATION. Nuke`(135)、
`MISSIONS CLAN STATION. Carpet Bombing Run`(106) 这几条**结构上就是"叫东西下来"**，理论上可试；
但任务物件往往依赖任务状态（终端、目标点），带进普通任务可能无反应或报错。

### 3.1 本页漏掉的三条（2026-10-28 盘点补入；同日一局实机，**三条全通**）

| id | 内部名 | 显示名 | 投放 / 次数 / 冷却 | 为什么漏 | 实测 |
|---:|---|---|---|---|---|
| **80** | `CONSUMABLES. HEALTH PACK RACK` | Medical Supplies（医疗补给） | 2 / ∞ / 300 s | 不在 T1/T2 任何一组 | `✓✓` 有名字有图标、可用 |
| **93** | `PRESIDENT REWARDS. HEALTH PACK RACK` | Medical Supplies（与 80 同名） | 2 / 1 / 30 s | 同上 | `✓✓` 可用 |
| **20** | `PRESIDENT REWARDS. MEDIC BACKPACK` | `B/MED-18` MEDIC BACKPACK | 2 / 1 / 600 s | 同上 | `✓✓` 可用 |

测法（已实测有效）：`python tools/stratagem_extra.py --chain 34:80,93,20 --out out/stratagem-extra/medical.plain --seal`

**由此得到一条可推广的判据**（`✓✓ 实机`）：未发布行先看 `+0x3C 投放方式`——`2`（投掷/空投）一律能叫且真掉东西；
`6` 是坏的（`SEAF Squad` id 119：有呼叫流程、投下空的）。

旁证（`✓ 离线`）：本 build 字符串表里有 `<i=1> Free Medical Supplies</i> stratagem on all missions.`（1483406869）
—— Medical Supplies 是**任务修饰符赠予**的免费战备，所以它「不常驻商店」而不是「不存在」。

### 3.2 T2 里第一条例外：89 `MISSIONS. REMOTE EXPLOSIVES`（✓✓ 投放链通，2026-10-31 实机）

| 项 | 值 |
|---|---|
| 挂法 | `stratagem_extra.py --host 34 --extra 89`（挂在 RESUPPLY 上），只改战备表，保哈希 |
| 表字段 | `+0x3C` = **2 `HellpodDeployment`**（不是任务物件的 `Special=4`）；`+0x50` uses = **∞**；`+0x70` origin_type=1；`+0x94` cooldown_type=1；`+0xB8` hud_type=1(Mission)；`+0xC8` extra=0 |
| 资产声明 | `+0xA8` package = `0x28812689506A3E9C`（原版已声明 ⇒ **不需要驻留补丁**） |
| 名字 | `name_id`/`upper_id` 都不在字符串表 ⇒ **无名**（战备栏空白，同 36/114/135 一类） |
| 载荷（rack 58） | authored 4 槽、`spawn=2` ⇒ 每次掉 **2 件**：`0x38CB9C758E07BC58`（interactable **炸药**，交互类型 **31**）+ `0x8E7968D7E7AA4EAB`（other_item **遥控起爆器**，交互类型 13） |

**实机现象（一局）**：能带（战备栏多一条无名项）、能按、**真掉东西**；但载荷**落地瞬间爆炸**，捡不了。

判读：

| 层 | 结论 |
|---|---|
| 战备行本身 | **✓✓ 可用** —— 投放链完整，是 T2 任务物件组里**唯一一条投放链完全打通**的 |
| 失效点 | 载荷实体：炸药/起爆器是任务脚本物件，落地即引爆、没有可拾取形态 |
| 判据补充 | 「`+0x3C=2` 一律能叫且真掉东西」样本 3 → **4 条** |
| 附带 | **交互类型 31** 首次实机露头（炸药），但因其瞬间爆炸，拾取语义仍未证 |

回滚：`cp /d/mod/backups/strat-89/generated_stratagem_settings.installed-before.dl_bin "<game>/data/game/generated_stratagem_settings.dl_bin"`
（该备份已核对 = 原版明文）

#### 3.2.1 载荷可换 ⇒ 89 是「万能自定义战备槽」（✓✓ 实机，2026-10-31 二测）

既然战备行本身可用、失效只在载荷，那就**把载荷换掉**：rack 58 槽 0/1 = **LAS-44 Nova**（`0x73D84EAAE8C75342`）+ **LIFT-182 Warp Pack**（`0xB49756795D9B0E68`），`spawn=2` 不变。

| 项 | 值 |
|---|---|
| 实体改动 | rack 58 槽0 Nova / 槽1 Warp Pack（槽2/3 原炸药/起爆器保留但不生成），只差 17 字节 |
| 资产驻留 | `f6fb08cc02d24255.patch_5` = **Nova 整包 41 条**（toc 2,699,632＋gpu 10,451,488＋stream 3,058,480）；`patch_6` = **Warp 整包 50 条**（toc 3,521,040＋gpu 1,836,728＋stream 2,654,472）；宿主序号 0–6 连续 |
| 战备表 | RESUPPLY(34) `+0xC8` = 89（同 §3.2） |
| 实机 | **Nova 与 Warp Pack 都正常渲染、都能拾取** ✓✓ |

⇒ **89 = ∞ 次、无名、可直接调用、载荷完全由 rack 58 决定的自定义战备槽**：把任意可拾取实体写进 rack 58（配合资产整包驻留）就变成“多一个战备位”。
⇒ 代价：rack 58 原是任务脚本用的（REMOTE EXPLOSIVES 任务物件），改动后凡用到该任务目标的任务会受影响。

复现：

```bash
python tools/rack_edit.py --plain refs/dlbin/plaintext-26251122/generated_entities.dl_bin --rack 58     --slot 0=0x73D84EAAE8C75342 --slot 1=0xB49756795D9B0E68 --spawn 2 --out out/nova-warp/step1.plain
python tools/whole_package_patch.py build --package 601d726de9c3962f --host f6fb08cc02d24255 --index 5 --out D:/mod/out/nova-warp-res
python tools/whole_package_patch.py build --package 68f670405a504f68 --host f6fb08cc02d24255 --index 6 --out D:/mod/out/nova-warp-res
python tools/stratagem_extra.py --host 34 --extra 89 --out out/strat-89/step1.plain --seal

## 4 T3 · 已发布（85 行，仅作对照）

支援武器 / 背包 / 哨戒 / 轨道 / 飞鹰 / 已发售载具（M-102 Gunner FRV、M-103 Supply FRV、EXO 四款、TD-220/TD-110）。
判定方式：内部名是常规分类 + 有 locid 名字 + 军械库能看到。

## 5 怎么测（一次带 3 件）

`tools/stratagem_extra.py --chain` 一次挂整条链（`HOST:A,B,C` = HOST 送 A、A 送 B、B 送 C）：

```bash
# 例：带 Resupply 就同时来 36 / 150 / 64
python tools/stratagem_extra.py --chain 34:36,150,64 --out out/stratagem-extra/t1a.plain --seal
python tools/dlbin_deploy.py install --file generated_stratagem_settings.dl_bin     --sealed out/stratagem-extra/t1a.dl_bin
```

判读：

| 看到 | 结论 |
|---|---|
| 图标出现 + 能按呼叫码 + 掉下来预期的东西 | **可用**，记进 "可带未发布战备" 名单 |
| 图标出现但叫不动 | 行在表里、引擎侧没生成逻辑（半成品行） |
| 图标出现、能叫、**运输机投下空的** | 呼叫流程完整、**载荷没生成**（119 就是这个：结构像、资源/生成逻辑缺）|
| 能叫、效果正常，但**Eagle 只有 4 次且 Rearm 补不上** | Eagle 类额外战备只吃**共享充能池**；Rearm 的补弹目标不含「额外」条目（36 实测）|
| 完全没图标 | 该行被过滤（多半缺 locid 或投放类型没人处理） |
| 任务开始崩溃 | 该行缺运行时前置；一次只链一条再定位 |

⚠ 链路上会**覆盖**中间行原有的 `+0xC8`（Eagle 的 51 会被改掉）——测试完记得回到原版或重挂。

## 5.1 Eagle 类额外战备的一个坑（id 36 实测）

- 额外带来的 Eagle 条目**吃共享的 4 次充能**（不是它自己 `+0x50` 的 3 次）；
- **Eagle Rearm 补不到它** —— 说明 Rearm 的"装填目标"不是"表里所有 Eagle 行"，
  而是与**配装里被选中的条目**（或另一组字段）绑定；额外条目不在补弹名单里。

⇒ 想要"无限用的未发布 Eagle"，光靠 `+0xC8` 不够，得再看 Rearm 的目标集合怎么定。

## 5.2 给开发者的「成品配方」（照抄即可做出一份可用 mod，不需要我们打包）

目标：让玩家带着熟悉的战备进任务时，**额外**拿到未发布战备（不占 4 个自选位）。

**第一步：查 id**

```bash
python tools/stratagem_extra.py --show          # 153 行：id / 名字 / 当前额外战备
python tools/stratagem_extra.py --find FRV      # 按名字找 id（108 / 26 / 138）
```

**第二步：选形态**

| 形态 | 命令 | 效果 |
|---|---|---|
| 单挂 | `--host 34 --extra 138` | 带 Resupply → 多一件 M-104 |
| 链式（一件带一串） | `--chain 34:138,36,150` | 带 Resupply → M-104 → 额外扫射 → A2A 导弹（4 件） |
| 4+4 成品 | 见下方 | 4 个自选位各带 1 条未发布 |

**第三步：4+4 成品示例**（假设自选：Resupply / 轨道精准 / 哨戒机枪 / 飞鹰空袭）

```bash
# 每条宿主只挂 1 条目标（不串链，避免互相覆盖）——四次调用，同一份明文上累加
python tools/stratagem_extra.py --host 34  --extra 138 --out out/p1.plain          # Resupply → M-104
python tools/stratagem_extra.py --plain out/p1.plain --host 121 --extra 64 --out out/p2.plain   # 精准 → 烟幕行走弹幕
python tools/stratagem_extra.py --plain out/p2.plain --host 124 --extra 150 --out out/p3.plain  # 哨戒 → A2A 导弹
python tools/stratagem_extra.py --plain out/p3.plain --host 18  --extra 145 --out out/p4.plain --seal
python tools/dlbin_deploy.py install --file generated_stratagem_settings.dl_bin     --sealed out/p4.dl_bin
```

（`--plain <上一步产物>` 是链式追加的正确写法；每次都会重新解一个校正字、哈希回到原版锚点。）

**第四步：进游戏验收**

| 看什么 | 通过标准 |
|---|---|
| 战备条数量 | 4 + 额外（本页实测 6 正常；8 未测） |
| 图标 / 名字 | 未发布战备多数**自带**图标与名字；没有的回退成同族图标或占位虚框 |
| 叫出来 | 有实体/弹幕/车辆落地并生效（"空的" = 半成品，如 119） |

**第五步：回滚** —— `python tools/dlbin_deploy.py restore --file generated_stratagem_settings.dl_bin`

### 照做前必须知道的五条约束

1. **别造环**：引擎顺着 `+0xC8` 无限跟，成环在任务开始崩（`--chain` 已做重复检测，手改请自己查）。
2. **链会覆盖中间行原有的 `+0xC8`**：Eagle 全家原本 = 51（Rearm），串链会把它们改掉 —— 想做「4+4」请用上面**不串链**的写法。
3. **Eagle 类额外条目只有 4 次共享充能，且 Eagle Rearm 补不到它**（id 36 实测）。
4. **只改本机**：队友的战备表是他们的，看不到你的额外条目。
5. **哈希必须保持**：工具已内置（tail 宿主 + Murmur64A 复原）；手写脚本请沿用 `plain_edit.py` 的 tail 宿主流程，否则引擎校验失败。

## 5.3 Eagle 的 Rearm「装填目标集合」查清了：**不在数据里**

### 结论

`EAGLE. REARM`（id **51**，group 2 row 8）的行里**没有任何目标列表**：

| 检查 | 结果 |
|---|---|
| `+0x98` / `+0x9C`（payload 指针/计数） | **`0xFFFFFFFF` / `0xFFFFFFFF`** ⇒ payload 为空，行内没有 id 数组 |
| 行内其它字段 | 全是标量：`+0x60=15.0`（冷却）、`+0x68=150.0`（**rearm time**）、`+0x104=0x80`、`+0x188=7` 等 |
| 外部独立模型（HD2Runtime `schemas/stratagem_authoring_catalog.json`，94 条**已发布**战备） | `eagle.rearm_time`（= Rearm 行 `+0x68`）的 consumers **恰好是 8 条已发布 Eagle**：Airstrike / Strafing / 500kg / 110mm / Cluster / Napalm / Smoke / Gas —— **36 / 150 / 50 根本不在它的 94 条目录里** |

⇒ Rearm 的「装填目标」是**代码侧的战备花名册**（按已发布战备判定），不是表里的数组。
**数据路线改不了「让 Rearm 补一条未发布的 Eagle」**（没有可改的字段）。

### 但真正的问题有更好的解：`+0x50` 在 Eagle 上就是「每次 Rearm 后的可用次数」

HD2Runtime 的字段命名把这件事钉死了：

| 字段 | 我方偏移 | HD2Runtime 语义 | 说明 |
|---|---|---|---|
| `+0x50` | 80 | **`eagle.uses_per_rearm`**（Eagle 行）／`stratagem.max_uses`（普通行） | 同一条 u32，Eagle 上是"每次重新武装后能用几次" |
| `+0x68` | 104 | `stratagem.cooldown` / `eagle.rearm_time`（Rearm 行） | 前者 15 s，Rearm 行 150 s |
| `+0x104` | 260 | （车辆种类位，见 §2） | — |

⇒ **不需要 Rearm 来补**：把未发布 Eagle 的 `+0x50` 直接调大，它一次就带够次数。

```bash
# 例：两条未使用 Eagle 各给 20 次（原 3 / 2）
python tools/stratagem_tune.py --plain <vanilla_stratagem.plain> --out uses.plain     --edit "EAGLE. (NOT USED) ADDITIONAL STRAFING RUNS::uses=20"     --edit "EAGLE. (NOT USED) AIR-TO-AIR MISSLES::uses=20"
# 再挂成额外战备（工具见 §5.2）
python tools/stratagem_extra.py --plain uses.plain --chain 34:36,150 --out final.plain --seal
```

已装盘验证件：`out/stratagem-extra/uses-chain.dl_bin`（36/150 的 `+0x50 = 20`，链条 `34→36→150`，
150 原生还带 Rearm），明文哈希仍 = `0x04BBE33EF809862A`。

**次数语义已整轮实测过**（[STRATAGEM-FIELDS §5.2/§5.3](STRATAGEM-FIELDS-26088801.md)）：

| 事实 | 值 | 依据 |
|---|---|---|
| 面板显示 = `+0x50` **+1**（「Eagle 使用次数 +1」升级在显示前做加法） | 36 的 `+0x50=3` → 显示 **4** ✓ 对上 | 已发布 8 条 Eagle 整轮灌值实测 |
| **实用上限** = `2²⁴ − 1 = 16,777,215`（超过后「+1」被 float32 舍掉） | 16,777,216 → 显示 16,777,216（+1 丢失） | 同上（一次重启读整条曲线） |
| **回绕点** = `2³² − 128 = 4,294,967,168` | 写它 / 更大 ⇒ 显示 **0**（等于不能用） | 同上（`4,294,967,167 → 4,294,967,040`，`…168 → 0`） |
| 安全区间 | **1 … 2²⁴−1**；本次写 20 ⇒ 预期显示 **21** | — |
| Rearm 是否补它 | **补不到**（已实机） | 花名册在代码侧（见上） |

⚠ 该曲线是在**已发布** Eagle 上测的；未发布 Eagle 走的是同一条字段/显示路径（36 的 3→4 已对上），
所以 `+0x50` 调大这条路成立；只是「显示值」这一局的最终读数仍以面板为准。

## 6 三态

| 结论 | 态 |
|---|---|
| 153 行 = 85 已发布 + 41 任务/子项 + 9 载具 + 2 `NOT USED` + 少量彩蛋 | **✓ 离线**（内部名从行内字符串直接读） |
| M-104（138）可带可叫 | **✓ 实机**（2026-10-25） |
| 36 = 未使用的 Eagle 扫射，能带能叫、效果同 Strafing Run | **✓ 实机**（4 次充能；Rearm 不补） |
| 150 / 64 / 145 都能带、都能叫，且有名字有图标 | **✓ 实机**（三连链一次测完） |
| 50 Eagle Fly By / 5 Orbital Illumination Flare 同样可用 | **✓ 实机**（链 `34→50→5`）|
| Rearm 的装填目标集合 = 代码侧花名册（表里无 id 数组） | **✓ 离线**（Rearm 行 payload 空 + HD2Runtime 目录 8 条）|
| `+0x50` = Eagle 的 uses per rearm（调大即可给足次数） | **✓ 离线**（HD2Runtime 字段名）；**⚠ 待实机**确认显示值 |
| `MISSIONS.` 前缀不决定可用性 | **✓ 实机反例**（id 5）|
| 150 会锁地面目标（空中目标筛选未完成） | **✓ 实机观察** |
| 119 SEAF Squad | **✓ 实机**：可带可叫，**空投为空**（占位图标；判定为半成品行） |
| 任务行带进普通任务会怎样 | **⚠ 未证**（依赖任务状态，预期大多无反应） |

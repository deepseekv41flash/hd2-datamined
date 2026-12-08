# HealthComponentData 字段表（build 26088801）

<!-- BUILD-REFRESH:26926980 -->
> **build `26926980` 复核块** · 自动生成（`tools/doc_refresh.py`），改数值请改正文不要改这里
>
> 本文数值取自 **26088801**。下面这些是它依赖的表，在当前 build 上的实测状态：
>
> | 表 | 明文字节 | 当前几何 | 与上一 build |
> |---|---:|---|---|
> | `generated_entities` | 48,884,826 | 279 个组件块 | ◆ (47,259,396 → 48,884,826) |
>
> ★ **组件步长变了**：本文里这几个组件的字段偏移图**已失效**，要按新 stride 重取
>
> - `HealthComponentData` 22096 → 22072
> - `MountComponentData` 120 → 128
>
> **有 1 张依赖表已变** ⇒ 引用这些表的几何 / 行号 / 行 id 必须按新 build 重取；其余结论不受影响。
>
> 全库几何口径见 [`TABLE-GEOMETRY-26926980`](TABLE-GEOMETRY-26926980.md)；逐篇状态见 [`BUILD-26926980-REFRESH`](BUILD-26926980-REFRESH.md)
<!-- /BUILD-REFRESH -->

> ⚠ **build 26926980 已变（2026-12-08）**：行宽 22,096 → **22,072**（−24），
> 伤害区数组起点 **+520 → +512**；ⓐ **主血块头部被重排**（`+44` 的成员由 4 B 长成 8 B，
> 吞掉旧的 `+0x30 KillScore`）⇒ 主块字段**只有 `+0` health 可照用**，下表里
> constitution / durable_resistance / armor 的主块偏移已失效；
> ⓑ `DamageZone` 结构（552 B）**逐成员未变** ⇒ §3 的**区内偏移仍有效**。
> 结构推导版读法见 [`tools/enemy_stats.py`](../../tools/enemy_stats.py)。详见
> [`BUILD-26926980-DIFF`](../builds/BUILD-26926980-DIFF.md) §2、§3.2。

> **一句话**：`HealthComponentData` 是**主血量块 + 1 个默认区 + 38 个伤害区槽**的结构，
> 每行 **22,096 B**、伤害区从 `+520` 起、每槽 **552 B**。武器/载具/敌人/哨戒/可部署物**共用这一套 schema**。
>
> 三态：`✓✓` 实机验证过（HD2Runtime 的 live evidence）· `✓ 离线` 本 build 数据复核 · `⚠ 未证` 只有名字没验证。

## 1 几何

| 项 | 值 | 证据 |
|---|---|---|
| 类型哈希 | `0xB3915DE3` | `✓ 离线`（typelib + 本 build 明文） |
| 行大小 | **22,096 B** | `✓ 离线` |
| 行数 | 506 行（keyed 哈希图） | `✓ 离线` |
| 伤害区槽 | **38 个**，从 `+520` 起，每槽 **552 B** | `✓ 离线`（与 HD2Runtime 文档一致） |
| 区是否启用 | 区 `+96` 非 0 | `✓ 离线`（SHODAN 用同一判据） |

## 2 主块字段

| 偏移 | 类型 | 名字 | 含义 | 证据 |
|---:|---|---|---|---|
| `+0x000` | u32 | `health` | **主血量池** | `✓✓` 实机（敌人实测改过，载具 gameplay-proven） |
| `+0x004` | f32 | `regeneration` | **每秒回血** | `✓ 离线`（SHODAN `h+4`） |
| `+0x018` | u32 | **`constitution`** | **体质**（成员名 `constitution`，len 12） | `✓ 离线`（HD2Runtime schema + 本 build 复核） |
| `+0x01C` | f32 | **`constitution_rate`** | **体质速率**（成员名，len 23） | `✓ 离线` |
| `+0x030` | u32 | `KillScore` | 击杀计分（敌人用） | `✓ 离线`（HD2Runtime `events.md`） |
| `+0x10C` (268) | f32 | `durable_resistance` | **默认区耐伤比例 0–1**（1 = 只吃 durability 伤害） | `✓ 离线` |
| `+0x118` (280) | u32 | `armor` | **默认区护甲 0–10** | `✓✓` 实机（载具区护甲 gameplay-proven） |
| `+0x120` (288) | u32 | `max_armor` | 护甲上限（HD2Runtime `0.28.1` 报告用过） | `✓ 离线` |
| `+0x55E0` (21984) | u32 | `death` | 摧毁它的破坏等级（与 `destruction` 表联查） | `✓ 离线`（SHODAN `KINDS[TYPES.destruction].DEATH`） |

## 3 伤害区（38 槽 × 552 B，起点 `+520`）

| 偏移 | 类型 | 名字 | 含义 | 证据 |
|---:|---|---|---|---|
| `+0x060` (96) | u32 | — | **区是否启用**（非 0 = 有实体） | `✓ 离线` |
| `+0x0CC` (204) | f32 | `durable_resistance` | 该区耐伤比例 0–1 | `✓ 离线` |
| `+0x0D8` (216) | u32 | `armor` | **该区护甲** | `✓✓` 实机（敌人区护甲 live-proven） |
| `+0x0E0` (224) | u32 | `max_armor` | 该区护甲上限 | `✓ 离线`（HD2Runtime `0.28.1`） |
| `+0x0E8` (232) | u32 | `health` | **该区血量**（`-1` = 用主血量池） | `✓✓` 实机 |
| `+0x0EC` (236) | ? | `constitution` | 区体质（类型未定，按 f32 读恒 0） | `⚠ 未证` |
| `+0x0F8` (248) | f32 | `affects_main_health` | **该区伤害分摊到主血量的比例 0–1** | `✓✓` 实机（载具区） |
| `+0x144` (324) | f32 | `explosive_damage_percentage` | 该区爆炸伤害份额；**未设时是 `FLT_MAX` 哨兵** | `✓ 离线`（哨兵值实测见 §4） |
| `+0x0F4` (244) | u32 | **`fatal`?** | 该区是不是**致死部位**（wiki 解剖表的 `Fatal?` 列）：1 = 打爆它即整机死亡 | `⚠ 未证`（见 §9） |
| `+0x154` (340) | u32 | **`overflow_cap`?** | wiki 解剖表的 `Overflow Cap?` 列：1 = 转嫁到主血量的伤害被该区「血+体质」上限截断 | `⚠ 未证`（见 §9） |

> HD2Runtime 的两条读法约定（`✓`）：**wiki 的「爆炸伤害减免 25%」= 原生爆炸份额 0.75**；
> **「Durable 75%」= durable share 0.75**。哨兵：区血 `-1` = 用主池；爆炸份额未设 = 走另一个区。

## 4 本 build 实测校验（拿真实行读出来的值）

| 实体 | health | regen | constitution | const_rate | durable | armor | maxArmor | 活跃区 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| M-104 FRV（车） | 2900 | 0.00 | **400** | **-40.0** | 0.85 | 3 | 0 | 29 |
| **GATER A** | **12000** | 0.00 | **2000** | **-200.0** | 0.75 | **6** | 0 | 10 |
| 共享运输机 | 2500 | 0.00 | 0 | 0.0 | 0.00 | 3 | 4 | 4 |
| SEAF 专家 | 150 | 0.00 | 75 | -1.5 | 0.00 | 0 | 0 | 6 |

`+0x30 KillScore` 在这四个上都 = 0（它们不是敌人）；`+0x55E0 death` 也都 = 0。
区 0 的爆炸份额读出 `3.4028235e38` = **`FLT_MAX` 哨兵** ⇒ 该区未设爆炸份额（与 HD2Runtime 的说明一致）。

## 5 对 GATER「落地前被摧毁」的意义

**血量、体质、护甲三项都不支持「太脆」这个解释**：

| 量 | GATER | M-104（同路径投送、能存活） | 倍数 |
|---|---:|---:|---:|
| 主血量 | 12000 | 2900 | **4.1×** |
| 体质 `constitution` | 2000 | 400 | **5×** |
| 默认区护甲 | 6 | 3 | 2× |
| 耐伤比例 | 0.75 | 0.85 | 略低 |

⇒ 要把 GATER 弄成「落地前被摧毁」，靠这几项是解释不了的，得往**非血量机制**找：
`ObjectiveDynamicLinkComponentData`（已试：把 `+0x04`/`+0x08` 清 0，见
[UNRELEASED-INVENTORY](UNRELEASED-INVENTORY-26088801.md) §7.2.3）、吊挂尺寸、或区结构差异
（GATER 只有 10 个活跃区 vs M-104 的 29 个）。



> **2026-10-29 更正**：上面「往非血量机制找」的结论被 wiki 解剖表推翻了一半 —— 「太脆」确实不成立，但致死路径**仍是血量**：主血量被打空后还有 **10 秒 constitution 倒计时**（见 §8）。

## 6 证据来源

| 来源 | 给了什么 |
|---|---|
| **HD2Runtime** `docs/enemy-authoring.md` / `vehicle-authoring.md` | **带偏移的 schema 表**（`+0` / `+24` / `+28` / 区 `+216/+232/+248/+204/+236/+324`），以及 live-proven / gameplay-proven 的等级 |
| **SHODAN Stat Editor** `stat_editor.lua`（`body_rows` 等） | 偏移与标签互证：`+0` health、`+4` regen、`+268` durable、`+280` armor、区 `+96` 启用判据、区 `+204/+216/+232`、`DEATH = 21984` |
| HD2Runtime `docs/events.md` | `+0x30` = `KillScore` |
| **本 build 明文** | 几何（22,096 / 38×552 / 506 行）+ 上表全部实测值 |
| 本地 wiki 镜像 | **没有**组件级字段（wiki 只到玩家可见的「Durable %」「爆炸减免」），只能当语义佐证 |
| 网上（`shalzuth/HelldiversData`） | `data/components/HealthComponentData.json` 只给结构（`hashmap` + `HealthComponent` 数组），**没有字段名**；`data/` 下只有 `components / entities / enums / settings / translations`，无 `types/` |

## 7 未解

* 区 `+236 constitution` 的类型（按 f32 读恒 0，可能是 u8/u16）
* `+0x120 max_armor` 只在运输机上非 0，含义待验证
* `+0x55E0 death` 全部为 0，说明这批实体没用到「按破坏等级判定死亡」这条路径

## 8 外部对照：wiki 解剖表 × 本 build 实测（2026-10-29，`✓`）

[wiki.gg 的 GATER 页面](https://helldivers.wiki.gg/wiki/Ground_All-Terrain_Extraction_Rig_(GATER)) 给了**逐部件解剖表**
（Health / AV / Durable / % To Main / Constitution / Fatal / ExDR），与本 build 的 `HealthComponentData` 三方对上：

| 部件（wiki） | wiki 数值 | 本 build 对应位置 | 本 build 读值 | 一致 |
|---|---|---|---|---|
| Truck（主） | 12,000 / AV6 / Durable 75% / Constitution 2,000 [−200/s] / Fatal | `0x0801B6B3C5D12EBC` **主块** | hp **12000** / armor **6** / durable **0.75** / const **2000** / rate **−200** | `✓✓` |
| Autocannon | 1,000 / AV4 / Durable 100% | **独立实体** `0x9872EEB31A5F88FD` —— GATER `MountComponentData` **唯一**一条挂载，挂节点 `attach_turret` | hp **1000** / armor **4** / durable **1.0** | `✓✓` |
| Tires (10) | 1,500 / AV2 / Durable 70% / %ToMain **0%** / ExDR **65%** | GATER 主行的 **10 个活跃区** | 10× hp **1500** / armor **2** / durable **0.7** / `affects_main` **0** / 爆炸份额 **0.35** | `✓✓` |
| Oil Tanks | 300 / AV1 / Durable 70% / %ToMain **0%** / Fatal **No** / ExDR 65% | **全表找不到** | hp=300 的 14 行里没有一行是 AV1 + 0.7 | `✗` 不是实体 |

**三条独立结论**

1. 主块 `+0x10C (268) durable` / `+0x118 (280) armor` 现在有**外部独立对照**：
   AV6 与 75% 这组值只有从这两个偏移才读得出来（`HealthComponentData` 本身没有名字表）。
2. 区 `+0x144 (324)` = **1 − ExDR**：wiki 说轮胎 ExDR 65%，本 build 读 **0.35**，精确互补。
   （§3 表里写的「爆炸伤害份额」就是"吃多少"，不是"抗多少"。）
3. **油罐不是实体**：GATER 的 `MountComponentData` 只有一条挂载（机炮塔），
   `GoreComponentData`(33,488 B) / `HitReactComponentData`(4,836 B) 里也搜不到 300。
   ⇒ 油罐是**外观/可破坏部件**（wiki 提过「油罐会同时显示损坏与未损坏两种外观」的修复），
   **不是带 `HealthComponentData` 的独立对象**。

**constitution 的真实语义**（wiki 脚注 5）：它是「主血量或肢体血量打空之后才可能衰减」的**二级血池**，
不是"开局就按 −200/s 掉"。所以 GATER `2000 @ −200/s` 的含义是
**主血量归零后还能撑 10 秒**；M-104 `400 @ −40/s` 同样是 10 秒。

⇒ 这与「投下来之前才被摧毁」完全吻合：挤压/撞击在主血量上结算 → 主血归零 →
**10 秒体质倒计时** → 车在吊运途中（落地之前）爆炸。
`⚠ 未证`：这是"数据 + wiki 语义"的解释，还没有实机读数（判据见
[UNRELEASED-INVENTORY §7.2.7](UNRELEASED-INVENTORY-26088801.md)）。

## 9 解剖表的两个布尔列在数据里的落点（2026-10-29，`⚠ 未证`）

wiki 解剖表有两列是布尔：**`Overflow Cap?`** 与 **`Fatal?`**。对 2 150 个活跃区做取值普查后，
只剩两个「布尔型」槽没被认领：

| 槽 | 取值分布（2 150 个活跃区） | 判定依据 | 等级 |
|---|---|---|---|
| `+0x0F4 (244)` | `0×1311`, `1×839` | 与下一格互斥地成对出现，最像 `Fatal?` | `⚠ 未证` |
| `+0x154 (340)` | `1×1264`, `0×886` | **GATER 十个轮胎区全 = 1**，而 wiki 明写轮胎 `Overflow Cap? = Yes`；M-104 的非轮胎区全 = 0 | `⚠ 未证`（这条更像） |

**关键结论（用 GATER 做交叉验证）**：GATER 主行的 **10 个活跃区就是 10 个轮胎**
（hp 1500 / AV2 / durable 0.7 / `affects_main` 0 / 爆炸份额 0.35），
wiki 对轮胎写的是 `Fatal? = No`、`Overflow Cap? = Yes`
⇒ 数据里对应 `+0x0F4 = 0`、`+0x154 = 1`，与上表判读一致。

⇒ **GATER 身上没有任何致死部位**（唯一的 `Fatal = Yes` 是主血量池本身）。
这正好解释了 2026-10-29 的实机结果：**主血量拉到 10,000,000 仍然爆炸**
⇒ 杀死它的不是血量/分区系统，是**销毁调用（destroy / 自毁脚本 / 物理强制销毁）**。

要坐实 `+0x0F4 = Fatal?`，还需要一个「wiki 明写某子部位 `Fatal = Yes`」的实体做样本
（敌人解剖表里有这种部位），拿它的区字节看 `+0x0F4` 是否 = 1。

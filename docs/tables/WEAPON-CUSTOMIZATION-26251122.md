# 武器配件在明文表上吗？—— build 26251122 实测（三层模型复核）

<!-- BUILD-REFRESH:26926980 -->
> **build `26926980` 复核块** · 自动生成（`tools/doc_refresh.py`），改数值请改正文不要改这里
>
> 本文数值取自 **26251122**。下面这些是它依赖的表，在当前 build 上的实测状态：
>
> | 表 | 明文字节 | 当前几何 | 与上一 build |
> |---|---:|---|---|
> | `generated_credits_settings` | 368,228 | 1 组 · 4,515 行 × 64 B · 尾块 79,224 B | ✓ sha256 未变 |
> | `generated_entities` | 48,884,826 | 279 个组件块 | ◆ (47,259,396 → 48,884,826) |
> | `generated_entity_deltas` | 362,608 | 1 组 · 4,532 行 × 80 B · 尾块 20 B | ◆ (352,345 → 362,608) |
> | `generated_stratagem_settings` | 78,312 | 14 组 · 167 行 × 392 B · 尾块 12,284 B | ◆ (82,376 → 78,312) |
> | `generated_stratagem_upgrade_settings` | 133 | 1 组 · 1 行 × 64 B · 尾块 25 B | ✓ sha256 未变 |
> | `generated_weapon_customization_settings` | 31,056 | 9 组 · 254 行 × 88 B · 尾块 8,340 B | ◆ (30,824 → 31,056) |
> | `generated_zone_data` | 505,524 | 87 组 · 421 行 × 1064 B · 尾块 44,253 B | ◆ (518,478 → 505,524) |
>
> ★ **组件步长变了**：本文里这几个组件的字段偏移图**已失效**，要按新 stride 重取
>
> - `WeaponDataComponentData` 1240 → 1272
> - `InteractableComponentData` 1104 → 1136
>
> **有 5 张依赖表已变** ⇒ 引用这些表的几何 / 行号 / 行 id 必须按新 build 重取；其余结论不受影响。
>
> 全库几何口径见 [`TABLE-GEOMETRY-26926980`](TABLE-GEOMETRY-26926980.md)；逐篇状态见 [`BUILD-26926980-REFRESH`](BUILD-26926980-REFRESH.md)
<!-- /BUILD-REFRESH -->

> 起因（2026-10-30）：用户问「武器配件相关字段在明文表上吗？之前 memmod 时期做过但没做出来」。
> 旧文档：`HD2SDK-CommunityEdition/docs/attachment-layers.md`（2026-10-08，三层模型 L0/L1/L2）＋
> `las22-unlock-analysis.md`（LAS-22 解锁路线）。本篇是**在新 build 上的复核**，结论一句话：

**L0（出生默认挂载）✓✓ 在明文表上，已完整解出、可直接改文件；L1（可选/解锁清单）⚠ 明文里有候选表但未解；L2（玩家当前选择）✗ 仍不在明文。**

---

## 1. 三层在新 build 的位置

| 层 | 旧文档（memmod 期） | 本 build 26251122 实测 |
|---|---|---|
| **L0 出生默认挂载** | 运行期 4872 B 记录，Suzuka 用**内存写 8 B** | **✓✓ 明文表**：`WeaponCustomizationComponentData`，块 `0xEBA8F3D0`，在 **`generated_entities.dl_bin`** |
| **L1 可选配件/解锁清单** | 运行期登记表（184 B 记录 + 24 B 映射 + 管理槽 512×148 + 进度组 112 B/行），LAS-22 用 6 个硬编码 RVA 改 | **⚠ 未定**：明文里有 `generated_weapon_customization_settings.dl_bin`（30,824 B，9 个结构化块），是否就是 L1 的数据源**待验证** |
| **L2 玩家当前选择/预设** | 三方都没找到 owner | **✗ 仍不在明文**（推测在档案/服务端） |

> 旧文档 §6 明确记过：第三方把 L0 标为 `not proven current player selection`、受控实验得
> `NO_OWNER_IN_BOUNDED_SCOPE`。**「改 L0 到底会不会改出生挂载」这一环，当年我们也没有实机验证过。**

---

## 2. L0 表结构（离线实测）

| 项 | 值 |
|---|---|
| 块类型 id | `0xEBA8F3D0`（`typelib.type_id_of("WeaponCustomizationComponentData")`） |
| 位置 | `generated_entities.dl_bin`，275 块中的 1 块，`payload = 966,056 B` |
| 组成 | `ComponentIndexData` **6,272 B**（**392 个 16 B 槽**：`u64 实体键 + u32 行号 + u32 0`）＋ `WeaponCustomizationComponent` **959,784 B** |
| 行 | **196 行 × 4,872 B**（`959784 / 4872 = 197`，实占 196 行） |
| 行内布局 | `+0x00` 起最多 **10 个 entry**，每个 `8 B = (u32 slot, u32 optionId)`；**`slot == 0` 为终止符** |

slot 枚举（与旧文档一致）：`1=Underbarrel 2=Optics 3=PaintScheme 4=Muzzle 5=Magazine 6=AmmoType 7=AmmoTypeAlternate 8=Internals 9=Triggers`

### 普查结果（`refs/weapon-customization-l0-26251122.json`）

| 指标 | 值 |
|---|---|
| 行总数 | 196（有名 166 / 无名 30） |
| **非空 L0** | **116 行**；空 80 行 |
| slot 出现次数 | 1:61、2:91、3:58、4:49、5:30、6:26、7:4、8:11、9:11 |
| kind 分布 | primary_weapon 59、support_weapon 45、sidearm 28、unit 20、interactable 7、throwable 6 |

optionId → 名字的翻译用第三方目录 `refs/hd2runtime-repo/research/weapon-attachments-F5FEE03DCFDB.json`
（241 条，含 `debugName`、`slots`、`addPath`）—— **100% 对得上**，例如：

| 武器（行） | L0 |
|---|---|
| Evictor（28） | `2:REFLEX SIGHT` → `3:Default` |
| Punisher Plasma（34） | `2:HOLOGRAPHIC SIGHT` → `3:Default` |
| Slugger（31） | `2:TUBE REDDOT 1,5x` → `3:Default` |
| Trenchgun 系（35） | `1:Trenchgun Bayonet` → `2:No Optics` → `4:No Muzzle` → `3:Default` |
| Knight（19） | `5:Extended 弹匣` → `6:FULL METAL JACKET` → `4:No Muzzle` → `2:REFLEX SIGHT` → `3:Default` |
| **Flamethrower / Crisper / Sterilizer** | **空**（支持武器没有配件面） |

---

## 3. 与旧文档的逐字节吻合（这是最硬的证据）

旧文档记 Suzuka 那 8 字节写的目标是 `stride=4872 index=113 offset=16`，且原文 `original` 前 16 B =
`01000000 452f0571 | 03000000 3de6fb80`（= `(slot1, Bayonet)` + `(slot3, Default 涂装)`，然后终止符）。

本 build 明文实测：

| 行 | 名字 | 键 | L0 |
|---|---|---|---|
| **114** | **Constitution** | `0x7B75E5132FFD4CA6` | `(1, 0x71052F45 Bayonet)` → `(3, 0x80FBE63D Default)` → **`+0x10` 为 `(0,0)` 终止符** |
| 113 | Amendment | `0x0F83639AB8C86165` | `(1, Bayonet)` → `(2, 0xE8C28B34 COMBAT SCOPE 4x)` → `(3, Default)` |

⇒ **Constitution 的 L0 与 Suzuka payload 的 `original` 逐字节一致**，`+0x10` 那一格正是它写瞄具的位置。
⇒ 顺带发现：**Amendment 这一行在官方数据里本来就带 4x 战斗瞄具**（= 官方自己用同一个机制做过"预装瞄具"的武器）。

---

## 4. 实验 J（设计好、未装盘）：文件路线复刻 Suzuka

当年这事要内存写 8 字节 + 6112 B 签名扫描；现在**只要改明文**。

| 项 | 值 |
|---|---|
| 目标 | `generated_entities.dl_bin` → 块 `0xEBA8F3D0` → Constitution 行（键 `0x7B75E5132FFD4CA6`） |
| 改动 | `+0x10` 的 8 B：`(0,0)` → **`(2, 0x4672A011)` = HOLOGRAPHIC SIGHT**（或 `0x67E0A480` = SNIPER SCOPE 10x） |
| 小端值 | `value = (optionId << 32) | slot` = `0x4672A01100000002` |
| 命令 | `python tools/entity_field_set.py set --block 0xEBA8F3D0 --key 0x7B75E5132FFD4CA6 --field 0x10 --type u64 --value 0x4672A01100000002 --expect-old 0 --out out/…plain`，再 `dlbin_seal.py seal-key` + 覆盖 `data/game/generated_entities.dl_bin` |
| 判据 | 军械库预览 / 进游戏看 **Constitution 上有没有全息镜**；同时全表 diff 确认其它行一字节未动 |
| 判读 | 有镜子 ⇒ **L0 就是出生挂载来源**（旧文档那个未验证的环被补上，以后所有配件改动都能走文件）<br>没镜子 ⇒ L0 只是"资源默认定义"、被 L2/服务端覆盖 ⇒ 与第三方结论一致，路线改走 L1 |

### 已装盘（2026-10-30 20:4x，单变量）：先撤胶囊，再只写这 8 字节

| 项 | 状态 |
|---|---|
| `spray_capsule_radius` | **已撤回原版**（`+0x10 = 0.0`，实体表恢复到与明文缓存**逐字节一致**） |
| Constitution 行 `+0x10` | `00 00 00 00 00 00 00 00` → **`02 00 00 00 11 a0 72 46`**（`(slot 2, 0x4672A011 HOLOGRAPHIC SIGHT)`） |
| 哈希 | G1/G2/G3/G4/G6/G7/G8 全 PASS；与原版明文差异 **6 字节**（5 字节字段 + 1 字节末块尺寸） |
| 封包/装盘 | `recipient.pk` 合法 MAC，47,259,456 B；`recipient.sk` 解封回读与目标明文逐字节一致 |
| 装盘后 L0 实读 | `(1, Bayonet)` → `(3, Default)` → **`(2, HOLOGRAPHIC SIGHT)`** → 终止符 |

⚠ 注意 entry **顺序不是按 slot 排序**：新项被追加在 `+0x10`（原终止符位），所以顺序是 1、3、2。
Suzuka 当年也是这么写的（写 offset 16），引擎应按 slot 查表、不依赖顺序 —— 若实验失败需回来怀疑这一点。

判读：

| 现象 | 结论 |
|---|---|
| Constitution 上**出现全息镜**（军械库预览/进游戏模型） | ✅ **L0 = 出生挂载来源**，旧文档 §6 那个未验证环补上；以后配件改动全走文件 |
| **毫无变化** | L0 只是"资源默认定义"、被 L2/服务端覆盖 ⇒ 与第三方 `NO_OWNER_IN_BOUNDED_SCOPE` 一致 ⇒ 转攻 L1 |
| 军械库改装页把"全息镜"显示为**已选** | 比只看模型更强的证据（UI 也读 L0） |
| 其它枪外观也变了 / 崩 | 写错行 ⇒ 立刻回滚 |

回滚：`cp "D:/mod/backups/spray-capsule/generated_entities.vanilla.dl_bin" "…/data/game/generated_entities.dl_bin"`

> 注：粒子的 F 档（65 m 远射喷火器）仍在装盘状态，与配件实验互不影响。

---

## 5. L1 的下一步（离线、零风险）

`generated_weapon_customization_settings.dl_bin`（9 块、30,824 B，块类型 `0x1E604234`，行结构是
`{u64, u32×5, u64×2, struct16, struct16, u32}` 这种复合体，**不是**平坦数组）。
下一步：把 9 个块逐字段解出来，与第三方 `attachment-unlock-lists-F5FEE03DCFDB.json`
（52 把武器的可选清单）对照 —— 若能对上，**L1 也能文件化**，LAS-22 那条当年没做出来的路线就有了替代方案。

---

## 6. 实机结果（2026-10-30 21:0x）：**L0 不驱动出生挂载 = ✗ 否证**

玩家实机：**毫无变化**（Constitution 没有出现全息镜，改装页也没把全息镜显示为已选）。

⇒ **L0（`WeaponCustomizationComponentData`）只是"资源默认定义"，不是出生挂载来源** ——
与第三方 `meaning: 'not proven current player selection'` / `NO_OWNER_IN_BOUNDED_SCOPE` / `selectedAttachmentOwnersProven: 0` **完全一致**。
⇒ 已回滚到原版实体表（与明文缓存逐字节一致，`Constitution +0x10 = 00…`、`FLAM-40 +0x10 = 0.0`）。

### 6.1 实验 J2（2026-11-05，已装盘待实机）：既然槽位本来就有，那就"借解锁组"

**起因**：LAS22FileTool 案把 `+0x12FC` 判定成"配件解锁/升级组键"（见
[RECON-LAS22-FILETOOL §7](../cases/RECON-LAS22-FILETOOL-26251122.md)）。回头重读 Constitution 行：

| 字段 | Constitution（`0x7B75E5132FFD4CA6`）| 说明 |
|---|---|---|
| `+0x50` `CustomizationSlots` | **`(1,3,2)`** = 下挂 / 涂装 / **光学** | **槽位本来就有，J 当年不缺槽** |
| `+0x00` 默认项 | `(1, 0x71052F45 Bayonet)`、`(3, 0x80FBE63D Default)` | 换弹/涂装两格 |
| `+0x12FC` | `0x75A17A94` | 它自己的解锁组（组内容不在明文）|
| `LoadoutEntry +0x0` | `0xF80523DD`（slot 1）| 目录 id |

⇒ J 失败的最可能解释不是"L0 不生效"，而是 **L0 里写的配件不在该武器的可选集合里，被过滤**。
可选集合的入口就是 `+0x12FC` 指向的解锁组 —— 于是有了 J2。

**J2 装盘内容（单变量 = 换组键）**

| 目标 | 字段 | 原值 → 新值 |
|---|---|---|
| `0xEBA8F3D0` 行 114 | `+0x10`（默认项第 3 格，8 B）| `(0,0)` → **`(2, 0xE8C28B34 COMBAT SCOPE 4x)`** |
| 同上 | `+0x12FC` | `0x75A17A94` → **`0xF3D7617E`（R-63 Diligence 的解锁组）** |

- 同族证据：R-63 Diligence 的默认光学就是 `0xE8C28B34`（4x 战斗镜），本行 `+0x50` 也含光学槽；
- 产物 `out/consti/r1.dl_bin`（sealed sha256 `130e449363b6b4ed`，明文 47,259,408 B），
  G1/G2/G3/G4/G6/G7/G8 全 PASS，解封回读逐字节一致；
- 已 `dlbin_deploy install --accept-current` 装盘（接管了盘上 `981422ab…` 那版，另存 `.replaced`）。

**判读表（实机后填）**

| 现象 | 结论 |
|---|---|
| 军械库改装页**列出** 4x / 其它光学项 | `+0x12FC` = 可选集合来源 → **不牺牲任何枪就能给武器加配件**，下一步换 10x 供体（R-63CS `0x8D78238D`） |
| 页里出现但显示**未解锁/灰** | 同上成立，只是进度按供体组算（拿 Constitution 打会涨 Diligence 的解锁） |
| 改装页变空/异常，进游戏也没镜 | 组键不是绑定层 ⇒ 走 J3：**目录 id 互换**（已备 `out/consti/r2.dl_bin`，Constitution ↔ AR-23 Liberator，sha `4af00a5736216d40`） |

回滚：`python tools/dlbin_deploy.py restore --file generated_entities.dl_bin`（回原版）；
要回 LAS-17 三档盘：`python tools/dlbin_deploy.py install --file generated_entities.dl_bin --sealed out/las17/las17-clean-gas-stim.dl_bin`。

### 6.2 J2 实机结果（2026-11-05 22:0x）：改装页崩溃 ⇒ 已回滚，转 J4 身份互换

| 项 | 结果 |
|---|---|
| 操作 | 军械库 → R-2124 Constitution → **点进改装页** |
| 结果 | **崩溃**（进程直接退出，未留 dump；WER LocalDumps 已为此 exe 打开，供后续取证）|
| 盘面 | 已 `restore` 回原版（解封回读 == 明文 `dc6d52a1…`，逐字节一致）|

**这轮不是白崩**：改之前（实验 J）页面能开、只是不显示镜子；改之后（J2）一进页面就崩 ⇒
**`+0x12FC` 确实被改装页读取**，它不是"进度元数据"这种没人读的字段。但把"组键"单独搬到另一把枪上
**不安全**，两个候选解释（下一轮区分）：

1. **槽位集合不匹配**：Diligence 的组含 slot 4/5/6/8/9，而 Constitution 的 `CustomizationSlots` 只有 `{1,2,3}`
   ⇒ 页面按组枚举时越界；
2. **组键必须与目录 id 成套**：LAS-22 文件版是 id + 组**一起**换的，单换组 = 内部不一致。

### 6.3 J4（已装盘）：整套身份互换，供体 = R-2 Amendment

选供体的三个条件都满足：**已拥有**（inventory 有 `0xDFF8870C`）、
`CustomizationSlots` 与 Constitution **完全相同** `(2,1,3)`、默认就带 4x 战斗镜 `0xE8C28B34`。

| 字段 | 原值 → 新值 |
|---|---|
| `LoadoutEntry` Constitution `+0x0` | `0xF80523DD` → **`0xDFF8870C`**（Amendment 的目录 id）|
| `LoadoutEntry` Amendment `+0x0` | `0xDFF8870C` → **`0xF80523DD`** |
| `WC` Constitution `+0x12FC` | `0x75A17A94` → **`0xAB6BEB66`**（Amendment 的组）|

产品 `out/consti/j4.dl_bin`（sealed `77b74ffea2a54a4e`，明文 47,259,424 B），G1–G8 全 PASS，已装盘。

| 实机现象 | 判读 |
|---|---|
| 页面能开且光学栏列出 4x | ✅ 身份互换成立；在军械库选上 4x（写 L2）即为成品 |
| 仍崩 | 改装页对"非原生武器"一律不安全 ⇒ 只剩 L0+资产驻留 / 资源侧两条路 |
| Constitution 从军械库消失 | 供体 id 没被认（ownership/整体解析问题），换一个已拥有供体再试 |

---

## 7. L1 在明文表里吗？—— **一半在，一半不在**（2026-10-30 实测）

用第三方解锁清单（52 把武器 / 1,322 条 option）当指纹，扫全部 55 张明文表：

### 7.1 ✓ **配件定义在明文**

| 证据 | 结果 |
|---|---|
| 204 个去重 optionId 的落点 | **`generated_weapon_customization_settings.dl_bin` 命中 204/204（各出现 1 次）**；`generated_entities.dl_bin` 命中 60 个（那是 L0 默认项） |
| 文件结构 | 9 个块，块类型 `0x1E604234`，**正好按 9 个槽位分组** |
| 分组实测 | 块0=`AmmoType`(+Alt) 84 项、块3=`Magazine` 45、块4=`Muzzle` 33、块5=`Optics` 9、块6=`PaintScheme` 12、块7=`Triggers` 3、块8=`Underbarrel` 12、块2=`Internals` 3、块1=混合 3 |
| 记录里能读到 | `optionId` + 3 个 id + **`addPath`（u64，与第三方字段逐字节一致，如全息镜 `0xE478A2FB566C818A`）** |

⇒ **"有哪些配件、各能装哪个槽、是什么效果资源"= 明文可改。**

### 7.2 ✗ **每把枪能选哪些（绑定/解锁）不在明文**

| 证据 | 结果 |
|---|---|
| 204 个 optionId 出现次数 | **每个只出现 1 次**（纯定义）；没有任何"同一 optionId 在多把枪下重复引用"的结构 |
| 武器 resource id 附近 | 52 把枪的 resource id 在 entities 里都能找到，但**其后没有 optionId 数组** |
| `node` id（1,322 个，解锁图的节点） | 全表扫描：entities 命中 **1** 个、customization_settings 命中 **1** 个 ⇒ **解锁图不在明文** |
| `generated_stratagem_upgrade_settings.dl_bin`（唯一像"进度"的表） | **0 个 optionId** |
| 第三方来源 | `mode: "snapshot"`、`writes: 0` —— 他们也是**从内存快照**抓的解锁清单，不是从表里读的 |

⇒ 当年 LAS-22「做不出来」的根因在此：**绑定层不在 55 张 dl_bin 里**，它在运行期/资源侧。

### 7.3 三层最终判定

| 层 | 在明文？ | 结论 |
|---|---|---|
| **配件定义**（204 个附件的名字/槽位/效果资源） | **✓** | 可改，但改了也没有"能被选中"的入口 |
| **L0 出生默认挂载** | **✓**（表在明文） | **✗ 改了不生效**（实测） |
| **L1 绑定/解锁清单** | **✗** | 运行期/资源侧，纯 dl_bin 路线打不通 |
| **L2 玩家当前选择** | **✗** | 同上 |

---

## 8. 能做什么 / 不能做什么（这条线的边界结论）

| 想做 | 判定 |
|---|---|
| 改某个附件的**外观/效果定义**（名称、槽位、addPath 指向的效果 delta） | ✓ 文件可做（`weapon_customization_settings`） |
| 让某把枪**默认挂着**某配件 | ✗ 实测无效（L0 不驱动） |
| 让某把枪**可选**新配件（含 LAS-22 解锁） | ✗ 数据表做不到（绑定不在明文）；只能走资源/运行期 |
| 查"某配件能装哪些槽 / 效果是什么" | ✓ 离线可查（本表 + 第三方 241 条目录） |

**建议**：这条线在"改表"层面收口。若将来还想做配件解锁，唯一剩下的方向是**资源侧**（武器资源里的 customization 定义）——成本高、且当年 memmod 已经证明要用运行期定位。

> **2026-11-05 更新（LAS22FileTool 案例，见 [RECON-LAS22-FILETOOL §7](../cases/RECON-LAS22-FILETOOL-26251122.md)）**：
> "新增可选"确实做不到，但有三条**数据表侧**的绕过/杠杆被验证或定位：
> ① 默认项改成宿主已解锁的选项（L0）；② 把宿主选项的 `AddPath` 换成目标配件资产（换皮，全局生效）；
> ③ `WeaponCustomizationComponentData +0x12FC`（原 `UnknownThinHash2`）= **配件解锁/升级组键**，改指针可借另一把枪的解锁树。
> 另：未发布装备可以不碰解锁层——交换 `LoadoutEntryComponentData +0x0`（目录 id）即"借位上架"。

---

## 9. 支援武器假设与实验 K（2026-10-30 21:1x 已装盘）

### 9.1 观察：支援武器的 L0 里**本来就有瞄具**

45 个 `support_weapon` 行里 **28 行 L0 非空**，而且几乎都是光学槽：

| 武器（行） | L0 |
|---|---|
| **RS-422 Railgun（181，键 `0x2E9D0BDC48B09E60`）** | `2: Railgun Scope`（`0x5A3E7EBC`） |
| Autocannon(157) / Commando(173) / Recoilless(182) / Airburst(155) / Meltagun(160) / Expendable Napalm(163) / Laser Cannon(172) | `2: Support Scope`（`0xDD0F1240`） |
| Spear(164) | `2: FAF SPEAR SCOPE` |
| Speargun(169) | `2: TUBE REDDOT 1,5x` |
| Stalwart(127) / Heavy Machine Gun(171) | `2: REFLEX SIGHT MKII` |

### 9.2 为什么值得单独测：支援武器**没有改装页**

主武器/副武器有军械库改装 UI（⇒ 存在 L2「玩家当前选择」层，可能覆盖 L0）。
**支援武器根本没有那个页面** ⇒ 没有 L2 可覆盖 ⇒ 若 L0 在任何地方生效，就该在支援武器上生效。
这也给实验 J 的失败提供了另一种解释：**Constitution 的 L0 可能被它自己的 L2 覆盖了**。

### 9.3 实验 K（单变量，已装盘）

| 项 | 值 |
|---|---|
| 目标 | 块 `0xEBA8F3D0` 行 181（键 `0x2E9D0BDC48B09E60`），`+0x0` 的 8 B |
| 改动 | `(slot 2, 0x5A3E7EBC Railgun Scope)` → **`(slot 2, 0x67E0A480 SNIPER SCOPE 10x)`** |
| 门禁 | G1/G2/G3/G4/G6/G7/G8 全 PASS；与原版明文差异 **5 字节** |
| 封包/装盘 | 合法 MAC 47,259,456 B；`recipient.sk` 解封回读 = 目标明文逐字节一致 |
| 装盘后实读 | Railgun 行 `entry[0] = (2, 0x67E0A480)`、`entry[1] = 终止符` |

判读：

| 现象 | 结论 |
|---|---|
| Railgun 上变成 **10x 大镜子**（军械库预览/进游戏） | ✅ **L0 对支援武器生效** ⇒ 支援武器配件可改；且 J 的失败原因是主武器被 L2 覆盖 |
| 还是原来的 Railgun Scope | L0 连支援武器都不用 ⇒ L0 彻底是"资源默认"死数据 ⇒ 数据表路线收口 |
| 瞄具消失 / 枪变灰方块 | 10x 镜的资源不在这个包里 ⇒ 需要**供体包驻留**（同 §5.6.9 粒子那条 Reinforce 配方） |
| 崩 / 枪不出现 | 写错行或 slot 冲突 ⇒ 回滚 |

回滚：`cp "D:/mod/backups/spray-capsule/generated_entities.vanilla.dl_bin" "…/data/game/generated_entities.dl_bin"`

> 注：粒子 F 档（65 m 远射喷火器）仍在装盘，与本次配件实验不相干。

### 9.4 实验 K 实机结果（✓✓ 部分成功）：**参数层生效，模型层没有**

玩家实机（截图 2026-10-30 21:0x）：**菜单里出现了 10x 瞄具才有的 50m / 100m / 200m 零位档位**，
但枪身上**没有模型**。

| 层 | 结果 |
|---|---|
| **参数/逻辑层**（倍率、零位档位、准星、`WeaponDataComponentData` 的 ergonomics/stat delta） | **✓✓ 生效** —— 零位档位实测出现 |
| **视觉模型层**（optics unit 网格） | **✗ 没有** |

⇒ **支援武器可以用 L0 换瞄具的全部"手感/参数"**，这是本轮最大收获；
而支援武器**没有 L1（没有改装页）**，所以 L0 成了它的唯一入口 —— 这解释了为什么它生效而主武器（Constitution）不生效。

### 9.5 模型为什么缺（离线排查，2026-10-30 21:1x）

| 检查 | 结果 |
|---|---|
| 10x 的 `addPath` = `0x19FC5C5B031A4AF2` | 只出现在 `weapon_customization_settings`（定义）与 **`generated_entity_deltas.dl_bin`**（delta 体）各 1 次 |
| `entity_deltas` 结构 | 1 块，类型 `0x683E604F`，payload 352,317 B，typelib stride **80**，实占 4,403 行（**复合结构，不是定长行**，按 80 B 硬切对不上 addPath 偏移） |
| 武器行内是否直接引用 scope/optic 命名的资源 | **0 处**（用 322,711 条资源索引反查 8 把枪的整行 u64，名字含 scope/optic/sight 的命中 0） |
| `WeaponCustomizationComponentData +0x78`（第三方称 "optics unit"） | **196 行全为 0** ⇒ 本 build 该偏移不是 optics unit |
| `+0x80` 实际是什么 | 解析出 `gazine/railgun_magazine`、`on_clip/autocannon_clip`、`FAF-14 Spear Ammo` ⇒ **弹匣模型** |

⇒ 两条解释，都指向"模型不该出现"：

1. **模型焊在武器网格里**（最可能）：支援武器的瞄具是武器 unit 的一部分，换 optics 只换参数不换网格；
2. 或者 optics unit 由 `entity_deltas` 在运行期下发、但该 unit 的**资源包没驻留**（需要 Reinforce `+0xA8` 供体包）。

要区分这两条，得先解 `entity_deltas` 拿到 optics unit 的资源 id（工作量中等），再决定要不要包驻留。

### 9.6 能力边界（支援武器配件）

| 想改 | 能做吗 |
|---|---|
| 支援武器的**倍率 / 零位档位 / 准星参数 / ergonomics·后坐力 delta** | **✓✓ 文件可做**（L0 换 optionId，已实测） |
| 支援武器的**瞄具模型外观** | **✗ 未成**（见 §9.5） |
| 主武器/副武器的配件（含默认挂载） | **✗**（L0 被 L2 覆盖，实验 J 已否证） |
| 主武器/副武器"可选择新配件" | **✗**（L1 绑定不在明文） |

### 9.7 用资源索引直接找到 10x 镜的资源包（绕开 entity_deltas）✅ 比路线 A 更快

放弃解 `entity_deltas`（5 列列存：A 列 1024×16 = `{addPath, 0..571 索引}` 哈希图，B/C/D/E 列语义未定），
改用**资源索引按名字反查**（`tools/res_index.py`，322,711 条目 / 3,425 包）：

| 附件 | mesh/bones 资源 id | 所在包 |
|---|---|---|
| **10x Sniper Scope** | **`0x6D54652EE217D712`** | `52ebdf76131c8f38`、`a37891d879cb3b1d`、`2404fa21fe49c32d`、`ea6967f8565a2d76`、`e0807831d6f456c8` |
| 4x Combat Scope | `0x44A2A59CA08AC865` | 多个 |
| 2x Support Scope | `0x2457B559AA341CC1` | 多个 |
| 2x Tube Red Dot | `0x129E5FB1B13C2018` | 多个 |

包 `52ebdf76131c8f38` 是 10x 镜的**完整自洽资产集**（8 条，无外部依赖）：

| 类型 | id |
|---|---|
| bones + mesh | `0x6D54652EE217D712`（10x Sniper Scope） |
| material | `0x20CAB97A40D12B05`、`0xC9EF8AD9A2BBAE84` |
| texture | `0x11D16B39328ABF82`、`0x9879FE7F28234491`、`0xA77FE193C439C83F`、`0xE703C134E7BADA38` |

⇒ **模型缺失的原因是"包没驻留"**，不是"模型不存在"：Railgun 自己的包里没有这份 scope 资产。

### 9.8 实验 L（✓ 已装盘 2026-10-30 21:4x）：Reinforce 行声明供体包

用已验证的跨包加载机制（`+0xA8` = toc 包 id，见 `docs/engine/LIMITED-CROSS-PACKAGE-LOADING-26088801.md`）：

| 项 | 值 |
|---|---|
| 表 | `generated_stratagem_settings.dl_bin` |
| 目标行 | `MISSIONS. REINFORCEMENT BEACON`（组5 行20，type 0x7F） |
| 改动 | `+0xA8`：`0x0` → **`0x52EBDF76131C8F38`**（原值为 0，空字段，不会破坏原有加载） |
| 门禁 | G1–G7 全 PASS；与原版明文差 15 字节（目标行 + 校正字） |
| 封包/装盘 | 合法 MAC，82,424 B；`recipient.sk` 解封回读 = 目标明文逐字节一致 |

判读：

| 现象 | 结论 |
|---|---|
| 叫一次增援后 Railgun **长出 10x 镜模型** | ✅ 打通：支援武器配件"参数 + 模型"全链可改；配方 = L0 换 optionId + Reinforce 声明供体包 |
| 模型还是没有 | 跨包加载对"武器配件资源"无效（只对枪体/粒子这类生效）⇒ 改走"把 scope 资产打进 Railgun 自己的包"（路线 B'：`7f37db9b767844c2` 打 patch_0，8 条资源 + gpu） |
| 增援本身出问题（增援舱灰方块等） | `+0xA8` 被别的系统占用 ⇒ 立刻回滚战备表 |

回滚战备表：重新 seal `refs/dlbin/plaintext-26251122/generated_stratagem_settings.dl_bin` 并覆盖 `data/game/` 即可。

### 9.9 实机确认（✓✓ 2026-10-30 21:2x）：Railgun **长出 10x 镜模型**

玩家实机：换上 10x 后 Railgun **有模型了**。⇒ **支援武器配件「参数 + 模型」全链可改**：
`L0 换 optionId`（参数/倍率/零位/准星/后坐力） + `资源驻留`（模型）。

### 9.10 换成不依赖战备的驻留方式（✓ 已装盘）：补丁路线

`docs/engine/RESOURCE-RESIDENCY-26088801.md` 的结论是「**声明口管包在不在，补丁管资源在不在**」。
我们先用的是声明口（`+0xA8`），现在换成补丁路线，**战备表已回原版**：

| 项 | 值 |
|---|---|
| 宿主包 | **`f6fb08cc02d24255`**（共享基础包，782 资源，必然常驻；该宿主此前没有补丁，用 `patch_0`） |
| 条目 | **8 条**：`bones 0x6D54652EE217D712`、`mesh(unit) 0x6D54652EE217D712`（gpu 501 KiB）、`material 0x20CAB97A40D12B05`、`material 0xC9EF8AD9A2BBAE84`、`texture 0x11D16B39328ABF82`（gpu+stream 1.33 MiB）、`texture 0x9879FE7F28234491`、`texture 0xA77FE193C439C83F`、`texture 0xE703C134E7BADA38` |
| 体积 | toc 8,032 B ＋ gpu 1,390,536 B ＋ stream 1,398,128 B |
| 安装 | `data/f6fb08cc02d24255.patch_0{,.gpu_resources,.stream}` |
| 门禁 | `resource_patch.py list` 回读 8 条类型/id 全对；战备表解封回读 = 原版明文逐字节一致 |

⇒ 这条路线**不用叫增援**，也不需要任何战备行声明；资源按 `file_id` 进全局索引，任一已加载包里有就能解析。

### 9.11 副武器（实验 M，✓ 已装盘）：P-2 Peacemaker 加反射镜

副武器同样**没有独立的自定义入口**（用户判断），所以用与支援武器相同的办法试探：

| 项 | 值 |
|---|---|
| 行 | 49（键 `0x05E4E5C2DB6E44A2`），`+0x18` |
| 改动 | `(2, 0x7766DA38 No Optics)` → **`(2, 0x469F34D9 PISTOL REFLEX SIGHT)`** |
| 门禁 | G1/G2/G3/G4/G6/G7/G8 全 PASS；链式写（在 Railgun 改动之上再跑一遍，哈希仍回到锚点） |
| 装盘后实读 | Peacemaker L0 = `(4,No Muzzle) (6,AMMO) (5,Magazine) (2,PISTOL REFLEX SIGHT) (1,Laser Sight Flashlight)` |

判读：

| 现象 | 结论 |
|---|---|
| Peacemaker 上**出现反射镜** | ✅ 副武器与支援武器同机制 ⇒ 副武器配件全链可改 |
| 只有参数层变（如准星/手感变）无模型 | 模型资源未驻留 ⇒ 给该附件包再加一份驻留补丁 |
| **毫无变化** | 副武器有 L2（玩家选择）覆盖 L0 ⇒ 与主武器同类，只有支援武器这条路可走 |

### 9.12 副武器确认（✓✓ 实机 2026-10-30 21:3x）：Peacemaker 长出反射镜

⇒ **副武器与支援武器同机制**：没有独立自定义层（或 L0 就是它的入口），L0 换 optionId 直接生效（参数 + 模型）。
⇒ 至此三期结论：**支援武器 ✓✓ / 副武器 ✓✓ / 主武器 ✗（实验 J）**。

### 9.13 实验 N（✓ 已装盘）：主武器**替换**已有配件（在它自己的解锁清单范围内）

思路（用户提出）：主武器没法"新增"配件（L1 绑定不在明文），但也许可以"**替换**"——
关键差别在于：**新选项必须在该枪自己的解锁清单里**，否则大概率被校验挡掉（这也许正是实验 J 失败的另一种解释）。

用第三方解锁清单与 L0 做交叉，**全库只有一把**满足「L0 已有光学槽 **且** 清单里还有别的光学选项」：

| 项 | 值 |
|---|---|
| 武器 | **LAS-13 Trident**（行 124，键 `0x3C86E871923F3970`），`PRIMARY` |
| 现状 | `+0x08` = `(slot 2, 0x661DF57B TUBE REDDOT 1,5x)` |
| 其清单可选光学 | HOLOGRAPHIC SIGHT / Iron Sights / TUBE REDDOT 2x / REFLEX SIGHT MKII |
| 改动 | `+0x08` → **`(slot 2, 0x4672A011 HOLOGRAPHIC SIGHT)`** |
| 门禁 | G1/G2/G3/G4/G6/G7/G8 全 PASS；链式写，哈希回锚点 |
| 装盘后实读 | `(4,No Muzzle)(2,HOLOGRAPHIC SIGHT)(3,Default)(1,Underbarrel)` |

判读：

| 现象 | 结论 |
|---|---|
| Trident 上**出现全息镜**（参数+模型） | ✅ **主武器也能"替换"**，条件 = 目标选项在该枪解锁清单内 ⇒ 主武器 per-weapon 改装配方成立 |
| 只有参数变、无模型 | 校验过了但资源没驻留 ⇒ 给该附件加驻留补丁（同 §9.10） |
| **毫无变化** | L0 对主武器根本不被读取（校验不是原因）⇒ per-weapon 路线死；改走"**option 定义重定向**"（全局：把 `weapon_customization_settings` 里 A 的记录改成 B 的 addPath，则所有能选 A 的枪都变 B） |

---

## 10. 投送舱塞主武器（实验 O，✓ 已装盘）—— 「玩到拿不到的武器」路线

用户提出：主武器是**可拾取的**，理论上投送舱也能吐；若能成，就能绕过解锁直接玩到未发布武器（如 LAS-22）。

### 10.1 先确认了一件关键事：舱槽吃的是**武器自己的实体键**

| 证据 | 值 |
|---|---|
| rack 47（MG-43 舱）槽 0 的 Item | `0x11C27D3BABB38956` |
| 该键在武器定制表里的身份 | **row 177 `Machine Gun`** —— 就是 MG-43 自己的武器实体键 |

⇒ 舱槽 `Item` 与 `WeaponCustomizationComponentData` 的哈希图键是**同一套实体键**。
⇒ 所以「把某把主武器塞进舱」= 把它的实体键写进任一 `RackAttach.Item`。

### 10.2 装盘内容（实验 O）

| 项 | 值 |
|---|---|
| 舱 | rack 47（MG-43 舱，原 `spawn=1`、authored 2 槽、两个真挂点 `0x76C6D1E3` / `0x7FE13CFF`） |
| 槽 0 | `0x11C27D3BABB38956 MG-43` → **`0x3C86E871923F3970 LAS-13 Trident`**（node/offset/side 全不动） |
| 槽 1 | 保留 MG-43 作对照 |
| `+0x22C` spawn | `1` → **`2`**（两槽都生成） |
| 门禁 | G1–G7 全 PASS；差异 10 字节；解封回读与目标明文逐字节一致 |
| 装盘后实读 | 槽0=Trident、槽1=MG-43、spawn=2、random=0 |

判读：

| 现象 | 结论 |
|---|---|
| 舱里落地**两件**：Trident + MG-43，且 Trident **可拾取、可开火** | ✅ 投送舱 = 通用武器载体 ⇒ **未发布武器可直接玩**（下一步把 LAS-22 Shear 塞进去） |
| 只出 MG-43 | 主武器实体不能当舱载荷（缺 world-item 组件）⇒ 换对象（载具级实体、或先补组件） |
| 出灰方块 / 崩 | 载荷资源未驻留 ⇒ 加驻留补丁（同 §9.10 的 8 条资源做法） |
| 舱空了 | `+556`/挂点组合不合法 ⇒ 先回滚 spawn=1 用单槽 Trident 再试 |

### 10.3 未发布武器：LAS-22 Shear **实体确实存在**

| 项 | 值 |
|---|---|
| 实体键 | **`0x7E3145A5BAA4B948`**（名字 `Shear`，`loadout_type = 1` 可装备） |
| 说明 | 它在实体表里存在、只是**不在任何解锁清单**里 ⇒ 「投送舱」正是绕过解锁的入口 |

⇒ 若实验 O 成立，下一步 = 把 `0x7E3145A5BAA4B948` 写进舱槽 + 给它做资源驻留补丁（模型/材质/贴图），
即可在任务里捡到未发布的 LAS-22 Shear。

### 10.4 LAS-22 的三个专属弹匣配件（散热器三条分支）—— 已定位 ✅

memmod 期文档 `docs/las22-unlock-analysis.md` §4.3 记的 7 条附件登记里有**三条同槽（slot 5 = Magazine）**的散热器分支；
在本 build 里全部找到，而且**定义都在明文表**里：

| 名称 | optionId | addPath | 谁在用 |
|---|---|---|---|
| `Laser Heatsink (Charge). Standard Heatsink` | `0x5672E4B7` | `0xB889C472C393E06B` | **LAS-22 L0 当前装载**；`nativeDefaultOf=['LAS-5 Scythe']` |
| `Laser Heatsink (Charge). Extended Heatsink` | **`0x3D0687C6`** | `0x7DCA2947CCDA8F56` | **0 把武器**（只有 LAS-22 该用，但未发布） |
| `Laser Heatsink (Charge). Rapid Heatsink` | **`0x53120A73`** | `0xB4E981030087D094` | **0 把武器**（同上） |

三条的 delta 都打 `WeaponCustomizationComponentData +0x80(magazine unit) / +0x88 / +0x8C` 与
**40+ 处 `WeaponHeatComponentData`**（热容/散热/冷却）；**`Rapid` 还额外打 `BeamWeaponComponentData +0`**
—— 说明它是给**光束武器**用的分支（LAS-22 就是光束）。

模型侧：资源索引里只有 **Standard Heatsink** 的 mesh（`0xBFC3A108C853A738`、`0x50CD7E9F909FE5A1`），
**没有** extended / rapid 的独立 mesh ⇒ 两个变体应共用标准散热器外观，**不需要额外驻留补丁**。

⇒ 因为 LAS-22 没有 L1/L2（不在任何解锁清单），它的 L0 就是唯一入口：
把行 121 的 `+0x18`（slot 5）从 `0x5672E4B7` 改成 `0x3D0687C6` 或 `0x53120A73`，即可用上**只有未发布武器才有的专属弹匣**。

### 10.5 实验 O 结果（✗ 载荷没出）+ 组件级差异 + 实验 P

**实验 O 实机**：舱里**只掉出 MG-43**，Trident 没出现。rack 47 的 "特殊" 只是 `spawn=1`（两槽同款左右镜像）；
本次已把 `+556` 抬到 2，所以问题更像**载荷实体本身没生成**，而不是 `spawn` 机制。

**组件级对比（离线，`refs/entity-components.json`）**：

| 组件 | MG-43（✓可当载荷） | Railgun（✓） | Trident（✗） | Shear（LAS-22，未测） |
|---|:-:|:-:|:-:|:-:|
| `EntityBindComponentData` | ✓ | ✓ | **✗** | **✗** |
| `SpottableComponentData` | ✓ | ✓ | **✗** | **✗** |
| `ProjectileWeaponComponentData` / `WeaponMagazineComponentData` | ✓ | ✓ | ✗（换成 Beam/Heat） | ✗ |
| `BeamWeaponComponentData` / `WeaponHeatComponentData` | ✗ | ✗ | ✓ | ✓ |

⇒ 支持武器（可作为舱载荷的那一类）才带 `EntityBind` + `Spottable`；主/副武器都没有。
另一种解释是「**未拥有 ⇒ 不授予**」（舱载荷可能走"给玩家一件装备"的路径）。

**实验 P（✓ 已装盘）**：rack 47 槽 0 = **P-2 Peacemaker**（一定拥有）、槽 1 = MG-43、`spawn=2`。
用来判别「所有权/授予」还是「实体类别」：

| 现象 | 结论 |
|---|---|
| Peacemaker + MG-43 **都出来** | `spawn=2` 正常；Trident 是"未拥有/未授权"被拒 ⇒ LAS-22 需要授予路径（L1 不在明文） |
| **只有 MG-43** | 主/副武器实体**根本不能当舱载荷**（与所有权无关）⇒ 只剩"给它 graft `EntityBind`+`Spottable`"或换载体两条路 |
| 两件都不出 | rack 47 的 `spawn` 被别处钳制 ⇒ 换 rack 67/68/69（`spawn=4/8`）再试 |

### 10.6 实验 P / Q 连续判别：舱能吐主武器，且主武器可拾取

| 实验 | 槽0 载荷 | 结果 | 判读 |
|---|---|---|---|
| **P** | P-2 Peacemaker（拥有） | 与 MG-43 **都出现**，Peacemaker **不可拾取** | `spawn=2` 完全正常；舱无问题 |
| **Q** | R-2124 Constitution（拥有） | **出现且能拾取** ✓✓ | **主武器可以当舱载荷并拾取** |

⇒ 实验 O 里 Trident 没出现，不是舱机制、也不是所有权，而是**它自己的资源问题**：

| 武器 | `bones/physics` 资源名 | 包 | 判 |
|---|---|---|---|
| Peacemaker（已发布） | `P-2 Peacemaker` | `e7ecee81b70d696f` | 有正经命名资产 |
| MG-43（已发布） | `MG-43 Machine Gun` | `73cfbbf2e883af96` | 同上 |
| **LAS-13 Trident** | `3C86E871923F3970`（哈希即名字） | `f79b65e482594bef` | **dev 占位资产** |
| **LAS-22 Shear** | `7E3145A5BAA4B948`（同上） | `487bcf38276eb725` | **dev 占位资产** |

⇒ 未发布武器的资产是**未命名占位**、不在常规加载路径 ⇒ 舱生成时取不到资源 → 静默不出。
⇒ 反过来说：**只要把它的资源整包驻留，就能用舱把它送到手上**。

### 10.7 实验 R（✓ 已装盘）：整包驻留 LAS-22 Shear +

| 项 | 值 |
|---|---|
| 资源包 | `487bcf38276eb725`（LAS-22 的完整资产集：**5 mesh / 20 material / 17 texture / 2 animation / 1 state_machine / 13 particles / 2 bones / 2 physics / wwise bank+dep = 64 条**） |
| 提取 | `srkit extract` 逐条，64/64 成功，94 个文件 / **16.76 MiB** |
| 驻留补丁 | `f6fb08cc02d24255.patch_1`：toc **6,275,312 B** ＋ gpu **7,608,200 B** ＋ stream **3,694,816 B**（宿主 = 共享基础包，与 patch_0 的 10x 镜并存，序号连续） |
| 舱 | rack 47 槽0 = **`0x7E3145A5BAA4B948 LAS-22 Shear`**、槽1 = MG-43（对照）、`spawn=2` |
| 门禁 | 舱编辑 G1–G6 全 PASS；解封回读逐字节一致 |

判读：

| 现象 | 结论 |
|---|---|
| 舱里出现 **LAS-22 Shear 且可拾取**（打出光束） | 🎉 **未发布武器到手**；后续可换专属弹匣 `Extended/Rapid` 与 10x 镜 |
| 出现但不可拾取 | 还缺 `LoadoutPackage`/字符串之类 ⇒ 继续补 |
| 只出 MG-43 | 驻留不足以让它"可生成"（可能还需要 `unit` 或 `state_machine` 之外的实体资源）⇒ 查 `Unt`/实体依赖链 |
| 卡顿/崩 | 17.6 MB 补丁的加载开销 ⇒ 回滚 patch_1 即可 |

---

## 11 成品配方：把未发布武器玩到手 + 任意改配件（LAS-22 Shear，✓✓ 全链实机 2026-10-30）

### 11.1 一句话

**舱送武器 → 整包资源驻留 → 捡起来 → L0 换配件 → 每条附件再补一份它的资产。**
实机结果：LAS-22 可开火、**有光束特效**、光学镜有模型、专属散热器参数与模型齐全。

### 11.2 核心机制：为什么"驻留"是必需的

| 事实 | 证据 |
|---|---|
| 未发布武器的资源名就是哈希（`7E3145A5BAA4B948`），不在常规加载路径 ⇒ 舱直接生成会**静默失败** | 实验 O：Trident 只出 MG-43 |
| 主武器**可以**当舱载荷、也**可以**被拾取 | 实验 Q：Constitution 出现且能捡 |
| 配件**参数**（倍率/热容/后坐力/光束行…）由 delta 写入，**永远生效**，与资产无关 | 实验 K：只出现 50/100/200 零位档位、无模型 |
| 配件的**模型/特效**必须资源已加载；memmod 时代靠"军械库装备路径按需流式加载"，走 L0 没有那条路径 | 实验 K/L/M/S；补丁驻留后模型立刻出现 |

### 11.3 五件套（build 26251122，全部装 `data/`）

| # | 文件 | 条目 | 解决什么 |
|---|---|---|---|
| 0 | `data/f6fb08cc02d24255.patch_0*` | 8 | 10x Sniper Scope 资产（给支援武器换镜用） |
| 1 | `data/f6fb08cc02d24255.patch_1*` | **64** | **LAS-22 整包**（5 mesh / 20 material / 17 texture / 2 anim / 1 state_machine / 13 particles / 2 bones / 2 physics + audio）≈17.6 MB |
| 2 | `data/f6fb08cc02d24255.patch_2*` | 8 | Reflex Sight MK.2（mesh + 2 material + 5 texture） |
| 3 | `data/f6fb08cc02d24255.patch_3*` | 6 | Standard Heatsink（mesh+physics+material+3 texture） |
| 4 | `data/f6fb08cc02d24255.patch_4*` | 32 | **激光武器共享特效包**（含炮塔光束粒子 `0x1EBE3CA801A89646` + mesh + 10 material + 7 texture） |

宿主 `f6fb08cc02d24255` = 共享基础包（必然常驻）；补丁序号必须连续 `0..4`（缺号后面整体不生效）。

### 11.4 LAS-22 的 L0 五槽（行 121，键 `0x7E3145A5BAA4B948`）与已验证取值

| 槽 | 槽位 | 原版 | 已验证可换 | 模型 |
|---|---|---|---|---|
| 4 | Muzzle | `0xD65DC159 Laser. Charge Standard` | — | ✓ 在整包里 |
| 2 | Optics | `0x322A9233 TUBE REDDOT 2x` | **`0xE790FA4F REFLEX SIGHT MKII`** ✓✓ | 需 `patch_2` |
| 1 | Underbarrel | `0xD9A3531E Laser Sight Flashlight` | — | ✓ 在整包里 |
| 5 | Magazine | `0x5672E4B7 Standard Heatsink` | **`0x53120A73 Rapid`** ✓✓（`0x3D0687C6 Extended` 同理） | 需 `patch_3`/`patch_4` |
| 3 | PaintScheme | `0x80FBE63D Default` | 任意涂装 | — |

### 11.5 ★ 关键知识：Rapid 走的是**哨戒炮那条 beam 行**

`BeamSettings`（类型 `0xC5085606`，30 行 × 112 B，`+48/+52` = 粒子 fx u64）：

| beam 行键 | 谁在用 | 粒子 fx | 该粒子在哪 |
|---|---|---|---|
| **8** | LAS-5 Scythe ＋ 切变配件 **Standard / Extended**（共用同一行，c4 §9.7d 实机） | `0x698B1C70167A03AE` | **LAS-22 自己包里**（patch_1 已覆盖） |
| **24** | **哨戒炮 MK2** ＋ 切变配件 **Rapid** | **`0x1EBE3CA801A89646`** | 激光武器共享特效包 `0014a4ba255675bd` ⇒ **必须 patch_4** |

⇒ 「Rapid 装上后没有激光特效」的根因就是这个：它把光束切到炮塔行、粒子换成炮塔的，而那份资产不在盘上。

### 11.6 复现步骤（游戏关闭时执行）

```bash
# ① 舱槽写 LAS-22 实体键（rack 47 = MG-43 舱，槽1 保留 MG-43 作对照，spawn=2）
python tools/rack_edit.py --plain refs/dlbin/plaintext-26251122/generated_entities.dl_bin   --rack 47 --slot 0=0x7E3145A5BAA4B948 --spawn 2 --out out/las22/step1.plain

# ② 换配件（可链式，每次一个字段）
python tools/entity_field_set.py set --plain out/las22/step1.plain --block 0xEBA8F3D0   --key 0x7E3145A5BAA4B948 --field 0x8  --type u64 --value 0xE790FA4F00000002 --out out/las22/step2.plain
python tools/entity_field_set.py set --plain out/las22/step2.plain --block 0xEBA8F3D0   --key 0x7E3145A5BAA4B948 --field 0x18 --type u64 --value 0x53120A7300000005 --out out/las22/step3.plain

# ③ 封包 + 装盘
python tools/dlbin_seal.py seal-key out/las22/step3.plain --key refs/dlbin/keys/recipient.pk --out out/las22/entities.dl_bin
cp out/las22/entities.dl_bin "…/data/game/generated_entities.dl_bin"
cp out/…/f6fb08cc02d24255.patch_{0..4}* "…/data/"
```

### 11.7 回滚

```bash
rm "…/data/f6fb08cc02d24255.patch_"{0,1,2,3,4}*
cp "D:/mod/backups/spray-capsule/generated_entities.vanilla.dl_bin" "…/data/game/generated_entities.dl_bin"
```

### 11.8 能力边界与坑（全部实机）

| 项 | 结论 |
|---|---|
| 主武器 L0 改默认配件（已发布武器） | **✗**（被 L2 玩家选择覆盖，实验 J） |
| 支援武器 / 副武器 / **未发布武器** L0 改配件 | **✓✓**（它们没有 L1/L2，L0 就是唯一入口） |
| 附件"参数" | 永远生效（纯数值 delta） |
| 附件"模型" | 必须**资产已驻留**；一套资产 = 一个 patch，用 `tools/res_index.py find <名字>` 按名字找包 |
| 舱载荷 | 主武器 ✓✓、支援武器 ✓✓、NPC ✓✓；**副武器能生成但原版就不可拾取** |
| 非 Standard 散热器 | 参数生效；外观取决于它的 magazine unit 指向哪套网格（Rapid 需 patch_3+patch_4 那两套） |
| 新增配件（L1 解锁） | **✗** 数据表做不到（绑定/解锁图不在明文） |

---

## 12 装备槽类型、世界拾取门与实体蓝图（2026-10-31，全部实机）

### 12.1 一句话

副武器不能拾取**不是缺组件**：是 `LoadoutEntryComponentData +0x04`（装备槽）与 `InteractableComponentData +0x30`（交互形态）两个枚举都不在"可拾取"集合。
槽类型**双向可换**（主↔副互换后都能正常装备、开火）；交互类型决定"以什么形态可交互"（掉落物 / 舱附着）。
另外还查明了实体表的**第三层**：块 0 的「实体→组件」蓝图 —— 只改组件块哈希图无效，改蓝图又会让实体落地瞬间卡死（P-41 三连败，见 §12.7）。

### 12.2 `LoadoutEntryComponentData +0x04` = 装备槽类型枚举

| 值 | 槽 | 离线统计（census 139/139 把武器 1:1 命中） | 实机 |
|---:|---|---|---|
| **1** | 主武器 PRIMARY | 59/59 | ✓✓ 原版全部；Peacemaker 3→1 后进 PRIMARY |
| **2** | 支援武器 SUPPORT | 45/45 | ✓✓ 原版全部；**改 1 无任何效果**（见下） |
| **3** | 副武器 SECONDARY | 28/28 | ✓✓ 原版全部；Constitution 1→3 后进 SECONDARY |
| 4 | 投掷 THROWABLE | 6/6 | **✓ 军械库进 PRIMARY、可装备；✗ 进任务崩**（G-16 4→1；投掷物无武器组件，见下） |
| 5 | 其它物品 | 1/1 | ⚠ 未测（预计无可观察变化：值 5 没有对应军械库页签，见 12.2.1） |

**表里不只武器**（2026-10-31 读数：LoadoutEntry 全表 199 个键）：值1=59、值2=46、值3=28、值4=27、值5=3、值6=36。

| 值 | 键数 | 构成 |
|---:|---:|---|
| 1 | 59 | census 主武器 59 |
| 2 | 46 | 支援武器 45 + 1 个投掷类杂项 `0x9B75217D8312DD67`（有 Throwable/Explosive/Spottable/Health，无武器组件） |
| 3 | 28 | census 副武器 28 |
| 4 | 27 | census 投掷 6 + 21 个非 census 交互物（Interactable+Spottable，部分带 Health） |
| 5 | 3 | 见 12.2.1 |
| 6 | 36 | 单位 / NPC / 载具等非装备条目 |

### 12.2.1 值 5（other_item）的 3 个实体

| 实体键 | 身份 | 证据 |
|---|---|---|
| `0x8E7968D7E7AA4EAB` | **Remote Explosives 战备（89，`MISSIONS. REMOTE EXPLOSIVES`）的遥控起爆器** | rack 58 槽 1/3 载荷（与两个 interactable 炸药实体配对）；unit = `nator/target_designator`；组件含 RemoteTrigger / Spottable / EntityBind / Interactable / WeaponData / WeaponCustomization |
| `0x557EA199F0713919` | **`ne_shot/adrenaline_shot`**（兴奋剂 / 肾上腺素注射器类道具） | dev_name 直接给出且与 unit 资源同名；组件 Wieldable / WeaponData / Attachable / AbilityWeapon / Ability / MeleeAttack；**无任何其它表引用** |
| `0x7548CBD5883F81A2` | **无名占位**（mesh 名就是哈希，仅 5 个组件） | 组件只有 Encyclopedia / Unit / Wieldable / Equipment / Attachable；**无任何引用** |

⇒ 值 5 = **任务 / 杂项道具**（不是军械库装备槽武器）：一个任务战备的载荷 + 一个未使用道具 + 一个占位。
所以“值 5 改 1 会不会进 PRIMARY”这类测试对它们没有意义 —— 值 5 本来就没有对应页签，改槽最多把它挪进某个列表，但缺武器组件的那两个（起爆器/针剂）大概率与投掷物同一下场。

**实机双向验证**：

| 实验 | 改动 | 现象 |
|---|---|---|
| 副→主 | P-2 Peacemaker `+0x04` 3→1 | 军械库从 SECONDARY 移到 **PRIMARY，可装备成主武器**；舱里仍无拾取提示（说明该字段不负责提示） |
| 主→副 | R-2124 Constitution `+0x04` 1→3 | 军械库进 **SECONDARY，能当副武器装备**；带进任务**能开火**；舱里失去拾取提示 |
| 支援→主 | MG-43 `+0x04` 2→1 | **完全无效**：军械库仍 SUPPORT、仍占支援武器栏、舱里落槽仍支援槽 —— **支援武器不读这个字段**（槽位由战备路径决定） |
| 投掷→主 | G-16 Impact `+0x04` 4→1 | 军械库**进 PRIMARY、可装备**；**进任务即崩** —— 槽类型只管"归到哪个槽"，**不负责把实体变成可用武器**：G-16 只有 13 个组件（Equipment / Explosive / Throwable / Interactable / Unit / Wieldable / WeaponCustomization…），**没有 WeaponData / ProjectileWeapon**，主武器槽的运行时装配拿不到武器数据 ⇒ 边界 |

### 12.3 `InteractableComponentData +0x30` = 交互形态枚举

| 值 | 语义（实机推断） | 行为 |
|---:|---|---|
| **1** | 掉落物拾取 | **只有舱被破坏、武器变成掉落物后**才能拾取；舱完好时**不给提示**（主武器形态） |
| **13** | 舱/容器附着取用 | **舱完好时直接取下来**；变成掉落物后**失效**（支援武器形态）；**对投掷物只出提示、不授予**（见 12.3.1） |
| 2 | 副武器默认 | 两种形态**都不**给提示（= 不可拾取） |
| 3 | 近战？（4 把近战支援的取值） | 未测 |
| **14** | 投掷物（G-16 原版值） | **✗** 作为舱载荷能出现，但**没有提示**（G-16 实测） |
| 19 | 炮台/阵地 | 未测 |

> 注意：`InteractableComponentData` 并非全武器都有 —— 28 把副武器里只有 11 把带该组件（P-2 有、P-41 没有）。

### 12.3.1 投掷物作舱载荷（G-16 Impact，2026-10-31 实机，✗ 边界）

| 步骤 | 改动 | 现象 |
|---|---|---|
| 1 | 舱槽0 = G-16 Impact（`0x7686544F539BB9B7`）、槽1 = MG-43、spawn=2，**值全原版**（槽 4 / 交互 14） | 舱里**出现** G-16，但**无提示** |
| 2 | 只把 G-16 `Interactable +0x30` **14→13** | **有提示、能取下来**；但取完**投掷物栏没有任何变化**（第一次带的就是 G-16，看不出） |
| 3 | 同上 + **G-16 资产包整包驻留**（`21e90918df69eff7`，19 条，即它 `LoadoutPackageComponentData +0x008` 里登记的包）+ **改带别的投掷物** | **仍然无变化**（地上物件是否消失未逐项记录） |

⇒ **投掷物没有世界拾取授予路径**：交互类型 13 能给它做出提示和取用动作，但引擎不会把它塞进投掷物槽。
⇒ 同时确认 `LoadoutPackageComponentData +0x008` = 该物品的资产包 id（与 LAS-22 的 `487bcf38276eb725` 同机制，可直接拿来查/驻留）。

### 12.4 世界拾取门：完整实机矩阵（10 组）

| # | 武器 | 槽 | 交互 | 舱完好 | 舱破坏（掉落物） | 落槽 |
|---|---|---|---:|---|---|---|
| 1 | Peacemaker 原版 | 3 | 2 | ✗ | ✗ | — |
| 2 | Peacemaker（只改槽） | 1 | 2 | ✗ | 未测 | — |
| 3 | Peacemaker（只改交互） | 3 | 1 | ✗ | ✗ | — |
| 4 | Peacemaker（槽+交互） | 1 | 1 | ✗ | **✓** | **主武器槽** |
| 5 | Peacemaker（槽1+交互13） | 1 | 13 | **✓** | 未测 | — |
| 6 | Peacemaker（槽3+交互13） | 3 | 13 | **✓** | ✗ | 未报 |
| 7 | Constitution 原版 | 1 | 1 | ✗ | **✓** | 主武器槽 |
| 8 | Constitution（改副武器槽） | 3 | 1 | ✗ | 未测 | — |
| 9 | MG-43 原版 | 2 | 13 | **✓** | 未测 | 支援槽 |
| 10 | MG-43（改槽1） | 1 | 13 | ✓ | 未测 | 支援槽（惰性） |

**两条规则**：

1. **交互类型决定"能不能交互、以什么形态"**：1 = 掉落物形态、13 = 附着形态、2 = 无。
2. **槽类型只影响"装备/落槽"**：对副/主武器，拾取后的落槽 = `LoadoutEntry +0x04`（#4 落主武器槽）；但对**掉落物形态**，槽=3 的物品不提供拾取（#3、#6）。
   注意 #3/#6 的"舱完好无提示"是交互类型 1 的固有行为（主武器也一样），不是槽=3 造成的。

### 12.5 回答：副武器为什么不能被拾取？

1. **不缺组件**：P-2 与 R-63 Diligence 的组件集合逐一相同（19 = 19，离线）。
2. 原版 P-2 同时踩两条：**交互类型 = 2**（没有任何拾取形态）+ **槽类型 = 3**（掉落物形态被拒）。
3. 三条互不相同、可分别使用的配方：

| 目标 | 改动 |
|---|---|
| 舱完好时直接取（不用改槽） | `InteractableComponentData +0x30` → **13** |
| 变成掉落物后可捡 | `Interactable +0x30` → **1** 且 `LoadoutEntry +0x04` → **1 或 2** |
| 当主武器装备（军械库） | 只改 `LoadoutEntry +0x04` **3→1**，不需要动交互 |

### 12.6 实体表顶层蓝图（块 0 `EntitySettingsHashmap`）—— 补组件的第三层

**结构**（type `0x80C1CA70`，payload 185,172 B）：

```
4096 槽 × 32 B  { u64 实体键 | u32 组件表偏移(payload 相对) | u32 0 | u64 组件数 | u32 misc | u32 0 }
+ 尾部 u16 数组 = 每个实体的组件类型清单（按槽序紧密排列，共 27,050 条）
```

**解码结果**：u16 清单与各组件块哈希图**逐实体精确同构**（272/272 个组件块都能找到一个 u16 值，其出现过的实体集合与块内键集合完全相同）。常用值：

| 组件 | u16 | 组件 | u16 |
|---|---:|---|---:|
| InteractableComponentData | **247** | WeaponMagazineComponentData | 5 |
| WeaponRoundsComponentData | 119 | LoadoutEntryComponentData | 29 |
| WieldableComponentData | 112 | EquipmentComponentData | 236 |
| TagComponentData | 3 | UnitComponentData | 88 |

**教训**：只往组件块哈希图插一条 `(实体键 → 行)` **不生效** —— 引擎按块 0 的蓝图实例化组件。
工具：`tools/entity_blueprint_edit.py`（同清单换组件值，保哈希，G1–G7）。

**另一个不变量**：组件行是**实体私有存储** —— 全表实测 Interactable 562 行/562 键、Unit 1719/1719、Wieldable 515/515、Magazine 276/276，**零共享**。
工具：`tools/entity_row_append.py`（组件块追加独立行 + 挂键，保哈希，G1–G7）。

### 12.7 未发布副武器 P-41 投送实验（V1–V3，✗ 路线否证）

目标：把未发布副武器 **P-41 Ombudsman**（`0xBDE1F2534280300D`，sidearm，18 个组件、**没有 Interactable**）用投送舱送到手上。

| 项 | 值 |
|---|---|
| 资源包 | `8c3b838d05731044`（42 条：unit×4 含 P-41 unit `0xBDE1F2534280300D` 23,456 B / physics×3 / animation×11 / state_machine（P-4 Senator 骨架）/ texture×12 / material×6 / particles×2 / bones / wwise） |
| 驻留补丁 | `data/f6fb08cc02d24255.patch_5`（toc 2,155,312 ＋ gpu 3,488,092 ＋ stream 3,233,216 B），**装盘后可正常启动** |
| 舱 | rack 47 槽0 = P-41、槽1 = MG-43、spawn=2 |

| 版本 | 改动 | 实机结果 |
|---|---|---|
| **V1** | 舱 + patch_5 + 哈希图把 P-41 挂到 Peacemaker 的 Interactable 行 259 + 该行 `+0x30`=13 | 舱里 **P-41 出现**，但**完全没有拾取提示** |
| **V2** | V1 + 蓝图把 77（百科）换成 **247（Interactable）**，行仍是共享的 259 | **舱落地瞬间游戏未响应**（启动、进任务都正常） |
| **V3** | V2 + 改为**独立行 562**（`entity_row_append.py` 追加），Peacemaker 行 259 保持原版 | **仍然卡死** |

**结论**：数据层「给没有 Interactable 的实体补该组件」这条路线**两次卡死、否证**。
V3 排除了"共享行"这个单一解释，说明卡因在**蓝图加组件的实例化路径本身**（或 Interactable 行内容与 P-41 骨架不兼容），不是可修复的配置问题。

**未测替代**：实体套壳（把 P-41 的武器数据行搬到 Peacemaker 实体上，借用它的 Interactable/蓝图）——留作后续。

> **2026-11-05 更省事的替代**：只交换**目录 id**——P-41 行 161 的 `+0x0 = 0xC9F609BA` 与 P-2 Peacemaker 的 `0xA7977F98` 互换
> ⇒ 配装界面直接装备 P-41，不需要拾取、不需要 Interactable、不需要动蓝图（机制见
> [RECON-LAS22-FILETOOL §7.3](../cases/RECON-LAS22-FILETOOL-26251122.md)）。代价是 P-2 从军械库消失；未实测。

**盘面**：实体表已回滚原版（`/d/mod/backups/spray-capsule/generated_entities.vanilla.dl_bin`）；`patch_5` 三个文件保留（无害，撤法见下）。

### 12.8 复现命令

```bash
# 槽类型互换（Peacemaker 副→主 / Constitution 主→副）
python tools/entity_field_set.py set --plain <in.plain> --block 0x4F2CF417 \
    --key 0x05E4E5C2DB6E44A2 --field 0x4 --type u32 --value 1 --out X.plain
# 交互类型 = 13（舱完好可取）
python tools/entity_field_set.py set --plain X.plain --block 0xFCCA29DB \
    --key 0x05E4E5C2DB6E44A2 --field 0x30 --type u32 --value 13 --out Y.plain
# 蓝图换组件（P-41：百科 77 → Interactable 247）
python tools/entity_blueprint_edit.py --plain Y.plain --key 0xBDE1F2534280300D \
    --old 77 --new 247 --out Z.plain
# 组件块追加独立行（不要共享行）
python tools/entity_row_append.py --plain Y.plain --block 0xFCCA29DB \
    --key 0xBDE1F2534280300D --copy-row-from 0x05E4E5C2DB6E44A2 --out Z.plain
```

舱与装盘命令同 §10.2 / §11.6；封包用 `tools/dlbin_seal.py seal-key`，装盘后必须解封回读逐字节一致。

### 12.9 本轮能力边界

| 项 | 结论 |
|---|---|
| 装备槽类型双向互换（主↔副） | **✓✓**（军械库页签 + 可装备 + 可开火） |
| 槽类型的"落槽"作用 | **✓✓**（Peacemaker 拾取后落主武器槽） |
| 支援武器读 `LoadoutEntry +0x04` | **✗**（惰性，槽位由战备路径决定） |
| 交互类型改拾取形态（副武器可拾取） | **✓✓**（13 舱内取 / 1+槽∈{1,2} 掉落物捡） |
| 掉落物形态对槽=3 的拒绝 | **✓✓**（槽=3 + 交互 1 仍不可捡） |
| 组件行共享 | **✗ 禁止**（全表零共享；共享行 + 蓝图 = 舱落地卡死） |
| 给无 Interactable 实体补组件 | **✗ 否证**（V2/V3 均舱落地卡死） |
| 未发布副武器走投送舱 | **✗**（资源驻留后能生成，但补不了交互；实体套壳未测） |
| 投掷物槽类型 4→1（军械库归类） | **✓**（G-16 进 PRIMARY、可装备） |
| 投掷物当主武器进任务 | **✗ 崩**（缺 WeaponData/ProjectileWeapon ⇒ 槽可换、用不了；槽类型 ≠ 武器能力） |
| 投掷物作舱载荷（原版值 4 / 交互 14） | **✗ 无提示**（出现但不可交互） |
| 投掷物交互改 13（舱内取） | **⚠ 半通**：有提示、能取，但**投掷物栏无变化**；资产驻留 + 改带别的投掷物后**仍无变化** ⇒ 无授予路径 |
| 值 5（other_item） | 3 个实体 = 任务遥控起爆器 + 未使用针剂道具 + 占位；**没有对应军械库页签**，改槽无实际意义（未实机） |

---

## 13. 支援武器为什么进不了军械库 & 怎么把它顶上去（2026-11-05，抓包+全表复读）

### 13.1 一句话

**军械库的成员资格 = 后端 `/api/Progression/inventory` 里拥有的 item id（951 个 `mixId`）。**
支援武器的 `LoadoutEntry +0x0` 根本不是"物品 id"，而是**武器家族/包声明 id**——多把同族枪共用同一个值，
它从来不在 inventory 里 ⇒ `+0x04` 改成 1 也没用（那个字段只决定**已入场条目**进哪个页签）。

### 13.2 证据

**直接因果证据（2026-11-05 实机对照，代理侧 `INVENTORY-INJECTION-2026-11-05.md` §3.2）**：
只改写 `/api/Progression/inventory`、把已拥有的 R-63 Diligence（`0x8986A03E`）从清单里删掉，
**重启后 R-63 Diligence 从军械库 PRIMARY 消失**；同一轮把 LAS-22 加进清单，它**没有**出现
（⇒「拥有」之外还需要物品目录里认识该 id）。这是"成员资格 = inventory"的正面观测，
而不是靠 24 件未发布武器在时出现的相关性。

抓包（`D:\mod\out\gwe\*api_Progression_inventory.json`，2026-10-29 两次一致）：

| 事实 | 读数 |
|---|---|
| inventory 物品数 | **951 个 `mixId`**（同一 id 空间：与 LoadoutEntry `+0x0` 交叉命中 83 个）|
| type1 主武器 id ∈ inventory | **47 / 59** |
| type3 副武器 | **19 / 28** |
| type4 投掷物 | **17 / 27** |
| **type2 支援武器** | **0 / 46** |
| **type6 背包** | **0 / 36** |
| type5 其它 | **0 / 3** |
| 关键个体 | LAS-5 Scythe `0xE673DCC8` ✓、LAS-7 Dagger ✓、AR-23 Liberator ✓、Constitution ✓、P-2 ✓；**MG-43 `0x1B4F8FA2` ✗、LAS-22 `0x7DE53646` ✗、P-41 `0xC9F609BA` ✗** |

支援武器的 id 是**家族共用**的（这也解释了 13.2 里那 7 组"重复 id"）：

| id | 谁在用 |
|---|---|
| `0x1FC9CA61` | TEAM WEAPONS. HEAVY MACHINEGUN：**3 个实体**（MG-206 ×2 + 1）|
| `0x00DAE676` | TEAM WEAPONS. LIGHT MACHINE GUN：**4 个实体**（Stalwart 家族）|
| `0x5563504D` | FLAMETHROWER：2 个（Flamethrower / Cremator）|
| `0x1E86BFC1` | GL-28 Belt-Fed + GL-28 Backpack（武器+背包共用一个声明 id）|
| `0x1B4F8FA2` | MG-43（家族只有它自己）|

这些 id 同时被 `generated_stratagem_settings` 当**包声明**引用（`+0x04` 与 `+0xF8`）：
MG-43 的 stratagem 行 @`0xE074`（id 95）`+0x04` 和 `+0xF8` 都是 `0x1B4F8FA2`，另一行 @`0xE394` 的 `+0xF8` 也是它。

### 13.3 为什么当年 2→1 没反应

不是"支援武器惰性"，而是它**不在军械库候选集**里。`+0x04` 只改页签，三个反例都能证明：

| 实验 | 结果 |
|---|---|
| Peacemaker `+0x04` 3→1 | 军械库进 PRIMARY ✓ |
| Constitution `+0x04` 1→3 | 军械库进 SECONDARY ✓ |
| G-16 `+0x04` 4→1 | 军械库进 PRIMARY ✓（但进任务崩，缺武器组件）|
| **MG-43 `+0x04` 2→1** | **无任何变化** ✗ —— 因为它的 id 不是"拥有物品" |

### 13.4 两条实现路线

| 方案 | 做法 | 代价 |
|---|---|---|
| **S1 借"没人用的已拥有 id"** | MG-43 行 `+0x0 := 拥有、且任何表都不引用的 id`（候选 753 个，如 `0x73EFF2F3`），`+0x04 := 1` | 牺牲一个纯装饰 id；MG-43 的 stratagem 包声明（3 处）会悬空，需要时再补 |
| **S2 与一把已拥有主武器互换 id** | LAS-22 文件版同款（见 [RECON-LAS22-FILETOOL](../cases/RECON-LAS22-FILETOOL-26251122.md)）| 那把主武器从军械库消失；MG-43 的 stratagem 声明会指向被换过去的实体 |

> 顺带把 LAS-22 文件版的根也钉死了：Scythe 的 `0xE673DCC8` **确实在 inventory 里（=已拥有）**，所以它借 id 才能上架。
> 也给"支援武器家族"开了另一扇门：挑**多成员家族**里的一个（如 HMG×3 中的一把）移出去，家族声明 id 仍留在兄弟行上，stratagem 声明不会悬空。

### 13.5 产物与判读（S1，已封包未装盘）

- `out/support2primary/v1.dl_bin`（sealed sha256 `bd10ae717fa9237b`，明文 47,259,408 B）：MG-43 行
  `+0x0` `0x1B4F8FA2` → `0x73EFF2F3`、`+0x04` 2 → 1；G1–G8 全 PASS。
- 判读：① PRIMARY 页出现「MG-43 Machine Gun」⇒ 成员资格模型成立 ② 能装备、能进任务开火 ⇒ 路线全通
  ③ 出现但配装保存被服务端拒 ⇒ 改用 S2（合法主武器 id）。
- 回滚/装盘命令同 §12.8；注意它会覆盖当时的实体表（装前先确认 J2 已测完）。

---

## 14. L1 配件表的「名字 → optionId → 槽位」映射（2026-11-05 破解）

`generated_weapon_customization_settings.dl_bin` 的 9 个块结构：`LDLD` 头 24 B → **body**；
每块 `body + 16` 起是 **88 B 的 item**，item 的 `+0x00`（u32）是**相对 body 的名字偏移**
（`cstr(body + name_off)` 就是选项名），`+0x08` = optionId，`+0x20` = AddPath，
`+0x30`/`+0x38` = 槽位数组偏移（同样相对 body）/个数。

已导出全量 **342 条（252 条有名字）**：`refs/weapon-customization-options-26251122.json`
（字段 `option_id / name / add_path / slots / block`）。例：

| optionId | 名字 | 槽位 |
|---|---|---|
| `0xE790FA4F` | REFLEX SIGHT MKII | 2 |
| `0xBF35EFF8` | **Angled Foregrip** | 1 |
| `0x53120A73` / `0x5672E4B7` / `0x3D0687C6` | Rapid / Standard / Extended Heatsink (Charge) | 5 |
| `0xD9A3531E` | Laser Sight Flashlight | 1 |
| `0xE8C28B34` | COMBAT SCOPE 4x | 2 |

⇒ 以后"换某个配件"不用再猜 id：按名字从 JSON 里取 optionId + 槽位即可。

### 14.1 当前实验（2026-11-05 夜）：无驻留的 L0 改装

盘面 = 原版两张表 + LAS-22 行 121 三个默认项：光学 `0xE790FA4F`、下挂 `0xBF35EFF8`、弹匣 `0x53120A73`；
**资源补丁全部删除**（不做驻留），LAS-22 靠代理注入上架。要回答两件事：
① L0 在"已拥有但不可改装"的武器上还生效吗（服务端 L2 里光学=红点、下挂=手电，可作判据）；
② 军械库装备路径会不会**按需流式加载**武器与配件资产（模型/特效），从而不再需要驻留补丁。

### 14.2 实机结论（2026-11-05 夜）：**已拥有但不可改装**的武器，L0 生效且资产按需加载

本轮配置：原版两张表 + LAS-22 行 121 三个默认项（光学 `0xE790FA4F`、下挂 `0xBF35EFF8`、弹匣 `0x53120A73`），
**资源补丁全部删除**，LAS-22 只靠代理注入上架（改装页 CANNOT EDIT）。

实机读数：**Reflex SIGHT MKII 与 Angled Foregrip 都出现了**，且**模型、倍率/手感、激光特效全部正常**。

两条结论（都很硬）：

1. **L0 仍然驱动出生挂载**。服务端 L2 里 LAS-22 的光学是红点 `0x322A9233`、下挂是手电 `0xD9A3531E`；
   实机显示的是 L0 里的 Reflex + Angled ⇒ **L0 赢，L2 没覆盖**。
   ⇒ 修正实验 J 的适用范围：**"主武器改 L0 无效"只适用于"可改装（有 L1/L2）"的已发布武器**；
   对"已拥有但不可改装"的武器（LAS-22 这种），L0 是有效入口。
2. **军械库装备路径会按需原生流式加载**武器与配件的模型/特效 ⇒ **不需要资源驻留补丁**。
   ⇒ §11.8 "附件模型必须资产驻留" 只对**投送舱 / L0-only** 路径成立；对**军械库装备**路径不成立。
   （LAS-22 自己包 + Reflex MKII 包 + Angled Foregrip 包，全部自动拉取。）

成本对比：旧配方 5 个 patch ≈ 20+ MB 资源；现在 = **2 个 dl_bin 字段 + 代理两行注入**。

### 14.3 由此得到的两条通用配方

| 目标 | 配方 |
|---|---|
| 让未发布武器"上架" | 代理注入 `/api/Progression/items`（克隆同族记录）+ `/api/Progression/inventory`（mixId）|
| 给它"改装" | **改 L0 默认项**（每把枪 10 组 `(slot,option)`，按名字查 `refs/weapon-customization-options-26251122.json`）；**不要**打资源补丁 |

副作用/边界：改装页仍 CANNOT EDIT（缺 manager 槽位）；要 UI 可编辑只能整套 id 互换（牺牲宿主）或 Lua/加载器。

### 14.4 复刻验证：一次注入三把，全部上架（2026-11-05 22:50 实机）

把配方套到另外三件上（`runtime/inventory_inject.json` +4 行拥有、`runtime/items_inject.json` +3 条目录克隆，
LAS-13 的目录记录本来就有所以只加拥有行）：

| 武器 | 页签 | 目录层 | 实机 |
|---|---|---|---|
| P-41 Ombudsman `0xC9F609BA` | SECONDARY | 需克隆 | **✓ 出现** |
| SG-8F Punisher fire of liberty `0x7349AF9A` | PRIMARY | 需克隆 | **✓ 出现** |
| LAS-13 Trident `0xAB1B4972` | PRIMARY | 本来就有 | **✓ 出现**（只加拥有层）|

离线单测：目录 3020→3023、拥有 951→955；资产按需原生加载，**没有任何资源补丁**。
审计日志对应 `ITEMS REWRITE +1 entries` ×3 + `INV REWRITE +1 -0 items`。

---

## 15. 附件的「拥有层」与等级：为什么"解锁配件"不能靠加物品（2026-11-05 排查）

> 统一入口：[UNLOCK-MAP ↗](https://github.com/deepseekv41flash/hd2-network-proxy/blob/master/docs/UNLOCK-MAP-2026-11-06.md)（武器上架 · 配件解锁 · CANNOT EDIT 三分类，网络层仓库）。
> 本篇保留 dl_bin 侧与字段级证据。

**背景**：武器本身已经能用代理两层注入上架（§14），那配件能不能同样处理？答案是不能，而且原因是结构性的。

### 15.1 附件不是"物品目录里的独立物品"，但**解锁状态就是 inventory 里的一行**

> **2026-11-06 17:25 实测修正（结论翻案）**：本节原结论"配件在 inventory/目录里 0 命中 ⇒ 没有拥有层"
> **是字段比错了**——当时拿 **optionId**（`0x…`）去比 inventory 的 **`mixId`** 字段。
> 实际上 `/api/Progression/items` 里 `progressionCategory == 2` 且带 `parentId` 的记录就是附件解锁行，
> 字段关系是：**`itemId` = 附件 optionId、`parentId` = 武器 mixId、`mixId` = 这把枪这个附件的库存键**。
>
> 实证链（2026-11-06）：
>
> | 事件 | 证据 |
> |---|---|
> | 花 Requisition 解锁 AR-23A 的 ANGLED FOREGRIP | `POST /api/Progression/ProgressionPackage/AcquireUnlockableItem` → `{itemMixId:718265621, targetLevel:7, packageId32:2221505542, expectedCost:[{mixId:3608481516, amount:5000}]}` |
> | 服务端回应 | `{packageId32, inventoryChanges:[{货币 −5000},{itemMixId +1}]}` ⇒ **解锁 = inventory 加一行** |
> | 早先解锁的 CB-9 REFLEX SIGHT | 下一次 `Progression/inventory` 由 963 → **964 条**，新增 `2828694410` = `{itemId:0xB7303DA1, parentId:0x73C93995, cat:2}` |
>
> ⇒ 客户端的"这个配件解锁了没有"就是查 **inventory 里有没有对应 mixId 那一行**。
> 全目录共 **1455 条附件行 / 57 把武器 / 247 种附件**，本账号当时已拥有 **279**。
> 详细报文与 id 模型见 proxy 仓库 `docs/API-ENDPOINTS-2026-11-01.md` §8.1–8.3。
> **由此获得一条新能力（✓✓ 实机 2026-11-06 17:35）**：往 `inventory.items[]` 塞 `{mixId, amount:1}` 即可解锁任意武器的任意附件
> （与武器上架同一条路，工具 `tools/attach_items.py`，配置 `runtime/inventory_attach_inject.json`）。
>
> 实机：给 AR-23A 注入 28 条未拥有附件行 → 用户回报 **28 个全可选、装上能用**，未花 Requisition；
> 代理日志 `INV REWRITE +51 -0 items`（= 24 武器行 + 28 附件行 − 已真买的 1 条）。
> ⇒ **客户端不校验等级/货币/包进度，只看 inventory 里那一行**。
>
> **第二组实机（2026-11-06 17:53）**：把 5 把「代理上架、此前全部 CANNOT EDIT」的已发布武器
> 各自的附件行全部注入（SMG-203 27 / MP-98 41 / R-4 Hyena 29 / LAS-13 21 / R-40 Sightliner 22 = **140 行**），
> 用户回报 **5 把全部可编辑、配件可选、装上能用** ⇒ **"CANNOT EDIT" 在它们身上只是"一行附件都没拥有"**。

### 15.1.1 `CANNOT EDIT` 的三分类（2026-11-06 定）

同一个只读字样背后有三种完全不同的成因，用「目录有没有附件行」+「客户端有没有配件数据」两问就能分开：

| 类别 | 判据 | 代表 | 能否救 |
|---|---|---|---|
| **① 没拥有** | 目录**有**该武器的附件行，但 inventory 里一行都没有 | 今天的 5 把（SMG-203/MP-98/R-4/LAS-13/R-40）、任何刚买的新枪 | **✓ 注入附件行即解**（已两组实机）|
| **② 服务端没有解锁行** | 目录里该武器 **0 条**附件行，但客户端数据里配件**存在**（L0 默认项 + L1 选项都在） | **LAS-22**（L0 五槽 + 三条 charge 散热器 + 枪口/光学/下挂，L1 全有）；**R/40-K Hot-Shot**（激光族 3 个默认项） | **? 待试**：伪造目录行（`itemId`=有效 optionId、`parentId`=该武器、`mixId`=新 id，`cat=2`）+ 对应 inventory 行，见 §15.6 的 C 方案 |
| **③ 本来就没有配件体系** | 目录 0 行 **且** 游戏本身不给它配件（wiki `scope_options = None`、L0 行无默认项） | **StA-52 Assault Rifle**（wiki：`scope_options = None`）| **✗ 不必救**，CANNOT EDIT 是如实反映；要改只能动 dl_bin 给它加槽位 |

> 判据用法：先查 `/api/Progression/items` 里 `parentId == <武器 mixId>` 的 `cat=2` 行数；有 ⇒ 类别①，直接注入。
> 没有 ⇒ 再查 wiki 的 `scope_options` / 本地 L0 默认项：有 ⇒ 类别②（有机会），无 ⇒ 类别③（放弃）。
>
> 注意：LAS-22 的情况比 R/40-K 更极端——它**连武器本身都不在目录里**（未发布，靠 inventory+items 双注入上架），
> 所以伪造附件行时还得同时伪造 `items` 里的武器行，工作量等同"给未发布武器补一整套目录数据"。

下面这段扫描结果仍然成立（**这两个清单里确实没有 optionId**），只是不能由此推出"没有拥有层"：

用 `refs/weapon-customization-options-26251122.json` 的 **321 个 optionId** 去查两个服务端清单：

| 清单 | 规模 | 命中附件 optionId |
|---|---|---|
| `/api/Progression/inventory`（拥有） | 951 条 `items[].mixId` | **0** |
| `/api/Progression/items`（目录） | 3020 条 | **0** |

附件在服务端状态里只以**已选值**的身份出现：`inventory.customization[].slots[]` 与
`GET /api/Progression/Items/Customize/v2` 的 `customizations[].slots[8]`。
⇒ **没有"拥有某个配件"这个概念**，所以也没有一行可以注入。

### 15.2 解锁关系也不在明文表里

同一批 321 个 optionId 扫全部 **55 张明文表**：

| 表 | 命中 | 判 |
|---|---:|---|
| `generated_weapon_customization_settings.dl_bin` | 1255 | ✓ **真引用**（选项定义本体，§14）|
| `generated_entities.dl_bin` | 318 | ✓ **真引用**（各枪 L0 默认项）|
| credits_settings / zone_data / stratagem_settings / weather | 零星 | ✗ 字符串池 ASCII 巧合 |
| **Requisition 费用（wiki 标的解锁货币）** | **0** | ✗ 任何表都没有 |

⇒ "某把枪多少级解锁某个配件"的绑定图**不在明文**，而在 `entities +0x12FC` 指向的解锁组里
（组键已确认，树内容在资源/运行期，见 §6.2）。

### 15.3 等级的载体也没找到

- 军械库改装页右上角的 **LUL 1/25** 就是**该枪的等级**；
- wiki 给每个配件标的是 `Weapon Level 1/3/8/13/18/22/23` + Requisition 费用 ⇒ 解锁确实按**武器等级**算；
- 但 **55 张明文表 + 19 个已抓端点响应里都没有 per-weapon 等级字段**（`Progression/levelspec` 是账号等级、
  `playerRank 300` 是玩家等级）。等级大概率是改装页打开时**按需请求**，或客户端本地计算。

### 15.4 结论与三条可行路

| 想做的事 | 能不能 |
|---|---|
| **通过代理"送"配件** | **✓ 可行（2026-11-06 定案）**：附件的解锁状态 = inventory 里一行 `{mixId: 库存键, amount:1}`，直接注入即可；1455 条附件行覆盖 57 把枪 / 247 种附件，生成器 `tools/attach_items.py`。实机验证待做 |
| 通过改表"解锁"配件 | ✗ 解锁图在资源/运行期；等级载体未定位 |
| **改 L0 默认项让武器出生即带某配件** | **✓ 已实机**（§14.2，不需要资源补齐，军械库装备路径按需流式加载）|
| 改 `+0x12FC` 借另一把枪的解锁组 | ⚠ 单独搬组键会崩（§6.2，槽位集合不匹配 / 必须与目录 id 成套）|
| 整套目录 id 互换继承对方配件页 | ⚠ 成立但**牺牲宿主**（§6.3）|

### 15.5 顺带确认的字段规则

- **每把枪能改哪些槽位**写在明文行内 `+0x50` 的 `CustomizationSlots`（10×u32）：Scythe 与 Shear 都是 `(2,1,4,5,3)`；
- **L0 的 10 组 `(slot, optionId)` 默认项与顺序无关**，`slot` 字段才是指针：
  Scythe 行内顺序 `5,4,2,1,3`、Shear 行内顺序 `4,2,1,5,3`，两者都能正确装配 ⇒ 写 L0 时不必凑顺序。

### 15.6 C 方案：给类别②伪造附件行（R/40-K 试点，2026-11-06 布好待判读）

目标：`R/40-K Hot-Shot Marksman Rifle`（mixId `0xF16B0BCF`）—— 目录里 **0 条**附件行，但客户端有激光族
3 个默认项（枪口 `0xE917F79B` / 光学 `0x322A9233` / 下挂 `0xD9A3531E`），属**类别②**。

**做法 = 两层伪造，optionId 直接借用同为激光族的 LAS-5 Scythe**

| 层 | 内容 |
|---|---|
| 目录 `/api/Progression/items` | 38 行：`{itemId: <LAS-5 的原生 38 个 optionId>, parentId: 0xF16B0BCF, mixId: 0xF1400000+i, progressionCategory: 2, isConsumable:false, buyPrice:[], sellPrice:[]}` |
| 库存 `/api/Progression/inventory` | 38 行：`{mixId: 0xF1400000+i, amount: 1, isDiscovered: false}` |

为什么用 LAS-5 的 optionId：R/40-K 的 L0 行（`weapon-keys` → 行 86）`code` 标的是 **LAS-5**，
默认项就是激光族那三个；LAS-5 在目录里有 **38 条**完整附件行，覆盖槽位 **1/2/3/4/5**
（枪口 Prism、5 种光学、5 种下挂、3 种散热器、11 种涂装）。

**钩子扩展**（`tools/war_proxy.py` `_gwe_items_rewrite`）：原实现只支持
`{id, template}` 克隆且把 `itemId=mixId=id`，无法表达「itemId ≠ mixId 的附件行」。现支持整行覆盖字段
`itemId / mixId / parentId / progressionCategory / isConsumable / requiredLevel / tags / requiredItems / buyPrice / sellPrice / maxCap`，
去重改为**按 mixId**（附件行会共享 itemId，按 itemId 去重会漏）。

**离线预检（通过）**：目录 `3020 → 3061`（+3 武器行 +38 附件行）；库存 `965 → 1167`（+24 武器行 +178 附件行
= B 的 140 + 本次 38）；178 条附件键全部就位。

**判读（待实机）**：

| 现象 | 结论 |
|---|---|
| R/40-K 改装页可编辑、配件可选、装上能用 | 🎯 **类别②可救**，未发布武器改装的最后一块拼图到手，可照搬到 LAS-22（多一层武器行伪造）|
| 可编辑但列表为空 | 目录行被接受、但客户端按**本地武器→配件绑定**渲染 ⇒ 需要 dl_bin 侧给它加槽位/绑定 |
| 仍 CANNOT EDIT | 说明还有 manager 槽位一层（`0x12FC` 那条线），回到 dl_bin/内存路线 |

#### 15.6.1 第一轮（借用 LAS-5 的 38 个 optionId）→ **失败：仍 CANNOT EDIT**

`ITEMS REWRITE +41` / `INV REWRITE +202` 都确认注入送达，所以是否证而非未生效。原因从数据里查到了：

**每把枪能用哪些 optionId 由本地数据决定，不是服务器目录决定。** 用 `weapon-customization-l0` 逐行对表：

| 武器 | L0 行 | 默认项数 | 默认项 | 可编辑 |
|---|---:|---:|---|---|
| MP-98 Knight | 38 | **5** | 下挂/光学/涂装/枪口/弹匣 | ✓ |
| SMG-203 Gallant | 43 | **5** | 同上 | ✓ |
| R-40 Sightliner | 115 | **4** | 光学/涂装/弹匣/枪口 | ✓ |
| LAS-13 Trident | 124 | **4** | 枪口/光学/涂装/下挂 | ✓ |
| **R/40-K Hot-shot** | **130** | **1** | **仅 `0xA10F7D9D` SNIPER SCOPE 10x SHARK（该枪专属变体）** | ✗ |
| **StA-52** | **100** | **1** | 仅 `0x2F7B4497` Flashlight | ✗ |
| LAS-22 Shear | 121 | 5 | 枪口/光学/下挂/弹匣/涂装 | ✗（未发布，服务端 0 行）|

⇒ 借用 LAS-5 的 38 个 optionId 对 R/40-K 全部"不适用"，客户端不认，于是依旧"一行附件都没拥有"。
⇒ **修正做法：只伪造该枪 L0 默认项那一个 optionId 的解锁行。**

#### 15.6.2 第二轮（只伪造 R/40-K 自己的 `0xA10F7D9D`）→ 已布好待判读

| 层 | 内容 |
|---|---|
| 目录 | 1 行 `{itemId: 0xA10F7D9D, parentId: 0xF16B0BCF, mixId: 0xF1410000, progressionCategory: 2}` |
| 库存 | 1 行 `{mixId: 0xF1410000, amount: 1}` |

离线预检：目录 `3020 → 3024`（+4 = 3 武器行 + 1 伪造附件行）；库存 `965 → 1130`（+165 = 24 武器行 + 141 附件行）。

**判读（2026-11-06 已出，此前只落在会话记忆里、文档没写）**：R/40-K 第二轮**仍 CANNOT EDIT**，
且注入确认送达（`ITEMS REWRITE +41` / `INV REWRITE +202`）⇒ **类别② 判定不可救**：
改装页能否编辑不由服务端目录行/库存行决定，另有**本地 manager 槽位**那一层。
要可编辑只剩 dl_bin（本 build 已被 EAC 封死）或运行时内存 / Lua 路线。

**第三个样本（2026-11-11，LAS-22）**：按同一「只伪造该枪自己的 optionId」正解，给 LAS-22 伪造三个散热器
（`0x5672E4B7` Standard / `0x53120A73` Rapid / `0x3D0687C6` Extended，`parentId=2112173638`，
目录 4 行 + 库存 4 行；离线预检目录 `3020 → 3027`、库存 +201），实机**仍然 CANNOT EDIT**
⇒ 类别② 的否证对**未发布武器**同样成立。

**回滚**：`runtime/items_inject.json` 删掉 `id ∈ {0xF1420000..2, 0xF1410000}` 的 4 条、
`runtime/inventory_attach_inject.json` 删掉同 4 个 `mixId`，重启游戏即恢复。

### 15.7 L2（`/api/Progression/Items/Customize/v2`）实测：它是 L0 的回写快照，不是出生挂载的权威

既然 L0 只能改文件、而文件路线已封死，2026-11-11 直接把目标转向**服务端 L2**：L2 就是
`GET /api/Progression/Items/Customize/v2`，结构
`{items:[{mixId32, modes[4], activeIndex, customizations:[{index, slots[8]}]}]}`，
`slots[i]` = 附件 optionId（与 L0 同一 id 空间），**槽下标 = 槽号 − 1**。

**槽位映射（由 LAS-22 的 L0 行反推，逐位吻合）**：

| 槽号 | 槽类型 | LAS-22 官方 L0 | L2 下标 |
|---|---|---|---|
| 1 | Underbarrel | `0xD9A3531E` Laser Sight Flashlight | 0 |
| 2 | Optics | `0x322A9233` TUBE REDDOT 2x | 1 |
| 3 | PaintScheme | `0x80FBE63D` Default | 2 |
| 4 | Muzzle | `0xD65DC159` Laser. Charge Standard | 3 |
| 5 | Magazine | `0x5672E4B7` Standard Heatsink | 4 |

**实验**：`tools/war_proxy.py` 新增 `DSH-GWE-CUSTOMIZE-V1` 钩子（`runtime/customize_inject.json` 每请求现读），
把 LAS-22（`mixId32=2112173638`）的**光学槽改成 4x**（`0xE8C28B34`）。
代理日志确认送达：`CUSTOMIZE plan applied to mixId(s) 2112173638` + `CUSTOMIZE REWRITE 1 slot(s) [from gzip]`。

**结果：游戏内毫无变化**（军械库与枪上仍是原样）。

**原因（数据结构直接给出）**：抓到的 L2 里 LAS-22 的 4 个槽**逐位等于官方 L0 默认值**，
只有 `slots[4]`（弹匣）是 `0x53120A73` Rapid Heatsink —— 那是 2026-11-05 我们改 L0 后被客户端
PUT 上去的历史痕迹（官方 L0 是 `0x5672E4B7` Standard）。
⇒ **L2 = 客户端把本地 L0 派生状态回写服务器的快照**，服务端改它不会反过来驱动出生挂载。

**结论**：L2 不是"玩家当前选择覆盖 L0"的层，而是 L0 的投影。
`能否通过改 L2 改配件`：**不能**（对无 L1 的武器必然无效）；配合 §15.6 的结论，
**LAS-22 这类武器的默认配件在代理侧无路可走**，只剩运行时内存 / Lua 路线。

### 15.8 结项（2026-11-11）：LAS-22 改默认配件 —— 代理侧无路；运行时线等 MDL3 正式版

**目标**：dl_bin 路线被 EAC 封死（替换官方散表会被判「未知的文件版本」，连 1 bit 的最小差分也一样）后，
为**未发布武器 LAS-22 Shear** 找一条"改默认配件"的替代入口。

**三层逐一否证（时间序）**：

| 层 | 手段 | 结果 | 证据 |
|---|---|---|---|
| **L0** 出生挂载（本地 `generated_entities.dl_bin` 的 `WeaponCustomizationComponentData`） | 改文件后装盘 | ❌ EAC 拦「未知的文件版本」；连最小差分（1 bit tag）都被判 | 本仓库 `data/game/*.dl_bin` 替换实验（2026-11-11）|
| **L1** 解锁清单（服务端 `Progression/items` 父子行 + `inventory` 行） | 类别①：注入 inventory 行 | ✅ **已实机 5 把**（SMG-203/MP-98/R-4/LAS-13/R-40，140 行） | §15.1（2026-11-06 17:53） |
| | 类别②：伪造目录行（该枪 0 行） | ❌ **3 个样本全否**：R/40-K 借 LAS-5 38 个 optionId（11-06）、R/40-K 自己的 `0xA10F7D9D`（11-06）、**LAS-22 自己三个散热器（11-11）** | §15.6、§15.6.1、§15.6.2、本报告上一段 |
| **L2** 当前选择（服务端 `Progression/Items/Customize/v2`） | 代理改写 L2 槽位 | ❌ 送达却不生效；L2 逐槽等于官方 L0 ⇒ 只是 L0 的回写快照 | §15.7（2026-11-11） |

**结论**：`CANNOT EDIT` 的类别②由**本地 manager 槽位**决定，服务端目录/库存补不进去；
L0 文件被 EAC 封死、L2 只是投影 ⇒ **代理侧对 LAS-22 这类武器没有任何可用入口**。

**唯一剩余路线 = 运行时内存**（进程内改已解析的 `WeaponCustomizationComponentData`）。
当前**不可行**：需要可写的进程内桥，而 MDL3 目前是**只读预览版**（`PREVIEW=true`，ffi stub，可写 API 只在 MDL 2.1.1 Pro 文档里）。
**重启触发条件：MDL3 正式版发布（提供 `ctx.write` 等可写后端）**，届时把 memmod 主线按 MDL3 mod 格式移植（见 `memmod-restart-brief.md`）。

**本轮留下的可复用成果（不浪费）**：

1. **类别①配件解锁配方**（已实机）：`/api/Progression/items` 的 `cat=2` 行给出 `(itemId=optionId, parentId=武器, mixId=库存键)`；
   往 `inventory.items[]` 注入 `{mixId, amount:1}` 即解锁，客户端不看等级/货币/包进度。
2. **L2 结构与槽位映射**：`slots[8]`，下标 = 槽号−1（0 下挂 / 1 光学 / 2 涂装 / 3 枪口 / 4 弹匣）；钩子 `DSH-GWE-CUSTOMIZE-V1` 留在 `war_proxy.py`（默认 `enabled:false`）。
3. **LAS-22 官方 L0 行**（`refs/weapon-customization-l0-26251122.json`）：muzzle `0xD65DC159` / optics `0x322A9233`（TUBE REDDOT 2x）/ underbarrel `0xD9A3531E` / magazine `0x5672E4B7`（Standard Heatsink）/ paint `0x80FBE63D`。
4. 工具：`tools/attach_items.py`（类别①注入）、`runtime/{items,inventory_attach,inventory,stratagems,customize}_inject.json`（全部每请求现读，改配置不用重启代理）。

**环境状态（收口时）**：

| 项 | 状态 |
|---|---|
| 代理进程 | 已 `stop.ps1`（重启：管理员 `run.ps1`；`run.ps1 -Passthrough` 为纯转发） |
| `hosts` | **保留** `100.67.169.17 api.live.prod.thehelldiversgame.com # variant-mod`（彻底卸载走 `teardown.ps1`，需管理员） |
| 证书 | ⚠️ **2026-11-13 18:27 (+08) 到期**，之后必须续期（`anchor.pem` / `server.pem` 同批），否则游戏登录会失败 |
| 注入配置 | 已回滚到 11-06 基线：`items_inject` 4 条武器行、`inventory_attach_inject` 140 条附件行；L2/战备/变种全关 |
| 游戏目录 | 全部官方文件（`data/game/*.dl_bin` 与 26568081 基线一致），`data/` 无 patch 文件 |
| 孤儿进程 | 已清（含崩溃时派生的 `runtime.dll` 映像进程，它会锁住转储并持续吃 CPU） |



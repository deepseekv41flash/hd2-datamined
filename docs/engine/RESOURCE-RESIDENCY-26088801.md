# 资源层驻留（`.patch_N`）— build 26088801

> **一句话**：**声明口管「包在不在」，补丁管「资源在不在」。**

> ## ⚠ 勘误（2026-12-12）：本文 §7.1 的 E-S 结论优先于文中旧归因
>
> 文中 §"后续更正"（约第 60–62 行）与 §结论区（约第 287–290 行）仍写着
> **"动画子系统要求包级加载、补丁里的动画不播"**，并把 E-S 对照列为**待做**。
> 这两处都过期了：同文 §7.1（约第 215–239 行）已经记录 **E-S 单变量对照完成**，
> 结论是**共享基础包、零声明条件下动画可正常播放**，P4 的异常来自 `layer5` 扫视 clip；
> 同时明确否证了"动画必须来自真实包""必须挂 boot 包"。
>
> ⇒ **以 §7.1 为准**。旧归因只作为"当时的解释"保留。
> 哨戒炮文档里的同一旧归因（"播放器不认补丁副本"）同样以该文的最终实验结论为准。

> 声明口（`+0xA8` / `+0xF8`）只有一百多个、还带「行不在普通任务栏就读不到」的死结；
> 而 `data/<宿主包>.patch_N` 把**资源**塞进**已经常驻**的包、按 `file_id` 全局可查 —— **不受口数限制**。
>
> 本文是这条路线的主档。声明口那条线（`+0xA8` / `+0xF8` / `+0xC8`、教学关行 138 陷阱、包解析链）
> 在 [LIMITED-CROSS-PACKAGE-LOADING](LIMITED-CROSS-PACKAGE-LOADING-26088801.md)，两者的分工见 §1。

**三态约定**：`✓` 离线可复核 · `✓✓` 实机验过 · `✗` 否证 · `⚠` 未证/未测

---

## 1 两条路线怎么分工（别混）

| | **声明路线**（[限跨包](LIMITED-CROSS-PACKAGE-LOADING-26088801.md)） | **补丁路线**（本文） |
|---|---|---|
| 改什么 | 战备行的 `+0xA8` / `+0xF8` / `+0xC8` | `data/<宿主包>.patch_N` 里的资源条目 |
| 解决什么 | **包会不会被加载** | **资源在不在**（能不能被解析） |
| 上限 | 155 个空口，且行必须真的会被读 | 条目数 51 / toc 3.5 MB 已通，上限未撞到 |
| 代价 | 抢占战备行的口 | 补丁体积 + **真加载**进内存 |
| 典型用法 | 让一台载具/一个哨戒的包进来 | 卸载声明口：把包整包搬进常驻包 |

**两者可以叠加并已实测**：投送舱三件 rig（`✓✓`）里 Nova 走舱行 `+0xA8`、Warp 与 GL-28 各走一个整包补丁，
同一舱三件全出、战备表里对后两件一个字都没写。

---

## 2 机制（`✓` + `✓✓`）

| 事实 | 状态 | 证据 |
|---|---|---|
| 文件名 `data/<宿主包>.patch_N`，引擎启动时**按连续序号**合并进**那一个包** | `✓✓` | 缺号时后面的补丁整体不生效（早期踩过）|
| 条目按 `file_id` 进**全局**资源索引（62,915 个 id ↔ 322,711 条条目）；任一**已加载**包里有的 id 都能解析 | `✓✓` | P1–P4 |
| **类型不挑**：`lua` / `texture` / `bones` / `physics` / `particles` / `material` / `state_machine` / `unit`… | `✓✓` | 见 §3 表 |
| 带 GPU / stream 负载的类型（`texture`、`unit`、`geometry_group`…）必须配套同名 `.gpu_resources` / `.stream` | `✓✓` | 缺了就是白模/紫问号 |
| 同 id 冲突**高号胜** | `✓✓` | [SAMEID-PATCH-PRIORITY](../cases/SAMEID-PATCH-PRIORITY-26088801.md) |
| 宿主 `9ba626afa44a3aa3` **就是 Stingray 的 boot 包**（`packages/boot`）⇒ 挂它 = 往启动包里加资源，永远在内存 | `✓` 离线 | `data/settings.ini` 的 `boot_package` + `murmur64`（§7.2）|
| 宿主**不限于** boot 包：`data/<任意包>.patch_N` 都会被读 | `✓✓` | P2/P4（共享基础包 `f6fb08cc02d24255`）|
| 一个宿主包可以有多条补丁（各自序号连续） | `✓✓` | `f6fb08cc02d24255.patch_0`（Warp）+ `patch_1`（火箭哨戒）|
| **动画可以从补丁播**（零声明、共享基础包宿主也行）；曾经以为"宿主决定动画"，已 `✗` 否证 —— 真凶是 `state_machine` 的 `layer5` 扫视 clip | `✓✓` | E-S vs P4（同一份 toc `eb2bfca7c5408a47`，只差 `layer5`）|
| 同一宿主包内**同 id 两处**：**高号胜**（可用来"只覆盖一个资源"）| `✓✓` 实机 | `f6fb08cc02d24255.patch_1` 整包含 unit 原件、`patch_2` 单条 unit 带 +2 m 位移 |

---

## 3 实测案例（每轮单变量）

| 轮 | 补丁 | 宿主包 | 条目 | 读数 |
|---|---|---|---:|---|
| **P1 资源级** | `9ba626afa44a3aa3.patch_5`（82,864 B）| 注册表包 | 19（3 `particles` + 16 `material`，79.3 KB）| 把 `SOS` 59 的 `+0xA8` **清零**后，火箭炮塔的**拖尾 / 命中爆炸 / 枪口全在** ⇒ 68 MB 的包被 79 KB 资源顶掉 `✓✓` |
| **P2 整包·基础包** | `f6fb08cc02d24255.patch_0`（3.52 MB toc + 1.84 MB gpu + 2.65 MB stream）| 共享基础包 `f6fb08cc02d24255`（782 资源，必然常驻）| 50（LIFT-182 Warp Pack 整包）| 舱里 **Warp Pack 正常渲染**，零 `+0xA8` `✓✓` |
| **P3 整包·注册表包** | `9ba626afa44a3aa3.patch_6`（2.74 MB + 6.06 MB + 4.19 MB）| 注册表包 | 51（GL-28 Belt-Fed 整包）| 舱里 **GL-28 正常渲染**，零声明 `✓✓` |
| **P4 整包·基础包·挂载件** | `f6fb08cc02d24255.patch_1`（1.26 MB toc + 4.37 MB gpu + 2.29 MB stream）| 共享基础包（第 2 条）| 41（火箭哨戒包 `11bbdf8ce39e5fc5` 整包：11 animation / 9 texture / 9 particles / 6 material / 1 bones / 1 **unit** / 1 physics / 1 state_machine / 2 wwise）| **✓✓ 实机**（部分）：M-102 炮手位挂载**火箭哨戒**，战备表 `+0xA8` **全清零** ⇒ 模型 / 材质 / 贴图**全部正常**；当时以为是"动画不播"（后来查明是 **`layer5` 扫视 clip 把升降摆到收拢位**，与宿主/加载无关，见 §7.1）|

| **P5 整包·基础包·换雷种** | `f6fb08cc02d24255.patch_13`（58,000 B toc + 284,018 B gpu + 1,572,928 B stream）| 共享基础包（第 5 条）| 11（毒气雷资源包 `18466005ef235d2b`：4 texture / 3 particles / 2 material / 1 physics / 1 unit）| **`✓✓` 实机**（2026-10-26 17:10）：AP 地雷阵的投掷实体换成 **MD-8 毒气雷**后，撒出的是毒气雷外形、**有作用、与原版 MD-8 Gas Mines 一致** ⇒ 这份驻留顶起了网格 / 材质 / 贴图 / **毒气云粒子**（爆炸行 270 的 `+0x38` 粒子就在这个包里）。<br>**为什么必须驻留**：每件布雷器的**声明包**里只带**自己那颗雷**的 mesh/physics（AP 包 `a4946425b2c70017` 带 `contact_mine`、Gas 包 `ef8edb7b47d8f0b3` 带毒气雷）⇒ 换雷后旧包顶不上新雷。详见 [SENTRY-TURRET-FIELDS §3.8.4.24](../tables/SENTRY-TURRET-FIELDS-26088801.md) |

**验收 rig（P2/P3，`✓✓` 三件全出）**：StA-X3 投送舱（rack 29）三件、`spawn=3` ——
Nova 走舱行 `+0xA8`（基准）、Warp 走共享基础包补丁、GL-28 走注册表包补丁。

> ⚠ **后续更正（2026-10-26 11:3x）**：整包驻留能把 **mesh / material / texture** 顶起来，但**动画子系统要求包级加载**——
> 火箭哨戒的"伸出"动画在补丁里也不播，直到整包被 `+0xA8` 声明加载。最终配方因此改为
> **声明口加载包 + 注册表补丁只带 `state_machine` 修正**（见 [SENTRY-TURRET-FIELDS §3.8.4.9](../tables/SENTRY-TURRET-FIELDS-26088801.md)）。
> 整包驻留仍然适用于"只想让资源可解析"的场景（P1 的粒子/材质就是这种）。

> P4 的实机也顺手暴露了一个**与驻留无关**的问题：火箭哨戒在炮手位"是展开的、但整体缩在车体里"——
> 那是壳的 `elevator_01/02` 升降骨骼没被抬起来（部署 clip 才抬），不是资源没加载。
> 判据与后续改法见 [SENTRY-TURRET-FIELDS §3.8.4.4](../tables/SENTRY-TURRET-FIELDS-26088801.md)。

**P4 新补的三件事**（此前三轮都没覆盖）：

1. **第一次用于「载具挂载件」**，不是投送舱 rack 物品 —— 挂载路径（`MountInfo.item`）
   同样只按 `file_id` 取资源，不需要包被"请求"；
2. **同一条补丁里可以既放整包拷贝、又放自己改过的资源**：`srkit unpack --raw` 出工作区 →
   改 `resources/<type>_<id>/toc.bin`、**同步改同目录 `resource.json` 的 `size`/`sha256`** → `srkit pack`。
   P4 就是这样把 `state_machine 37079568DC86E9C6` 的 `layer0.DefaultState` 改成 3 带进去的
   （`resource_patch.py dump <patch> 14` 出来 4,364 B，与 `sm_rocket.bin` 逐字节相同）；
3. **`+0xA8` 清零后依然出模型** —— P1 的「零声明」结论在「整包 + 挂载」上复现。

**一条旧判断的修正**：`content/fac_helldivers/hellpod/aa_turret`（AC-8 壳）的
`bones / physics / state_machine / unit` **在 `54dc633a67baa93d` 与 `418322d5ff8b13bc` 里各有一整套**
（`srkit list --id 0xCBFE1FC7158347F3` 共 8 条，两个包各 4 条、尺寸逐项相同），
所以当初"AC-8 必须声明两个包"是**保守做法，一个就够**。
（曾误判为"两套壳都没有 `unit` 资源"，那是 `srkit` 类型名显示 bug，见 §8。）

---

## 4 四条配方

```bash
# A) 资源级：几个 (type,id,payload) 进注册表包
#    以现有补丁为模板解析 → 清条目 → add_entry → to_bytes（别新建容器，会丢头里 56 B 元数据）
python tools/resource_patch.py build spec.json -o out --index 5
#    spec.json: [{"type":"A486D4045106165C","id":"0x3707...","file":"sm.bin","gpu":null,"stream":null}]

# B) 整包：解→打
python -m srkit unpack "<game>/data" -o ws --package <源包> --raw
python -m srkit pack   ws -o out --name <宿主包>.patch_<N>

# C) 整包 + 顺手改资源（本文的推荐路径，一条命令、带门禁）
python tools/whole_package_patch.py build \
    --package 11bbdf8ce39e5fc5 --host f6fb08cc02d24255 \
    --edit state_machine:0x37079568DC86E9C6=sm_rocket.bin \
    --out D:/mod/out/rocket-res-patch

# D) 同包补丁：件"自己声明了自己的包"时，一条资源、4 KB 顶掉 11 MB
#    语义最硬：同包 patch_N 是**合并进那个包本身**，同 id 必然覆盖
python tools/resource_patch.py build --base 154bd6143819df7d --index 0 -o out spec.json
#    spec.json: [{"type":"A486D4045106165C","id":"0x37CDE43876BA26BB","file":"sm_new.bin"}]
#    ⇒ data/154bd6143819df7d.patch_0（4,208 B + 两个空伴生）
```

> ✗ **配方 D 已被实机否证（2026-10-26 13:3x，载具挂载件场景）**：撤掉整包驻留、只留 4 KB 同包补丁后，
> 炮手位上出现的是**紫色问号**（资源缺失占位）——说明那个包**根本没被加载**，
> 所以它的 `patch_N` 也无从合并。根因：`mount_table` 显示的 `declared=<包>` 只是**该件战备行 `+0xA8` 的声明**，
> 只有**调用那条战备**才会用到它；把件当**挂载件**塞到车上时，引擎不会去加载它声明的包。
> ⇒ **挂载外来件只能走 C（整包驻留）**。D 依然适用于"包确定会被别的路径加载"的场合
> （例如先按 §3.8.2 用战备行 `+0xA8` 声明，再改包内资源），但那需要额外一局验证。

**配方怎么选**（2026-10-26 载具挂载件案例）：

| 场景 | 选 |
|---|---|
| 资源原本**不在**任何已加载的包里（外来哨戒包 / 挂载件） | A / C：进注册表包或共享基础包（"资源层驻留"）——**挂载件只能走这条** |
| 资源**本来就在**那个件自己声明的包里，且那个包**确定会被加载**（战备 `+0xA8` 声明过、或载具/负载链里） | **D**：同包 `patch_N`，几 KB（但挂载件不满足这个前提，见上框） |
| 既不确定谁赢、又不想多花一局实机 | **D + C 装同一份字节**（内容一致 ⇒ 无论谁赢结果相同，见 §9 第 3 条） |


资源级写入器**回归**：`resource_patch.py repack` 要打 `IDENTICAL`（它证明"解析→重写"不丢字节）。

---

## 5 工具：`whole_package_patch.py`

`tools/whole_package_patch.py`（依赖 `srkit` + 同目录 `resource_patch.py`）：

| 子命令 | 作用 |
|---|---|
| `list --package <id>` | 只列包内资源（类型直方图 + toc/gpu/stream 总量），不解包 |
| `build --package <id> --host <包> [--index N] [--edit TYPE:ID=FILE]...` | 解包 → 改资源（含 `resource.json` 同步）→ 打包 → 复核；序号默认自动取下一个连续值 |
| `check <patch> [--edit ...]` | 复核成品：条目/类型/伴生文件，可选核对改过的载荷是否逐字节相同 |

门禁：**G1** 源包可列且非空 · **G2** `--edit` 的资源在工作区找得到 · **G3** 补丁可解析且条目数 == 源包 ·
**G4** 改过的载荷 dump 回来逐字节相等 · **G5** 伴生文件该有就有 · **G6** 序号连续 ·
**G7** sha256 · **G8** `resource.json` 的 size/sha 与写入一致。

**复现证明**（`✓`）：用它重跑 P4 那条补丁，三件产物与盘上**逐字节相同**
（toc `a3f71af78d333f02` / gpu `9c63665fe8e4c6eb` / stream `56e9e6715ec76329`），耗时约 5 s。

---

## 6 上限与代价

| 项 | 现状 |
|---|---|
| 补丁体积 | toc 1.26 / 2.74 / 3.52 MB 已通（含 gpu 6 MB、stream 4 MB 级伴生）；**上限未测** |
| 条目数 | 50 / 51 / 41 条已通；资源级 19 条 |
| 序号 | **每个宿主包各自连续**（0…N），中间缺号后面全部不生效 |
| 同 id 冲突 | **高号胜**；同一 id 出现在两条补丁里时内容必须一致，否则"谁胜"没有保证（`⚠`）|
| 内存 | 驻留 = **真加载**；200 MB 级特效包会明显掉帧（旧档）|
| 启动耗时 | `⚠` 未测（整包越多、启动越慢，没有量化）|

---

### 6.1 补丁到底占多少内存？——"登记 ≠ 解码"，要分三层看

社区（wiki / HD2SDK）把资源一律塞进 `9ba626afa44a3aa3.patch_N`（= **boot 包**，§7.3），
所以"是不是全都被默认加载、会不会拖性能"这个问题值得拆开说。**三层要分开：**

| 层 | 会发生什么 | 是否随 mod 累积 |
|---|---|---|
| ① **索引登记**（`file_id` → 条目） | 启动时补丁并入宿主包，条目进资源索引 | **一定累积**（几十字节/条，可忽略）|
| ② **toc / 元数据进内存** | boot 包启动即加载 ⇒ 它名下的 toc 都在内存 | **累积**：与补丁 toc 体积同阶（我们火焰整包 = **1.94 MB toc**；火箭 1.26 MB；SM-only = 4.5 KB）|
| ③ **有效负载驻留**（GPU/stream 数据、网格、动画） | **按类型与使用情况**：贴图走流式（`settings.ini` 里 `texture_streaming.memory_budget_mb = 1536`、`max_mip = 0`、`minimum_unseen_delay = 60`、`minimum_unload_delay = 2` ⇒ 用完会驱逐）；unit/mesh/animation 在被引用时建、常驻在各自的缓存里 | **不随补丁体积线性增长**；真正"用不到也占着"的是 toc 与已加载对象 |

**结论（可直接引用）**：

- **"全部资源都被引擎默认加载"这个说法不准确**：进内存的**元数据**确实会随补丁体积增长；
  **大头（GPU 数据）走流式池**，未被使用的贴图 mip 会被驱逐。
- **真正会累积的成本**：① 启动时合并补丁 + 解析 toc 的时间；② 常驻的 toc 体积；
  ③ 一旦某资源被引用（例如你挂了那台车的 unit），它对应的 unit/mesh/animation **就会常驻**。
- 旧档里"200 MB 级特效包整包驻留会明显掉帧"（§6 表）与这条一致：**那类包一旦被使用就是真驻留**。

**因此省内存的三条做法**（按收益排）

1. **只放必需的那几条**（例如只放 `state_machine`，4.5 KB）＋ 用 `+0xA8` 声明让原包正常加载；
2. 非必要不整包驻留（我们的 7.6 MB 火箭 / 1.9 MB 火焰整包属于"实验方便"，发布版应瘦身）；
3. 贴图类替换尽量**同 id 替换**而不是新增（同 id 只换数据，不增加条目数）。

**社区仓库里有没有这类讨论？**（2026-10-26 实测检索）

- `Boxofbiscuits97/HD2SDK-CommunityEdition` 的 issues/PRs 搜 `performance` 命中 5 条，
  **全部是 SDK 工具自身的速度/内存**（mesh 导入导出提速、slim 文件加载、压缩/非压缩文件混放导致的内存暴涨），
  **没有一条**讨论"mod 装多了拖累游戏"；
- `Boxofbiscuits97/HD2-Modding-Wiki` 搜 `performance/memory/lag`：**0 条**。
- 社区真正成文的性能纪律在**另一层** —— Lua/JIT 共享代码缓存：Bingus loader 的规则要求 mod
  **不得 `jit.flush()`、不得下调 `jit.opt.start` 的 `maxmcode/maxtrace`、不得 `jit.attach`**，
  因为这些缓存是**游戏与所有 mod 共享**的，一个 mod 违规会伤到全部（本项目
  `docs/loader-authoring-rules.md` / `docs/public-re-offsets.md` 有记录）。
  ⇒ "mod 太多会不会掉帧"在社区语境里**主要指这件事**，不是补丁包体积。

**能怎么量**（本机现成入口）：`settings.ini` 里有
`resource_memory_usage = "%APPDATA%/Arrowhead/Helldivers2/resource_memory_usage.txt"`，
游戏正常退出后会写一份逐资源的内存占用报告。**装 mod 前后各跑一局、对比这个文件**就能把上面的推理变成数据
（⚠ 本机还没生成过——需要一次干净退出；这条仍是**未测**）。

## 7 能力边界

**补丁只解决"资源在不在"，不解决"包在不在"** —— 要让引擎**主动请求**某个包，仍然只有
`+0xA8` / `+0xF8` 两条声明口。区别在于：**被直接引用的资源（挂载件、rack 物品、粒子/材质引用）
不需要包被请求**，只要 id 能解析就行；而"某个系统按包名/包 id 去加载一包东西"的路径，
没有声明口就不会发生。

---

### 7.1 动画：**补丁里就能播**，P4 的"沉"与宿主无关（2026-10-26，`✓✓` 实机，两轮否证后收敛）

**三轮实测（同一个壳、同一个挂点、同一份补丁字节 `eb2bfca7c5408a47`）**

| 轮 | 宿主包 | 声明 | `layer0` | **`layer5`** | 观测 |
|---|---|---|---|---|---|
| P4 | 共享基础包 | 无 | 展开态（`=3`）| **23 s 扫视 clip（`=0`）** | 模型/材质/贴图全对，**不伸出、缩在车体里** |
| E-R | 注册表/boot 包 | 无 | 展开态 | 空态（`=1`）| 正常 |
| **E-S** | **共享基础包** | **无** | 展开态 | **空态（`=1`）** | **正常**（位置正确、不卡车体、不自转）|
| C3 | 共享/注册表均可 | 有 | 展开态 | 空态 | 正常 |

⇒ **P4 与 E-S 用同一份字节、同一个宿主，唯一差别是 `layer5`**；E-S 正常 ⇒
**"沉"是 `layer5` 那段 23.33 s 扫视 clip 摆的姿态造成的，与宿主包、与"包级加载"都无关。**
"动画必须来自真实包 / 必须挂 boot 包"这两个推断 **都被否证**。

**收敛后的结论**

1. **补丁里的动画能播**（零声明、共享基础包宿主也行，E-S 已证）；
2. 那两个"看起来像加载问题"的现象，其实都是 **`layer5` 的扫视 clip**：
   - 把 `elevator_01/02`、`traverse` 摆到**收拢位** ⇒ 整机被压下去 ~2 m（"卡车体"）；
   - `traverse` 84 个键 ⇒ 没人操作时**自己左右转**；
3. 所以正确修法是**把 `layer5` 的默认态设成空态**（`layer5.DefaultState = 1`），
   再配合 `layer0.DefaultState = 3`（展开态）；`+0xA8` 声明与 `unit` 位移**都不需要**；
4. 依据（`✓` 离线）：部署 clip 里 `elevator_01` 的**位置几乎不动**（Z 0.801→0.807，跨度 5 mm），
   抬升是**连杆旋转**；而 `layer5` 的 clip 对 `elevator_01`(76 键) / `elevator_02`(26 键) / `traverse`(84 键) 全打键。

**保留的、仍然成立的周边事实**

- `9ba626afa44a3aa3` 是 Stingray 的 **boot 包**（§7.2），所以挂它的补丁"永远在内存里"——这条与动画无关，但解释了补丁机制的地基；
- `.patch_N` 让 **mesh / material / texture / particles** 按 id 可取（P1–P4）—— 未被本轮否证；
- `state_machine` 走补丁有效（`patch_9` / 各整包补丁里的 SM 都生效）。

**留下的教训（写给自己）**：P4 那次"沉"与"换宿主""带战备""声明包"三个变量纠缠在一起，
逐个拆开花了四轮；**下次遇到"A 变了 B 也变了"，先固定 A 再动 B**。

### 7.2 「必然常驻」是谁说了算：`data/settings.ini`（2026-10-26，`✓` 离线，本 build 实测）

不用运行时探针、也不用问社区——**游戏自己的 Stingray 配置里写着**（
[Stingray: ブート パッケージについて](https://help.autodesk.com/cloudhelp/JPN/Stingray-Help/stingray_help/managing_content/loading_unloading/about_boot_package.html)：
每个游戏至少有一个 boot package，启动时自动加载，并且建议把 core 资源都放进去）。

`<game>/data/settings.ini`：

```ini
pre_boot_package           = "packages/pre_boot"
boot_package               = "packages/boot"
fallback_resource_package  = "packages/fallback_resources"
```

包 id = `murmur64(路径)`（`srkit hash` 现算）：

| 设置 | 路径 | 包 id | 清单条目 | 组成 |
|---|---|---|---:|---|
| `pre_boot_package` | `packages/pre_boot` | **`bca0ea9bbcb1a2f0`** | **2** | `havok_ai_properties` / `havok_physics_properties` |
| **`boot_package`** | `packages/boot` | **`9ba626afa44a3aa3`** | **4,052** | `package×3632` `strings×265` `shading_env_mapping×59` `material×28` `texture×23` `wwise_metadata×11` `entity×7` `lua×6` … |
| `fallback_resource_package` | `packages/fallback_resources` | **`495cd5b6043a104d`** | **25** | 缺失资源兜底（texture/material/unit/level/physics/flow/particles/prefab）|

> ★ **`packages/boot` 的 id 就是 `9ba626afa44a3aa3`** —— 也就是所有 mod 补丁（`9ba626afa44a3aa3.patch_N`）挂的那个
> "注册表包"。所以"注册表包"这个叫法是**结果不是原因**：
> 它就是 Stingray 的 **boot 包**，`.patch_N` 挂它 = **往启动包里塞资源**，
> 这才是"补丁里的东西永远在内存里"的**真正地基**。

**`.package` 资源的格式**（每个包的清单，全部躺在 boot 包里）：

```
u32 version(=1) | u32 unk | u64 count | count × (u64 type_id, u64 file_id)
```

⇒ "必然常驻的包"在本 build 上是 **3 个**（pre_boot / boot / fallback_resources）；
其中真正"内容丰富、可当宿主"的只有 **boot**（4,052 条）。另外两个：pre_boot 只有 2 条（havok 属性）、
fallback 只有 25 条（兜底替身），**都不适合当宿主**。

**这条事实同时解释了 §7.1 的宿主差异**：boot 包在**启动时**就把内容载入，动画库随之建立；
`f6fb08cc02d24255`（共享基础包）是**任务期**为 hellpod / 穿梭机 / 武器架载入的，
往它上面打动画补丁时，绘制类资源仍按 id 现取（所以 mesh/材质正常），动画注册却赶不上。
（⚠ 仍需 E-S 排除 `layer5` 这个混杂变量。）

**工具**：[`tools/boot_manifest.py`](../../tools/boot_manifest.py) —— 读 `settings.ini` → 算 id →
抽 `.package` 清单 → 打类型直方图。`--package <id>` 还能看任意包的组成：

```bash
python tools/boot_manifest.py
python tools/boot_manifest.py --package 9ba626afa44a3aa3 --verbose
```

**顺带**：boot 包里还躺着 **3,632 个 `.package` 清单**（全游戏每个包一份），
所以"哪个包里有哪个 id"这类问题，理论上可以纯离线从这 3,632 份清单里查表得出。

### 7.3 为什么社区（wiki / HD2SDK / 所有 mod）都把补丁叫 `9ba626afa44a3aa3.patch_N`

**两条独立的原因，缺一不可：一层是引擎事实，一层是加载器写死的约定。**

**① 引擎：`9ba626afa44a3aa3` 就是 boot 包（§7.2），内容无条件常驻**

- `murmur64("packages/boot") = 0x9BA626AFA44A3AA3`，而 `data/settings.ini` 的 `boot_package = "packages/boot"`；
- Stingray 启动即加载 boot 包（[官方文档](https://help.autodesk.com/cloudhelp/JPN/Stingray-Help/stingray_help/managing_content/loading_unloading/about_boot_package.html)），
  所以塞进它的资源**永远在内存里**、按 `file_id` 全局可解析 —— **与"资源原来在哪个包"无关**，
  也不受任务包流式卸载的影响。这就是我们的 mesh / material / texture / particles / animation / state_machine
  全都能从一个补丁里生效的原因。
- ⚠ 但**技术上并非必须**：我们 E-S 实测过 `f6fb08cc02d24255.patch_1`（打原包）零声明也能跑。
  打 boot 是"最省事、最不挑上下文"的选择，不是唯一解。

**② 约定：共享加载器把族名写死，只认这一个文件名**

`refs/BingusSharedLoader-fresh`（社区 Bingus Shared Loader）：

```lua
-- src/discover.lua:8
local family = '9ba626afa44a3aa3'
-- src/discover.lua:299
local handle = kernel.FindFirstFileA(prefix .. '.patch_*', buffer)
-- src/discover.lua:311
if name:match('^' .. family .. '%.patch_%d+$') then ...
```

它自己就是 `data/9ba626afa44a3aa3.patch_0`。⇒ **补丁若按"原包 id"命名（例如 `f6fb08cc02d24255.patch_1`），
共享加载器根本不会枚举到它**。于是"一个 mod = 该族的一个序号"成了社区硬约定。

**③ 这个约定为什么是好事（不只是历史包袱）**

| 好处 | 说明 |
|---|---|
| 序号即槽位 | 多个 mod 各占一个 `patch_N`，按序号合并进**同一个包**；同 id 冲突"高号胜"（已实测） |
| 一个补丁跨多个原包 | 一个 mod 常要改贴图(A) + unit(B) + state_machine(C) 里的资源 ⇒ 打 boot 可以把它们放进**一个文件**；按原包拆就得分三个族、各自编号，跨 mod 协调会变成灾难 |
| 不受流式卸载影响 | 任务包会卸载/重载，boot 不会 |
| 可整体回滚 | 删一个文件 |

**代价 / 注意**

- boot 包内容多（本 build 4,052 条），它同时是**全部补丁的宿主**，所以 `patch_0` 这个槽位是各方争抢的（Bingus loader 自己占 `patch_0`）；
- 打原包的补丁虽然可行，但**上下文相关**：那个包只在任务里加载时，船上/预览里就看不到你的改动。

## 8 坑清单

1. **实体库不是普通 LDLD**：实体 `u32 type | 'LDLD' | ver | type | payload | …`（头 28 B、尺寸在 `head+16`），
   普通表 `'LDLD' | ver | type | payload | wide | extra`（头 24 B、尺寸在 `head+12`）。
   `plain_edit.py` 只能改后者；实体表用 `rack_edit.py` / `entity_field_set.py` / `mount_table.py`。
2. **`srkit` 类型名显示 bug**（`✓` 已核）：`0xE0A48D0BE9A7453F` 常量名是 `TYPE_UNIT`，
   但 `srkit/util/ids.py` 的 `TYPE_NAMES[TYPE_UNIT] = "mesh"` ⇒ `srkit list` 把 **`unit` 显示成 `mesh`**。
   `resource_patch.py` 的映射是对的（显示 `unit`）。
   ⇒ 按名字过滤会拿错类型；**按 type id 过滤最稳**（`--type 0xE0A48D0BE9A7453F`）。
   副作用：以前"整包里没有 unit"的判断是被这个显示名骗的（见 §3 末）。
3. **伴生文件**：`texture` / `unit` / `geometry_group` 这类带 GPU/stream 的资源，缺 `.gpu_resources`
   / `.stream` 就是白模或紫问号。
4. **补丁序号必须连续**，且是**按宿主包**计数的（`9ba626…patch_0..8` 与 `f6fb08…patch_0..1` 互不影响）。
5. **整包 = 真加载**：把 200 MB 级的敌人/特效包整包常驻会掉帧。
6. **改工作区里的资源一定要同步 `resource.json` 的 sha**，否则打包出去的东西自述与实际不符
   （`whole_package_patch.py` 的 G8 就是防这个）。
7. **`mount_table.py` 默认读的是明文参考表**（`D:\mod\refs\dlbin\plaintext-26088801\generated_entities.dl_bin`），
   也就是**原版**；它不会去读 `data/game/` 下那份 sealed 的。用它复核"盘上现在装的是什么"会看到**原版内容**
   （2026-10-26 就被这条骗过一次：`show --row 19` 显示 MG-206 重机枪，其实盘上已经是 MG-43 哨戒）。
   正确姿势：①`sha256sum data/game/generated_entities.dl_bin` 与自己的产物对前缀；
   ②要读行内容，用 `--plain <产物明文>`（如 `D:/mod/out/mg43-es/m2.plain`）。
8. **同 id 的"两个提供者"在跨宿主时语义未测**：同宿主内是"高号胜"（见
   [SAMEID-PATCH-PRIORITY](../cases/SAMEID-PATCH-PRIORITY-26088801.md) `✓✓`），
   但"原包 vs 另一个宿主的补丁"谁优先还没实验。规避法见 §4 配方 D 第三行（两份装同样的字节）。
9. ⚠ **"高号胜"的反噬：新加的驻留补丁会把你在低号补丁里改过的同 id 资源顶回原版**
   （2026-10-26 真踩：`patch_3` 里把迫击炮 SM `51A0812E` 改成 `layer0=3`，随后 `patch_4` 整包驻留
   `8c5a99a9a40d5b8d` —— 那个包里**也有一份同一 id 的原版 SM** ⇒ 高号赢 ⇒ 迫击炮退回折叠态，
   而 SP/特效都没问题，很容易误判成"改法失效"）。
   **规则**：**每一份驻留补丁都必须自带它覆盖到的所有"改后字节"**。
   实操：`whole_package_patch.py build ... --edit <type>:<id>=<改后文件>`，每次都把改过的资源一起塞进去。
   离线自检：`resource_patch.py list <patch>` 按 id 搜一遍，确认每份补丁里该 id 的字节都是改后版本。
10. ★ **查"某个包存不存在"不能用条目索引下否证**（2026-12-09 真踩，当时据此误判两个包"不是归档包"）：
    `D:\mod\index\all_entries.json` 只有 **322,711 条 / 3,425 个包**，而全 build 是
    **9,725 个包**（30 个 bundle，见 [EXPLOSION-VISUAL §7](../explosions/EXPLOSION-VISUAL-26088801.md)）
    ⇒ **覆盖率仅约 35%**；而且 `.package` 清单资源**本身**（其 `file_id` 就是包 id）根本不进条目索引。
    ⇒ 在它里面查不到某个包 id，**只能说明索引没覆盖，不能证明包不存在**。
    **权威判法（问游戏自己）**：
    ```bash
    python tools/boot_manifest.py --package 0x<包id> --verbose   # ⚠ 必须带 0x 前缀
    ```
    boot 包里躺着 **3,759 份 `.package` 清单**（`u32 ver|u32 unk|u64 count|count×(u64 type,file_id)`）。
    ⚠ 用法坑：`int(path,16) if path.startswith("0x") else murmur64(path)` —— 不带 `0x` 会拿到
    `murmur64(字符串)` 出来的**假 id**，然后报"清单取不到"，极易误判成"包不存在"。
    ⚠ 反向也不成立：boot 只有 3,759 份（≈39%），**"boot 里没有"同样不等于包不存在**。
    正例：`0x853468ecb8b2b3bd`（BUZZARD BOMB 的 `+0xA8`）索引里 0 命中，boot 清单里 **38 条、
    含两个载荷粒子** —— 见 [BUZZARD-FAMILY §13.25](../tables/BUZZARD-FAMILY-26926980.md)。

---

## 9 还没做（`⚠`）

1. 补丁**体积上限**与**条目上限**（现在最大 3.52 MB toc / 51 条）；
2. **启动耗时**与**内存峰值**的量化；
3. 能不能让引擎把补丁里的资源当成"包"来请求（目前 `✗`：只能让 id 可解析）；
4. P4 的实机读数（火箭哨戒在 FRV 炮手位是否出场即展开、材质是否正常、150 s 是否自消失）。
5. ~~跨宿主同 id 优先级~~ —— **问了也没意义**（2026-10-26 结论）：MG-43 那局证明**原包从来没被加载**，
   所以"原包 vs 补丁"从来不是两个提供者，唯一提供者就是驻留补丁；§4 配方 D 的否证框就是它的答案。
6. ~~**"声明口"能不能把驻留省掉**~~ —— **✓ 已答（2026-10-26，见
   [LIMITED-CROSS-PACKAGE-LOADING §6.6.7](LIMITED-CROSS-PACKAGE-LOADING-26088801.md)）**：
   **能**，条件是**该行在这一局的战备栏里**（R3 `Reinforce` 填上就驻留；R4 不在栏的行填了等于没写；
   R9 单人默认栏的 `SOS Beacon` 白拿 2 口）。且原担心的"顶掉载具自己声明的包"不成立 ——
   **`+0xA8` 是纯增量声明**（R5-B：`EAGLE. REARM` 的 `+0xA8` 换成 Warp 的包后，4-4-4-4 回收照常）。
   ⇒ 优先级：**能靠声明口解决就别做整包补丁**（4 KB 改包 vs 复制 9–11 MB）。

---

## 10 相关

- [LIMITED-CROSS-PACKAGE-LOADING](LIMITED-CROSS-PACKAGE-LOADING-26088801.md) —— 声明口那条线（`+0xA8` / `+0xF8` / `+0xC8`）
- [POD-RACK](../tables/POD-RACK-26088801.md) —— 投送舱 rack 与物品解析
- [SENTRY-TURRET-FIELDS](../tables/SENTRY-TURRET-FIELDS-26088801.md) §3.8.4 —— P4 用的挂载配方与状态机修正
- [FILE-ROUTE-WORKFLOW](../cases/FILE-ROUTE-WORKFLOW-26088801.md) —— 数据表路线（与资源内容互补）
- [SAMEID-PATCH-PRIORITY](../cases/SAMEID-PATCH-PRIORITY-26088801.md) —— 同 id 高号胜

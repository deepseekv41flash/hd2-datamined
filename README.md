# Helldivers 2 · 离线数据表逆向笔记（数据挖掘成果）

> 当前文档 build **`26926980`**（8.0.0「Wings of Annihilation」） ｜ 历史基线 `25480438` → `25988413` → `26088801` → `26251122` → `26568081`
>
> 逐表 sha256 清单见 [`refs/build.json`](refs/build.json)（`tools/build_manifest.py` 生成）；本次变化见 [`BUILD-26926980-DIFF`](docs/builds/BUILD-26926980-DIFF.md)。
>
> **这个仓库现在的用途只有一个：发布数据挖掘成果** —— 把 `data/game/*.dl_bin`
> 里的表结构、字段语义、数值和机制解开并记录下来，供查阅、对照与二次研究。
> **它不再是一个"用它做 mod"的仓库**（原因见下一节）。

---

## ⚠️ 先读这一节：当前 build 已经不能靠改 `dl_bin` 做 mod

> 一句话：**不是我们做不到，而是校验对象变了** —— EAC 索引的是**磁盘上的密封字节**，
> 而任何改动（甚至"明文一字不改、只重新封包"）都会产生一份它没见过的字节。
> 证据与推导：[`docs/cases/EAC-FILE-INDEX-26568081.md`](docs/cases/EAC-FILE-INDEX-26568081.md)。

### 为什么会这样

`.dl_bin` 是 libsodium 的 **sealed box**：

```
文件    = epk(32) || tag(16) || ciphertext
keystream = XSalsa20( X25519(esk, recipient_pk), nonce = blake2b(epk || recipient_pk) )
ciphertext = plaintext XOR keystream[32:]
tag        = Poly1305(ciphertext, key = keystream[0:32])
```

于是同时存在**两道互斥的闸门**：

| 闸门 | 比什么 | 失败行为 |
|---|---|---|
| **引擎内容校验**（`game.dll` 白名单 `0x2CAED08`，55 条 × 16 B：文件名 murmur64 + **明文**内容 murmur64） | **解密后的明文** | 只打印 `Game resource mismatch…`，**不退出** |
| **EAC 文件索引**（`easyanticheat_x64.eac`，32 MB，随 deployment 下发） | **磁盘上封印后的 blob**（路径 → 大小 + 哈希） | 弹 `Easy Anti-Cheat Error! 未知的文件版本 (<path>)`，**拦启动** |

任何一次重封，`esk` 都是新的 ⇒ `epk` 不同 ⇒ nonce 不同 ⇒ keystream 不同 ⇒ **密文与 tag 全变**。
所以"明文完全相同"推不出"文件相同"：

- 要对上**引擎**（明文哈希不变）→ 必须明文一致；
- 要对上**EAC**（磁盘 blob 逐字节等于官方）→ 必须一个字节都不动。

**同时满足的唯一方式是"什么都别改"。** 要改内容就必须改密文，而密文一变就过不了 EAC。

### 一个常被误解的点：我们**有**密钥，但这不解决问题

`recipient.sk` 早已从旧 build 的崩溃转储里还原出来（**并已在本仓库公开**，见
[`SEALED-BOX-KEYSTREAM §1`](docs/cases/SEALED-BOX-KEYSTREAM-26568081.md)），并且：
**55 张官方表 tag 校验 55/55 通过**、用推导出的 keystream 重封官方明文
**55/55 与官方文件逐字节相同**（[`SEALED-BOX-KEYSTREAM-26568081`](docs/cases/SEALED-BOX-KEYSTREAM-26568081.md)）。

也就是说，**我们可以做出密码学上完全合法的封装**。但这只解决"tag 合法"，
不解决"EAC 索引的是 blob"。做出来的仍是一份它没见过的新文件 ⇒ 照样 `error_file_version`。

另外，每次游戏更新官方会把**全部表重新封一遍**，所以也不存在"沿用上个 build 的官方 blob"这种巧合。

### 还剩什么

| 路线 | 状态 |
|---|---|
| **读取 / 解析 / 数据挖掘** | ✅ **始终可用** —— 本条不受任何影响，也正是本仓库现在做的事 |
| 改官方 `data/game/*.dl_bin` | ❌ **已判死**（`error_file_version`，拦启动） |
| **新增补丁文件 `data/*.patch_N`** | ✅ **可用 —— 这是当前唯一能"改内容"的路线**。见下 |
| 运行期内存 / 网络代理 | 不在本仓库范围（网络层见 [hd2-network-proxy](https://github.com/deepseekv41flash/hd2-network-proxy)） |

### 为什么 `data/*.patch_N` 仍然可用

因为两道闸门查的对象不同：

- **EAC 文件索引**是「**已知官方文件** → 大小 + 哈希」的名单。它拦的是**替换**官方文件，
  **新增文件不在名单内**，所以扫不到；
- **覆盖层是"加文件"而不是"改文件"**：引擎在 `data/` 下发现 `*.patch_N` 就按序号叠加加载，
  官方原始文件一个字节都不动。

**实测**：本机**改文本的补丁测试已实机生效**（新增 `data/*.patch_N` → 游戏正常启动、无 EAC 弹窗、
改动内容在游戏里生效）。更早在 `26088801` 上有一大批实机验证的覆盖层案例——整包资源驻留、
载具挂载件、贴图替换等（见 [RESOURCE-RESIDENCY](docs/engine/RESOURCE-RESIDENCY-26088801.md)、
[MOUNT-SEATS](docs/tables/MOUNT-SEATS-26088801.md)）。

⚠️ **一个已否证的边界**：以上证明的是**普通资源**（贴图 / unit / lua / 字符串……）可以走覆盖层。

**把 `.dl_bin` 数据表放进覆盖层 —— ✗ 否证（静态判据，不是实机试错）。**
`.patch_N` 是 Stingray **bundle 叠层**，只能覆盖 `bundle_database` / `bundles.nxa` 里的资源；
而 `data/game/*.dl_bin` 是**引擎按路径直读的加密松散文件**，根本不在包体系里。
判据是**寻址性**：55 个 `generated_*.dl_bin` 表名在 `bundle_database.data` 与 31 个 `.nxa` 里
**0 命中**（2026-11-11，build `26568081`）⇒ **不是包资源，补丁层无处寻址**。

> 所以这里**没有做过"把表塞进 patch、看它不生效"的实机测试** —— 不是"试了没用"，
> 而是**没有可放置的对象**。记录见 [FILE-ROUTE-WORKFLOW §0 状态表](docs/cases/FILE-ROUTE-WORKFLOW-26088801.md)
> （`✗ 否证`）与同文坑 #66、[`skills/hd2-file-route-mod`](skills/hd2-file-route-mod/SKILL.md)。

**准确说法：覆盖层能改资源，不能改数据表 —— 后者是结构上不可行，不是没试过。**

### 那这些"改表"的工具和文档还留着做什么

`tools/` 与 `docs/cases/` 里的写盘链路、保哈希编辑、封装器、门禁 **全部保留**，原因有三：

1. 它们是**读**能力的另一半 —— 要验证"某个偏移就是某个字段"，最硬的办法是改一个值看它变不变；
2. 是历史 build（`25480438`–`26251122`）上**真实成立过**的方法记录，跨 build 的机制结论仍然有效；
3. 新 build 若哪天闸门松开（或走非磁盘通道），这套东西就是现成的。

**但请把它们当"研究方法与历史记录"读，不要当成当前可用的 mod 制作教程。**

---

## 这个仓库发布什么

一份持续累积的**离线数据表逆向成果集**，主线是：解密 `data/game/*.dl_bin` → 解出表结构与记录布局 →
给字段/行/配件/战备命名 → 用实机或离线交叉验证定值 → 标三态记录。

已公开的成果类型（全部在 [`INDEX.md`](INDEX.md) 里按问题或按类型可查）：

- **表结构与容器格式**：`LDLD` 组容器、类型 id = `(djb2(name, seed=5381) - 5381) & 0xFFFFFFFF`（**要减 5381**；只算 djb2 会与文档 ID 差 5381）、行 stride、
  `entity_deltas` 的字段写入表（`arr3` = `{field_offset, 4, blob_offset}`）、密封盒格式。
- **数值与机制**：战备冷却/次数/弹幕、爆炸半径与破片、弹头与装药、武器配件目录、
  激光散热器热参数与 FIRE LIMIT、载具挂载表、背包/狗、Booster、状态效果……
- **命名链路**：行名、本地化 id ↔ 显示名、配件 option id ↔ 名字、表名 ↔ 类型哈希。
- **否证记录**：走不通的路线也如实写「否证」并附证据（这类记录和正面成果同样重要）。

**每篇事实类文档的文件名都带 build 号**，结论只对那个 build 成立；方法类不带 build 号，跨 build 有效。

**→ 全部文档从 [`INDEX.md`](INDEX.md) 进（唯一索引入口）。**

---

## 不是什么

- **不包含任何游戏资产**。`tables/` 只有三张很小的参数表（合计 ~180 KB），用于验证解析器；完整明文表不入库（体积大，且属于游戏数据）。
- **密钥情况要说清**：`recipient.sk` / `recipient.pk` **已在本仓库公开**，连同完整推导配方 ——
  见 [`SEALED-BOX-KEYSTREAM §1`](docs/cases/SEALED-BOX-KEYSTREAM-26568081.md)。
  它能解封任意 build 的官方表、也能产出密码学合法的封装；**但它不能让改过的官方文件通过 EAC**
  （见上文第一节），也别把"有密钥"理解成"能做 mod"。能力与未验证项在该文档 §1.1 逐条列了。
- 不提供"解除封锁 / 解锁付费内容 / 破坏他人游戏"的方法。已证否的路线也如实写「否证」。
- **不提供在游戏进程内加载未签名 DLL 的方法** —— 不是没写，是实测走不通：加载器只映射它自己带的映像，
  未签名 `577`、签名但不在名单 `193`、自签并装进 `LocalMachine\Root` 仍然 `577`
  （[MEMORY-ACCESS §12](docs/boundaries/MEMORY-ACCESS-25988413.md)）。要绕开只能动反作弊本身，不做。
- 不是通用 mod 管理器，也不是 mod 制作教程（当前 build 的写盘路线已判死，见上）。

## 三十秒上手（读 → 解析 → 验证）

核心工具**纯 Python 3.11+，无第三方依赖**（少数可选工具需要 PyNaCl / Pillow / lupa / `srkit`，见 [INDEX §3](INDEX.md#3-工具清单tools)）。

```bash
# 1) 解析一张表（用仓库自带明文，不需要游戏、不需要密钥）
python examples/parse_examples.py --projectile tables/generated_projectile_settings.dl_bin

# 2) 算一个文件的 Murmur64A —— 引擎用来校验内容哈希的就是它
python tools/murmur64.py <file>

# 3) 离线练"改字节 + 过门禁"（不需要密钥、不碰游戏，练的是绝对偏移 / 值语法 / tail 宿主）
python tools/plain_edit.py --plain tables/generated_projectile_settings.dl_bin \
    --set 0x<偏移>=u32:123 --out /tmp/out.plain.dl_bin

# 4) 读当前 build 的武器配件目录 / 散热器参数（含可跑通的最小复现脚本）
#    → docs/tables/WEAPON-CUSTOMIZATION-AND-HEATSINKS-26568081.md §10
```

**要读更多表** → 先看 [BUILDS.md](BUILDS.md) 拿到当前 build 的锚点，再从 [INDEX](INDEX.md) 找对应文档。
**案例在哪** → [`docs/cases/`](docs/cases) · 表类在 [`docs/tables/`](docs/tables) · 引擎机制在 [`docs/engine/`](docs/engine)。

## 仓库结构

```
INDEX.md   ★ 唯一索引入口：按问题找 / 按类型浏览 / 能力明细 / 已验证结论
BUILDS.md  换 build 的操作手册：三步 / 判读规则 / 锚点复验 / 基线存放
docs/      文档（tables/ 表 / cases/ 案例 / engine/ 引擎 / explosions/ 爆炸 / builds/ 换版 / boundaries/ 边界）
tools/     离线工具链（解析 / 改字节 / 保哈希 / 行级编辑 + 门禁）
tables/    三张很小的明文参数表，供离线验证解析器
refs/      字段图与索引：表几何 / 行名 / 本地化名 / 弹头引用链 / 组件块类型名
examples/  可直接运行的示例（纯标准库）
skills/    代理技能 hd2-file-route-mod —— 方法论文档（注意其写盘前提已被当前 build 的 EAC 关闭）
```

## 相关仓库

- **[hd2-network-proxy](https://github.com/deepseekv41flash/hd2-network-proxy)** —— 网络层：战况接口（`Status` / `GWE`）
  抓包与 effect 菜单、遥测通道解剖、以及「改写 Status 能做什么」的实机实验。两边唯一的接口是本地 presence 表的身份键。
- **[hd2-srkit](https://github.com/deepseekv41flash/hd2-srkit)** —— Stingray/HD2 资源解包打包工具（资源层：toc/bundle/DSAR、
  unit/texture/material/lua）。本仓库的 `tools/` 是**数据表**层面的实验脚本，两者互补。
  > 它**不**包含运行期内存改写与 Lua addon 构建管线 —— 那些在 build 25988413 已不可用（Lua 无 `ffi` + EAC 拒绝外部读内存），不发布以免误导。

## 免责声明

- 仅供**单人 / 私人环境**的研究与学习。本仓库以**只读分析**为主；任何改动游戏文件的行为都可能违反游戏服务条款，
  并可能导致崩溃、存档异常或联机异常。
- **不要**在多人游戏中使用会改变他人体验的改动；不要分发改过的游戏数据。
- 所有结论标注三态：`✓ 实机` / `✓ 离线` / `✗ 否证` / `⚠ 未证`。游戏更新后偏移与哈希会整体失效，本仓库不保证跨版本。
- 链接自检：`python tools/check_links.py`（0 断链才算过）。

## 许可证

[MIT License](LICENSE) —— 代码、文档、索引一并用 MIT。

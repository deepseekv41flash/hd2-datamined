# 更新后差异：26926980 → 27243501

> 全部只读、离线：解封 `data/game` 里的密封盒后逐表比对，未启动游戏、未碰进程内存。
> 权威清单见 [`refs/build.json`](../../refs/build.json)（由 `tools/build_manifest.py` 生成，含每表 sha256）。
> 本机明文：`D:\mod\refs\dlbin\plaintext-27243501\`（57 个文件 / 60,319,170 B 明文）。
> 逐层原始报告：`D:\mod\refs\build-diff-27243501.json`（`tools/build_diff.py` 产出，不入库）。

## 0. 一句话

**这次数据表零变化**：56 张表（55 个 `generated_*.dl_bin` + `dl_library.dl_typelib`）的**明文
sha256 逐张相同**，大小、组数、行数全部沿用。变的只有**代码与打包层**。

⇒ 本仓库所有**字段偏移、行号、行宽、导出数据、组件块几何，在这个 build 上继续成立**；
按旧偏移写死的解析器不会静默读错。这是自 25480438 以来**最省事的一次**（对照 26926980 那次是
「24 相同 / 31 变化 / 1 新增」的大改）。

Steam 侧增量只有 **179,808,560 B**（约 180 MB），也印证了内容面很小。

---

## 1. 表级差异（56 表）

```
相同 56 · 变化 0 · 新增 0 · 消失 0
```

`tools/build_diff.py --old D:/mod/refs/dlbin/plaintext-26926980` 的三层输出：

```
文件层：磁盘 sha256 全变（见 §2）
封装层：--sk 解封后比明文 sha256 —— 0 张不同，解封失败 0，缺旧副本 0
结构层：无表进入，无需比 LDLD 组
```

## 2. ★ 为什么"每个 dl_bin 的 sha256 都变了"却"内容没变"

拿备份基线（`D:\mod\backups\pre-update-26926980-20261212\`）逐文件哈希对比更新后的目录：

```
未变 91 · 变化 67 · 缺失 0          （162 条 manifest，其中 eac_system 4 条单算）
```

那 67 个里有 **55 个 `generated_*.dl_bin` + typelib + `game.dll`，全部 `+0` 字节**——
大小一字节不差，只有哈希变了。这就是**密封盒重新封装**：`明文 + 48 B 头`，
头里带随机 IV / 收件人签名，每次打包都不同。

**判读纪律（这次差点踩）**：`dl_bin` 的完整文件 sha256 **不是内容指纹**。
判断"表改没改"必须解封后比明文 sha256（`tools/build_diff.py` 第 2 层）。
本仓库的 `refs/build.json` 记的就是**明文** sha256，所以它这次是 0 变化。

## 3. 真正变化的部分

### 3.1 二进制

| 文件 | 大小（旧 → 新） | 新 sha256 前 16 |
|---|---|---|
| `bin/runtime.dll` | 66,165,848 → **66,561,624**（+395,776） | `69947f71f4e7ade1` |
| `bin/preloader.dll` | 46,168（不变） | `9a3d50393699c0c0` |
| `bin/helldivers2.exe` | 28,780,632（不变） | `d37ee15226f43648` |
| `bin/libcurl.dll` | 571,992（不变） | `44e623ad123c67d3` |
| `bin/plugins/wwise_pluginw64_release.dll` | 6,170,200（不变） | `e2d0a41edf923e40` |
| `bin/plugins/level_generation_pluginw64_release.dll` | 626,264（不变） | `528dc9463ecb19a3` |
| `data/game/game.dll` | 51,106,392（不变，内容换） | `4b7c8588ca69e91d` |

`runtime.dll` 是唯一**体积真的变了**的文件（+395 KB），符合"壳本体有改动"。

### 3.2 打包层与配置

| 文件 | 旧 → 新 | 说明 |
|---|---|---|
| `data/bundle_database.data` | 193,910（不变，内容换） | 包索引 |
| `data/bundles.nxa` | 6,564,782 | 资源包索引 |
| `data/bundles.00..05.nxa` | 各自变化 | **资源包本身**（美术资源，本仓库不追） |
| `data/bundles.region_hints` | 4,910,643 → **4,910,645**（+2） | 区域提示表（+2 B 很可能是尾部计数/哨兵） |
| `data/settings.ini` | 5,195（不变，内容换） | 引擎配置 |
| `EasyAntiCheat/Certificates/base.bin` | 60,239 → **60,236**（−3） | EAC 证书材料 |

## 4. 对仓库的影响：**不需要改任何字段结论**

| 项 | 处理 |
|---|---|
| `refs/build.json` | ✅ 已重算到 27243501（56 表 / 60,319,170 B，与 26926980 对照：0 变） |
| 字段偏移 / 行宽 / 组件几何 | ✅ **沿用 26926980 的全部结论**，无需复验 |
| `exports/*-26926980.*`、`TABLE-GEOMETRY-26926980`、`BUILD-26926980-REFRESH` | ✅ **继续有效**（数据逐字节相同），故不改名、不重生成 |
| 工具链 | ✅ 无需改动；`CURRENT_BUILD` 由 `refs/build.json` 自动取到 27243501，指向新明文目录 |
| 明文缓存 | ✅ 新增 `D:\mod\refs\dlbin\plaintext-27243501\`（57 文件），旧 build 缓存保留 |

**为什么不去重新生成那些 `*-26926980.*` 导出**：它们的输入（表明文）逐字节没变，
重生成只会得到同样的内容、却换来一次全仓链接改名。文件名带 build 号是为了标记**效力范围**，
而这次效力范围确实覆盖了新 build —— 在 BUILDS/INDEX 里注明"27243501 沿用 26926980 的表事实"比批量改名更准确。

## 5. 复验命令

```bash
# 1) 新旧明文逐表比对（判定"表改没改"的唯一可信口径）
python tools/build_diff.py --sk /d/mod/refs/dlbin/keys/recipient.sk \
    --old D:/mod/refs/dlbin/plaintext-26926980 \
    --out D:/mod/refs/build-diff-27243501.json

# 2) 重算逐表指纹清单（写入 refs/build.json）
python tools/build_manifest.py --build 27243501 --previous 26926980 \
    --dir  D:/mod/refs/dlbin/plaintext-27243501 \
    --prev-dir D:/mod/refs/dlbin/plaintext-26926980

# 3) 确认工具拿到的是新 build
python tools/build_paths.py
```

## 6. 代码侧的旁证

本 build 的二进制改动与"表不变、代码变"的判断一致：`runtime.dll` 是唯一体积真的变了的文件
（+395,776 B），其余二进制大小不变但内容换了。
（页面加密层与容器壳的分析不属于本仓库范围，此处只记录"代码变了、数据没变"这一层结论。）

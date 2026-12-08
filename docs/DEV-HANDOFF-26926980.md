# 对外开发者 6 项索取：仓库里有什么 / 没有的怎么补（build `26926980`）

> 本文是给外部开发者的一次性交接清单。**每一项都写清「有没有 / 在哪 / 缺口是什么 / 怎么补」**，
> 不写"大概有"。生成物都在 `exports/`，可重跑：`python tools/dev_export.py`。

| # | 索取项 | 状态 | 交付物 |
|---|---|---|---|
| 1 | 56 张表 → 哪个 `.dl_bin` / 文件内块偏移 | ✅ **本轮新生成** | [`exports/tables-map-26926980.md`](../exports/tables-map-26926980.md) · [`.json`](../exports/tables-map-26926980.json) |
| 2 | 字段字典（entities 块 + armor kit + passive/stratagem/weapon_customization） | ✅ **本轮新生成** | [`exports/field-dictionary-26926980.md`](../exports/field-dictionary-26926980.md) · [`.json`](../exports/field-dictionary-26926980.json) |
| 3 | locid / 显示名表（护甲 434 / 被动 34 / 战备 / 武器） | ⚠ **只有战备齐全**，其余见 §3 | [`exports/names-26926980.md`](../exports/names-26926980.md) |
| 4 | `26926980` 逐表字段偏移文档 | ✅ | 同 #2 + [`TABLE-GEOMETRY-26926980`](tables/TABLE-GEOMETRY-26926980.md) |
| 5 | `helldivers2.exe` 解密后 `.text` / `.pdata`（菜单 + 一局后） | ⚠ **菜单态已产出；`.pdata` 原理上拿不到**，见 §5 | 本机 `state/decrypted/`，清单见 §5.3 |
| 6 | `game.dll` 在内存里是否密文只读映射 | ✅ **本轮实测，答案：不是** | 见 §6 |

---

## 1. 表 → 文件 → 块偏移

`exports/tables-map-26926980.json` 每张表一条：

```json
{ "file": "generated_explosion_settings.dl_bin", "plain": 71548, "sha256_16": "...",
  "blocks": [ { "block_at": 4, "payload_at": 28, "payload": 71520,
                "container": "ExplosionSettings", "element": "ExplosionInfo",
                "stride": 152, "rows": 445, "tail": 3864,
                "row_base": 44, "rows_from_descriptor": true } ] }
```

口径（三条都是踩过坑才定下来的，别自己改）：

- `block_at` = `LDLD` 块头在**明文**里的绝对偏移；一个 `.dl_bin` 可以有多个块（`add_resource_dependencies` 有 2 个，`stratagem` 有 14 个）。
- `row_base` = **第 0 条记录的绝对偏移**；第 N 条 = `row_base + N × stride`。
- `rows` 取**数组描述符**（载荷头两个 u64：`0x10` + 行数），**不是**拿文件长度除步长。
  爆炸表就是这样：描述符写 445，长度除出来是 470 —— 差的 3,864 B 是**尾块**，是组内字符串 blob，不是 padding。

## 2 + 4. 字段字典（逐表 + 实体组件块）

`exports/field-dictionary-26926980.json` 两块：

- `tables.<file>.<元素类型>.members[]` —— 56 张表的元素类型逐成员 `{offset, size, type_id, type_name, type_size}`
- `entity_blocks[]` —— `generated_entities` 里 **277 个组件块**：`{block_type, block_type_id, element, stride, rows, members[]}`

索取单里点名的四种，对应关系如下（偏移都可在导出里逐成员核）：

| 索取项 | 表 | 元素类型 | 行宽 | 规模 |
|---|---|---|---:|---|
| armor_sets kit 字段 | `generated_customization_armor_sets` | `HelldiverCustomizationKit` | 64 B | 434 组 / 6,934 行 |
| passive 行字段 | `generated_customization_passive_bonuses` | `HelldiverCustomizationPassiveBonusSettings` | 56 B | 34 组 / 41 行 |
| stratagem 行字段 | `generated_stratagem_settings` | `StratagemInfo` | 392 B | **14 组** / 167 行 |
| weapon_customization 行字段 | `generated_weapon_customization_settings` | `WeaponCustomizationSettings` | 16 B（容器）→ 记录 88 B | 9 组 / 254 行 |

> ⚠ **stratagem 表是多组**（14 个 `LDLD` 块），按"单组 167 行"去切会错位。用 `tables-map` 里每块的 `row_base`。
> ⚠ `weapon_customization` 的容器类型 16 B ≠ 记录宽；记录宽 88 B，抓 option id 在**记录 `+8`**（不是 `+0`）。

entities 的用法：`entity_blocks[]` 里 `block_type` → `element.stride` 就是该组件一行的宽度。
**stride 变了就说明字段偏移要重取**；逐组件跨 build 的步长差分在 `refs/component-geometry-diff.json`
（本次只有 13 个组件真变了，例如 `HealthComponentData` 22096→22072、`WeaponDataComponentData` 1240→1272）。

## 3. locid / 显示名表 —— 这一项我们**没有**齐全

| 要什么 | 我们有没有 | 在哪 / 为什么没有 |
|---|---|---|
| 战备显示名 | ✅ **齐全**（167 行，内部名 / upper / 显示名 / name_id / wiki 对照） | `refs/stratagem-display-names.json` |
| 护甲（434 条）显示名 | ✗ **没有** | 见下 |
| 被动（34 条，含 id 43）显示名 | ✗ **没有**（id 43 = PERSONAL SHIELD 是从官方更新说明对上的，不是从数据里读的） | 见下 |
| 武器 / 装备显示名 | ⚠ **部分**（wiki 对照 + 未发布清单，不是数据导出） | `docs/tables/UNRELEASED-INVENTORY-26088801.md`、`refs/weapon-keys.json` |

**为什么没有**：56 张明文表里只有 **32 位 locid**，没有文本本体；
文本在 bundle 的 `strings` 资源里（locid → 多语言文本）。我们不掌握那一层，所以这三类名字读不出来。

**怎么补（两条都可行）**：

1. srkit 抽 `strings` 资源 → `id → text`，再按表里的 locid 字段 join（技术路线现成，只是本仓还没做）；
2. 按 `refs/stratagem-display-names.json` 的既有做法：拿 wiki 标题做锚，反查 locid。

## 5. `helldivers2.exe` 的 `.text` / `.pdata` —— 菜单态已产出，`.pdata` 拿不到

### 5.1 先说结论

| 段 | 能不能从内存拿到 | 本轮实测 |
|---|---|---|
| `.text`（RVA `0x1000`，21,573,632 B） | **只有「执行过」的页能拿到** | 菜单态 **58.44% 非零**，其余是不可读页（`PAGE_NOACCESS`） |
| `.pdata`（RVA `0x2881000`，1,122,304 B） | **拿不到** | 页 100% 可读，但**内容 0.00% 非零**，首条 `RUNTIME_FUNCTION` 全 0 |

`.pdata` 不是"没读到"，是**内存里就是零**：457 页（game.dll 那边）同样全零。加载器解析完异常表就把这段清零/映射成零页。
所以 **`.pdata` 这条路在内存侧是死的**，别再指望 dump。

而磁盘上的 `bin\helldivers2.exe` 是加密件，实测：

```
.text   rawsize 21,573,632  非零 99.60%  entropy 7.9998
.pdata  rawsize  1,122,304  非零 99.60%  entropy 7.9998
        .pdata 前 5 条三元组 = (0xf3f3aa9a,0xd8d0bb79,0x11cb08a1) … 全在 .text 范围外 ⇒ 乱码
```

⇒ **`.pdata` 想拿到只能走解密（有密钥的话）或从官方 PDB/符号侧**，dump 不行。

### 5.2 本轮实际产出的（菜单态）

```
python scripts/re_dump_module.py --kdu --pid 11308 --module helldivers2.exe --state menu-26926980
   base 0x7FF6871B0000   可读 8863 / 10759 页
   .text   captured 64.0%（13,807,616 B 有内容 / 7,766,016 B 是洞）
   .rdata / .data / .rsrc / .reloc 等 100%
   .pdata  captured 100% —— 但内容全零（见 5.1）
```

### 5.3 交付物清单（本机，未进公开仓）

路径 `D:\mod\work\hd2-kernel-research\state\decrypted\`：

| 文件 | 字节 | sha256/16 |
|---|---:|---|
| `helldivers2.exe.menu-26926980.20261208-214803.image.bin` | 44,068,864 | `bb53c0a46bc1a314` |
| `helldivers2.exe.menu-26926980.20261208-214803.pe.exe` | 28,780,632 | `38ab845edfe4d2a4` |
| `helldivers2.exe.menu-26926980.text.bin`（裸 `.text` 切片） | 21,573,632 | `9d92d2eb10f5c463` |
| `helldivers2.exe.menu-26926980.20261208-214803.pages.json`（逐页保护 + 是否读成功） | 204,929 | `2c9fc3dd2de5c11d` |
| `helldivers2.exe.menu-26926980.20261208-214803.holes.txt`（洞清单） | 18,448 | `d8f1245d88a54be2` |
| `game.dll.menu-26926980.20261208-214826.pages.json` | 322,041 | `86cc28f1259b4301` |

**给开发者一定要连 `pages.json` / `holes.txt` 一起给**：`.text` 里 42% 是洞，不标出来会被当成"全零函数"。

**「一局后」那份还没有**：需要在**跑过对应代码之后**再 dump 一次（这恰好也是补洞的唯一办法 ——
未执行的页不会解密）。要的时候说一声，打一局再跑同一条命令、`--state` 换 `mission-after` 即可。

## 6. `game.dll` 在内存里是不是密文只读映射？—— **不是**

本轮实测（pid 11308，base `0x7FFAAB5D0000`，size `0x356E000`，13,678 页）：

| 段 | RVA | 大小 | 可读页 | 保护分布 |
|---|---:|---:|---:|---|
| `.text` | 4,096 | 34,967,552 | **4,536 / 8,537** | `EXECUTE_READ` 4,536 · **`NOACCESS` 4,001** |
| `.rdata` | 34,971,648 | 5,349,376 | 1,306 / 1,306 | `READONLY` 全 |
| `.data` | 40,321,024 | 13,631,488 | 3,328 / 3,328 | `READWRITE` 936 · `WRITECOPY` 2,392 |
| `.pdata` | 53,952,512 | 1,871,872 | 457 / 457 | `READONLY`（**内容全零**） |
| `.reloc` | 55,840,768 | 184,320 | 45 / 45 | `READONLY` |

**准确说法是「按需解密的明文」**，不是"整份密文只读"：

1. **被 CPU 执行过的 `.text` 页** = **明文 + `PAGE_EXECUTE_READ`**（只读可执行）—— 可以读，读出来是正常的 x86-64 代码；
2. **没执行过的 `.text` 页** = `PAGE_NOACCESS` —— 读不到，仍是密文；
3. 数据段（`.rdata` / `.data`）**100% 可读明文**，`.data` 可写（`READWRITE` + `WRITECOPY`，后者是映像写时拷贝）；
4. `.pdata` 可读但**内容为零**。

⇒ 所以「读代码」的可用上限就是**已执行页的占比**（本机菜单态 53%），要更多只能**让那段代码跑一遍**。
本仓所有静态 RE 结论都是在这个约束下做的（页级差分 / 页故障预言机）。

---

## 附：怎么重跑

```bash
# ① 表映射 + 字段字典 + 名字清单（不需要游戏、不需要密钥）
python tools/dev_export.py

# ② 逐组件跨 build 步长差分（要两个 build 的明文）
python tools/component_geometry_diff.py

# ③ 模块 dump（要游戏在跑 + 一次 UAC；只读）
python scripts/re_dump_module.py --kdu --pid <pid> --module helldivers2.exe --state menu-26926980
python scripts/re_dump_module.py --kdu --pid <pid> --module game.dll --probe-only
```

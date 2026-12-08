# `.strings` 资源与 locid → 文本导出（build 26926980）

社区要的「locid(32 位) → 文本 JSON」在这里：

```
exports/locid-strings-us.json        20,275 条   **纯 UI 文本**（推荐，已剔除时间轴/口型数据）
exports/locid-strings-us-full.json   24,613 条   全量（含 4,338 条时间轴/口型数据）
```

生成器：`tools/extract_locid_strings.py`（用 srkit 的 Python API 直读归档，只读、不解包到磁盘）。

```bash
python tools/extract_locid_strings.py                       # 默认 us → exports/locid-strings-us.json
python tools/extract_locid_strings.py --include-timeline     # 含时间轴
python tools/extract_locid_strings.py --lang cn             # 任意语言（31 个代码见下）
python tools/extract_locid_strings.py --lang us,cn --out out/two.json   # 同 id 后写的覆盖
```

---

## 1. `.strings` blob 格式（实测解出）

定位方式：`srkit list <data> --type strings --json` → 265 个资源、合计 25.0 MB、全在包
`9ba626afa44a3aa3`。它们没有专用 codec（srkit 当 `raw` 处理），所以格式是我们自己解的：

```
偏移      宽度   内容
0x00      4     magic = AE F3 85 3E（小端 0x3E85F3AE）
0x04      4     version = 1
0x08      4     count   = 条目数 N
0x0C      4     language = ThinHash(两字母代码, seed 0) 的高 32 位
0x10      4N    locid[N]     N 个 u32，升序
0x10+4N   4N    offset[N]    N 个 u32，**绝对文件偏移**；offset[0] == 0x10 + 8N
...             文本区       每段 UTF-8，NUL 结尾；第 i 条 = offset[i] .. offset[i+1]
```

自检（在样本 `strings_005B6B7FDC09E813.toc.bin` 上）：`offset[0] = 34,272 = 0x10 + 8×4,282` ✓，
偏移单调 ✓，取出的文本可读 ✓。

### 语言字段 = `ThinHash(两字母代码)`

就是 MurmurHash64A(text, seed 0) 的**高 32 位**（`tools/strings_inventory.py` 里有同款实现）。
本 build 实测对上的代码：

| 代码 | hash | 代码 | hash | 代码 | hash |
|---|---|---|---|---|---|
| `us` | `0x03F97B57` | `gb` | `0x6F4515CB` | `de` | `0xBA39C3EC` |
| `fr` | `0xFEA0F61F` | `es` | `0x31806842` | `it` | `0xE2FB1ACD` |
| `jp` | `0x90B6AF29` | `kr` | `0x55612F0A` | `cn` | `0x5942CCF7` |
| `tc` | `0x9EBA952A` | `pl` | `0x0F8857AA` | … | 共 31 个代码 |

（`--lang` 接受：us gb de fr es it jp kr cn tc pl pt ru ms bp nl tr ar th vi ua cz dk fi no se hu ro gr il in）

---

## 2. ★ locid 空间是全局的，但**混了两类内容**

同一条 locid 在每个语言的 blob 里指向同一条文本的不同译文 —— 这点成立。但 265 个 blob
里有一部分根本**不是 UI 文本**，而是**时间轴 / 口型同步数据**，长这样：

```
0.00<TAB>B
0.06<TAB>F
0.18<TAB>B
```

把它们并进主表会污染 `locid → 文本`。所以生成器按「该 blob 里超过一半的条目符合
`数字.两位小数<TAB>大写字母`」判定为时间轴 blob，默认**剔除**（`--include-timeline` 可保留）。

统计：

```
英文原始条目      24,613
其中时间轴/口型    4,338   ← 默认剔除
纯 UI 文本        20,275   ← exports/locid-strings-us.json
```

**为什么可以确认老表混了它们**：这 4,338 条时间轴 locid 里有 **4,328 条（99.8%）
在旧 build 的 `strings-en-26088801.json`（24,834 条）里也存在** ⇒ 旧表确实是全量未筛版本。
所以本次 20,275 不是"少抓了"，而是**筛对了**。

---

## 3. 完整性自检

| 检查 | 结果 |
|---|---|
| strings 资源解析 | 265 个里 **264 成功**；唯一失败的是 `AC8972D50565FE0A`，**只有 12 字节**（连 16 字节头都不够，是占位资源，不是数据丢失） |
| 同 id 不同文冲突 | **0**（20,275 条零冲突 ⇒ locid 全局空间在本 build 内无冲撞） |
| 同 id 同文重复 | 0 |
| 与旧 build 对比 | 共有 19,340；本 build 新增 945；旧有本无 1,166（含被剔除的时间轴 4,338） |

新增里能看到本 build 的新内容，例如 `Stone Burner`（BOM-30）、`ROUNDS RELOAD`、`SOS BEACON`。

抽查（我们别的文档用过的 locid）：`124960475 → "Hellbomb"`、`2616040 → "MISSION INCOMPLETE"`
两者新旧一致 ✓。

---

## 4. 用法提示

* JSON 的键是**十进制字符串**（原始 u32 值），值是原文，含 `<c=FFFFE900>` 这类富文本标记，
  原样保留未做剥离。
* 表里的 `locid` 字段（`+4`/`+0` 等）直接拿十进制去查即可；若查到空串说明该 id 存在但文案为空。
* 想要别的语言：`--lang jp` 之类，同一个 id 空间，直接对照。

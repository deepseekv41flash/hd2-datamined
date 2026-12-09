# BUZZARD 空中支援家族（build 26926980 · 客户端已预埋，服务端未上架）

> 一句话：客户端里存在一整套新的空中支援（**BUZZARD**，与 EAGLE 同类：带飞行员代号与大量 VO），
> **6 个战备行齐全、文案大体齐全**，但**名字占位缺失 + 服务端零下发** ⇒ 属于"预埋未上架"。

## 1. 家族成员（战备表里是真实行，不只是字符串）

`generated_stratagem_settings.dl_bin` 里按名字 locid 反查，共 **6 个战备**：

| 名称 | 名字 locid | 短名/标题体 locid | 描述 locid | 行号 | 文件偏移 |
|---|---:|---:|---:|---:|---:|
| **BUZZARD NAPALM BARRAGE** | 2828579894 | — | — | 31 | 0x1830 |
| **BUZZARD 200KG BOMBING RUN** | 1746523391 | 3252041496 | 1766893879 | 33 | 0x19B8 |
| **（迷你核打击，名字无文本）** | **3526455643** | — | 2723841048 | 35 | 0x1B40 |
| **BUZZARD HEAVY STRAFING RUN** | 3310795957 | 3480287648 | — | 37 | 0x1CC8 |
| **BUZZARD PURSUIT MISSILE STRIKE** | 1753118391 | — | 1753524252 | 43 | 0x2160 |
| **BUZZARD REARM** | 40532418 | — | — | 47 | 0x2470 |

另有 **8 处** `BUZZARD`（locid 1809332783）出现在另一组 stride 0x40 的记录里（同组内还有 `EXPLOSIVE` 等标签），
形态像"按战备展开的子条目"，不是 8 个独立战备。

描述文案原文（节选）：

```
200KG BOMBING RUN     The Buzzard will drop multiple 200kg bombs, creating a wide carpet of explosions.
PURSUIT MISSILE STRIKE The Buzzard will drop a barrage of pursuit missiles that automatically disperse
                       and home in on individual targets near t…
迷你核打击             The Buzzard will drop a single mini-nuke, obliterating almost any target close to impact.
```

还有整套**飞行员 VO**（70 条含 `Buzzard` 的字符串，例如
`This is Buzzard 1, standing by.` / `Buzzard 1, heading back to the nest.`），
以及 `Buzzard Pilot` 这个角色名 —— 与 EAGLE 的"飞行员代号 + 语音"结构相同。

## 2. ★ 表几何（本轮解出）

```
行宽 196 B，行内 +116 = 名字 locid，+120 = 短名/标题体 locid，+124 = 描述 locid
file_off = 116 + row*196
```

判据：6 个独立已知 locid **全部**落在同一条 196 字节网格上（6/6 整数解，非巧合），
且"名字 @+116 / 描述 @+124 恒相隔 8 字节"与 §其他章节独立观察到的规律一致。

## 3. 为什么判定"未上架"

| 判据 | 结果 |
|---|---|
| 迷你核打击的名字 locid `3526455643` | **在 `.strings` 里没有任何文本**（有结构、无文案 ⇒ 典型占位） |
| 战备行里是否有后端 catalogue id / mixId | **没有** —— 整行 196 B 全是 locid、枚举、f32 |
| 服务端 489 个抓包文件按这 6 个 locid 搜 | **0 命中**（MITM 线独立验证） |
| 客户端 57 张 `generated_*.dl_bin` 搜第 27 战团 id 与 4 个货币 mixId | **0 命中** |
| 客户端是否有"按 1..1023 小序号索引物品"的表 | **没有**（战团 `itemIds` 是不透明序号，纯服务端） |

⇒ **BUZZARD 家族当前是纯客户端预埋**：结构在客户端、内容不在服务端。
将来上架的判据很简单：**新战团 16 个位置里出现上表任一 locid**，或 **cat11 新增行的名字 locid 落在上表内**。

## 4. 与"秃鹳"的对应

社区/泄露图里列的四条与上表一一对应：

```
迷你核打击      → row 35（名字 locid 3526455643，无文本）
追踪导弹打击    → row 43  BUZZARD PURSUIT MISSILE STRIKE
重火力扫射      → row 37  BUZZARD HEAVY STRAFING RUN
200KG 轰炸      → row 33  BUZZARD 200KG BOMBING RUN
```

社区图里没有、但客户端里也存在：**NAPALM BARRAGE**（row 31）与 **REARM**（row 47）。

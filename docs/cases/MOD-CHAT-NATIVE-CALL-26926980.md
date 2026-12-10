# 第三方 mod「Heavy Kill Notice」的聊天机制，与我们的等效方案（build 26926980）

> 对象：`D:\Downloads\HeavyKillNotice-v1.5.0.zip`（含源码 `Source/mods/heavykill/heavy_kill_notice.lua`，90,405 B）
> 性质：**只读侦察**。本轮未写游戏内存、未装 mod、未改 `data/`。
> 三态：✓ 实测 / ⌨ 源码原文 / ⚠ 推断 / ✗ 否证

---

## 1. 它到底怎么"改聊天"（⌨ 源码原文 + ✓ 语义核对）

**不是改写聊天系统，而是调用游戏自己的队伍聊天发送器，新增一条消息** —— 与玩家按 Enter 发一条完全相同的调用。
mod 头部原文：*"the chat line: the game's own native team-chat sender … the same call the game makes when you press Enter. No hooks, no code writes."*

整个机制 4 行（`raw_send()`）：

```
ctx  = *(game.dll + 0x347CEF0)      -- 会话上下文指针（.data 全局槽）
chat = ctx + 0xC418                 -- 聊天对象（内嵌在上下文里）
send(chat, 0, text)                 -- send = game.dll + 0x1097560
```

Win64 调用约定：

| 寄存器 | 值 | 说明 |
|---|---|---|
| `rcx` | `*(base+OFF_CTX) + OFF_CHAT` | 聊天对象地址 |
| `rdx` | `0` | 通道/类型 |
| `r8` | NUL 结尾字节指针 | 文本 |
| 返回 | void | — |

配套细节（复刻时要一起带）：文本 **≤512 字节**（`MAX_TEXT`）、NUL 结尾、`ffi.copy` 直接拷字节（不做编码转换 ⇒ 喂 UTF-8 中文成立）；
发送前用 `u32(chat) & 0xFF != 0` 判"队伍聊天可用"；外层还有 0.5–6 s 最短间隔防刷屏。

**它只做加法（新增一条），不做改写、不 hook、不改代码。** 已发送内容在客户端可读内存里**不留明文**（✓ 见 §4），所以"改写历史消息"这条路本身也不存在。

## 2. 它依赖的生态（✓）

- `manifest.json` 要求 **Bingus Shared Loader v15+ / API 1**；该 loader **只支持 Steam build 25480438 / EXE 1.8.46015.0**。
- 它能 `ffi.cast('void(*)(...)', base+RVA)` 调原生函数，是因为 **Shared Loader 把 LuaJIT 风格 `ffi` 重新注入了游戏内 Lua 5.1**
  （loader 自己的 `docs/AUTHORING.md` 就是 `require('ffi')` + `ffi.cdef` + `ffi.load('kernel32')`）。
- 另一个组件 `BingusNativeBridge` v0.1 **只提供三个信息函数**，fair-play 策略明确不做"任意地址调用"⇒ 与本机制无关。
- ⇒ **我们当前 build（26926980）不在其支持范围**，整套生态搬不过来；此 mod 只能当**蓝图**。

## 3. 旧常量在本 build 的重定位（✓ 全部实测自校验）

| 常量 | 旧 build 25480438 | **本 build 26926980** | 验证方式 |
|---|---|---|---|
| `OFF_ROSTER` | `0x347CED8` | **`0x301C178`** | 形状扫描 + **唯一** `.data` 指针锚 + 呼号 `CAS MONSTER` |
| 名册对象 | — | `0x201B8D980C0` | 8 槽 × 0xC0；slot0 peer `0xc0b8c67f93500302` |
| `OFF_CTX` | `0x347CEF0` | **`0x301C190`** | 与 `OFF_ROSTER` 同差 `0x18`；且该对象里 peer id 正好落在旧偏移 |
| `OFF_LOCAL` / `OFF_HOST` | `0xB398` / `0xB3A8` | **未变** | 本机 peer 在两个槽都对上（`+B398` 与名册 slot0 一致） |
| `OFF_CHAT` | `0xC418` | **未变** | `u32(chat)=1`，低字节 = 1 ⇒ 正是"聊天可用"判据 |
| `send` RVA | `0x1097560` | **未定位** | 见 §5 |

**方法学**（沿用项目 2026-12-08 的分层结论）：**形状扫描只当候选生成器，必须再上一条独立证据收敛**。
本次的独立证据 = **名册对象必然被 `.data` 里的全局槽指着** ⇒ 把 15,340 个堆指针目标压到 **1 个**。
判据收紧过程本身也是记录：放宽版扫出 3,734 个垃圾候选（符号表碎片、ASCII 打包的假 peer id），
加两条硬约束（peer id 高 32 位非零且非 ASCII 打包、呼号字符白名单）后归零。

## 4. 为什么"纯读写"这条路基本走不通（✓ 实测负结论）

- **已发送内容不可回溯**：全内存 8.30 GB 搜 13 字符标记 `Xq7Zk9Vb3TrmW`（ASCII + UTF-16LE）**0 命中**；
  阳性对照（`Helldivers` / `chat` / `Super Earth` / `TEAM`）全部命中 ⇒ 扫描管线正常。
- **输入框中未发送的文本也不在**：同样的标记在输入框打开、未发送状态下再搜一次，仍是 **0 命中**；
  任意步长（1~64）稀疏匹配也未见。
- ⚠ 推断：聊天文本可能逐步送服务端、本地不留持续性明文缓冲。
- **聊天对象本身几乎是空的**：`ctx+0xC418` 前 0x200 字节只有 `+0 = 1`，其余全零，**没有 vtable**
  ⇒ 也无法从对象内部拿函数指针。
- ⇒ 纯读写方案最多只能"打历史/打队列"，而这两处都没有可写的明文槽。**判为不可行。**

## 5. 还剩的唯一缺口：`send` 的 RVA

已试并 ✗ 否证的定位法：

| 方法 | 结果 |
|---|---|
| 旧 32 字节签名 / 通配栈 cookie 序言 | **41 份映像 0 命中**（`push r14;push r15;sub rsp,imm32` 在本 build 不存在）⇒ 函数被重写 |
| 按偏移平移 | ✗ 映像规模差 33%（旧 `0x4744000` vs 本 `0x356E000`） |
| `+0xC418` 位移反查 | 全 `.text` 只有 3 处：`lea rdx,[rsi+0xc418]`（入队 `{ptr,0xF3}`）、`lea rcx,[rdi+0xc418]; call 0xbb6bb0`（**被调页未执行**，形态像析构）、`mov byte [rax+0xc418],1`（启用位写入）。都不是 sender |
| `cmp byte [rcx],0`（旧签名函数体特征） | 命中处是通用环形缓冲写入器，非聊天 |
| 发一条聊天消息后再 dump `.text` | 可读页 4552 → 4601，**该页早已解密** ⇒ 聊天代码随加载成批解密，页活性法对它无效 |

⚠ 下一步建议（按性价比）：
1. **拿一份 25480438 的 `game.dll` 映像**（旧 build 备份里的 15.5 MB 那份是 loader 桩，不是真 DLL），
   在其 `0x1097560` 处读出 `send` 的**被调集合/特征立即数**，再到本 build 做结构对结构匹配。这是最稳的。
2. 或从**聊天输入确认路径**反推：找"Enter 确认输入"的处理函数（输入动作名是运行期哈希查表，需另找锚）。
3. 或**放弃直调**，改用输入侧（§6 方案 C）。

## 6. 等效方案矩阵

| 方案 | 做法 | 保真度 | 现状 |
|---|---|---|---|
| **A. 调用桩直调 `send`** | 外部读 `ctx=*(base+OFF_CTX)`、算 `chat=ctx+0xC418`，命令块发 `call(send, chat, 0, textptr)` | **完全等价**（同一函数、同一路径） | 4/5 常量已就位；`m4_callstub.dll` + `m4_hook` + `m4_call.py` **2026-11-25 EAC-on 实机 PASS**（≤6 参数、指针参数已验证、`WriteText` 落盘）。**只差 `send` RVA + 一次真游戏跑** |
| **B. 纯读写** | 写输入框/待发槽/历史 | — | ✗ **不可行**（§4 实测） |
| **C. 输入侧** | `SendInput` 送文本 + Enter | 高（走游戏自己的输入路径，游戏自己组装并发送） | **今天就能用**，零内存写、零注入；代价：需要游戏窗口聚焦；EAC 对合成输入的检测面**未评估** |
| **D. Lua 路线** | 自己的 boot + 源码 Lua 在当前 build 成立，但**官方 Lua 没有 ffi**；提供 ffi 的 Bingus 只服务 25480438 | — | ✗ 当前 build 关闭 |
| **E. 数据表** | 聊天无数据表 | — | ✗ 不可行 |

**结论**：要"完全等价"就走 A（已具备 4/5，缺 `send` 一处）；要"今天就能生效"就走 C。
**"做不到"这个前提已经不成立** —— 调用原生函数的能力在 2026-11-25 就已经实机打通了。

---

## 附：本轮新增工具

- `tools/roster_scan.py` —— persona 名册**形状**扫描（`scan`）+ **全局指针反查**（`globals`）+ 指针 xref（`xref`）+ 离线自检（`selftest`，11 条全 PASS）。
  判据全部可离线验证；`globals` 子命令就是"形状生成候选 + 全局指针收敛"这条方法学的落地形态。


---

## 7. 补记：`send` 已在 build 26926980 定位（✓ 实测，2026-12-10 晚）

§5 当时把 `send` 列为未定位。**已解决** —— 关键是我们手上有一份 **25480438 的全内存 dump**
（`E:/hd2-dumps/kept/crash-212937-pid26876-full.dmp`），它里面的 `game.dll`
`timestamp = 0x6AB3B43F`、`SizeOfImage = 0x4744000`，与 mod 的 `EXPECT_*` 完全一致，
且 `base+0x1097560` 处的 32 字节与 mod 的 `SEND_SIG` **逐字节相同** ⇒ 拿到了 `send` 的真身。

**旧 build `send` 的解剖**（作为跨 build 指纹）：

- 长度 **`0x3A8`**，217 条指令，7 个 call
- 早期特征：`cmp byte ptr [rcx],0` → `mov r14,r8`（文本）/ `mov r15,rcx`（聊天对象）
- 内部 RIP 引用：`0x347CEF0`（=`OFF_CTX`，2 次）、`0x347CDA0`、`0x3326E68`、`0x263C010`

**到本 build 的匹配过程**（三步，全部可复核）：

1. 本 build 的 `.text` 活页里对 `OFF_CTX=0x301C190` 的 RIP 引用是 **0** ⇒ 该代码当时未解密。
2. 对比"发消息前/后"两份 `.text` 快照：**49 页**由未执行变为可执行（发消息解密出来的）。
3. 在这 49 页里找 `send` 的形状，命中 **`0x105A000`** 页。

**决定性证据 —— 函数长度逐字节相同**：

| | 旧 build 25480438 | 新 build 26926980 |
|---|---|---|
| `send` RVA | `0x1097560` | **`0x105A580`** |
| **长度** | **`0x3A8`** | **`0x3A8`** |
| 指令 / call | 217 / 7 | 219 / 8（多一个是错误路径 call） |
| 栈帧 | `sub rsp,0x478` | `sub rsp,0x478` |
| 启用位检查 | `cmp byte [rcx],0` | `cmp byte [rcx],0` |
| 文本寄存器 | `r8`（→`r14`） | `r8`（→`rsi`） |
| 文本上限 | `0x200` | `cmp rbx,0x200`（=512=mod `MAX_TEXT`） |

### 7.1 ★ 本 build 的完整调用式（5/5 常量）

```
ctx  = *(game.dll + 0x301C190)        // OFF_CTX（旧 0x347CEF0）
chat = ctx + 0xC418                   // OFF_CHAT（未变）
send = game.dll + 0x105A580           // 旧 0x1097560
可用性 = (u32(chat) & 0xFF) != 0

send(chat, 0, text)                   // rcx / rdx=0 / r8，text NUL 结尾且 <=512 字节
```

常量对照：

| 常量 | 旧 build | **本 build** |
|---|---|---|
| `OFF_ROSTER` | `0x347CED8` | **`0x301C178`** |
| `OFF_CTX` | `0x347CEF0` | **`0x301C190`** |
| `OFF_LOCAL` / `OFF_HOST` | `0xB398` / `0xB3A8` | **未变** |
| `OFF_CHAT` | `0xC418` | **未变** |
| `send` | `0x1097560` | **`0x105A580`** |

运行时实测（pid 40136，base `0x7FFA9E390000`）：`ctx=0x201b88e2ea8`、`chat=0x201b88ef2c0`、
`u32(chat)=1`（可用），`send` 首字节 `40 56 41 57 48 81 EC 78 04 00 00 … 80 39 00`。

### 7.2 由此得到的等效方案（A 方案已无缺口）

R4 调用桩只需两件事：读 `ctx`（现有 RPM 即可）、发一条 `call(send, chat, 0, textptr)` 命令。
`m4_callstub.dll` / `m4_hook` / `m4_call.py` 已于 2026-11-25 在 EAC-on 下实机 PASS
（≤6 参数、指针参数、`WriteText` 落盘均验证）⇒ **本 build 的直调已具备全部地址，只差一次真游戏端到端跑。**

> 方法学留档：这次能一次命中，靠的是**先拿到目标 build 的真身**（旧 dump）再取"函数体形状"
> 而不是硬扫签名。`0x3A8` 这个长度、`0x478` 栈帧、`0x200` 文本上限三者同时相同的概率极低，
> 足以作为身份判据。


---

## 8. 修正与补充：`send` 实际读的是 `0x301B190`；以及"能否指定说话者名称"

### 8.1 ★ 一处修正（✓ 实测）

把本 build 的 `send`（`0x105A580`）内部 RIP 数据引用与旧 build 逐一对齐：

| 函数内偏移 | 旧 build 25480438 | 新 build 26926980 | 一致性 |
|---|---|---|---|
| `+0x00b` | `0x263C010`（栈 cookie） | `0x2673010` | ✓ 同偏移 |
| `+0x189` | `0x347CEF0` | **`0x301B190`** | ✓ 同偏移 |
| `+0x1bc` | `0x347CDA0` | **`0x301B040`** | ✓ 同偏移 |
| `+0x264` / `+0x255` | `0x347CEF0`（第 2 次） | **`0x301B190`** | ✓ 近似同偏移 |
| `+0x293` / `+0x284` | `0x3326E68` | `0x2EC42A0` | ✓ 近似同偏移 |

**⇒ `send` 实际使用的是 `0x301B190`，不是 §7 里经由 `OFF_ROSTER+0x18` 推出来的 `0x301C190`。
两者相差 `0x1000`，是同一张管理器表里的不同条目。**

三个条目的运行时内容（同一 build，同一进程）：

| 全局 | 指向 | `+B398` local | `+B3A8` host | `+C418` u32 |
|---|---|---|---|---|
| `0x301C190` | `0x201B88E2EA8` | **`0xc0b8c67f93500302`（= 本机 peer）** | `0x011000017284ed23` | **1** |
| `0x301B190` | `0x201C5FC392C` | `0` | `0x49a468df` | 12 |
| `0x301B040` | `0x201C5FC329C` | `0` | `0x51f9eb16` | 26 |

⚠ **仍待实测**：调用 `send` 时 `chat` 该取哪一个——取"local 等于本机 peer"的那个（`0x301C190`），
还是取 `send` 自己读的那条链（`0x301B190`）。这两者不一致，**必须用一次端到端调用定论**，
不能靠推断。（名册与 `OFF_ROSTER` 的定位不受影响，仍成立。）

### 8.2 能否"以指定的说话者名称"发一条消息？

**`send` 的签名里没有说话者参数**：`send(chat, 0, text)` 只有 rcx=chat、rdx=0、r8=text，
函数内部的数据引用只有 栈 cookie、`0x301B190`、`0x301B040`、`0x2EC42A0`（当前为 0），
**没有任何"名字/peer id"入参**。⇒ 说话者身份不是可以指定的一项，它由会话层与本地 peer 决定。

可行与不可行：

| 做法 | 效果 | 判定 |
|---|---|---|
| **把名字写进文本** | 聊天行显示为 `你的呼号: XXX: 内容`；正文可以伪装成任何人 | ✓ **零风险，唯一可靠**。mod 自己就是这么做的（正文是 `"<who> killed <heavy> with <weapon>"`） |
| 改自己的呼号（名册/persona） | 改变"你叫什么"，但仍是你在说话；且呼号是账号侧数据，本地改很可能被服务端覆盖或不参与同步 | ⚠ 只影响本地显示的可能性大 |
| **伪造 peer id**（改会话里的 local peer 等） | 理论上让接收端把消息解析成别人的名字 | ⚠ **未验证且高风险**：消息身份校验在会话/网络层；`is_host()`（比较 local/host）与消息自身过滤都依赖 local peer，改它会破坏会话匹配，且极可能被服务端丢弃 |

**结论**：以"干净的 API 方式"指定说话者名称 **做不到**；实际可用的只有"把名字放进正文"。
要真正做到冒名，得伪造会话/网络层的发送者身份，那已不是调用 `send` 的范畴。


---

## 9. ★ 网络层/库层方案：聊天其实是 PlayFab Party 的 ChatControl（✓ 实测）

### 9.1 事实

- 游戏线程列表里有 **`PartyChatWorkerThread`**（`hd2-offline-research` 的 `A2-HOST-DEPENDENCIES` 记录），
  且 HellForge 日志出现 `PartyDeviceCreateChatControl` / `ConnectChatControl`
  ⇒ **HD2 的队伍聊天走 PlayFab Party 的 ChatControl，不是自研协议。**
- `bin/PartyWin.dll` = **PlayFab Party 1.10.16**（`Microsoft.PlayFab.PlayFabParty.Cpp.Windows 1.10.16`），
  本机文件 SHA-256 与官方 NuGet 包 **完全相同**（`DE34667C…995E0`，见 offline-research `STAGE2-E1-E3-E4-RESULTS`）。
- **157 个导出，56 个是 `PartyChatControl*` 系列**（本机离线解析导出表实测），关键几个：

| 用途 | 导出 |
|---|---|
| 发文本 | `PartyChatControlSendText` |
| 取句柄 | `PartyDeviceCreateChatControl`、`PartyDeviceGetChatControls`、`PartyGetChatControls`、`PartyNetworkGetChatControls` |
| 发送者身份 | `PartyChatControlGetEntityId`、`PartyChatControlIsLocal`、`PartyChatControlGetEntityType` |
| 其它 | `Get/SetTextChatOptions`、`Get/SetCustomContext`、TTS / 转录 |

### 9.2 三层对比（这是关键判断）

| 层 | 方案 | 跨 build 稳定性 | 能否拿到发送者身份 | 成本 |
|---|---|---|---|---|
| **游戏内部** | hook `send`（`0x105A580`）/ 找接收路径 | ✗ 差（本 build 就换了 RVA，且聊天文本在内存里不留字符） | 只能靠自己解析 | 每次更新都要重定位 |
| **SDK 边界（推荐）** | hook `PartyWin.dll` 导出 / 调 `PartyChatControlSendText` | **✓ 好**（Party 是独立 DLL、版本固定、文档化 API，游戏更新基本不动它） | **✓ `PartyChatControlGetEntityId`** | 一次 hook 拿句柄 |
| 线上抓包 | 抓 UDP | — | — | ✗ **不可行**：Party 走 EOS/Steam SDR 中继（UDP 高端口）且加密 |

**⇒ "网络层的解法"不在抓包，而在 Party 这个 SDK 边界上拦。** 它是进程内最高的"网络层"。

### 9.3 落地形态

```
出站：hook Party 状态变更回调（或 hook PartyChatControlSendText 拿自己发的）
      → 得到 (senderEntityId, text)  —— 这是唯一能同时拿到"说话者身份"的通道
入站：PartyChatControlSendText(chatControl, text, ...)
拿句柄：hook PartyDeviceCreateChatControl 的返回值，或遍历 GetChatControls
```

仍需要一次 in-process hook（句柄与回调都在进程内），但目标从**游戏内部未文档化函数**
换成了**公开 SDK 的导出表** —— 这是质变：不必再随 build 重定位 `send`，也不必猜内存布局。

### 9.4 与"指定说话者名称"的关系

Party 层给出的是**真实身份**（每个 chatControl 有 entity id），**不能伪造**；
但它让"区分是谁说的"变得可靠 —— 这正是 LLM 桥/日志筛选真正需要的能力。


---

## 10. ★ Party 层 hook 点定稿（网络线产出 + 我方独立复核）

网络侧会话（`session-f75e13fd`）产出 `hd2-offline-research` `docs/PARTY-CHAT-MECHANISM.md`（commit `5e832db`）。
**我方已独立复核**：本机 `bin/PartyWin.dll` 导出表逐个比对，五个 RVA **逐一相同**，
且导出表里**不存在任何 `ChatTextReceived` / `Chat*Callback` 注册函数** ⇒ 对方结论成立。

### 10.1 接收不是回调，是状态变更队列

文本作为 **`PartyStateChangeType::ChatTextReceived (= 36)`** 的状态变更，
由游戏每帧用 `PartyStartProcessingStateChanges` 泵出来。
⇒ **hook 落点不是"注册函数"，而是泵取函数。**

| 用途 | 函数 | RVA（ImageBase `0x180000000`） |
|---|---|---|
| 出站发送 | `PartyChatControlSendText` | `0x00013390` |
| **入站 hook（首选）** | `PartyStartProcessingStateChanges` | `0x0001FEE0` |
| 入站 hook（备选） | `PartyFinishProcessingStateChanges` | `0x000193C0` |
| 取发送者身份 | `PartyChatControlGetEntityId` | `0x00011890` |
| 判本地/他人 | `PartyChatControlIsLocal` | `0x000130A0` |

```c
PartyError PartyStartProcessingStateChanges(PARTY_HANDLE handle, uint32_t* count,
                                            const PARTY_STATE_CHANGE* const** stateChanges);
// stateChanges 是指针数组；PARTY_STATE_CHANGE { uint32_t stateChangeType; }  // +0x00
```

`PARTY_CHAT_TEXT_RECEIVED_STATE_CHANGE`（**sizeof = 104**）：

| 字段 | 偏移 |
|---|---|
| `senderChatControl` | **+0x08** |
| `receiverChatControlCount` | +0x10 |
| `receiverChatControls` | +0x18 |
| `languageCode` | +0x20 |
| **`chatText`** | **+0x28** |
| `data` / `translations` | +0x38 / +0x48 |
| `options` | +0x50 |
| `originalChatText` | +0x58 |

### 10.2 ★ 会咬人的时序约束

SDK 规定：状态变更里的字符串**只在 `PartyFinishProcessingStateChanges` 之前有效**。
⇒ hook 里**必须当场把 `chatText` 复制走**；Finish 之后再解引用该指针是 use-after-free。
（这是整个方案唯一一处"写错就崩"的地方。）

### 10.3 发送侧的语义缺口

`SendText` 的 `targetChatControls` 是**对端 chat control 集合**，**Party 层没有"队伍/全局"频道概念** ——
频道是游戏侧概念。而游戏内部 `send(chat, 0, text)` 的 `rdx=0` 正是那个频道标识。
⇒ 走 Party 直发时，"队伍"要自己映射成 target 集合（可用 `PartyGetChatControls` / `PartyNetworkGetChatControls`
枚举后按需选取）。**映射规则未验证。**

### 10.4 头文件可核

`Microsoft.PlayFab.PlayFabParty.Cpp.Windows` **1.10.16**：nupkg 2,629,792 B、SHA256 `3C8A5170…828D08`；
包内 `build/native/include/Party.h` / `Party_c.h`；本机 DLL 4,031,520 B、SHA256 `DE34667C…4E7995E0`、ProductVersion 1.10.16
⇒ 三方一致。

### 10.5 结论

**Party 边界是唯一同时满足「明文文本 + 版本固定 + 公开 API + 带发送者身份」的面。**
内存侧"字符不存在"与网络侧"加密中继"两条负结论，共同把方案收敛到这里。


### 10.6 ★ 两条追加（2026-12-10 晚，网络线 notice 引出 + 我方实测）

**① `game.dll` 不做静态导入 ⇒ IAT hook 对 Party 失效，必须 inline detour**

实测 `game.dll` 的导入目录（live 进程，`DataDirectory[1]` @ rva `0x2EB7250`）：**只有 4 个 DLL**

```
preloader.dll / DWrite.dll / KERNEL32.dll / USER32.dll
```

`PartyWin.dll` **不在导入表里**。网络线另证：全库只有 `PartyWin.dll` 自己含其导出名字符串
⇒ 游戏是**动态解析**（很可能按序号取）。

| 机制 | 可行性 |
|---|---|
| **IAT hook**（改导入槽） | ✗ **不可行** —— `game.dll` 里没有 Party 的导入项，无槽可改 |
| **inline detour**（改导出函数入口字节） | ✓ **可行** —— 导出 RVA 已知、DLL 为官方原版 |
| 替换 `PartyWin.dll` 文件改导出表 | ✓ 理论可行，但需替换签名 DLL，风险高，不优先 |

⚠ 由此产生一个**新风险点**：项目此前验证过的是 **IAT hook**（`CAPABILITY-GAPS-AFTER-D2K` §1）；
inline detour 虽在文档里列为可行，但**无实机验证记录**。这是本方案唯一未经实机检验的机制环节。

**② entity id ↔ 名册 peer id 的联接键未验证**

Party 只给 `PartyChatControlGetEntityId`（实体 id），**不提供显示名** —— 名字映射在游戏侧。
我方能提供名字的是 persona 名册：

| 需要 | 已有 |
|---|---|
| 实体 id → 呼号 | `OFF_ROSTER = 0x301C178`；8 槽 × 0xC0；`+0` peer id、`+8` 呼号（本机 `CAS MONSTER` 已验证） |

⚠ **待验**：`PartyChatControlGetEntityId` 返回的 entity id 是否**等于**名册里的 peer id
（本机观测值 `0xc0b8c67f93500302`）。若不等，需另找映射表（游戏侧可能另有一张 peer↔entity 表）。
这是实机第一步要确认的事，成本极低。

---

## 11. ★ Party 是**动态加载**的：没有 IAT 槽可劫持，但也**不需要**它（✓ 实测，2026-12-10）

§10.6 只证明了 `game.dll` 没静态导入 Party。本轮把范围扩到**全进程 181 个模块**，
并把 `game.dll` 的头用磁盘文件补齐（它的首頁 NOACCESS，见 §12），结论是闭环的：

| 检查 | 结果 |
|---|---|
| 全进程任何模块的 import / delay-import 里有 `Party*` / `PlayFab*` | **0 处** |
| `"PartyWin.dll"` 字面量 | 只在 `helldivers2.exe` 的 `.rdata+0x170D8F0`，全局**仅 1 处** |
| 该字面量的代码引用 | `helldivers2.exe+0x88B04`：`lea rdx,[rip+…]` → `call +0x7A4960`（旁邻一串别的 DLL 名 + `0x19/0x1B` 这类 id ⇒ 一个**动态模块加载器**） |
| 五个导出 RVA 从**活体导出表**重新独立解出 | `SendText 0x13390` / `StartProcessing 0x1FEE0` / `FinishProcessing 0x193C0` / `GetEntityId 0x11890` / `IsLocal 0x130A0` —— **与 §10 完全一致** |

⇒ **是 `helldivers2.exe`（不是 `game.dll`）在 `LoadLibrary("PartyWin.dll")` + `GetProcAddress`。**
所以全进程**不存在**指向 Party 导出的 IAT 槽，「指针劫持（纯数据写）」这条路不存在。

**指针扫描（三层，全部实测）**

| 范围 | 扫了 | 指向 PartyWin 区间的 qword |
|---|---|---|
| 所有模块镜象 | 0.934 GB | 3,599：**3,597 在 PartyWin.dll 自己的指针表**（`+0x318DB0` 起的密集数组），2 在 `ntdll` |
| 全进程内存 | 8.99 GB | 4,690：除上述外**1,091 在非模块内存（堆）** ——数量级与"每个 Party 对象一个 C++ vtable 指针"吻合，**不是**游戏的 API 表 |
| `game.dll` / `helldivers2.exe` / `PlayFabMultiplayerWin.dll` | 各自完整镜象 | **0 处** |

★ **关键澄清**：找不到指针槽**并不阻塞 hook**。绝对地址可以从活体导出表直接算：

```
PartyStartProcessingStateChanges = PartyWin.base + 0x1FEE0 = 0x7FFAAEC4FEE0（本次会话实测值）
```

指针槽只对"不写代码"的那种方案有意义。要 hook 就得写代码，写代码就不需要那个槽。

## 12. ◇ 方法论更正：按"保护属性 run"读，不要按固定块长读（✓ 实测）

之前报过 `helldivers2.exe` 的可读代码页是 **1 / 5268**，据此推过"EXE 的代码基本没在内存里"。
**这是读法缺陷造成的假象**：`ReadProcessMemory` 只要范围内**有任何一个不可读页**就**整块失败**。
按 1 MB 块读时，只要块里夹了一页 `PAGE_NOACCESS`，整块就被丢弃。

实测该模块的真实保护分布：

| 保护 | 大小 | 可读 |
|---|---|---|
| `PAGE_EXECUTE_READ` 0x20 | 13.91 MB | ✓ |
| `PAGE_WRITECOPY` 0x08 | 14.48 MB | ✓ |
| `PAGE_READONLY` 0x02 | 6.52 MB | ✓ |
| `PAGE_READWRITE` 0x04 | 1.48 MB | ✓ |
| `PAGE_NOACCESS` 0x01 | 7.66 MB | ✗ |

⇒ 正确做法：先 `VirtualQueryEx` 把区间切成**同保护的连续 run**，只在 run 内读。
修正后同一扫描的结果：**3397 / 3397 页全部可读**，`helldivers2.exe` 的代码页是完整的。

**这条更正也回溯影响 §11 与之前的全内存扫描数字**：凡是用固定块长读过的地方都要重跑。
（全内存那种按 `VirtualQueryEx` 区域读的实现本来就是对的，不受影响。）

## 13. ⚠ 「崩溃才能读到解密代码」是伪命题（✓ 本轮实测纠正）

准确的说法只有三句：

1. 活体进程里代码页**按需解密**，未执行过的页 `PAGE_NOACCESS`；
2. **崩溃转储不会解锁 NOACCESS 页** —— dump 机制同样读不到它们；
3. dump 的真正价值是：把**崩溃那一刻已解密**的页固定下来（崩前刚执行的路径，平时抓不到），
   以及可离线反复分析。`crash-212937-pid26876-full.dmp` 里有 `send` 正是这个原因。

**本轮 dump 资产盘点（✓ 逐份解析 ModuleListStream）**

| 事实 | 值 |
|---|---|
| `E:\hd2-dumps\kept` 下 14 份 dump 的 `game.dll` 时间戳 | **全部 `0x6AB3B43F`（build 25480438，`SizeOfImage 0x4744000`）** |
| build **26926980**（`0x6B071448` / `0x356E000`）的 dump | **0 份** |
| `selfdump-*.dmp` 的来源 | Lua 时代的 `selfdump` mod（"让游戏自己造崩溃转储"），**本 build 已不可用** |

⇒ 想要当前 build 的完整 image，只能**主动抓**，不能等崩溃。
本轮新增 `tools/dump_live.py`（`dbghelp!MiniDumpWriteDump`，活进程直抓），
标志里特意带 `MiniDumpWithPrivateWriteCopyMemory (0x10000)` ——否则 `helldivers2.exe` 那 14.5 MB
`PAGE_WRITECOPY` 的 `.text` 会漏。自检（抓一个旁观进程）：mini 0.03 MB / full 14.71 MB，**PASS**。

WER 侧也顺手改对了：`DumpType 1(mini) → 2(全内存)`、`DumpFolder → E:\hd2-dumps\auto`（D 盘只剩 15.7 GB，装不下一份 10 GB）、`DumpCount = 1`。

## 14. ⚠ 2026-12-10 实机事故：从工作线程调 `send` 把游戏挂死（✓ 现象确凿，根因高置信）

**做了什么**：注入 `m4_callstub`（EAC-on 已验证通道）→ 自动扫热 IAT 槽 → 命中 `EOSSDK-Win64-Shipping.dll!Sleep`
（0.9 s 内 55 次）→ 投递 `send(chat, 0, "M4 PROBE 2")`。

**结果**：
- 命令块 `status = 1`（桩已进 `send`）并**永不返回**；
- `hook_count` 冻结在 56，不再增长；
- 151 个线程 **CPU 增量 0**（800 ms 采样）、窗口 `Responding = False`；
- 16:58:04 只有一条 `EasyAntiCheat_EOSSys 筛选器卸载`；**没有任何 Application Error / WER 记录**；
  `D:\mod\state\crashdumps` **空** ⇒ 进程是被**终止**的，不是异常崩溃 ⇒ 无 dump、内存不可追。

**根因（高置信）**：`send` 有**线程亲和性**。`EOSSDK!Sleep` 的调用者是工作线程；我们的钩子在工作线程里
调 `send`，工作线程等主线程、主线程等这把锁 ⇒ 整体死锁。证据链：① 全局 CPU 归零，不是单线程卡住；
② 期间 `EOSSDK!Sleep` 的命中数不再增长（若 `send` 内部真调了它会更涨）；③ 窗口无响应。

**修法（已写进 `scripts/m4_chat_send.py`）**：
用 `GetWindowThreadProcessId(hwnd)` 精确取主线程 TID，再用命令块的 `last_tid` 逐候选槽比对，
**只接受"命中线程 == 主线程"的槽**；不合格立即还原换下一个。
`main_thread_id()` 已对真实窗口进程验证过（示例：pid 1672 → 主线程 tid 14808，命中即返回）。

**排除的替代解释**：不是 EAC 当场封——没有任何 EAC 告警/事件，也没有 dump；如果是 EAC 冻结，
`EOSSDK!Sleep` 的命中数同样会停，但不会留下 `status=1`（说明我们的桩确实进去了且卡在里面）。

**下次的纪律**：① 只从主线程执行 game 侧调用；② 抓 dump 用 `dump_live.py` 主动抓，不等崩；
③ 调 `send` 前先用一次只读探针确认 `chat` 可用性（`u32(chat) & 0xFF != 0`，本轮实测 = 1）。

## 15. ★★ 发送调用点完整解出：`0x301C190` 定论 + 文本在 `this+0x16D4`（✓ 活体反汇编，2026-12-10）

### 15.1 页活性差分精确定位了"跑过哪些页"

在**新进程**（base `0x7FFAC2FE0000`）里先拍页快照，玩家发一条聊天后再拍一次：

| | 发送前 | 发送后 |
|---|---|---|
| 可读页 | 9715 / 13678（71.0%） | 9717 / 13678 |

只新增 **2 页**：`RVA 0x105A000`（含 `send`=`0x105A580`）与 `RVA 0x192F000`。

- 发送前 `RVA 0x105A580` **不可读**（页未解密）——这本身就是一个强证据：
  **该页只因"聊天发送"这一动作而解密**。
- `0x192F000` 反汇编是 **UTF-8 首字节分类 + strlen + 补 NUL**（`and al,0xe0/cmp al,0xc0`、
  `and al,0xf0/cmp al,0xe0`、`and dl,0xf8/cmp dl,0xf0`），即 `send` 内部的字符串长度 callee。

★ 方法论：**页活性差分比 crash dump 好用**。它逐页回答"这段代码到底跑过没有"，
而 dump 只能给"崩溃那一刻已解密的东西"，且本项目在 EAC 下的失败全是
`TerminateProcess`（见 §16），根本拿不到 dump。

### 15.2 全模块扫 `E8 rel32`：`send` 只有 1 个直接调用点

在 18.74 MB 可读代码里扫"直接调用 `send`"，命中 **唯一 1 处**：`RVA 0x189E732`。
（按概率，18.74 MB 里偶然出现一条 rel32 恰好等于目标的期望值约 1.7e-5 ⇒ 非巧合。）

### 15.3 调用点上下文（逐条实测）

```
0189E6F0  inc rax
0189E6F3  cmp byte ptr [rcx + rax], bpl      ; bpl = 0 → strlen
0189E6FB  je  0189E74F                       ; 空串 → 直接不走 send
0189E700  cmp byte ptr [rcx], 0x20           ; ' '
0189E703  jne 0189E71D                       ; 非"全空格" → 发送
0189E705  inc edx / inc rcx / cmp edx,eax / jb 0189E700   ; 数前导空格
0189E71D  mov rcx, qword ptr [rip + 0x177DA6C]   ; → 目标 = 0x301C190  ★
0189E724  lea r8, [rdi + 0x16D4]                 ; ★ 文本 = this + 0x16D4
0189E72B  add rcx, 0xC418                        ; chat = *(0x301C190) + 0xC418
0189E732  call 0x…05A580                         ; send(chat, 0, text)   rdx=edx=0
0189E737  mov rcx,[rip+0x177D982] ; → 0x301C190+0x… 之后是发送后处理
```

`0x189E6F0+0x34 = 0x189E724`，`0x189E724 + 0x177DA6C = 0x301C190` —— 位移算得平。

**三条定论**：

1. **`chat` 必须用 `0x301C190` 这一路**，不是 §8 提出的 `0x301B190`。这是游戏自己的写法，
   端到端实测与静态一致，分歧关闭。
2. `rdx = 0` 就是频道 id（`mov edx, ebp`，`ebp` 在此恒为 0）。
3. 文本指针 `r8 = rdi + 0x16D4`，而 `rdi` 来自函数入口 `0189E1EE  mov rdi, rcx` ⇒
   **`rdi` = 该函数第一个参数（this）**，文本缓冲是 `this` 对象内的一个字段。
   该对象很大（其他字段到 `+0x139C8`），`+0x110` 是标志位（测 `0x8000000`）、
   `+0x139A0/A8/B0` 是指针、`+0x139BD/BE` 是字节、`+0x139C8` 是 float。

⇒ **出站（读玩家输入）的最短路径**：在"输入框里有字"的时刻于内存中找到那串字符，
确定 `this` 基址后即可**轮询 `this+0x16D4`**，全程只读，不需要 hook、不会死锁。

### 15.4 该函数是**间接调用**的

- 扫 0.933 GB 全部模块镜象找"值等于 `base+0x189E1BC` 的 qword"：**0 处**。
- 扫全模块可读代码找 `E8 rel32` 指向 `0x189E1BC`：**0 处**。

⚠ 注意这不是"不存在"的证据：`game.dll` 当时只有 71.0% 页可读，
调用者所在页可能尚未解密。需要先把相关页跑热再扫。

## 16. ⚠⚠ 两次静默击杀与共同根因：转发参数个数写错（✓ 已定位并修好）

### 16.1 两次事故的形态完全一样：**没有 dump**

| 时间 | 触发 | 现象 | 事件日志 | dump |
|---|---|---|---|---|
| 16:40 前后 | 从 `EOSSDK!Sleep` 钩子里调 `send` | 命令块 `status=1` 不返回；151 线程 CPU 增量 0；窗口无响应 | 16:58:04 `EasyAntiCheat_EOSSys` 卸载 | **无** |
| 17:17 前后 | `slot_sweep` 连装 146 个 IAT 钩子 | 第 146 个（`CRYPT32!LeaveCriticalSection`）之后所有内存读转 `None` | 17:17:36 `EasyAntiCheat_EOSSys` 卸载 | **无** |

两次都**没有 Application Error、没有 WER 记录** ⇒ 是 `TerminateProcess` 式的终结，
不是异常崩溃 ⇒ **WER 的 `DumpType=2` 全内存配置对此完全无效**（它只对异常生效）。

### 16.2 根因：`orig_nargs` 填 0，转发时把寄存器踩烂了

桩的转发代码是 `m4_call(orig, on, oarg)`，`on` 决定把几个寄存器喂回原函数。
此前所有安装点都填 `on = 0` ⇒ 实际调用是 `orig()`，**不传任何参数**。
x64 下参数走 `rcx/rdx/r8/r9`，而命令块分支（拷贝 argv、调目标函数等）早已把它们踩烂：

- `LeaveCriticalSection(rcx)` 收到垃圾指针 → 访问违例 → 进程终结（无 dump，与观测一致）；
- `Sleep(rcx)` 收到垃圾毫秒数（32 位，最大 ≈49 天）→ 该线程永不返回
  → `hook_count` 冻结、游戏整体冻结（与 16:40 的现象逐条一致）。

**这条同时推翻了 §14 的"线程亲和性"结论**：`send` 并不要求主线程；
16:40 的挂死是**转发 `Sleep` 时参数被破坏**造成的。证据：
`EOSSDK!Sleep` 这个槽在 `slot_sweep` 里只由**单个线程**（tid 29480，0.6 s 内 56 次）调用，
那个线程一旦睡死，对应职责停摆，全局冻结。

### 16.3 修法（已改代码）

`orig_nargs` **恒填 4**：`orig(a0,a1,a2,a3)` 把 `rcx/rdx/r8/r9` 精确还原，
对任何 ≤4 参数的函数都正确（x64 下多余参数无害）。已改：
`m4_call.install_hook` 默认值、`run_against`、`m4_eac_on_run`、`slot_sweep`、
`m4_chat_send`、`c3_slot_rank`、`c3_step1_frame_boundary`。
并对 `orig_nargs > 4` 直接拒绝（栈传参在我们的栈帧里，无法还原）。

### 16.4 由此确立的三条纪律

1. **绝不批量装钩**。`slot_sweep` 一次连装 146 个槽，等于把 146 个真实调用路径
   全部置于"转发必须完全正确"这个前提下，一次错误就是一次击杀。
   若必须探测，改成"装 1 个 → 立刻验 → 立刻还原"，并且**先跑自检靶子**。
2. **任何钩子在装之前先过一遍参数个数**；未知 arity 或 >4 的函数一律不钩。
   尤其**不要钩 `EnterCriticalSection`/`LeaveCriticalSection`** 这类基础锁原语。
3. **失败形态记牢**：EAC 下我们的失败都是"静默终结、无 dump"。
   所以判断"是否真的在跑代码"只能靠**页活性差分**与命令块自检计数，
   不能靠等 dump。

## 17. ★★★ 出站彻底解决：消息队列就在 `chat` 对象里（✓ 两条消息实测确认，2026-12-10）

### 17.1 定论布局

```
ctx   = *(game.dll + 0x301C190)
chat  = ctx + 0xC418                     ; u32(chat) & 0xFF == 1 ⇒ 聊天可用（与 mod 判据一致）
slot k = chat + 0xC8 + k*0x228           ; 单槽 552 字节
slot   = { u64 ts; u64 senderPeerId; char text[536] }
```

`ts` 实测形如 `0x00066244xxxxxxxx`（高位固定、低位单调递增）。

### 17.2 证据链（每一步都可复现）

1. 玩家发送 `M4QZPROBE7788XK` 后，全内存扫该串（**15 字符，只 3 处命中**）：
   其中一处 `text-8` 的 qword 正是本机 peer id `0xc0b8c67f93500302`，
   `text-16` 是一个 `0x00066244…` 时间戳 ⇒ 疑似 `{ts, peerId, text}` 记录。
2. 再发 `M4SECONDMSG`，**两条同时存在**：
   `0x1F5382CFE60`（旧）与 `0x1F5382D0088`（新），**间距正好 `0x228`**，
   两条的 `text-8` 都是本机 peer id ⇒ **是队列，不是单槽暂存**。
3. 沿 `0x228` 前后各扫 6 槽：只有这两槽非空，其余全 0 ⇒ 数组结构成立。
4. 扫全内存找指向该数组区间的指针：4 处，全部指向 `0x1F5382CF2C0`；
   而 `ctx + 0xC418 = 0x1F5382C2EA8 + 0xC418 = 0x1F5382CF2C0` ——
   **正好是 `chat` 对象本身**。数组起点 `chat+0xC8`，则
   `chat+0xC8+5*0x228 = 0x1F5382CFE50` = msg1 的槽位 ✓（逐字节对得上）。

### 17.3 为什么这条通路价值最大

- **纯只读**：不注入、不 hook、不写任何字节 ⇒ 不可能触发 §16 那类静默击杀；
- **自带发送者身份**：每条记录都带 `senderPeerId`，配合名册
  （`OFF_ROSTER=0x301C178`，8 槽 × 0xC0，`+0` peer id / `+8` 呼号）即可显示"谁说的"；
- **别人发来的消息同样会进队列**（peer id 是逐条的，不依赖本机身份），
  这正是"日志关键行筛选 / LLM 桥"需要的入向数据；
- 与**发信**共用同一个 `chat` 对象，坐标一致。

### 17.4 已落地的工具

`tools/chat_watch.py`（私密仓）：
  · 动态解析 game.dll 基址（ASLR 每次不同，实测从 `0x7FFAC2FE0000` 变到 `0x7FFAC0ED0000`）；
  · `--once` 打印名册 + 全部非空槽；
  · `--follow` 每 `--interval` 秒扫一个滑窗，只吐新增，输出 JSONL（`slot/ts/peer/name/text`）。
  · 三重校验过滤假记录：`ts != 0`、`peer != 0`、`ts` 落在 `0x0006____…0x0007____` 区间、
    文本非空且不含控制字符。（不加过滤时扫 1024 槽会冒出 28 条假记录、cursor 冲到 605。）

实测输出（`--once`）：

```
chat=000001F5382CF2C0   低字节=1
名册: C0B8C67F93500302 → CAS MONSTER (本机)
slot   5  ts=662442E8A175E  CAS MONSTER  'M4QZPROBE7788XK'
slot   6  ts=662444D5306B2  CAS MONSTER  'M4SECONDMSG'
```

### 17.5 仍未解的部分

- **队列容量与写索引未知**：两条消息落在 slot 5/6 而 slot 0–4 为空，说明写索引既非从 0 开始、
  也未见环形回绕证据。当前用"滑窗 + 窗口末尾非空则扩大"兜住，长期跑需补一次容量实测。
- **入向（发信）仍需要执行点**：`send` 必须被调用，而 §16.4 已证实 IAT 钩子/批量装钩的路子
  在 EAC 下不可用。发信这一半仍是待解问题。

## 18. ★★★ 发信的本地可见部分也解决了：UI 聊天行缓冲可直接写（✓ 截图实证，2026-12-10）

### 18.1 决定性实验：就地改已显示的那行

把一条**已经显示在屏幕上**的聊天正文原地改掉（`M4SECONDMSG` → `M4SCNDXXXZZ`，
同长度、同一地址、只写 11 字节），**屏幕上的字立刻跟着变**（用户截图确认：
聊天栏三行变为 `M4QZPROBE7788XK` / `M4SCNDXXXZZ` / `M4LIVE1`）。

⇒ 这块缓冲是**实时渲染源**，不是"事件发生时重建的快照"。
⇒ **在聊天栏显示任意内容可以是纯数据写**：不调用 `send`、不经过 Party、不注入任何代码。

### 18.2 UI 聊天行记录布局（实测）

`R` = 名字字段起点：

| 偏移 | 内容 |
|---|---|
| `R-0x20 .. R-0x10` | 若干 `float 1.0` |
| `R-0x14` | 4 字节标记（实测 `7f 03 12 1c`） |
| `R+0x00` | `char name[0x80]` —— 屏幕 "NAME: …" 里的那个名字 |
| `R+0x80` | 4 × `float` RGBA —— 实测 `(1, 1, 0.6165, 0.2588)`（黄调） |
| `R+0xA0` | `char text[0x414]` —— 正文 |
| 记录步长 | **`0x4B4`** |

两条实测记录（同一会话）：`R=0x…6BD0`（`CAS MONSTER` / `M4SECONDMSG`）、
`R=0x…7084`（`CAS MONSTER` / `M4LIVE1`），差正好 `0x4B4`。

### 18.3 追加新行的做法（已跑通）

不猜字段，**复制一条已知良好记录当模板**，写到下一个空槽，再替换 `name` / `text`。
`tools/chat_line_write.py` 已实现：

```
模板 name=b'M4 BOT'   text=b'UPLINK ONLINE'      ← 前一次追加的内容仍在（没被游戏覆盖）
目标槽 R=0x…79EC（+2 槽，写前全零）
写入：模板复制=True  name=True  text=True
回读 name=b'TEST' text=b'SPEAKER NAME OVERRIDE'
```

写入用 `WriteProcessMemory` **直写成功**（无需改页保护），说明该堆区可写。

### 18.4 这条通路覆盖了什么

| 能力 | 手段 | 状态 |
|---|---|---|
| 读出聊天（带发送者 peer → 呼号） | 轮询 `chat+0xC8` | ✅ 实测（含实时监听 JSONL） |
| 在聊天栏显示任意内容 | 写 UI 行缓冲 | ✅ 截图实证 |
| **指定任意说话者名字** | 同上，改 `R+0` | ✅ 写入并回读（`TEST` / `M4 BOT`） |
| 真正把消息发给队友 | 仍需调 `send` / Party | ❌ 未解（见 §16.4） |

★ 对用户三个诉求而言，**"本地可见"这一侧已全部打通**：
日志关键行筛选、LLM 回答、命令控制台回执，都只需要往 UI 行缓冲追加一行；
而"读玩家输入"走 `chat+0xC8` 轮询。**两边都是只读+数据写，零代码注入。**

★ 也顺带回答了 §8 的"能否指定说话者名字"：**在显示层可以，任意字符串，
且不需要伪造会话身份或 peer id**。发给别人的那个方向仍然做不到（那由会话层决定）。

### 18.5 尚未解决 / 需要补测

1. **每会话定位**：当前靠 `--anchor`（拿一条仍在缓冲里的正文反推数组位置）或直接给 `R0`。
   真正产品化需要找到**持有这块缓冲的对象**（扫指向该区间的指针）或一个稳定锚点。
   若开局没有任何聊天行，anchor 不存在 —— 这时需要另外的定位手段。
2. **数组容量与生命周期**：连续追加多少行会被回绕/重建未测；游戏在收到新真实消息时
   是否会重建整个缓冲（从而冲掉我们插入的行）也未测。这决定"插入的行能存活多久"。
3. **颜色字段语义**：`R+0x80` 四个 float 实测为黄调，是否就是 RGBA 未验证；
   若成立，则可以给不同来源的消息上不同颜色（对"日志筛选"很有用）。
4. **写坏的风险边界**：超长名字/正文、非法 UTF-8、把指针字段写坏 —— 均未测。

## 19. 「插入新聊天行」仍未解决：4 次尝试各自排除了什么（✓ 实测，2026-12-10）

§18 已证明**就地改写**已显示行的正文会立刻反映到屏幕。但**追加**一条新行连试 4 种做法均失败。
四种失败合起来把问题夹到了很窄的范围，值得记下来避免重走。

### 19.1 四个实验与各自排除的假设

| # | 做法 | 结果 | 排除的假设 |
|---|---|---|---|
| 1 | 往消息队列 `chat+0xC8` 的下一空槽写一条 `{ts,peerId,text}` | 不显示 | 队列**不是**直接渲染源 |
| 2 | 往 UI 行缓冲（步长 `0x4B4`）写一条完整记录（含名字/颜色/正文） | 不显示 | 那块记录不是渲染入口 |
| 3 | 往**节点元素数组**（步长 `0x3D8`）占用一个空闲槽，填 `magic=0x1C12037F` + 名字/正文指针 | 不显示 | 渲染器**不按类型扫描**，而是遍历一个固定范围 |
| 4 | 队列写 + 推进 `ctx+0x38C`（写游标）+ 真消息触发重建 | 不显示（且真消息把我们的槽覆盖了） | 渲染条数**不由写游标决定** |

### 19.2 由此确证的机制

1. **`ctx+0x38C` 是消息写游标**（不是渲染条数）。
   证据：实测游标=8 时，真消息 `M4REALMSG` 精确写入 slot 8，覆盖了我们放在那里的合成记录。
   ★ 更正：早先因为它邻域是连续值 `[5,6,7,8,9,10,11]` 而判定"它不是计数器"，**该判断错误**；
   邻域连续只是巧合。
2. **消息队列与 UI 渲染是两层**：队列是数据，UI 元素数组是渲染列表，后者在**真实消息到达时**构建。
   所以"写队列"永远不会单独显示。
3. **UI 元素数组**（本次会话实测）：
   - 元素步长 `0x3D8`，`N0 = 0x…6EA0`（会话内地址，重启即变）；
   - 聊天行元素：`+0x00` magic `0x1C12037F`、`+0x08` id1 `0x1341F7711`、
     `+0x10` →名字字符串、`+0x20` id2 `0x17518C954`、`+0x28` →正文字符串；
   - 空闲槽：`+0x00` 为哨兵 `0x14DCC78A`，其余全零（+3..+20 连续 18 个都是空闲，可直接占用）；
   - 每个元素都引用同一对象 `0x1F5366C2C20`，该对象 `+0xE0..+0xF8` 有四个指针
     （`0x…C4730 / 0x…C2B10 / 0x…C6C80 / 0x…E1D0E0`），疑似若干 vector 的 begin/end/cap。

### 19.3 结论与剩余路径

**能力边界（截至 2026-12-10 18:00 实测）：**

| 能力 | 状态 |
|---|---|
| 读聊天（含发送者 peer → 呼号） | ✅ 已实测（`chat+0xC8` 轮询，实时 JSONL） |
| **改写**某条已显示行的正文/名字 | ✅ 截图实证（立即生效） |
| **追加**一条新行 | ❌ 4 次失败 |

剩余只有两条路，都必须先解出 UI 元素容器的**渲染上界**：

- **路 A（读侧解法）**：确定 `0x1F5366C2C20 + 0xE0..0xF8` 四指针里哪一对是 `begin/end`，
  然后"填空闲元素 + 把 `end` 前移一格"。风险：改错边界会让 UI 错乱，需先备份、备好还原。
- **路 B（写侧解法）**：调 `send`（真发给队友，也会走游戏自己的重建）。
  但 §16.4 已证 IAT 钩子路线在 EAC 下不可用，执行点仍未解。

**当下可用的实用折中**：既然改写已有行立即生效，可以把一条已显示的聊天行当作
"外部输出槽"——每次要显示新内容就改写它的正文。代价是只能有一行滚动输出、
无法保留历史，但对"LLM 回答 / 命令回执"这类一次性显示**已经够用**。

## 20. 阶段小结（2026-12-10 18:2x）：追加未解，但能力边界已清楚

### 20.1 preloader 不是解密器（RE 线判据级否证，已采纳）

`preloader.dll`（46,168 B，sha256 前缀 `5bca3f86…`，Authenticode 签名者 = **Arrowhead Game Studios AB**）
是**明文 PE 手工加载器**：读 `runtime.dll` → 校验 `MZ`/`PE\0\0`/`0x20B` → 分配 → 逐节 `NtReadFile`
→ 按 `Characteristics` 查表（表 @RVA `0x6798`）设保护 → 应用基址重定位（跳表 @RVA `0x76E4`）。
**全程无任何字节变换**；`.rdata` 无 S-Box / 无密钥块 / 无 `aesenc`。
⇒ 此前"preloader 是解密器"的判断**错误，撤回**。

真载荷在 `runtime.dll`（66,165,848 B，节名 `packer0/1/2/30/40/31/42`，节内嵌 `MZ`/`PE`）。
且静止态 `bin/helldivers2.exe` 的 `.text` 熵也是 8.00、入口 `0x12F22D8` 落在加密段内
⇒ **必然存在外部解密环节**（Steam 包装 / `bin/GameGuard/` nProtect / 启动器），这是待查的正主。

### 20.2 「71% 天花板」的更优解法：可能根本不需要解密

两份独立捕获按页合并：`.rdata`/`.data`/`.pdata` 均 **100%**，只有 `.text` **67.4%**
（缺 2,782 页 = 10.87 MB，781 个碎片段）。关键诊断：缺口页在对方镜像里**读出来是全零**，
且所有非零页熵 ≤7.0（无一是密文）⇒ **不是惰性解密，而是 RPM 被挡**。

判据只有一个熵值：`≈8.0` ⇒ 真加密，需解密例程；`~6.3` 且含 `0xE8/0xCC/0x48` 分布
⇒ **只读驱动直读即得 100%**。首批可测 RVA（缺口段起点）：
`0x1000`、`0xBB000`、`0xBE000`、`0xCB000`、`0x102000`、`0x115000`、`0x121000`、`0x128000`。

### 20.3 UI 上界仍未知：三条假设全部被现场字节否掉

| 假设 | 现场读数 | 结论 |
|---|---|---|
| 上界 = `u32[CHATUI+0x139C0]` | 池里 5 个聊天行、该字段 = **0** | ✗ RE 已撤回 |
| 真基址由构造签名 `00 00 84 42 …` 定位（`V-0x139C4`） | `N0±2MB` **0 命中** | ✗ |
| `CHATUI`/`Pi` 的 `+0x12D00/+0x12D04` 是字符串列表 head/count | 读到 `10.0f`/`≈350.0f`/浮点 | ✗ |

已确定无疑的部分（两条独立锚）：
- 元素池首元素 `N0`，步长 `0x3D8`，聊天行元素 `+0x00 magic=0x1C12037F`、空闲哨兵 `0x14DCC78A`；
- 发送函数 `RVA 0x189E1BC` 的 `this`（`mov rdi,rcx`）其 `+0x139A0/A8/B0` 三个指针
  与 `N0-0x4390` 处对象的对应字段**逐字节一致** ⇒ 该对象就是那条链上的 CHATUI 类实例。

**剩下的可行定位法**（比继续猜偏移可靠）：在发一条真聊天消息前后，对同一批只读候选做**双次差分**，
候选取「`CHATUI` ± 0x14000 内所有 u32」与「4 个 Pi 各自 ±0x200 内所有 u32」，
**5→6 的那个就是上界**。一次差分即可收敛，代价是每条候选只要 4 字节读。

## 21. 追加聊天行：机制已证，元素版式未解（2026-12-10 18:3x 三次实测）

### 21.1 指针表达式（RE 线静态解出，本方活体全部验证通过）

```
root  = *(game.dll + 0x300BDD0)          ; 实测 0x1F5366AE450（会话内地址）
E     = root + 0x144A0                   ; 元素列表（渲染用）
        u32[E+0x13990] = head,  u32[E+0x139C0] = count
S     = root + 0x5482B8                  ; 字符串列表
        u32[S+0x12D00] = head,  u32[S+0x12D04] = count
开关  = byte[root+0x29B96C]              ; 实测 1

S 条目 k = S + k*0x4B4 ：+0x00 u32 id、+0x14 char[0x80] 名字、+0xB4 char[0x400] 正文
E 元素 k = E + 0x45B0 + k*0x3D8 ：+0x00 magic=0x1C12037F、+0x08 id1、+0x10→名字、+0x20 id2、+0x28→正文
```

验证：`S条目0` 的 `+0x14`/`+0xB4` 实测读出 `CAS MONSTER` / `M4QZPROBE7788XK`；
`E`/`S` 的 head/count 实测均为 5，与池里 5 个 `0x1C12037F` 元素一致。

★ **上界机制成立**：把 count 从 5 推到 6 后，渲染器确实去读 `element[5]` 了——因为随后卡死。

### 21.2 三次元素构造尝试（结果互相矛盾）

| # | 元素内容 | 结果 |
|---|---|---|
| 1 | 整块复制 `element[4]`（含其内部指针原值） | **主线程卡死**：进程活着但无响应、无 dump；回滚 6 项后 **10 秒内解冻** |
| 2 | 只填 `+0x00/+0x08/+0x10/+0x20/+0x28`，其余全零 | 不卡，但**不显示** |
| 3 | 复制 `element[4]` + 把所有落在 `[e4, e4+0x3D8)` 的 qword 整体 `+0x3D8` 重定位（实测 4 个） | **仍然卡死** |

⇒ 渲染器读的**不是**上述几个字段；元素内部存在被它遍历的结构，
复制/重定位方式不对会成环或双重引用；全零时它直接跳过（不画也不卡）。
补充实测：元素内部确有指向**自身范围**的指针（`element+0x1B8`、`element+0x2C8` 处各有一个 qword 指回本元素）。

### 21.3 纪律

- **停止黑盒构造元素**：每次卡死损失一次游戏会话，回滚虽已验证有效（2/2 次、均 ≤10 秒解冻），代价仍然高。
- 下步只走一条路：让 RE 反汇编绘制函数 **`0x17C0D20`**（`call element_i+0x110`），
  交出"它实际读了哪些偏移 / 是否遍历链表 / 可绘制的最小字段集"，然后
  **先建元素但不推 count（不进渲染集）做零风险校验**，确认后再推 count 并带看门狗。
- 备份/回滚件：`state/append_safe1.json`、`append_safe2.json`、`append_v1.json`
  （`tools/chat_append_safe.py --restore <file>`，一次命令回到干净态）。

### 21.4 本轮已确定可用的能力（不受此问题影响）

| 能力 | 手段 | 状态 |
|---|---|---|
| 实时读聊天（含发送者 peer → 呼号） | 轮询 `chat+0xC8` | ✅ `tools/chat_watch.py`，实时 JSONL |
| 改写某条已显示行的正文 | 直接写 UI 字符串记录 | ✅ 截图实证，立即生效 |
| 追加新行 | 填元素 + 推 count | ❌ 版式未解 |

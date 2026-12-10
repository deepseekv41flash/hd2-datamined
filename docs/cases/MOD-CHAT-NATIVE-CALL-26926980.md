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

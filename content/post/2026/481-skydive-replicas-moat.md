---
title: "SkyDive 一周 5 个「复刻」，MiniMax 承认「还差得远」"
subtitle: "Five SkyDive Clones in a Week: MiniMax Admits It Is Nowhere Near"
date: 2026-12-27
share_img: "/img/2026/skydive-replicas-moat.png"
tags: ["openai-skydive", "computer-use", "open-source", "ai-agent", "minimax", "moat"]
---

12 月 27 日，MiniMax Code 研发负责人何涛（@Ronny_MiniMax）在 X 上连发了三帖。第一帖是预告：团队跟进 SkyDive 一两周，预研跑通，Real-Time BU（Browser Use）很快上线，「一句话语音指令，网页画图、填表、搭问卷，实时原速完成」。第二帖话锋一转：「距离 skydive 还有非常远的距离，skydive 是模型、infra、harness 的极致优化。」第三帖干脆把话说死：「必须再公开叠了甲了……距离 skydive 的差距非常大，需要等待模型范式的大升级。」

一个模型大厂的研发负责人，为什么要对着一款竞品连发三帖「认差距」？因为就在同一周，X 上有 5 个开源项目扎堆宣布「复刻 SkyDive」，赞数从一百多到上千。一边是「复刻潮」的热闹，一边是「还差得远」的坦白。这两件事放在一起，恰好戳破了一个流行错觉：**「复刻」不等于「追平」，更不等于「超越」**。

[![Five SkyDive Clones in a Week: MiniMax Admits It Is Nowhere Near](/img/2026/skydive-replicas-moat-thumb.jpg)](/img/2026/skydive-replicas-moat.png)

<!--more-->

我把这 5 个项目逐一核对了仓库、release notes 和 X 原帖，结论是：**「复刻 SkyDive」这句话，至少混进了三种完全不同的东西**。5 个项目里，3 个是把真 SkyDive 搬上手机的开源客户端（要登录 ChatGPT 账号），只有 2 个是真正的开源重实现——而且都在桌面端，都没做到 SkyDive 的模型级实时视频音频流 + 全双工。复刻潮是真的，但护城河也是真的。这篇就想把「复刻」这个词拆开，看看哪些被复制了，哪些没有。

## 先核对口径：5 个「复刻」，其实是三类

先把 5 个项目摆出来（star 数为 12-26 / 12-27 实测，许可证与平台来自各自仓库）：

| 项目 | 类别 | 平台 | 后端 / 模型 | Star · 许可证 | X 宣布（赞数） |
|---|---|---|---|---|---|
| ZeroDive | 桌面重实现 | Windows / macOS | 任意模型（演示用 DeepSeek V4.1 Flash 1214） | 171 · MIT | @harizero63 12-25（1055） |
| QwenDive（千跃） | 桌面重实现 | Windows 客户端 + Linux 服务器 | Qwen4-35B-A3B-FP8（vLLM） | 179 · MIT | @box2ai 12-27（438） |
| DSH-Go Skydive 实验室 | 手机桥接 | Android | 真 SkyDive（ChatGPT 账号） | 78,367 · AGPL-3.0 | @cccch1mneyyyy 12-25（445） |
| mobilerun-portal | 手机桥接 | Android | 真 SkyDive（ChatGPT 账号） | 545 · AGPL-3.0 | @mobilerun_ai 12-27（168） |
| mobile-dive | 手机桥接 | iOS | 真 SkyDive / OpenRouter / Local | 309 · Apache-2.0 | @pallavmac 12-27（625） |

注：DSH-Go 的 78,367 star 是整个 dsh-Go 仓库的数字，Skydive 实验室只是它 v2.3.0 里的一个实验功能；QwenDive 的 README 致谢里还列了 MiniSkydive、OpenSkydive、FlashCUA、Agent S2、StructAgent——这波浪潮其实比 5 个更大。

需要说明的是，标题里的「一周」指的是 12-25 到 12-27 这波 X 宣布潮；实际的建仓和发布窗口拉得更长。mobilerun-portal 的 Skydive 功能 12-18 就随 v0.9.0 发布（release notes 原文「Add ChatGPT Skydive: real-time screen control with a ChatGPT account」），mobile-dive 12-18 建仓，DSH-Go 的 Skydive 实验室 12-22 随 v2.3.0 上线，ZeroDive 12-23 建仓，QwenDive 12-26 建仓。「一周 5 个」是宣布的节奏，不是从零写出来的节奏。

把「复刻」拆开，我用一个三层清单来核对——这也是我以后看到任何「复刻 X」新闻时的检查框架：

- **身体层**：复制的是入口和「身体」，把 SkyDive 的能力接到一个新设备 / 新界面上。3 个手机桥接属于这一层。它们不复制大脑，而是借用大脑——登录你的 ChatGPT 账号，背后跑的还是真 SkyDive。DSH-Go 用低延迟 WebRTC 共享屏幕 + 实时语音、支持屏幕批注、边说边点；mobilerun-portal 到 v1.1.2 已经做到「ChatGPT 说话时默认继续听」。
- **能力层**：复制的是感知、规划、执行这些能力组件，用开源模型重新实现一套。ZeroDive、QwenDive 属于这一层。它们不依赖 SkyDive，但用的仍是「标准模型 + 工程管线」。
- **系统层**：模型、infra、harness 的极致协同优化，做到模型级实时视频音频流 + 全双工。这一层，5 个项目没有一个做到——它正是何涛说的「极致优化」，也是真正的护城河。

一句话：**桥接借大脑，重实现造组件，系统层没人碰到**。

### 一个要纠正的口径：「SkyDive for iOS 端侧」

这里要专门纠正一个流传的说法。@pallavmac 12-27 的帖子（625 赞）开头是「GAME CHANGING feature now in Skydive for iOS」，还说「It runs Microsoft's Sico-GUI-4B on the Neural Engine」。听起来像 OpenAI 官方把 SkyDive 做到了 iOS 端侧。**不是**。这是他自家 mobile-dive 的 Local 模式，不是 OpenAI 官方功能——mobile-dive 的 README 写得很清楚：「This is an independent, experimental integration」。

mobile-dive 有三种 AI 模式：ChatGPT（Skydive）最好最快；OpenRouter 每步 1–3 秒；Local 模式在 iPhone 的 Neural Engine 上跑微软开源的 4B GUI 模型 Sico-GUI-4B，需要 8GB 内存的 iPhone、2.6GB 下载、10–40 分钟一次性设置，命名按钮约 1 秒、其余 2–4 秒，README 自己也承认「It gets lost in long tasks and on long web pages」。换句话说，被传成「SkyDive iOS 端侧」的东西，是一个第三方实验集成里、跑着小模型的本地模式，和真 SkyDive 的实时体验差着量级。这正是「复刻」口径需要核对的原因：同一句话，可能是身体层的桥接，也可能是能力层的本地小模型，传着传着就成了「官方端侧」。

## 差距在哪：不是单点，是系统

何涛第二帖里那句「skydive 是模型、infra、harness 的极致优化」，是整件事的题眼。第三帖他把差距说得更具体：

> 我们目前没有从模型层面做 skydive 的 webrtc 实时视频音频流的体验，也没有做到全双工的交互，距离 skydive 的差距非常大，需要等待模型范式的大升级。

注意两个限定词：「从模型层面」「模型范式的大升级」。这不是「工程再堆一堆就能追上」的差距，而是模型本身要换范式。

我在 [SkyDive 不是 RPA 的升级版：从模拟人的操作，到 Agent 理解任务](https://hugozhu.site/post/2026/473-skydive-rpa-to-agent-bot/) 里判断过：「SkyDive 不是简单地升级了 RPA，而是让传统 RPA 的技术范式开始过时。」那篇也写过架构上的关键差别：旧 computer use 是「请求截图 → 送模型 → 执行 → 再截图」的离散循环，两次截图之间模型是盲的；SkyDive 把整个桌面的实时视频流持续送进模型，声音以 audio token 流直接进模型、不走单独转写，所以它常在你还没说完需求时就开始做第一步。这里不重复展开，只强调一点：**连续感知 + 音频直入模型，是模型级的能力，不是外面套一层管线就能等效的**。

对照两个真开源重实现，就能看清「单点都做得出来，叠到实时是系统问题」：

- **ZeroDive** 的感知是 UIA / Accessibility 文本优先、按需截图（可设 `ZERODIVE_VISION=always` 每步截图）。这本质仍是离散循环——文本 + 截图喂给一个标准模型。它自报 673/673 单元测试、56/56 OpenDive 任务通过，工程完成度不低，但架构范式没变。README 自称「the closest thing to a real Skydive built as open source so far」，也补了一句「That is our opinion, not a ranking」——这份自知之明难得。
- **QwenDive** 走得更远：1080p 视频流 + Windows UIA 树、双 WSS 连接、交互层全双工可打断、端侧 ASR（中英、CAM++ 声纹学习）。自报延迟：转写 80–240ms（笔记本 CPU）、热态 1080p 规划步 550–1100ms（双 RTX 4090）。每个单点都很快，但「规划步」三个字说明它仍是按步循环，语音也仍走 ASR 转写而非 audio token 直入模型。单点快 ≠ 系统实时：把转写、规划、执行串起来，和 SkyDive 把感知融进同一个模型推理过程，是两种范式。

有意思的是何涛第二帖提到的底座：「我们基于当前的 M4 和 ds-flash-1214」。M4 是 MiniMax 的模型，ds-flash-1214 是 DeepSeek 的模型——和 ZeroDive 演示用的 DeepSeek V4.1 Flash 1214 同系。也就是说，无论大厂还是开源，现阶段都是在「现成的标准模型」上做能力层整合，谁都没有那个为连续流式而生的模型范式。这恰恰印证了何涛的判断：差距在模型范式，不在工程勤快。

## 护城河：复制的边界，与变便宜的身体

这波复刻潮，其实是我在 [AI 最擅长的不是创造，而是复制](https://hugozhu.site/post/2026/477-copying-intelligence-productivity-software/) 里那个判断的现场验证。那篇写过：「AI 最擅长的不是创造，而是复制；更准确地说，是以极低的边际成本复制和迁移智能。」能力组件确实可以低边际成本复制——从建仓到公开宣布，ZeroDive 用了两天（12-23 → 12-25），QwenDive 只用了一天（12-26 → 12-27），感知、规划、执行这些组件被开源社区快速重实现，这正是「第二份、第一百份的成本趋近于零」。

但那篇也留了一个反问：如果这套闭环人人都能搭，护城河在哪？答案是：「难复制的是循环把数据转化为智能的效率」，「竞争不在『能不能复制』，而在『复制得多快、多准、能不能越复制越好』」。SkyDive 的护城河正是这个——不是某个组件，而是模型、infra、harness 协同优化、把屏幕数据实时转化为操作的效率。何涛说的「极致优化」，就是这条护城河。组件能被复制，系统级协同优化的效率复制不了，至少短期内复制不了。

当然，护城河不是永久的，开源的速度是真的，几个月后也许就有重实现摸到系统层的边。但按那篇的口径，护城河从来不是「永远复制不了」，而是「复制得多快、多准、能不能越复制越好」。系统级协同优化是一条要持续投入的循环，不是一次性搭好的组件——这正是它和「几天建仓」的能力层复制的本质区别。

另一条线呼应 [66 秒，AI 抓起了积木：屏幕只是 Agent 的第一个身体](https://hugozhu.site/post/2026/478-skydive-screen-first-body/)。那篇判断：「理解任务 → 观察环境 → 决定下一步」的执行回路可以在不同「身体」间迁移，「屏幕只是 Agent 的第一个身体」。3 个手机桥接正是这个判断的现场：SkyDive 的执行能力被搬上 Android 和 iOS，身体从桌面屏幕换成了手机屏幕。身体在变便宜——一个开源客户端、一个 ChatGPT 账号，就能让 Agent 长出一具新身体。但大脑 + 神经系统的协同优化不便宜：桥接借用的还是真 SkyDive 的大脑，重实现卡在模型范式。**身体可以低成本泛化，系统级实时体验不能**。这两件事合起来，才是这波复刻潮的完整图景。

复刻潮会继续，「复刻」的口径也会继续被混用。下次再看到「一周 N 个复刻」，不妨先问一句：复制的是身体、能力，还是系统？

留一个可以站队的问题：**接真 SkyDive 的「复刻」（手机桥接，要 ChatGPT 账号），和真开源重实现（自己的模型和管线，但还没到实时），你选哪个？** 是「借一个最强的大脑，先长出身体」，还是「自己造大脑，哪怕现在还慢」？欢迎留言，说说你的选择和理由。
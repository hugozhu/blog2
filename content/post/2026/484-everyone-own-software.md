---
title: "一个人复刻了微信客户端：每个人都会有属于自己的软件"
subtitle: "One Person Rebuilt the WeChat Client: Why Everyone Will Have Their Own Software"
date: 2026-12-29
share_img: "/img/2026/everyone-own-software.png"
tags: ["personal-software","ai-agent","open-source","reverse-engineering","moat","wechat"]
---

12 月底，一个看起来不该存在的项目冲上了 GitHub Trending（据报道）：[agent-wechat](https://github.com/thisnick/agent-wechat)。一个人，加上 AI，用纯 Rust 重写了微信的原生协议栈——不是给官方客户端换皮，不是 RPA 模拟点击，也不是私服，而是直连腾讯服务器，收发消息、打音视频通话。作者 Nick Yu 在软件工程行业干了 18 年，待过 Microsoft、Airbnb 和 Virta Health，但他在 12 月 27 日的回复里说：「整个项目是通过 AI 自动化测试开发完成的，我根本不懂 Rust」（据报道）。仓库 2026 年 2 月 1 日建立，12 月 26 日他发了一条两分钟 demo 视频，几天内 star 从几百涨到 3661（12 月 29 日实测）。

更值得玩味的是时间线。今年 3 月他第一次尝试时，折腾了一个月，得出的结论是「完整独立客户端仍遥不可及」；10 月他换了工具和方法，一天之内就让独立客户端扫码登录、从微信服务器拉回 382 条真实消息。同一个人，同一个目标，七个月之隔天壤之别。

[![One Person Rebuilt the WeChat Client: Why Everyone Will Have Their Own Software](/img/2026/everyone-own-software-thumb.jpg)](/img/2026/everyone-own-software.png)

<!--more-->

报道这件事的文章，落点大多是「AI 还没强到能复刻一切」——这话没错，微信的护城河确实还在。但我从这个项目里读出的是另一个结论：**工程门槛第一次塌到了个人水平，软件正在从「厂商定义的商品」变成「个人物品」。每个人都会有属于自己的软件**。个人开发者当然一直存在，独立软件也从来不缺；塌掉的是「大软件」的门槛——过去一个数十万行的协议栈要一支团队经年累月，现在一个人加 AI 就能啃下来。护城河还在，和每个人都能拥有自己的软件，这两件事不矛盾——因为剩下的护城河，恰恰不是代码砌成的。

## 复刻了什么，没复刻什么

先把事实摆清楚。agent-wechat 做到的：单聊群聊、音视频通话、超过 60 秒的 SILK 语音、视频号流式播放、朋友圈浏览发布点赞评论、公众号文章转 Markdown、小程序查询与包下载；官方 Linux 版的加密 profile 可以原地读写；桌面三端安装包之外，还有 wx CLI 和 HTTP/SSE/WebSocket API，配一个 OpenClaw 插件（21 个结构化工具，白名单默认关闭），整套东西共享一个 wx serve 守护进程，可以跑在无图形界面的服务器上。没做到的也写在 README 里：付费表情不支持，搜索仅限本地历史，转账红包只能追踪状态、不能完整发起。

一位同事看了 demo 后说：「现在这个 demo 里的界面框架就是逆向了微信的架构后逐步搭建的」。这句话点出了第一层：**界面层最容易**。架构看懂了，UI 让 AI 逐步搭起来就行。

真正难的是第二层：**协议层**。加密、protobuf 字段、短连接路由，这些藏在二进制里没有文档，要靠人深度参与逆向才能啃下来——3 月的失败和 10 月的成功，差别全在这一层，下一节细说。

第三层复制不了：**社会层**。14 亿人的关系链、公众号和小程序生态、支付体系，这些不是代码，是网络效应和牌照。你复刻了客户端，你的朋友不会跟着搬过来。

我在 [SkyDive 一周 5 个「复刻」，MiniMax 承认「还差得远」](https://hugozhu.site/post/2026/481-skydive-replicas-moat/) 里用过一个三层清单核对「复刻」：身体层桥接借大脑，能力层重实现造组件，系统层没人碰到。agent-wechat 比「能力层重实现」走得更深——它不借官方客户端的大脑（无 RPA、无 DLL Hook），把协议本身重造了出来。但那篇文章的结论在这里依然成立：**「复刻」不等于「追平」**。只是这次的护城河换了位置：

| 层 | agent-wechat 的现实 | 谁能复制 |
| --- | --- | --- |
| 界面层 | 逆向架构后 AI 逐步搭建 | AI 为主，最容易 |
| 协议层 | 纯 Rust 重写，直连腾讯服务器 | 人深度参与 + AI，已经有人做到 |
| 社会层 | 关系链、公众号小程序生态、支付 | 复制不了，代码之外的护城河 |

作者自己的态度很清醒：能正常用，但不建议用（据报道）。README 也写明：这是独立项目，非腾讯出品或背书，微信用户协议仍然适用，非官方客户端可能被限制账号。

## 为什么是现在

3 月那次失败值得复盘。他用 Claude Code + Frida 对着官方 Linux 客户端做逆向，花了约一个月（其中逆向两周多），只做到 RPA 层。卡死他的不是智力，是工作流：单条发送路径跑一整天毫无进展——模型撞上下文上限，压缩，丢失调查线索，再从头来过，循环。他当时的判断是「完整独立客户端仍遥不可及」。这个判断在当时是对的。

转折来自两件事。一是朋友 Huan 发给他关于 REA（Reverse Engineer Anything）的消息——把 Ghidra、Hopper 这类逆向工具通过 MCP 接给 coding agent，12 月底在圈子里爆火（据虎嗅报道）。几天后他意识到：可以试着把微信客户端重建为开源。二是模型能力的跃迁：微信每次发新二进制，更新 Frida offsets 原来要约 2 天，GPT-6.1 Sol 约 1 小时搞定双架构。

然后是那著名的一天。他让模型用 REA 对着 Linux 二进制恢复 login/sync 的 protobuf 字段、实现内层加密、修复短连接路由错误、生成可用二维码；扫码之后，独立客户端完成原生认证，直接从微信服务器拉回 382 条消息。整个协议突破阶段：91 次提交、约 14.5 万行代码、7 天——注意这是 10 月突破阶段的口径，和全项目「约 75 万行」（据报道）是两回事。

把账算总：仓库名义上历时 11 个月，实际有效投入不到 2 个月（据报道）。12 月 29 日实测的贡献者提交结构是 thisnick 2707 次、claude 113 次、github-actions[bot] 339 次——提交大多记在他名下，但按他自述，代码主要是 AI 通过自动化测试开发写出来的，他不懂 Rust。人的角色变了：不再是写代码的人，而是定方向、做判断、验收结果的人。

这不是孤例。他在自述里引了两个西方旁例：DHH 用 AI 三个月做出 Omarchy Quattro，1000 个 PR，代码库四倍于上一代，说这「给了我的野心一个无上限的天花板」；Theo 把 TypeScript 编译器移植到 Rust，烧了约 40 万美元 Codex token 数月进展甚微，换 Opus 约两周跑通，而「这代码我一行都没读过」。工具链和模型一起到位之后，「一个人做不出大软件」这条默认假设，正在失效。

## 每个人都会有属于自己的软件

作者自述里有一段话，我认为是整个项目最重要的部分。他说，开源客户端让他兴奋的是它给人们的 control（控制权）：

> 你可以检查和修改客户端，让 AI 助手只访问你选择的那些会话，围绕你自己的消息构建工作流，维护自己的归档，用本地搜索来组织它们。

注意这段话里没有一句在炫耀技术。他说的全是「你」：你的客户端、你选择的会话、你的工作流、你的归档。一位同事的评论更直接：「每个人都可以有自己的微信，走向个性化趋势」。

而且这已经不是愿景，是正在发生的生态。README 的「Built with Agent WeChat」一节里挂着两个第三方客户端：LiteTalk，一个 iPhone 上的 SwiftUI 客户端；whochats，一个 Rust/GPUI 的轻量桌面客户端。底层的 wechat-protocol crate 是纯 Rust、不依赖 OpenSSL、可编译到 wasm32、可嵌入 Node.js——**协议层变成了公共库，上面开始长出自己的客户端**。这才是「个人软件」的完整图景：不是每个人都去逆向一遍微信，而是一个人把协议啃下来，所有人都在这个公共地基上盖自己的房子。

类似的信号还有 dsh-Go：一个人加 AI Agent，两个月做出 DSH（DeepSeek Harness）的社区手机客户端，覆盖 Android、iOS、鸿蒙、Windows、macOS、Linux 六端，78,367 star、5,112 次提交、57 个 release、release 累计下载 248 万（12 月 26 日实测）。据报道，还有人让 12 年前的黑莓 Q20 跑上了微信。需求一直在那里——「我想要一个按我的方式工作的客户端」——过去只是工程门槛把它挡死了。

这条线和我之前两篇文章接得上。在 [AI 最擅长的不是创造，而是复制](https://hugozhu.site/post/2026/477-copying-intelligence-productivity-software/) 里我说过，AI 让经验第一次具备软件的成本结构：一次编译，处处运行。个人软件是这个命题的消费侧表达——当复制和迁移智能的边际成本趋近于零，「为我自己编译一份软件」第一次变得划算。在 [代码便宜了，注意力更贵了](https://hugozhu.site/post/2026/474-code-cheap-attention-expensive-software-factory/) 里我说过，瓶颈从代码生产移到了判断和注意力。agent-wechat 是现成的例证：75 万行代码没有压垮一个人，因为他的有效投入不到两个月——代码由 AI 生产，他付出的是方向判断和验收注意力。

## 边界与代价

把最强反方摆出来：个人客户端违反用户协议、有封号风险、bug 多、没有客服，社会生态又复制不了——所以这不过是极客的玩具，「每个人」从何谈起？

风险是真实的，我不淡化。一位同事提醒：「现在 A 厂和 OpenAI 对 reverse 都加了防护了，会被阻拦和封号」。平台对逆向的防护在收紧，这是正在发生的对抗。作者自己也清楚：他不公开完整的加密与协议重建细节，因为「腾讯有追究逆向微信者的名声」；他的主账号留在官方手机客户端，协议重建用隔离测试账号，官方客户端跑在 Docker 里供 Frida 观察。平台依赖的代价也不抽象——dsh-Go 的作者在 12 月 23 日晚遭遇 GitHub 账号级误封，仓库直接 404，DeepSeek Harness 负责人崔添翼公开声援，约 11 小时后才恢复。你的软件建在别人的地基上，地基随时可能晃。

但反方论证错在把「个人软件」等同于「人人逆向微信」。趋势的实质是：**你用的软件开始由你定义**。协议层变成公共库之后，个人客户端、个人 Agent、个人工作流都有了地基；封号风险属于「在微信地基上盖房」这一特定场景，不属于「软件由你定义」这个一般趋势。dsh-Go 的 78,367 个 star 说明需求是真的，误封 11 小时说明代价也是真的——两者并存，恰恰说明这是真实的产业变化，不是玩具。

护城河的位置也随之移动。过去软件的护城河是代码本身——你写不出来，就只能买我的。现在代码这一层塌了，护城河转移到代码之外：数据、关系、权限。微信守得住 14 亿人的关系链，守不住「用户想要一个自己的客户端」这个念头。对厂商，这意味着靠代码复杂度收租的时代结束了；对个人，这意味着你第一次有资格问：这个软件为什么不能按我的方式工作？

回到开头那个项目。一个人，不懂 Rust，有效投入不到两个月，复刻了微信的协议栈——这件事的意义不在于微信可以被复刻，而在于它标定了一条新的地平线：**工程门槛塌到个人水平之后，每个人都会有属于自己的软件**。剩下的问题只是：你的那一份，长什么样？

你希望自己的客户端、Agent 或工作流先替你改掉哪一件「只能忍」的事？欢迎留言讨论。

## 来源

- [GitHub 仓库：thisnick/agent-wechat](https://github.com/thisnick/agent-wechat)
- [项目文档](https://thisnick.github.io/agent-wechat/)
- [作者自述（Wechaty 博客，2026-10-26）](https://wechaty.js.org/2026/10/26/reverse-engineering-wechat-native-client)
- [原始报道（新商业派，人人都是产品经理，2026-12-28）](https://www.woshipm.com/ai/6518426.html)
- [Trendshift 收录](https://trendshift.io/repositories/202471)
- [wechat-protocol crate](https://crates.io/crates/wechat-protocol)
- [LiteTalk](https://github.com/teest114514/LiteTalk)
- [whochats](https://github.com/bbkingisking/whochats)
- [dsh-Go](https://github.com/ccch1mneyyy/dsh-Go)
- [REA 报道（虎嗅）](https://www.huxiu.com/article/4896423.html)
- 旧文：[AI 最擅长的不是创造，而是复制](https://hugozhu.site/post/2026/477-copying-intelligence-productivity-software/)、[代码便宜了，注意力更贵了：一个人的软件工厂自查](https://hugozhu.site/post/2026/474-code-cheap-attention-expensive-software-factory/)、[SkyDive 一周 5 个「复刻」，MiniMax 承认「还差得远」](https://hugozhu.site/post/2026/481-skydive-replicas-moat/)
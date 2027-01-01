---
title: "Grok 5 开测：从聊天模型到工程团队，差的是什么"
subtitle: "Grok 5 Beta: What Stands Between a Chat Model and an Engineering Team"
date: 2027-01-01
share_img: "/img/2027/489-grok5-one-prompt-to-a-team.png"
tags: ["grok-5", "multi-agent", "orchestration", "ai-coding", "cost"]
---

除夕 Grok 5 开测，元旦一早，Hacker News 榜首出现一个只有两个词的标题：「Grok 5」。截至 1 月 1 日中午，这个帖子 829 分、602 条评论（快照来自我的科技趋势雷达，分数还会涨）。

可我翻完一整天的信息流，印象最深的不是榜单，是三个人在元旦一早晒出来的三个演示：Vercel CEO Guillermo Rauch 让 Grok 5 给 Vercel AI Gateway 的 token 分布做实时可视化，产出的 WebGL 没引任何库和框架，沙粒落地还实时合成出沙声；有人用 350+ 个 AI Agent 把整个旧金山重建成可玩的 3D 赛车游戏，真实街道里包括 Lombard Street，还能开带火箭推进器的 Tesla Roadster；头部主播 xQc 和 lauren（@poteto）的直播里，一句 prompt 做出一款游戏，poteto 给自己的片段配文「One Prompt Man」。

如果这只是「聊天模型又强了一点」的新闻，我不会写它。真正值得管理者停下来看的信号是：**一个 prompt 变成一支工程团队的样片，第一次同时在交付质量、编排和速度三个维度上刷了屏**——而这恰恰是我过去一年在自己那支 Orca 数字员工流水线里天天算账的地方。

[![Grok 5 Beta: What Stands Between a Chat Model and an Engineering Team](/img/2027/489-grok5-one-prompt-to-a-team-thumb.jpg)](/img/2027/489-grok5-one-prompt-to-a-team.png)
<!--more-->

## 结论先行：模型只给了最底下一层，另外三层都在模型之外

我的判断是：三个演示真正验证的是 Grok 5 的 **单 Agent 交付质量**——模型层的门槛线过了。但从「一句 prompt」到「一支能交付的工程团队」，还有三件事不在模型里：**编排**（谁分解、谁并行、谁验收）、**成本**（一次任务到底花多少钱、记在哪本账上）、**上下文**（长会话能不能复用、重复计费占多少）。这三件事，我在[《把博客流水线当产品迭代》](https://hugozhu.site/post/2026/475-blog-pipeline-as-a-product/)和[《AI 时代，既要做一个有上下文的人，也要做一个会组织智能的人》](https://hugozhu.site/post/2026/482-org-capability-orca-bot-team/)里已经按自己的账本算过一遍。

所以这篇文章不写发布新闻。先对齐口径，再拆三个演示各自证明了什么、没证明什么，最后把它们放到我自己的流水线上对照——看看选型时真正该问的问题是什么。

## 一、先对齐口径：Beta 不是全面第一

先把必要事实用官方和独立来源对齐（Grok 5 于 2026-12-31 开启 beta，官方定位是 「our new frontier model for coding, engineering, and knowledge work」，来源[官方发布页](https://spacexsi.com/news/grok-5)；独立佐证见 [Simon Willison 的实测](https://simonwillison.net/2026/Dec/31/grok-5-river-1/) 和 [Economic Times 报道](https://m.economictimes.com/tech/technology/spacexsi-launches-grok-5-in-beta-says-it-beats-rival-models-on-spacex-and-tesla-engineering-tests/articleshow/137215267.cms)）。

几个容易被忽略的口径细节：

- 开发方现在是 SpaceX Super Intelligence（前 xAI，并入 SpaceX 后改名；Simon Willison 指出其 ToS 在 2026-10-12 就改了名）。Musk 在 12-30 晚宣布跳过 4.8 直接叫 Grok 5（二手来源：[teslaownersSV 帖](https://x.com/teslaownersSV/status/2138552084916232255)、[geotoolbox 记录](https://geotoolbox.ai/blog/grok-5)）。
- **门槛是申请制**：企业客户走 account team，API beta 期限定选定企业团队（[官方 beta 文档](https://docs.grok.com/developers/grok-5-beta)）。Simon Willison 拿到的是 Grok Build 里的 beta 资格，他测的是「骑自行车的鹈鹕」SVG。
- **不是全面第一**。官方表格里，AA Intelligence Index v5.1.1 给 Grok 5 Beta 打 60，Opus 5.6 是 65，GPT-6.3 Astra 61，Gemini 4 Neon 59（Simon Willison 的概括：与 Gemini 4 Neon 持平、仅次于 OpenAI 与 Anthropic 的最强模型）。分项也不是全胜，下面这张表照官方数据列：

| 指标（官方表格口径） | Grok 5 Beta | 同期对比 |
|:---|:---|:---|
| AA Intelligence Index v5.1.1 | 60 | Opus 5.6 65、GPT-6.3 Astra 61、Gemini 4 Neon 59 |
| CodeBench 4.1 | 67.5% | Astra 67.7%、Neon 65.4%、Opus 5.6 63.9% |
| Terminal-Bench 4.1 | 67.7% | **Opus 5.6 73.7%，Grok 5 更低** |
| SWE-Marathon v1.2 | 85.0% | Astra 81.7%、Opus 5.5 72.5%、Neon 58.3%（Opus 5.6 未列） |
| TeslaBench | 85.3% | 官方称全场最高 |

厂商自己的口径是 「On real world SpaceX and Tesla engineering benchmarks, Grok 5 exceeds all publicly available models」——注意这是 **内部 benchmark**，第三方还没有复现；官方训练数据是 1.8T 参数的 looped transformer、100T tokens，首个用新 C++ 训练栈的模型，用 22 万块 NVIDIA GB300 GPU 训了 11 天（训练时机架中位功耗到额定 136kW/架的 86%）。

**成本是这次最实在的数字**，但也要看清它是官方自测的 cost-per-task：

| 任务 | Grok 5 Beta | 对比模型 |
|:---|:---|:---|
| CodeBench 4.1 | $4.27 | Opus 5.6 $15.62 |
| AA Briefcase | $7.93 | GPT-6.3 Astra $17.58、Opus 5.6 $22.29、Fable 5.2 $59.95 |
| OfficeQA Pro V2 | $3.13 | Gemini 4 Neon 约 $5、Fable 约 $8 |

官方称部分 benchmark 的成本不到其它前沿模型的一半。定价本身是 $2/M 输入、$6/M 输出、$0.2/M 缓存；beta 期 API 5 折并给更高用量上限，beta 之后 1M 长上下文按标准价的 3 倍计费。推理侧，自研引擎（纯 CUDA + inline PTX）让每 GPU token 吞吐做到 Grok 4.7 的 5 倍；prefix cache 跨 GPU、DRAM、NVMe，官方原话是 **「so long agentic sessions reuse context」**。RL 侧重写了 RL 栈，用 VM 快照支持可恢复的 agentic rollout，数千万次 rollout、单条可达百万 token，环境里放了 SpaceX 和特斯拉 20+ 能力团队的真实工程问题。

这些数字里，和「工程团队」关系最大的其实不是分数，是那句 prefix cache 的官方原话——它直接承认了 Agent 的账单大头是长会话的上下文复用。这一点我在自己的账本上见过同样的形状。

## 二、三个演示：各自证明了什么，没证明什么

### 1. Rauch 的实时可视化：单 prompt 的工程交付质量

Vercel CEO Guillermo Rauch 的原始帖是这么说的：让 Grok 5 对 Vercel AI Gateway 的数据集做 token 分布实时可视化，产出 「highly optimal WebGL code with no libraries or frameworks」，并且按沙粒落地数量实时合成沙声（[原帖](https://x.com/rauchg/status/2138758428969615707)，雷达抓取时 986 赞）。无库无框架、实时音频合成、还要有视觉设计感，这是一个懂行的人拿一个真实数据集做的单任务交付。

- **证明了**：给一个清晰、单一、可当场验收的任务，模型的编码与工程交付质量已经到了「专业前端直接拿去用」的水平线。
- **没证明**：需求会变、要多人协作、要长期维护的系统。它是一次性任务，不是团队。

### 2. 旧金山赛车游戏：多 Agent 编排

DogeDesigner 的帖子说，Grok 5 把整个旧金山重建成可玩的 3D 赛车游戏，真实街道包含 Lombard Street，**350+ 个 AI Agent 参与**（**这个数字只有 DogeDesigner 单源，未见官方数字佐证**），可开带火箭推进器的 Tesla Roadster，试玩地址在 [sf-racing-sigma.vercel.app](https://sf-racing-sigma.vercel.app)（[原帖](https://x.com/cb_doge/status/2138745597108822213)；雷达抓到时 1.6K 赞，1 日下午已涨到 2.2K 赞 / 255 转）。其中「11,000 家商户位置」得到了 [Emilio 的独立证实](https://x.com/EmilioSchwaiger/status/2138744208332554606)，[niccruzpatane 的合集帖](https://x.com/niccruzpatane/status/2138746763661946956) 还补充说另有超过 45,000 栋曼哈顿建筑由照片、lidar、城市数据重建，交通遵守信号灯。

我本机访问试玩链接时超时，**没亲自试玩过**——所以我对「可玩」的判断只到「有第三方愿意打开并转发」这一层。

Musk 本人元旦当天回了帖：「This has banger game potential. We will keep working on it, make it multiplayer and all the NPCs will be like talking to real people! There will also be a lot of humor in the style of Mike Judge's Silicon Valley. Community feedback and additions are most welcome.」（[回帖](https://x.com/elonmusk/status/2138791546082505005)）连他自己都说下一步要做 multiplayer、要做 NPC——说明现在还是 demo。

还有一个冷静素材：刷屏的视频里混着概念视频，有发布者自己在帖子里注明 「AI-generated concept video. No actual gameplay footage.」（原帖自述，未附链接）。**可玩 demo 和概念视频是两种东西**，评估时不能混进同一个分母。

- **证明了**：多 Agent 的分解、并行、验收足以撑起一个 3D 城市游戏的内容量级——商户、街道、建筑、交通信号都在。
- **没证明**：350+ 是单源数字；代码质量、缺陷、验收标准、编排成本都没有公开；「可玩」不等于「可维护」。

### 3. xQc 直播里的一句 prompt：从想法到可玩产品的速度

主播 xQc 和 lauren（@poteto）的直播片段里，Taitdoe 的原帖写 「This was built in on 1 prompt with Grok 5」，poteto 转发时配文「One Prompt Man」（[原帖](https://x.com/poteto/status/2138823874665988118)，4,027 赞 / 133 转）。

同一个旧金山街头赛车 prompt 的成本对比也有人晒了：Grok 5 花 $1、2 分钟，Gemini 4 Neon 花 $58、35 分钟（**单源，归因 @0xmurasame**，[原帖](https://x.com/0xmurasame/status/2138832892507685266)；其余模型数字被截断，这里不写）。

- **证明了**：从一句 prompt 到「直播里能玩的东西」，时间被压缩到一场直播的时长；单次任务的成本可能落到个位数美元量级（单个第三方样本，不是定价承诺）。
- **没证明**：可长期运营的产品。上线的生产、付费、维护，和「直播里做出来」是两件事。

## 三、差的是什么：从 prompt 到交付的四层栈

把三个演示和我的账本摆在一起，从「聊天模型」到「工程团队」之间其实是四层，模型层只是最底下一层：

```text
                 一句 prompt
                      │
   ┌──────────────────▼───────────────────┐
   │ 上下文层   长会话复用 · 项目记忆        │  ← 我账本里 99.5% 的 token 花在这
   ├──────────────────────────────────────┤
   │ 成本层     路由 · 缓存 · 按任务计价     │  ← cost-per-task 之外还有一本账
   ├──────────────────────────────────────┤
   │ 编排层     分解 · 并行 · 验收 · 例外    │  ← 350+ agents 与带 Bot 五动作
   ├──────────────────────────────────────┤
   │ 模型层     单 prompt 的交付质量        │  ← 三个演示里唯一由模型给出的那层
   └──────────────────┬───────────────────┘
                      │
                  可玩的产品
# generated by hugo AI
```

### 编排：350 个 Agent 中间的规则是谁写的

演示里没讲 350+ 个 Agent 怎么分工、接口谁定、验收谁做。但从我自己的流水线看，这层恰好是「带 Bot 五动作」：**定 spec、划授权边界、定交付标准、做验收、处理例外**。模型能写出 WebGL，不会替你决定谁负责验收，也不会替你定义「这一步算完成」。这层规则写不出来，350 个 Agent 只是 350 个各自理解需求的实习生。

### 成本：cost-per-task 之外，还有你的账本

官方 cost-per-task 是官方口径，且只算模型 token，不算编排失败的重试和人工验收的时间。我 [元旦那天的账本](https://hugozhu.site/post/2027/488-ai-native-token-cost/)是这么写的：过去 7 天 16.0 亿 token、26,571 次请求、275.90 元，日均 2.28 亿 token、39.4 元，混合单价 0.17 元/百万 token。其中最扎眼的一条是：**旗舰模型用了不到两成 token，却花掉约七成的钱**；如果所有请求都走旗舰，同样的工作量会贵 100–300 倍。还有，输入比输出是 15.92 亿比 759 万，输出不到 0.5%——**账单里 99.5% 的 token 是上下文重复计费**。OpenRouter 的《State of AI 2026》也显示，Agent 消耗的 token 占比从 19% 涨到 79%，平均每个 Agent 请求带 8.6 万 token。

这正好解释了为什么 Grok 5 的 prefix cache 原话值得看：长会话复用不是锦上添花，是账单本身。但「省了多少钱」只有在你自己记了成本账之后才是可验证的命题；否则它只是感觉。

### 上下文：一次性演示证明不了长会话

Rauch 的 demo 是一次性任务，350+ agents 的赛车是多人并行搭起来的城市，两个场景都没展示「同一个会话跑几百轮还能复用上下文」。官方说 prefix cache 跨 GPU / DRAM / NVMe，长上下文 1M 在 beta 后按 3 倍标准价收费——这恰好说明长会话复用是个要算钱的产品决策：便宜的地方在于缓存，贵的地方在于你要为 1M 付 3 倍。

## 四、最强反方：模型自己会规划了，还需要你组织吗？

最聪明的读者会这么反驳：三个演示里，模型已经能自己分解、自己写、自己合成，你说的「编排」迟早被模型吞掉；而且 cost-per-task 摆在那，成本也不再是问题，买最强的模型就完了。

我回三条：

第一，三个演示里没有一个是「零编排」。一句 prompt 只是触发入口，Agent 之间的任务划分、接口约束、验收标准不会凭空消失——它们要么由模型在一次 rollout 里生成（那就得靠 RL 环境把规范内化，官方说的 SpaceX/Tesla 团队真实工程问题正是干这个的），要么由人提前写好。无论哪种，**「验收标准由谁定义」这件事没有消失**，只是换了个位置。

第二，模型越强，组织越值钱。模型能力是租来的、同质化的，你租得到的别人也租得到。模型越强，它越能忠实执行你给的 spec，也越能放大你 spec 里的含糊——职责说不清，强模型只会更高效地做错事。这不是新话，我在 #482 里就写过，这次三个演示只是又给了它一份样本。

第三，演示的主角本身就是「能验收的高级用户」。Vercel CEO 当场就能判断 WebGL 够不够好，头部主播有整支直播团队接住效果；而且连 Musk 都说还要加 multiplayer、还要改 NPC。把他们的成功直接推到普通组织，是最常见的选型错误。

## 五、对照我的 Orca 数字员工流水线

我每天让一支 Bot 队伍跑博客流水线，带 Bot 五动作对照三个演示是这样：

| 带 Bot 五动作 | 350+ Agent 赛车演示里 | 我的博客流水线里 |
|:---|:---|:---|
| 定 spec | 未公开 | 写下任务的标题、立意、证据包、禁写清单 |
| 划授权边界 | 未公开 | 只读/低风险任务直接派；写文件、发第三方、对外发布才预览确认 |
| 定交付标准 | 未公开 | 自评 ≥18 分 + 机械检查 + 头图规格 |
| 做验收 | Musk 回帖还在说要继续改 | 我回「发布」两个字才 commit |
| 处理例外 | 未公开 | 发布 404 重试、push 被拒走兜底 |

演示里空着的四格「未公开」，就是我流水线里最花时间的四格。这不是说他们的做法不对，而是说：**公开的 demo 只给你看编排的产出，不给你看编排的成本单**。

再对一遍三本账（来自 #475 的定义：缺陷账、验收账、成本账）：

- **缺陷账**：每次运行结束后把缺陷记成 issue，分 P0/P1/P2。赛车演示的缺陷记在哪？没公开。
- **验收账**：每条优化写成第三方可验证的标准。演示的验收标准是「能开起来」还是「能长期维护」？Musk 的回帖说明还在第一档。
- **成本账**：每次运行对一次账，每个 session 的 token、耗时、轮数加账单。官方给了 cost-per-task，但 350 个 Agent 的编排成本、失败重试、人工验收时间，没有一本公开的账。

#475 里那一次端到端：08:30 handoff，08:33 派单到 dev4，08:49 草稿完成（195 行），09:01 我回「发布」两个字，09:02 commit。整个过程我被中断了三次（09:01、09:54、10:05），最贵的不是 token，是每一次恢复上下文的注意力。这也是为什么看「350 个 Agent 一起造游戏」时，我第一反应不是「模型好强」，而是「谁在验收、谁在付钱、谁在兜底」。

所以这个 swarm 演示：**证明了**「一句 prompt + 多 Agent」在「可玩 demo」这一档验收标准上可行，内容量级到了 3D 城市；**没证明** 可维护（缺陷账）、可计费（成本账）、可验收（验收账）。另外两个坑也要记住：概念视频不是可玩 demo；厂商内部 benchmark（SpaceX/Tesla 那组）不是第三方复核；单源数字（350+）不能当采购依据。

## 六、收尾：给管理者和工程师的自查清单

**给管理者（选型与多 Agent 协作 ROI）：**

1. 你选的 benchmark，和你的任务是同一类吗？你的「真实工程测试」是自己写的，还是厂商的 SpaceX/Tesla 内部集？
2. 你的成本单是按「一次任务」记的，还是按「百万 token」记的？官方 cost-per-task 和你的实际账单口径差在哪？
3. 你的编排层写在纸上还是只在脑子里？350 个 Agent 的验收标准，你写得出吗？
4. 换一个更强的模型，是让队伍更快，还是让你的 spec 含糊被放大得更快？

**给工程师：**

1. 同一个 prompt 拿三个模型各跑一次，记下时间和钱，别只看分数。
2. 长会话的上下文复用你测了吗？缓存命中率和长上下文定价档位要一起算。
3. 把「可玩」和「可维护」分成两条验收标准，别用前者给后者背书。
4. 单源数字别写进选型报告；概念视频别混进可玩 demo。

回到标题的问题：从聊天模型到工程团队，差的不是分数表上那几十分的差距，是模型之外的三层——编排、成本、上下文。**三个演示里真正稀奇的，不是 350 个 Agent，而是一个 prompt 就能启动一次交付的时代开始了；当生成变便宜，真正稀缺的是能把 spec、边界、验收标准写清楚的人。** 说得清的人，手里是一支团队；说不清的人，Bot 再多，用起来就是一堆玩具。

你的团队用多 Agent 跑过最长的任务是什么？cost-per-task 记下来了吗？欢迎留言讨论。

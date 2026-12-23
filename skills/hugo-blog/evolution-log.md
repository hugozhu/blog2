# Evolution Log — hugo-blog-agent

记录每次使用后的规则提炼、反模式发现和结构优化。

---

## 2026-11-17: #452 观点升级（外部挑战 → 最小化修正）+ more 位置规则固化

两份对 #452 的挑战（会话内红队 + 外部架构师视角），用户要求「最小化修正」：不推翻原文，把战略命题提高一层。净增 26 行（+44/−18），六节结构、交叉引用、表格、配图全保留。

**有效的动作：**
- 核心论断从「形状不变，只换执行者」升级为三步递进（换执行者 → 重构工作流 → 重构组织），原句保留为「我最初说过、后来修正了自己」的自我迭代——比直接删掉更有说服力，符合 Epistemic Honesty
- 用作者自己的承诺跟进案例做反例（「脑子记」「周会逐项过问」两步消失），不引外部假设案例
- 次要论点各以 1–2 段插入对应章节（组织激励 / 事实→经验→能力 / FDE 编译成 Agent / 运行时治理 + Outcome Economics / 底表依赖倒置），不新增章节、不改编号
- 「判断力再生产断裂」这条刻意不收——会破坏主线，适合单独成篇

**新规则（用户拍板）：**
- `<!--more-->` 统一放在头图正后方（摘要 = 开头钩子 + 头图），不放在论点句后、也不放在正文信息图后。已写入 SKILL.md「Structure → <!--more--> Placement (STRICT)」+ 三种结构大纲 + Pitfalls + 插图步骤。#451/#452 已按此调整
- 用户在 Zed 里同步手改文件：编辑前先重读当前状态；edit 报「already in the file」时不要重复改，顺手清理多余空行

---

## 2026-11-17: #451 AI 重塑企业工作流（演讲稿 → Mode D 扩写）

用户给完整演讲稿（11-17 EC 会议），明确要求「不要大改」。按 Mode D 执行：六节结构、全部金句逐字保留，只加连接 prose、4 处交叉引用（#450/#444/#447+#445/#443）、1 张 ASCII 执行者替换图、1 张传统咨询 vs FDE 对照表。

**有效的动作：**
- 演讲稿转博客的先例对齐 #443（曾鸣公开课整理稿）：编辑性引子交代演讲出处 + 真实实验 grounding，金句用 blockquote/加粗保留原话
- Adversarial Pass 抓到「形状不变」的最强反方（Agent-native 流程会压缩步骤）→ 只补一句骨架粒度澄清（概念澄清，不加新论点），符合「不要大改」约束
- hook 补一个真实冲突细节（台账替我记承诺、到期主动提醒，源自 #444 已发布机制），不编新案例

**新反模式 / 环境教训：**
- `image_generate` 默认 provider 凭证失效（Invalid credential）且 skill 写的 Gemini 代理（192.168.1.1:4000）在本机不可达、无 hermes 时：**用 Pillow 程序化绘制同风格 banner 是可靠 fallback**——Claude 暖色扁平 + Hiragino Sans GB W6/W3 中文渲染零乱码，几何信息图比 AI 生图更可控。脚本模式：2x 画布（2752×1536）→ LANCZOS 缩到 1376 宽 → PNG <1MB + 800px JPG q85 thumb
- litterbox.catbox.moe 返回 `Invalid uploader`（换浏览器 UA 仍失败）→ 预览链接不可用时直接在会话内展示 banner，不死重试

**评分：** hook 5 / insight 4 / framework 5 / technical 4 = 18 → publish 档（opinion 型，technical 评工程具体性而非可运行代码）

**发布验证教训：**
- 本仓库 hugozhu.site 走 **Tencent EdgeOne Pages** 分支（非 GitHub Pages）：历史成功耗时 241-440s，skill 写的「等 ~90s」不够。3 次 URL 检查预算耗尽后不要盲重试——改查 Actions API（runs → jobs → steps）定位部署分支进度，等 deploy job success 后再验一次 URL
- 本机 blog2 remote 是 HTTPS + credential helper，skill 的 `id_ed25519` SSH 条款不适用；远端常有另一台机器的新提交，push 被 reject 时 `pull --rebase` 后重推

---

## 2026-10-28: #445 企业上下文编译器（已发布稿 → 优化重写）

原稿是抽象类比开头、无 `<!--more-->`、无反方、与 #439 / #444 部分重复。

**有效的优化动作：**
- 开头换成系列前文的真实 ❌（「今天弄好」），并接住 #444 结尾留下的开放问题，单案例贯穿全文
- 类比当真：把编译器各阶段做成对照表，第三列写同一案例在这一步变成什么——类比从修辞变成框架
- 新增「类比在哪里不成立」：每个不成立点对应一条设计约束，这是全文最强的 insight
- 增量写法：只写相对旧文的新增（链接 / 组织尺度），旧文已讲的流水线、长窗口反方只引用不重复
- 组织尺度未实测的部分显式标注「推测」，查不到出处的量级断言改为观点表述

**确认的模式：**
- 修订已发布稿要重打保护戳：`sha256` = front matter 结束 `---\n` 之后正文的 sha256

---

## 2026-08-26: #369 组织的损失函数（观点稿 → 达标稿）

用户自带锋利观点草稿（朋友讨论整理），按草稿扩写 + 补强达标。

**有效的补强动作：**
- 草稿第三节「试错系统」纯抽象 → 补 Booking.com 实验文化锚点（标注「公开报道」，不带不可溯源数字）
- 「可微」隐喻没落地 → 结论处展开为「可度量、可归因」并回扣三缺陷的反转（可分解/可验证/可归因）
- 论点说「写成损失函数」但没展示形态 → 加 `OrgLossFunction` dataclass + `run_trial` 最小内核，代码实测三用例（有效/无效/超预算）
- framework 维度缺命名 → 「损失函数闭环」四阶段命名 + 两个迁移示例（客服响应、库存周转）证明可复用
- insight 维度补「为什么组织选择许愿」的激励结构洞察（许愿是最便宜的管理动作）

**确认的模式：**
- 用户草稿自带案例（导购执行率/时差）优先保留原样，只补论证不碰案例
- 草稿的锋利金句（「老板的祈祷文」「死得越快」）全部保留进正文

---

## v3.4.0 — 2026-05-29: 流程 / 结构改进

把单向流水线改造成带回路的迭代系统，新增旧文去重，并把篇幅标准从行数代理改为论证驱动。

**Pipeline 改为回路（不再是一条道走到底）：**
- Evaluator 新增 **Revision Loop**：reject (<13) 回到 Argument Map 重想 claim/反方/证据再重写；revise (13-17) 修复后**重跑 adversarial pass + 重新打分**；循环直到 ≥18 或判定选题不成立
- 两轮重写仍 <13 → 说明 claim 本身有问题，换角度或放弃并告知用户
- 旧「Auto Improvement Rules」升级并入回路；修正其中「strengthen contrarian thinking」（与 v3.3.0 新 insight 标准矛盾）→ 改为「让洞见更站得住脚：补证据 + 回应最强反方」
- Pipeline 总览加 ASCII 回路图说明

**Style Compiler 新增 Originality vs Corpus（旧文去重，强制）：**
- Cross-Reference 搜出相关旧文后多一步自我去重，规避 self-plagiarism
- 高度相关旧文已讲过该主张 → 换新角度或只写增量（「在 X 文基础上更进一步」）
- 每篇必须能回答「相对已发布所有文章，这篇新增了什么」，答不上就别写

**Length Guide 从行数代理改为论证驱动：**
- 篇幅由论证决定不由行数决定，唯一标准是「讲透所需，多一句废话都不要」
- 删除测试：每段问「删掉它论证会变弱吗」，不会就删
- 原 60-170 / 800-1300 行数降级为事后描述性参考，不再是写作目标

**Lesson**: 单向流水线把「评估」当终点，导致烂论证靠打补丁过关；行数目标激励注水；只引用不去重导致越写越重复自己。回路 + 去重 + 论证驱动篇幅，三者共同把质量门从「格式达标」抬到「论证达标且不重复」。

---

## v3.3.0 — 2026-05-29: 思考质量内核增强

把 skill 从「写作模板」往「思考系统」推进，新增论证严谨性、反方预判、事实核查、认知诚实四道护栏，并修正会激励「为反而反」和「假框架」的评分导向。

**Planner 新增 Argument Map（强制，动笔前完成）：**
- 写正文前必须先产出论证骨架：claim / why_nonobvious / evidence / counter(steelman) / rebuttal / implication
- claim 必须是可被反驳的命题，counter 必须是 steelman（最强反方而非稻草人）
- 证据不足时触发 web research 或要求用户提供真实案例

**Style Compiler — Framework 从配额改为奖励（修复假框架激励）：**
- 原「MANDATORY for opinion/hybrid」要求每篇都有命名框架，与 `fake_framework` 反模式自相矛盾
- 改为：只有结构确实可复用时才提炼并命名；判断标准「读者能拿这框架解决我没写到的问题吗」
- 结构不足时不硬凑命名，靠逻辑递进取胜

**Style Compiler — 新增 Epistemic Honesty（认知诚实）：**
- 区分「事实/观点/推测」三种断言的用词
- 具体数字必须可溯源，否则降级为定性表述或标注估算
- 不过度声称，给出适用边界；诚实标注不确定性

**Evaluator — 新增 Adversarial Pass + Fact-Check（评分前强制）：**
- 红队视角主动找毛病：最弱论点、最套话段落、无证据断言、案例真实性
- 编造数字 / 查无实据引用 / 张冠李戴案例 → 直接 reject 重写
- 解决自评虚高问题：先证伪再打分

**Evaluator — 重写 insight 与 framework 评分标准：**
- insight：满分要求「非显而易见 + 站得住脚 + 回应最强反方」；为反而反（contrarian-for-its-own-sake）扣到 2 分
- framework：加注「框架是奖励不是配额」，本不需要框架的文章改评论证结构清晰度，空壳框架扣分

**Pipeline 总览同步更新**（step 1 加 Argument Map，step 5 加 adversarial pass + fact-check）。

**Lesson**: 之前 skill 重排版机械规则、轻论证质量；insight 只奖励反直觉、framework 强制命名，都会把 AI 推向「正确的废话」和「唬人的空壳」。真正的思考质量来自：先有可被反驳的主张和最强反方的回应，再写；写完先证伪再打分。

---

## v3.2.1 — 2026-05-29: 一致性修复

修复三处自相矛盾 / 脱节问题（不改动仓库路径与 Gemini 尺寸说明）。

**版本号对齐：**
- frontmatter `version` 从 `3.1.0` 提升到 `3.2.1`，此前一直落后于 v3.2.0 配图风格大改的实际状态

**GoAT 状态与日志对齐：**
- 现状澄清：当前 `SKILL.md` Visual Elements 部分将 ` ```goat ` 标记为 **FORBIDDEN**，原因是主题无法可靠渲染 GoAT，一律改用 ` ```text `
- v2.3.0 曾把 GoAT 提升为首选并「移除 FORBIDDEN 标记」，但后续又回退为 FORBIDDEN **却未记录日志**，导致日志与 SKILL.md 脱节
- 本条正式登记该回退：**GoAT = FORBIDDEN，ASCII ` ```text ` 为流程图/架构图首选**，v2.3.0 的提升决定作废

**评分边界空洞修复：**
- Evaluator Decision 原为 `publish ≥18 / revise 14-17 / reject <13`，13 分既不属于 reject 也不属于 revise，落在缝里
- 修正为 `revise: 13-17`，使三档区间连续且无空洞（reject <13 / revise 13-17 / publish ≥18）

---

## v3.2.0 — 2026-05-26: Illustration Style Overhaul

**Trigger**: User rejected dark/cyberpunk/futuristic illustration style. Requested Claude-style warm flat design.

**Changes**:
- Replaced all 「未来感、深色背景、蓝紫色光效、电影级 UI」 style keywords with 「极简扁平化、奶油色背景、赤陶橙色、暖棕色、温暖克制」
- Replaced 漫画分镜 (manga panel) style preference with Claude-style warm flat design
- Updated Blog Illustration Style Preferences section with full Claude-style prompt template (flowchart + three-zone narrative)
- Updated `references/blog-banner-prompts.md` — replaced English cinematic prompts with Chinese flat design prompts
- Updated negative constraints: 「不要卡通人物、不要深色背景、不要赛博朋克、不要 3D 效果、不要阴影」
- Added specific color palette with hex values: cream #FAF7F2, terracotta #CC785C

**Lesson**: User prefers clean, warm, readable illustrations over flashy dark-tech aesthetics. The illustration should serve the content (show the flow/diagram clearly) not be a standalone art piece.

---

## v3.1.0 — 2026-05-26 (内联外部 skill 依赖)

将原本 optional 引用的两个 skill 内容完整内联进 SKILL.md，使本 skill 完全自包含。

**内联 `chinese-markdown-typography`：**
- 完整 5 条排版规则（CJK/EN spacing, 中文引号, 标点间距, 列表 bold, blockquote bold）
- 内联 `fix_chinese_markdown(content)` Python 函数（per-line 处理、跳过 frontmatter 和 code fence）
- 完整 Typography Pitfalls 列表（特别强调禁用 `[^*\s]` 负向字符类）

**内联 `ai-image-generation`：**
- Gemini provider 完整规格（size 约束表、2048×2048 强制返回的坑）
- Wan2.7 fallback provider 规则（square 优先、纯英文 prompt、≤2 句话、retry 策略）
- Provider 切换命令（`hermes config set`）
- Litterbox/transfer.sh/0x0.st 临时分享对比表
- DingTalk MEDIA: 发送语法
- 完整 Image Pitfalls 列表

**新增 `scripts/crop-to-ratio.py`：**
- 从 ai-image-generation skill 复制
- 支持 landscape/portrait/ultrawide/banner 四种 ratio
- 中心裁剪 Gemini 2048×2048 输出到目标比例

**清理：**
- `related_skills` 改为 `[]`
- 移除所有 "optionally load X skill" 引用
- 顶部 When to use 加上 "self-contained" 声明
- description 强调 inlines + no external skills required

---

## v3.0.0 — 2026-05-26 (合并 hugo-blog2)

将 `~/.hermes/skills/productivity/hugo-blog2` 内容合并进本 skill，hugo-blog2 保留不动。

**新增章节：**
- Repository（仓库路径、SSH key、deploy 方式）
- Case Study Patterns（Single-Case-Thread-Through 原则 + Scope Matching 表）
- Auto-Illustration（强制步骤 [4]，Gemini 16:9 裁剪流程）
- Mode C: Conversation-as-Draft（实时设计对话 → 博客）
- Mode D: User-Provided Outline Expansion（用户提供大纲 → 扩展）
- Mode E: Research-Driven Outline-First（话题 + 角度 → 调研 → 写作）
- Images 章节（缩略图 + click-to-enlarge 模式）
- Pitfalls（汇总跨场景的踩坑记录）

**Pipeline 升级：**
- 5 步 → 6 步（插入 Illustration 作为强制步骤 [4]）
- Publisher 从简单 git 命令扩展为完整发布工作流（含 typography fix + 用户确认）

**新增 references/（3 个文件，从 hugo-blog2 复制）：**
- `case-study-templates.md`
- `long-horizon-agent-case-studies.md`
- `blog-banner-prompts.md`

**保留并强化：**
- 原 5 阶段 Pipeline 框架不变（Planner/Style Compiler/Generator/Evaluator/Publisher）
- 原 Evaluator rubric 完整保留
- 原 Markdown Formatting Rules 完整保留
- 原 Anti-Patterns 扩展（加入 case study scope mismatch、generic 假设场景）

---

## v2.4.0 — 2026-05-07

**Title & Subtitle 双引号禁用：**
- `title` 和 `subtitle` 字段值内部不允许出现双引号 `"`，否则破坏 YAML 解析和 Hugo 渲染
- 改用中文标点（「」、《》、：）或重写句子规避
- 原 Subtitle Rule 升级为 Title & Subtitle Rule，覆盖两个字段

---

## v2.3.0 — 2026-04-14

**GoAT diagrams 替代 ASCII 作为首选：**
- Hugo 0.108+ 原生支持 GoAT 渲染器（```goat 代码块自动转为 SVG）
- 将 GoAT 提升为流程图/架构图的首选格式，ASCII text 降级为 fallback
- SKILL.md 中 Visual Elements 部分更新：GoAT preferred, ASCII fallback
- 移除 GoAT 的 FORBIDDEN 标记

---

## v2.2.0 — 2026-04-14

**Visual Elements 精确化：**
- ASCII 流程图使用 ` ```text ` 代码块（不是 ` ```goat `，主题不支持 GoAT shortcode）
- ASCII 使用 box-drawing 字符 (┌─┐│└┘) 构建框线和箭头
- Mermaid 仅在需要交互式渲染时使用，主题是内置支持的
- 在 SKILL.md 中明确标注 GoAT 语法为 FORBIDDEN

---

## v2.1.0 — 2026-04-13 (全面优化)

**与 memory 对齐：**
- 新增 Visual Elements 规范（ASCII 架构图/mermaid/对比表格）
- 新增 Python 代码风格（type hints, dataclasses, docstrings）
- 新增 Length Guide（短文 60-170 行 / 长文 800-1300+ 行）
- 新增 Tags Format（英文、连字符、3-6 个）
- 新增 File Naming & ID（顺序编号、slug 规则）
- 新增 Ending 规范（技术总结/升维问题 + 评论引导）

**Evaluator 升级：**
- 评分从抽象维度改为具体 0-5 分 rubric，每个分数有明确描述
- 可操作：3 分和 5 分的区别一目了然

**Anti-Patterns 修复：**
- 移除 「AI-generated markers」，新增明确的 Code Block Requirement

---

## v2.0.0 — 2026-04-13 (初始版本)

- 统一 5 阶段 Pipeline: Planner → Style Compiler → Generator → Evaluator → Publisher
- 新增 Code Block Requirement: 所有代码块必须以 `# generated by AI` 结尾
- 移除原 Anti-Patterns 中的 「AI-generated markers」（与 memory 冲突）

---

_后续使用本 skill 后，请在此文件顶部追加变更记录。_

## 2026-12-07 — #458 纳德拉第二前沿审计（hybrid，审计型）

**强模式：**
- 「外部新框架 × 自有系统实测审计」是低重复风险选题：框架是别人的（纳德拉 12-06 新文），增量是首次公开的实测数据 + 两个新区分（gate≠router、能过≠常过）。与 438/393/327 高度相邻时，用「补推论/补操作化定义/补动态视角」明确增量边界，避免 self-plagiarism
- 审计型文章的可复用骨架：不及格报告开场（真实丑数字）→ 框架压缩 → 单案例贯穿五步 → 汇总表（判定+一句话证据）→ steelman 专节 → 三个可执行动作
- 诚实标注反而加分：n=1 偏差、M11 未校准、「证据不足」判定、「我判断」措辞，都写进正文

**环境教训（复验）：**
- generate_image 默认 provider 仍 Invalid credential；Pillow 程序化 banner 二次验证可靠（Hiragino Sans GB index=1 为 W6）。注意 CJK 小字标签与相邻节点的水平重叠：先算文字宽度再定中心 x
- litterbox 本次返回 500（上次 Invalid uploader）→ 会话内展示 banner，不死重试

**评分：** hook 5 / insight 4 / framework 5 / technical 4 = 18 → publish 档

## 2026-12-07（二）— #458 原地升级：审计稿 → 企业 Agent 生产体系战略稿

**强模式：**
- 用户给出整篇升级表达时，**原地更新同 URL**（换 title 不换 slug），避免与已发布稿自我重复；旧头图降为正文插图保留资产
- 战略稿的相邻旧文必须显式划界：456（AI 中台）在 §3 收敛为三体系、454（AI Workforce）在 §8 补平台侧路径——升级稿最容易撞的是战略类旧文，不是案例类
- 用户草稿里的示意性精确数字（「成功率只有 60%」）按 fact-check 规则改成无数字表述；「例如」不构成估算标注的豁免
- 总架构图 Pillow 布局验证：分层（入口→三主体→Router→Context）+ 外侧虚线供给回路，避免穿越节点；反馈回路走主体下方空隙

**评分：** hook 5 / insight 4 / framework 5 / technical 4 = 18 → publish 档

<<<<<<< Updated upstream
## 2026-12-12 — #461 Orca bots/automations 机制拆解（hybrid，机制说明书型）

**强模式：**
- 「读本机产品的 CLI 帮助与包内源码」是一手研究源：钩子用真实只读命令的反直觉输出（`orca bot list` → `No bots.`），每个机制配「帮助文本/建表语句原文引用块 + 我的解读」，证据全部可溯源；凡运行时序类推断显式标注
- 三层契约式框架比硬命名模型稳：身份/触发/台账各用一句话回答一个问题（以谁的名义做 / 什么时候值得醒 / 做完算不算数），可迁移性靠结尾「三问验收清单」落地，不靠标签
- steelman 直接引用作者自己旧文的立场（455「上下文决定主动性」），rebuttal 给分工而非硬顶（上下文决定上限，机制决定下限）

**Anti-Patterns 新增：**
- 修辞滑步：把字面空状态输出（`No bots.`）直接当哲学结论。修正法：先承认字面含义（「字面上只是说我一个都没建」），再引申
- 枚举类事实必须数全：第一版漏了 gmail/calendar 两个事件来源；「定期」「到点自动回来」这类运行时行为无证据时，降级为状态描述或标注推断

**环境教训：**
- gemini 图像模型在自托管 LiteLLM 上只有 `/v1/images/generations` 可用；chat/completions 一返回图片就 500（litellm `convert_dict_to_response_object` 崩）。size 必须传 `1280x896`，实际返回 2400×1792（4:3）
- 4:3 → 16:9 用背景色补边（pad），不要中心裁剪：信息图标题在顶、结论在底，中心裁剪必切文字
- SKILL.md 正文里代理地址 `192.168.1.1:4000` 已过时，实际为 `192.168.1.10:4000`（待修）；OpenCode `generate_image` 的 image model 列表不含 gemini（仅 seedream/grok），需直连代理
- litterbox 连续三次 500 → 不死重试，本地展示 banner

**评分：** hook 5 / insight 5 / framework 5 / technical 5 = 20 → publish 档

## 2026-12-13 — #462 Dynamic Workspace Delivery（hybrid，架构决策型，Mode D 用户全稿）

**强模式：**
- 用户给出完整收敛稿时，agent 增量在三处而不动论证结构：Hook 场景化（把稿内自带的 A/B/C 三任务变成开头场景 + 后果推演，不编造事件）、steelman 补节（§4.3 正面回应「不就是 K8s+RBAC」）、原则落成可运行代码（§4.1 权限交集函数）
- 相邻旧文定位增量：143 也是「五层架构」但 Workspace 是状态层；在 §5 显式写「在那篇基础上往前走的一步」，把去重风险转成系列引用；交叉引用控制在 4 处（455/106/143/300）
- 安全原则写成交集函数并验证语义（组织否决 → 空集），比纯 prose 更有说服力；technical 4→5 靠这一处

**环境教训：**
- 4:3→16:9 第三条路线（优于 pad 和中心裁剪）：重生时 prompt 强制「内容集中垂直中部 65% 带状、上下纯空白边距」，再用行均值色差测色带边界、沿带精确裁切（inset 12px 避接缝行）；成品无缝且内容保持全宽密度。pad 会缩小内容，中心裁剪必切标题/结论
- 代理 192.168.1.10:4000 的 images/generations 返回 OSS URL 而非 b64_json（与 461 记录不同），下载脚本需兼容两种；size 传 1376x768 会 400，aspect_ratio 参数被忽略
- litterbox 连续 500（累计第四次）→ 本地展示 banner 为默认动作，不死重试

**评分：** hook 5 / insight 5 / framework 5 / technical 5 = 20 → publish 档

## 2026-12-15 — #463 续篇扩充（用户长反馈 → 第三个核心观点，Mode D 增量整合）

**强模式：**
- 用户反馈是观点升级而非措辞微调：「任务经济学（C_agent ≤ 1/3 × C_human）+ 双速创新（Capability Commercialization / Capability Foresight）」从补充意见升为核心章节，全文由七节重排为八节；原「飞轮」独立节降级为 §4 的 ### 小节，给新核心章节让位
- 新章节找旧文锚点接地：1/3 门槛接 #393（两份成本单 = C_agent 与 C_human 对比的前置论证），「不要卖模型能力，要卖任务结果」接 #296（模型商品化）——新观点挂进语料库既有认知网络，同时完成自我去重
- 数字门槛的认知诚实标注：显式写「1/3 是经验门槛，不是物理定律」+ 四个留余量方向，避免伪精确；「便宜 10% vs 1/3」用对比讲清门槛的商业含义
- 同文两组「二」的命名消歧：开发侧保留「两大范式」，创新侧用「两种机制 + Track A/B」，避免范式一词过载

**环境教训：**
- 当天已发布文章的修订保守处理：title/slug/头图/#459 互链全部不动（不破坏 URL 和已分享链接）；用户大纲里的新标题《Agent 产品价值验证 Loop：从 AI Coding 到 AI Native Product Development》与现有 title+subtitle 渲染结果基本等价，是否改 title 留用户拍板

**评分：** hook 5 / insight 5 / framework 5 / technical 4 = 19 → publish 档（technical 沿用原 ValidationTask 代码，无新增实现）

## 2026-12-15 博客 #464 微信小钉 Orca Bot 实操
- 本机博客仓库以 ~/Projects/hugozhu/blog2 为准；Orca workspace 的 blog2 副本（/Users/hugozhu/orca/workspaces/blog2/blog2）已废弃并移除，以后不要再往那边写
- 实操型 hybrid：用「四道闸门」（触发/感知/动作/记忆）串真实案例，代码/脚本/prompt 引用全部来自 dev4-macmini 上的真实配置与日志
- 数据必须标明口径：24h 指标含 cache read，注明「含 input/output/reasoning/cache read」和成本边界
- 已发生的坑才写「事故」，未确认发生过的只说「风险」；避免编造「第一版失败」叙事
- 评分：hook 5 / insight 5 / framework 5 / technical 5 = 20 → publish 档

## 2026-12-15 — #463 就地重写为公众号版（Mode W + Mode D，用户给收敛稿）

**强模式：**
- **就地重写已发布文章的四件套冻结**：filename / slug / share_img / 头图全部不动，只改 title / subtitle / tags / 正文 → URL 和已经分享出去的 og:image 继续有效。改 title 不破坏 URL（slug 来自文件名），这点比想象中安全
- **砍代码必须补一个「可截图转发的结构化产物」**：公众号版删掉 Python dataclass 后，technical 分会塌。补位手段不是保留代码，而是换一种锚点——本次用「任务规格卡（示例模板）」text 块 + 双速对比表 + 1/3 公式块。管理者转发的是表格和模板，不是代码
- **框架命名要中文化，不是删除**：AI-Driven Development → AI 驱动开发，Track A/B → 第一条线/第二条线。英文命名对管理者受众是负资产，但完全无命名会让 framework 从 5 掉到 4（rubric 明确要求「有命名」）。中文化是同时满足两边的唯一解
- **金句 blockquote 化**：`>` + 加粗独立成块，公众号排版会渲染成引用卡片，是可转发的最小单位。本次 7 处，密度约每节 1-2 条
- **身份焦虑钩子要显式写出来**：「这四个岗位都不会消失，但它们的价值来源变了」——原稿只有角色清单（信息），补上价值来源转移（焦虑）才有「这说的就是我」的转发驱动

**Anti-pattern 命中（自己初稿）：**
- 无源倍数断言：初稿写「一个工程师一天能产出过去一周的代码量」，查不到出处 → 删掉数字，只保留设问里的「十倍」（该量级由前置文 #459 承载）。Fact-Check 规则对 hook 里的修辞性数字同样生效，不能因为「只是开头」就放过
- 重复段落：规格卡注解和下一段都在讲「及时停止是有效产出」→ 合并成一段，把第二处改成回答「便宜试错是否等于该更频繁试错」的反问，避免同义反复

**环境教训（重要，与 SKILL.md 记载冲突）：**
- **SKILL.md 的 Publisher 路径和 SSH key 在本机全部失效**：仓库不在 `/home/hugo/Projects/blog2` 而在 `~/Projects/hugozhu/blog2`；`~/.ssh/id_ed25519` 不存在，本机只有 `id_rsa`，但 `git push origin main` 用默认 key 就能成功——不要照抄 `GIT_SSH_COMMAND="ssh -i .../id_ed25519"`
- **`public/` 没有被 .gitignore 忽略**（`.gitignore` 里那行是注释掉的 `# public`）。跑 `hugo --gc` 做本地验证后，必须 `rm -rf public/ resources/_gen/` 再 `git add`，否则构建产物会污染 git status
- **`sha256` / `ingested` front matter 是入库流水线的源标记，不是内容哈希**：声明值与 whole-file、body-only 两种算法算出的哈希都不符（345 篇文章都有这两个字段）。重写正文时原样保留即可，不要试图「更新」它

**互链收敛口径：** 7 篇 → 3 篇。选法是「1 篇前置（问题篇 #459）+ 1 篇给核心新主张接地（#393 两份成本单 → 1/3 门槛）+ 1 篇给机制接地（#380 Harness RSI → 飞轮）」。每条都在正文语境里承担论证，不做尾部堆链

**代价记录：** 开发者版独有内容从线上消失（`ValidationTask` 代码、Track A/B 英文命名、#446 / #456 / #327 / #308 四条互链），完整保留在 git 历史 `a3ea7b9`，需要时可捞回

**评分：** hook 5 / insight 5 / framework 5 / technical 4 = 19 → publish 档（technical 扣在无可运行代码，为公众号可读性的刻意取舍）

**标题决策：** 博客 title 用用户原稿「Agent 产品的价值验证：从写代码，到经营任务」；另按后台流量规律（朋友圈 40%，T1 100+ 阅读标题均指向普遍痛点/身份焦虑）给出 3 个公众号推送备选，首推「代码快了十倍，产品为什么还是按周迭代」——博客标题与公众号标题分开是 Mode W 明确规则

## 2026-12-16 — #466 目标放大/规则压缩（Mode D + 去重冲突化解 + 出图链路全换）

**强模式：**
- **Mode D 收敛稿与旧文核心主张重叠时，找「区分维度」当增量主轴**：用户稿的「规则要压缩」与 #236 的「Harness 越完善自主空间越大」表面矛盾。正确处置不是放弃也不是硬写，而是找出旧文没覆盖的二分（过程规则 vs 边界规则），把矛盾化解成「规则没被压缩，只是搬了家」，并正面对话旧文（引用原文 + 一行 Prompt/两百行 Harness 案例）。重叠由此变成系列引用而非自我抄袭
- **最高价值增量常藏在用户自己给的例子里**：用户示例中「功能不回退、性能最优、代码简洁、通过测试」四条其实是验收标准而非目标——指出来补成第三乘数，比新造概念更有说服力，且完全忠于原稿
- **Adversarial pass 抓自己两次**：① 边界规则「留错的代价几乎没有」是错的（过度拦截是真实代价），改成显性摩擦 vs 隐性损失的不对称后论证反而更强；② 「我自己就踩过这个坑」无事故证据，改「我自己写过这样的模板」。教训：表格里的「几乎没有 / 没有代价」这类绝对化单元格，几乎都是漏洞

**环境教训（出图链路全换，SKILL.md 记载已失效）：**
- 内置 `generate_image` 报 `Invalid credential`，不可用
- SKILL.md 记的代理 `192.168.1.1:4000` / evolution-log 记的 `192.168.1.10:4000` **都不通**；实际代理是 opencode.jsonc 里 local provider 的 `baseURL=http://dev2:4000/v1`，apiKey 从同一文件读
- 代理只吃固定尺寸：`1280x896` 返回 **2400x1792（4:3，非 16:9）**；`2048x1152` 直接 400。别再指望 size 参数给原生 16:9
- **4:3→16:9 第四条路线：横向补边（pad）**。本次内容带占 87.4%，需抽 442px 但单条内部空白带最大仅 112px，垂直 splice 必然切掉标题/底部标签的呼吸空间 → 改 pad 背景色到 16:9。修正旧结论「pad 会缩小内容」：判据是**内容带占比**——>80% 优先 pad（保构图，文字缩 ~25% 可接受），<70% 优先 splice（保文字大小）。行均值测色带这次的作用是**证明 splice 不可行**，而非执行裁剪
- **litterbox 第 5 次 500**：「不死重试、本地展示 banner」确认为稳定默认动作

**验证教训：**
- **摘要泄漏检查会被标题自带字样误报**：#466 标题含「目标要放大，规则要压缩」，grep 该词在摘要命中是标题不是正文。检查必须先剥掉 `<h2>` 标题块和 post-meta 再判，或改用标题里不出现的论点句做判据

**评分：** hook 5 / insight 5 / framework 5 / technical 4 = 19 → publish 档（opinion 型，无运行代码，靠决策块 + 二分表 + reward-hacking 失败模式撑 technical）

**公众号标题备选：** 现标题已可用（「两招」= 干货清单钩子，无开发者术语）；更打身份焦虑的备选首推「你给 AI 的规矩越多，它干得越差」

## 2026-12-17 — #467 Agent 评测与爬坡（多 Agent 接力：取舍评审 → 终稿）

**流程新模式：素材先被另一个 Agent 优化过（551→323 行），我的角色从作者变成「取舍评审 + 终稿作者」。** 评审四栏法：① 改得好的（新增叙事 hook、回扣纪律、补外部证据、标题改问句）② 砍得对的（去内部化、删 §11 行动项、删 repo 路径）③ 砍得可惜的（报告字段清单、10/5/5/5 配方、git-commit-as-fixture）④ 新增需核实的（开头三个事故、Anthropic 数字）。再按读者定位裁决：对外公众号 → 接受新版 + 补回③中「对外安全 + 可抄 + 高实操密度」三者同时满足的项。

**强模式：**
- **二手稿里的具体数字一律回原文核**：dev2 稿写「24 轮从 66.1% 爬到 87.9%」，对 Anthropic 原文发现 24 是 inbox-routing 的 case 数、轮数实为 three phases；「95% 经验线」实为博客明确建议而非经验，需署名。两处都已修。教训：转手过的稿子，轮数/百分比/阈值是最容易漂移的字段
- **承重 hook 要单独做事实确认**：开头三个「评测没拦住、人眼发现」的事故是全文承重墙，来自团队自己的 doc；发布前须作者确认确有其事，不能因为「doc 里写了」就默认成立
- **eval 语料已厚，空位在操作层**：#326/#327/#350/#384/#424/#438 覆盖了 why / 来源 / 品位 / 问责 / 活评测集，但回归闸门机制（sign test、不能删题）、爬坡纪律（先量噪声、train/test、卡住归类）、判分器设计（程序判优先、judge 分离）没人写过——新篇增量定位在此，避免与五篇旧文重复
- 互链四篇各司一职：取材接 #424、不能删题接 #384 问责、RSI 外圈接 #380、结语接 #327

**环境/出图：**
- Pattern A 对比 + 中间裂缝（覆盖缺口）一次成型：左「评测在量的」全绿对勾、右「你真正关心的」空框、裂缝里红虫「漏掉的失败」、底部三闭环 + 虚线回流。论点可视化比流程图更贴 thesis
- pad 路线（4:3→16:9 横向补边）第二次验证有效：内容带占比高时优先 pad

**评分：** hook 5 / insight 5 / framework 5 / technical 5 = 20 → publish 档（jsonc case、sign test 闸门、方差控制、报告字段、成本分档，technical 首次拿满）

**公众号标题备选：** 现标题「你的 Agent 改完，到底变好了没有？」已是问句痛点型可直接用；备选首推「AI 改了一版，你怎么知道它没改坏？」（更口语、非开发者也懂）

## 2026-12-17 — #468 六 First 之争 / 交付单元 App→Bot（战略型 Blog）

**强模式：**
- **战略文的 hook 来源 = 作者自己的系统拓扑，不是事件**：用户原稿以「过去几十年软件产业范式」起笔（skill 明令禁止的 abstract opening）。换成作者自己那个 Bot 的真实拓扑（云端接任务 / 本机执行 / 钉钉管身份权限），冲突自然落在「四层里哪层是组织原则」。没有编事件也拿到了具体场景
- **同题多套「五层」必须显式桥接**：#332 是员工内部五层（身份/上下文/执行/验收/学习），#462 是 Managed Infra 五层（控制面/编排/运行时/身份/可观测），本篇是平台侧五层。加一句「个体与组织双视角，不是重复」把第三次炒五层的风险变成体系化
- **涉自家产品分工要立场自曝**：钉钉/小钉/千问办公三分工最易被读成 vendor 宣传；加「我就在这个体系里，判断不免受影响；但分工可脱离立场单独检验」，把风险转成可信度
- 战略文刻意不放假精确数字：全文零外部数据，产品名（ChatGPT/Claude Code/Cursor）只作举例不作断言

**Anti-pattern 命中（自己初稿）：**
- **编造硬件型号**：hook 初稿写「家里一台 Mac mini」，实际 orca1 跑在本机 hugomac-m4。教训：hook 引用「我自己的环境」时先查 profile/记忆里的机器清单，不能凭印象写型号
- **补边色差未量化验收**：#468 原图底色 (238,230,221) 与硬编码补边色 (249,244,238) Δ≈13，肉眼可见色带（#467 Δ≤3 才无感）。修正：补边色必须从原图四角采样；验收标准 = 成品角点 vs 原图边距 Δ≤2

**流程固化：**
- 线上验证判据**先在本地产物 grep 确认存在**再上线上（#467 曾用了只存在于头图里的字符串，白跑 8 轮轮询）。本次三个判据（哪一层才是组织原则 / 两个五层不是重复 / 脱离立场单独检验）本地 grep=1 后才用
- **验证脚本的 workflow 等待循环必须把 `pending` 也当作「还在跑」**：只匹配 `in_progress/queued` 会在构建尚未启动（status=pending）时 fall through 直接轮询，8 轮全抓旧内容、误报「修订未生效」。#468 的 §七 删除验证就踩了；修正为 `pending|queued|in_progress` 全匹配后再轮询

**评分：** hook 4 / insight 5 / framework 5 / technical 4 = 18 → publish 档（hook 的冲突是概念性而非事件性，给 4；战略文 technical 上限靠五层职责划分 + 两张 ASCII）

**公众号标题备选：** 现标题偏 SEO/判断型；备选首推「下一个十年，你买的不是软件，是一个能扛活的 Bot」


## 2026-12-16 — #465 AI 如何帮我修好家里网络（人机协作排障复盘，Mode A）

**强模式：**
- **把排障对话变成叙事主线**：从「帮我查 ClickHouse 有哪些表」这个无关起点切入，按「提问 → AI 查证据 → 发现慢 → 分层验证 → 改配置 → 回归测速 → 写 README 并脱敏」的真实对话顺序展开，所有数字（313ms、2ms 握手、56ms 直连、TLS 0.13s、20s 超时）都来自本次会话实测
- **可复用框架「AI 排障闭环：问、查、证、固化」**：每格都写清「我负责 / AI 负责 / 本次例子」，把「AI 怎么协作」从抽象夸赞变成可复制的分工表
- **核心主张可被反驳**：AI 的价值不是「记住 Clash 规则」，而是把分散在 ClickHouse/Docker/Tailscale/路由器的证据串成可证伪的链路；并用「第一次改完规则测速没变 → 继续确认源 IP 和规则命中 → 再改才成功」证明 AI 的回归验证价值
- **诚实写边界**：AI 没有路由器控制面、改配置和确认源 IP 仍靠人；`netcheck` 残留 320ms 不代表没修好；无认证 SOCKS5 是顺带发现的隐患；公开文档必须脱敏公网 IP

**互链（4 篇，正文语境自然出现）：**
- #440 AI 路由器（对比：本篇是 AI 操作现有网络基础设施的低配预演）
- #88 Tailscale Exit Node、#83 DERP relay 节点、#82 macvlan + OpenWrt 组网

**环境教训：**
- **本地 Gemini 生图入口在 `192.168.1.10:4000`，不是 SKILL.md 里写的 `192.168.1.1:4000`**：读取 `~/.config/opencode/opencode.json` 里 `providers.local.settings.baseURL`（`http://192.168.1.10:4000/v1`，apiKey `sk-1234`），直接 POST `/v1/images/generations`，`model: gemini-3.1-flash-image`，返回 OSS 图片 URL；`tools.generate_image` 的 `model` 只接受注册的 image model，自定义 local provider 不在其中，所以走本地 OpenAI 兼容接口可行
- **本地 Gemini 返回 2400×1792（4:3），并非 16:9**：需要中心裁剪到 16:9 再缩放；PNG 直接 1376×774 约 1.09MB 超 1MB，循环缩宽 1376→1300 得到 983KB；Go 标准库 `image/png` + `image/jpeg` 足够做裁剪/缩放/缩略图，不依赖 Pillow
- **litterbox 上传返回 500**，24h 预览链接暂不可用；保留本地 PNG/JPG 路径供确认
- **README 脱敏**：公网 IP（exit node / DERP server）统一换成 `<EXIT_NODE_PUBLIC_IP>` / `<TOKYO_DERP_IP>` / `<SELF_HOSTED_DERP_IP>` 占位符，私网和 Tailscale CGNAT 地址保留

**评分：** hook 5 / insight 5 / framework 5 / technical 5 = 20 → publish 档（待用户确认后发布）


## 2026-12-21 — #471 我用 Orca 自动化审批（真实审批工作流实操，Mode A）

**强模式：**
- **用同一条主线走完全文**：一粟转发 → 只读核对（READ）→ 主管一句话确认 → 执行（APPROVED），再对照审批分派器的规则自动批；开头用真实早晨场景（开会收到卡片、回「同意」、38 分钟后完成）抓住人
- **可复用框架「审批三档授权」**：档一规则内自动批 / 档二两段式人确认 / 档三只报不批，判定标准不是「重不重要」而是「能不能写成不会出错的规则」
- **两段式做成外部状态机**：只读与执行是两条独立请求（不是 prompt 里的软分支），用 nonce + 单号 + 状态词 + 一句话构成的 `DWH-RESULT` 回执协议保证可对账、可审计
- **规则文件化**：请假 / changefree 规则放在 memory/*-rules.md，每轮以「以文件为准」先读；处理完邮件标已读作为队列消费语义
- **真实数据与真实踩坑**：5 张经一粟转来的单（含 2 分钟 / 1 分钟 / 38 分钟的间隔）、请假 4 条 + 0.5 天、changefree 自动同意、119 轮 automation；9 个真实坑（串台 / question↔handoff / 钉钉 OA 看不到请假 / No Data 链接 / Browser not launched / profile 被切 / 余额 0 天先例等）

**互链（4 篇）：** #461 Orca bot 唤醒模型、#468 App→Bot 入口变化、#464 桌面 GUI 闸门对照、#242 SKILL.md 是编译器

**环境教训：**
- `tools.generate_image` 走 muse-image-2.0 报 Invalid credential；本地 Gemini 入口是 `http://dev2:4000/v1/images/generations`（OpenAI 兼容，`sk-1234`，模型 `gemini-3.1-flash-image`），返回 OSS URL
- 本地 Gemini 返回 2400×1792（4:3）：直接中心裁剪 16:9 会切掉标题和底部文字；正确做法是**左右补边**（四角取平均底色 #FCF9F4），再缩宽到 1376×773（845KB）<1MB
- litterbox 本次返回 `Invalid uploader`（图片预览链接不可用），保留本地 PNG / JPG

**评分：** hook 5 / insight 5 / framework 5 / technical 5 = 20 → publish 档（待用户确认后发布）

## 2026-12-23 — issue #3：blog 流水线省 token / 稳定性优化

- `skills/hugo-blog/SKILL.md` 从 41,077 字符 / 1,068 行瘦身到 ~21.5KB / 610 行：Provider 细节、模式（Mode A/W/B/C/D/E）、案例、图片细节、坑清单下沉到 `references/image-generation.md`、`references/modes.md`、`references/case-study-patterns.md`、`references/pitfalls.md`；新增 `Token Discipline`；Publisher 更新为 dev4 路径 + `gh` HTTPS 回退 + EdgeOne/GitHub Pages 双 workflow + 404 重试；配图规则改为 4:3 → 左右补边 16:9（不中心裁剪）。
- 新增脚本：`scripts/check-blog-draft.py`（postflight 校验）、`scripts/check-blog-spec.py`（旧文引用/链接预检）、`scripts/process-cover.py`（补边 + <1MB PNG + 800px 缩略图）。
- `blog-write-dispatch` skill 重写为脚本化（preflight/model-config/postflight）、模型配置不再手工编辑 `opencode.json`、同一 worker 复用、站点发布后自动续 wx post、最终回执 ≤150 字 + 机器字段。

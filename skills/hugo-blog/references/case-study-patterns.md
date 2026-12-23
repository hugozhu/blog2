# Case Study Patterns (reference)

## Single-Case-Thread-Through Principle

For AI/Agent/workflow posts: **use ONE deep, specific case study that threads through every section** — not different abstract examples per section.

```
✅ GOOD: One Windows ACL case flows through all 6 stages:
   - 信号采集: This specific user's PermissionError stacktrace
   - 智能归因: AI clustering finds Windows 11 + OneDrive concentration
   - 知识关联: System finds March macOS iCloud fix experience
   - 方案生成: Migrate sandbox to %LOCALAPPDATA%
   - 代码修复: Agent writes 3 files under Harness constraints
   - 验证发布: 4-hour timeline from VOC to full release

❌ BAD: Different abstract examples per section
```

A single case creates narrative momentum and proves the system works end-to-end. Scattered examples feel like theory; one case feels like a war story.

### Structure for each section using the same case

1. **Problem Statement** — Concrete pain from the specific case
2. **Stage N** — Show what happened at this stage for THIS case, with real data/timelines/errors
3. **Code/Data** — Python dataclasses or ASCII diagrams specific to THIS case
4. **Comparison** — Metrics from THIS case (before/after, with/without)
5. **Key Insight** — Engineering principle extracted, grounded in the case

## Case Study Scope Matching

**The case study's complexity and time horizon must match the article's thesis.**

| Article Topic | Appropriate Case Study | Inappropriate Case Study |
|--------------|----------------------|------------------------|
| Agent 长程任务/架构 | 季度 OKR 制定与追踪（4-16 周，多角色，多系统） | 请假审批（单轮，单角色） |
| 多 Agent 协作 | 跨部门项目推进（多团队，多阶段） | 单 Agent 问答 |
| 系统可观测性 | 长链路数据管道（多步骤，跨系统） | 单 API 调用 |
| Prompt 工程技巧 | 具体 Prompt 优化前后对比 | 抽象理论描述 |

**When in doubt, ask: 「Does this case study demonstrate the problem the article is about?」**

### Good long-horizon case study domains
- OKR 制定与追踪（2-4 周制定 + 12 周执行）
- DeepResearch / WideResearch（数天到数周）
- 季度规划、年度复盘
- 多角色协作项目（跨部门、跨层级）
- 跨系统数据流转任务（OKR + 项目管理 + 财务）

### Bad case study domains (too short/transactional)
- 单次审批流程（请假、报销）
- 单轮对话问答
- 单次会议纪要生成
- 简单的 CRUD 操作

For concrete long-horizon templates with timelines, roles, and failure modes, see `references/long-horizon-agent-case-studies.md`.
For two-stage pipeline and collect-compile-query case study patterns with metrics tables, see `references/case-study-templates.md`.

## Content Standards

### Do
- Use real DingTalk/悟空 (Hermes Agent) examples when discussing AI workflows
- Include specific metrics and cost models
- Show code that could actually run
- Reference actual tools (dws CLI, Hermes Agent, etc.)
- Cross-link between series posts

### Don't
- Write pure theory without concrete examples
- Use generic AI examples (no 「假设有一个电商场景」)
- Combine multiple distinct techniques into one post — split into series
- Publish without user confirmation
- Mismatch case study scope to article thesis (user will reject)

---


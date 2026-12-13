---
title: "小钉的基础设施依赖：从 Agent Runtime 到 Dynamic Workspace Delivery"
subtitle: "From Managed Runtime to Managed Workspace: Architecting Next-Generation Managed Agent Infrastructure"
date: 2026-12-13
share_img: "/img/2026/dynamic-workspace-delivery.png"
tags: ["AI", "AI-agents", "agent-infrastructure", "architecture", "managed-workspace", "digital-employee"]
---

过去几周，我们围绕小钉的基础设施依赖做了好几轮讨论。其中一轮，我们把同一个用户委派给小钉的三个任务并排摆在桌面上：

- 任务 A：总结一份钉钉文档；
- 任务 B：分析一份 Excel 数据；
- 任务 C：登录企业 ERP 修改一条业务数据。

直觉上，这是「一个数字员工干三件事」。但拆到执行环境层面，它们是三个世界：任务 A 只需要企业身份、文档读取权限和一个轻量 Runtime；任务 B 需要 Python、Pandas、LibreOffice 和文件读写权限；任务 C 需要浏览器、企业登录态、特定网络权限，还要求对业务操作进行授权和确认。

讨论到这里，我们意识到一件事：**一个静态预装了一套工具的云端容器，无法同时支撑这三个任务中的任何一个做到最好。** 差距不在 CPU 和内存，而在软件、身份、权限、数据和网络——整个工作环境。

如果把三个任务硬塞进同一个 Linux 容器：任务 A 勉强能跑，任务 B 要有人手工装 LibreOffice、调试依赖版本，任务 C 根本跑不起来——它需要一个真实浏览器、一份企业登录态和一条通往内网的网络路径。

这篇文章把这几轮讨论的结论整理出来：为什么 Agent 基础设施需要从 Managed Runtime 走向 Managed Workspace，以及如何把「根据组织、用户、Agent 和任务动态交付执行环境」落成一个可实现的技术架构。

[![From Managed Runtime to Managed Workspace: Architecting Next-Generation Managed Agent Infrastructure](/img/2026/dynamic-workspace-delivery-thumb.jpg)](/img/2026/dynamic-workspace-delivery.png)

<!--more-->

## 一、Agent 正在从调用工具走向承担真实工作

过去几年，Agent 基础设施的建设主要围绕几个核心问题展开：

- 如何接入不同的大模型？
- 如何管理上下文和工具调用？
- 如何实现 Planning、Reasoning 和执行循环？
- 如何管理 Agent 的生命周期？
- 如何让 Agent 在云端稳定运行？

这些问题构成了今天 Agent Runtime 的基础。

但随着 Agent 开始承担越来越多真实的企业工作，我们发现一个过去没有被充分重视的问题：

**Agent 完成不同工作，需要的执行环境可能完全不同。**

一个 Coding Agent 需要 Linux、Terminal、Git、编译器和 IDE。

一个 Office Agent 可能需要 Windows、Microsoft Office、浏览器和企业登录态。

一个 Web Agent 需要完整的浏览器、插件、Cookie、代理和网络访问能力。

一个 Design Agent 可能需要 GUI、专业设计软件、GPU 和文件系统。

一个企业业务 Agent 甚至需要预装特定版本的 ERP 客户端、企业证书、私有网络和内部系统连接器。

这些差异不仅是 CPU、内存和操作系统的差异，还包括软件依赖、身份、权限、数据、网络和工作状态。

这意味着，未来云端沙箱不应该再被理解为一种标准化的计算容器。

它应该是一种根据 Agent 工作目标动态交付的、完整的数字工作环境。

这也是我认为 Managed Agent Infrastructure 需要发生的一次重要架构升级：

**从 Managed Runtime 走向 Managed Workspace，从 Sandbox Provisioning 走向 Dynamic Workspace Delivery。**

## 二、小钉需要的是一套 Agent 工作系统，而不只是一个 Agent

小钉的产品定位决定了它对基础设施有不同于传统 Chatbot 的要求。这个定位我在[主动性 Agent：从自动执行，到自主发现和推动工作](https://hugozhu.site/post/2026/455-proactive-agent-from-automation-to-initiative/)里详细讨论过——小钉不是一个等待用户提问、调用几个工具、返回答案的聊天机器人。

它需要持续理解用户的工作上下文，识别工作目标、协作关系和待办事项，主动发现值得推进的工作，在获得授权后组织 Agent 执行，并持续跟踪执行结果。

从完整工作链路来看：

1. Context：理解用户、组织、协作关系和工作事项。
2. Intelligence：发现值得推进的工作，判断优先级和时机。
3. Planning：将工作目标转化为可执行任务。
4. Delegation：选择合适的 Agent 和 Skill，委派任务。
5. Execution：为任务提供合适的执行环境。
6. Verification：检查执行结果，必要时请求用户确认。
7. Feedback：将执行结果、用户反馈和新的工作状态重新编译进上下文。

这是一条持续运行的 Agent Loop，而不是一次性的模型调用。

其中：

- Context Compiler 负责把企业协作数据编译成 Agent 能够理解和使用的工作上下文。
- 小钉负责理解工作目标、主动发现机会、组织任务和协调执行。
- Skill Hub 负责提供可组合、可分发的工作能力。
- Managed Agent 负责数字员工的生命周期和任务执行。
- Managed Workspace 负责为不同任务提供合适的执行环境。
- Agent Harness 负责可靠执行、状态管理、异常恢复和人工协同。

这几个部分共同构成一套完整的企业 Agent 执行体系。

从这个角度看，基础设施的目标不应该只是让 Agent 运行起来，而是让 Agent 能够持续、可靠、低成本地完成真实工作。

## 三、从 Compute Sandbox 到 Managed Workspace

传统 Compute Sandbox 的设计目标是为程序提供隔离的计算资源。去年我写 [E2B 云沙箱最佳实践](https://hugozhu.site/post/2025/106-e2b-ai-infrastructure-best-practices/)的时候，这条路线的关注点就非常清晰：

- CPU、Memory、Disk。
- 容器和进程隔离。
- 网络隔离。
- 资源调度。
- 容器创建和销毁。

但 Managed Agent 需要的远不止这些。

Managed Workspace 关注的是 Agent 能否获得完整的工作环境：

| 维度               | 具体能力                          |
| ---------------- | ----------------------------- |
| Operating System | Linux、Windows、macOS 等运行环境     |
| GUI              | 桌面、显示分辨率、窗口管理、远程交互            |
| Browser          | 浏览器、插件、登录态、代理                 |
| Applications     | Office、IDE、设计软件、行业软件          |
| Runtime          | Python、Node.js、Java、SDK、编译工具链 |
| Data             | 文件、文档、数据库和企业数据                |
| Identity         | 用户委托、Agent 身份、凭证              |
| Network          | 公网、企业内网、访问策略                  |
| Resources        | CPU、内存、GPU、磁盘和并发              |
| Persistence      | 工作现场、文件、快照和恢复                 |

因此，两者的本质区别是：

**Compute Sandbox 提供计算能力，Managed Workspace 提供完成工作的数字环境。**

未来，一个 Agent 可以拥有多个 Workspace，一个 Workspace 也可以在授权条件下被多个 Agent 使用。

例如，小钉委派一项研究和报告生成任务：

- 第一个 Agent 在浏览器环境中收集资料。
- 第二个 Agent 在 Python 环境中清洗和分析数据。
- 第三个 Agent 在 Office 环境中生成报告。
- 最后由小钉汇总结果，请用户确认。

这些 Agent 不需要运行在同一个容器中，也不应该被同一种 Runtime 限制。

## 四、Dynamic Workspace Delivery：根据组织、用户、Agent 和任务动态交付环境

这是我认为 Managed Agent Infrastructure 最值得重点建设的核心能力。

传统沙箱通常按照 Agent 或用户分配固定资源：

一个 Agent 对应一个容器，容器中预装一套软件和工具。

这种方式简单，但无法很好地适应企业场景。

因为同一个用户的不同任务，可能需要完全不同的执行环境；同一种任务，不同组织也可能需要不同的软件、网络和权限配置。

回到开头摆在桌面上的那三个任务。同一个用户在同一家企业里委派它们：

**任务 A：总结钉钉文档**

需要企业身份、文档读取权限和轻量级 Runtime。

**任务 B：分析 Excel 数据**

需要 Python、Pandas、LibreOffice、文件读写权限。

**任务 C：登录企业 ERP 修改业务数据**

需要浏览器、企业登录态、特定网络权限，以及对业务操作进行授权和确认。

这三个任务不应该共享完全相同的沙箱配置。

因此，Workspace 的交付决策至少应该考虑四个维度：

| 维度           | 决定内容       | 示例                       |
| ------------ | ---------- | ------------------------ |
| Organization | 企业策略和资源边界  | 软件白名单、网络策略、数据隔离          |
| User         | 用户身份和委托授权  | 文件访问、个人账号、数据范围           |
| Agent        | 实际执行主体及其职责 | Agent 身份、角色、能力和信任等级      |
| Task         | 当前任务的执行需求  | GUI、浏览器、Office、Python、权限 |

可以将它抽象成：

**Workspace = f(Organization, User, Agent, Task)**

这里不是简单地把四种配置拼接起来，而是由策略引擎综合计算出最终的环境和权限。

### 4.1 Workspace Policy Engine

建议在 Managed Workspace 中引入独立的 Workspace Policy Engine。

它负责：

1. 获取组织策略和资源限制。
2. 验证用户身份及委托授权。
3. 验证 Agent 身份及其可执行职责。
4. 解析 Task 和 Skill 的环境依赖。
5. 计算最终权限和数据访问范围。
6. 选择合适的 Workspace Template。
7. 生成 Workspace Spec。
8. 记录策略决策和审计信息。

这里有一个重要的安全原则：

**最终权限必须受到组织策略约束，并同时满足用户授权、Agent 职责和任务需求，而不是简单地叠加各方权限。**

例如，Skill 声明需要访问 ERP，但企业策略禁止该 Agent 访问 ERP，那么即使用户本人拥有 ERP 权限，也不能绕过企业策略。

把这个原则写成代码，就是一句话：最终权限是四个约束集合的交集，而不是并集。

```python
from dataclasses import dataclass


@dataclass(frozen=True)
class PermissionContext:
    """Workspace 权限裁决的四维输入。"""

    org_allowed: frozenset[str]     # 组织策略允许什么（白名单）
    user_delegated: frozenset[str]  # 用户委托授权了什么
    agent_entitled: frozenset[str]  # Agent 职责范围内有什么
    task_required: frozenset[str]   # 当前任务需要什么


def decide_permissions(ctx: PermissionContext) -> frozenset[str]:
    """最终权限 = 四个集合的交集（最小权限）。

    任何一个维度缺席（例如组织策略禁止 ERP），
    交集自然不包含它，不存在绕过路径。
    """
    return (
        ctx.org_allowed
        & ctx.user_delegated
        & ctx.agent_entitled
        & ctx.task_required
    )
# generated by hugo AI
```

任务实际拿到的权限就是这个交集。任务「想要」但交集里没有的能力，要么走用户确认升级授权，要么直接拒绝，裁决结果写入审计日志。

### 4.2 动态环境交付架构

整个过程可以抽象成：

```text
Organization Context
       |
User Identity & Delegation
       |
Agent Identity & Role
       |
Task Context & Skill Requirements
       |
       v
+----------------------------+
|   Workspace Policy Engine  |
|                            |
|  Policy Evaluation         |
|  Permission Decision       |
|  Environment Matching      |
|  Resource Decision         |
+----------------------------+
       |
       v
+----------------------------+
|     Workspace Planner      |
|                            |
|  Template Selection        |
|  Runtime Selection         |
|  Environment Composition   |
|  Persistence Strategy      |
+----------------------------+
       |
       v
+----------------------------+
|    Workspace Provisioner   |
|                            |
|  Create / Reuse / Restore  |
|  Credential Injection      |
|  Network Configuration     |
|  Health Check              |
+----------------------------+
       |
       v
+----------------------------+
|      Agent Execution       |
|                            |
|  Runtime + Harness         |
|  Skill + Tools              |
+----------------------------+
# generated by hugo AI
```

需要注意，Policy Engine 和 Workspace Planner 是两个不同的职责。

Policy Engine 决定什么是允许的。

Workspace Planner 决定如何用合适的资源实现。

Provisioner 则负责真正交付环境。

这样的分层有利于后续接入不同云厂商和专业沙箱供应商。

### 4.3 比 Kubernetes + RBAC 多走的一步

对这个方案最尖锐的反问大概是：这不就是 Kubernetes + RBAC 换了个名字吗？Pod Spec、node selector、network policy、ServiceAccount，K8s 早就有了。

我的回应是三句话。第一，K8s 的调度单位是容器，而这里的交付单位是「工作环境」——浏览器登录态、Windows GUI 会话、企业内网连接器，都不是容器原语。第二，K8s 的策略回答「这个 Pod 能不能跑」，Policy Engine 回答「这个任务该不该做、做到什么程度、出了事谁负责」——用户委托和 Agent 职责，是 K8s 里没有对应抽象的概念。第三，我们不排斥 K8s——它完全可以作为 Provisioner 的底层实现之一，但 Workspace 抽象层必须在它之上，否则每接入一种新的执行环境，就要把编排逻辑重写一遍。

## 五、Managed Agent Infrastructure 的五层架构

在此基础上，我建议将整个基础设施划分为五层。

读过 [构建企业级 Agent Runtime：从 Skill 到 Workspace 的五层架构](https://hugozhu.site/post/2026/143-enterprise-agent-runtime-five-layer-architecture/) 的读者可能会觉得眼熟——那篇也讲了五层（Agent、Sub-Agent、Skill、MCP、Workspace），但那五层解决的是「一个 Agent 系统内部如何组织」，Workspace 在其中只是承载执行状态的一层。这里的五层解决的是「整个基础设施如何分层」，而 Workspace 从存状态的一层，升级成了需要独立编排和动态交付的一整层。这是在那篇文章基础上往前走的一步。

### 5.1 Agent Control Plane：Agent 控制面

负责数字员工和任务的统一管理。

主要能力：

- Agent 身份、生命周期和组织关系。
- Agent 创建、启动、暂停和销毁。
- 任务分配、调度和优先级管理。
- Agent 状态机和执行状态管理。
- 多租户隔离。
- 并发、配额和成本管理。

一个关键设计原则：

**Agent 的生命周期不能与某一个容器或 Workspace 绑定。**

Agent 是长期存在的数字员工，其身份、工作目标、记忆和任务进度应该独立于底层计算资源。

### 5.2 Workspace Orchestration：工作环境编排

这是未来需要重点建设的基础设施层。

负责异构 Workspace 的发现、创建、调度和管理。

核心能力包括：

- Workspace Template Registry：环境模板注册和版本管理。
- Environment Provisioning：动态创建和初始化。
- Software Management：软件安装、依赖管理和版本控制。
- Browser Management：浏览器、插件和登录态管理。
- GUI Management：桌面环境、远程显示和交互控制。
- Snapshot & Restore：环境快照、恢复和迁移。
- Workspace Sharing：多个 Agent 之间的授权共享。
- Resource Scheduling：CPU、内存、GPU 和并发调度。

最重要的抽象是 Environment as Code。

开发者不应该手工维护每一种沙箱，而应该通过声明式 SPEC 描述所需环境，由平台负责交付。

### 5.3 Agent Runtime & Harness：执行引擎

负责 Agent 的实际执行机制。

主要能力：

- 模型接入与路由。
- Context Window 和上下文管理。
- Tool Calling。
- Skill Loading。
- Planning 和任务分解。
- 执行循环和事件处理。
- 长程任务管理。
- 超时、重试和异常恢复。
- 人工确认和 Human-in-the-loop。

Runtime 与 Workspace 应该保持解耦。

Runtime 决定 Agent 如何思考和执行；Workspace 决定 Agent 在什么环境中执行。

同一个 Agent Runtime 可以根据任务切换不同 Workspace，同一个 Workspace 也可以在授权条件下承载不同的执行任务。

### 5.4 Identity & Security：身份与安全

企业场景下，这是基础设施不可妥协的能力。

需要解决：

- 用户身份与 Agent 身份。
- 用户授权委托和权限继承。
- Workspace 之间的安全隔离。
- 企业凭证和密钥管理。
- 网络访问策略。
- 文件和数据访问控制。
- GUI 操作和工具调用审计。
- Agent 执行行为的可追溯性。

尤其是浏览器登录态、企业 Cookie、数据库凭证和内部系统证书，不能简单地作为普通环境变量管理。

它们必须拥有独立的凭证生命周期、访问策略和审计机制。

### 5.5 Observability & Economics：可观测性与经济性

Agent 基础设施最终必须能够被计量和优化。

不能只统计 Token 消耗，还应该统计：

- 每个任务的执行成本。
- Workspace 创建和运行成本。
- CPU、内存、GPU 利用率。
- Agent 执行时间。
- 环境初始化时间。
- 任务成功率。
- 人工介入率。
- 重试和失败恢复成本。
- 单个数字员工的日均运营成本。

未来评价 Managed Agent 的关键指标，不应该只是 Token 消耗，而应该是单位成本下完成有效工作的数量和质量。

## 六、异构 Workspace：统一控制面，不统一底层实现

我不建议把所有执行环境都做成统一的 Linux Container。

更合理的方式是建立统一控制面，底层允许不同类型的执行环境并存。

| Workspace 类型         | 主要能力             | 典型任务           |
| -------------------- | ---------------- | -------------- |
| Linux Sandbox        | CLI、Runtime、文件系统 | Coding、数据处理    |
| Browser Workspace    | 浏览器、插件、登录态       | Web 操作、信息收集    |
| Windows Workspace    | GUI、Office、桌面软件  | 文档处理、业务操作      |
| GPU Workspace        | GPU、图形计算         | AI 推理、设计处理     |
| Mobile Workspace     | 移动端运行环境          | App 测试、移动端操作   |
| Enterprise Workspace | 私有网络、企业软件        | ERP、CRM、内部业务系统 |

在供应模式上，可以采用三种策略。

**第一，自建核心 Runtime。**

对于 Linux、CLI、常规 Coding 等通用环境，自主控制基础设施。

**第二，集成专业环境。**

对于 Browser、Windows GUI、GPU 等专业环境，接入成熟的第三方基础设施。

**第三，支持企业自定义环境。**

对于私有软件、内网、特殊硬件和行业应用，提供企业自托管的 Workspace Connector。

我们需要掌握的是统一的控制面、API、身份安全、生命周期和治理能力，而不是试图自己实现所有操作系统和专业软件。

这也意味着 Managed Workspace 不应该成为另一个容器服务，而应该成为一个可以连接多种执行环境的基础设施平台。

## 七、Skill 应该包含环境声明

另一个重要变化是 Skill 的定义方式。

传统 Skill 通常包含工具定义、执行说明和业务逻辑。

但当 Skill 需要在不同的环境中执行时，它还应该声明自己的运行环境要求。

例如：

```yaml
name: financial-report-analysis
version: 1.0

environment:
  os: linux
  runtime: python-3.13

  packages:
    - pandas
    - matplotlib
    - openpyxl

  applications:
    - libreoffice

  capabilities:
    browser: false
    gui: false
    network: restricted

  resources:
    cpu: 4
    memory: 16Gi

  persistence:
    workspace: persistent
    snapshot: enabled

security:
  permissions:
    - read: user-files
    - write: workspace
# generated by hugo AI
```

当 Agent 加载这个 Skill 时，平台可以自动检查环境依赖，选择合适的 Workspace Template，并完成环境初始化。

这里需要明确三个概念：

- Tool 是一个可调用的接口。
- Skill 是一项可组合、可交付的工作能力。
- Workspace 是承载这项能力的执行环境。

Skill 可以组合多个 Tool，也可以声明一个或多个环境依赖。

这样，Skill Hub 就不再只是工具市场，而是连接能力定义、执行环境和权限治理的生态系统。

## 八、长程任务：Agent 状态与 Workspace 状态必须解耦

小钉有一个重要的产品场景：

任务委派之后，Agent 可以在后台持续执行，用户不需要一直在线等待。

这意味着基础设施必须支持长程任务。

一个任务可能持续数小时，甚至数天。

期间可能发生：

- Agent Runtime 重启。
- Workspace 被回收。
- 底层机器故障。
- 浏览器进程异常。
- 网络中断。
- 模型调用超时。
- 用户修改任务目标。

如果任务进度、环境状态和进程状态全部绑定在一个容器中，恢复将非常困难。这也是我在 [Agent 跑了两小时，你一无所知：长程任务的人机通信协议](https://hugozhu.site/post/2026/300-long-running-task-communication-protocol/)里从通信侧拆过的问题——心跳、里程碑、异常、交付要有协议，前提是执行侧的状态先要拆得开、恢复得回来。

我建议将状态拆成三类：

| 状态              | 内容            | 持久化要求    |
| --------------- | ------------- | -------- |
| Agent State     | 目标、计划、记忆、任务进度 | 长期持久化    |
| Workspace State | 文件、软件配置、浏览器状态 | 按任务策略持久化 |
| Execution State | 进程、工具调用、检查点   | 可恢复、可重放  |

恢复任务时：

1. 恢复 Agent State。
2. 根据策略恢复 Workspace State。
3. Harness 检查最后一个安全执行检查点。
4. 恢复执行并验证前序操作结果。

这里有一个重要的工程要求：

对于有副作用的操作，不能简单地重放工具调用。

例如发送消息、提交审批、修改 ERP 数据，都需要幂等键、执行记录和结果确认，避免恢复时重复执行。

**任务的持续性应该由 Managed Agent Platform 保证，而不是依赖某一台永远不关机的机器。**

## 九、Workspace 的复用、隔离和成本优化

动态交付并不意味着每一个任务都必须从零创建一台新的虚拟机。

如果每次任务都完整启动一个操作系统、安装软件和初始化浏览器，成本和延迟都无法接受。

因此，Workspace 应该有多种生命周期模式。

| 模式             | 特征          | 适用场景            |
| -------------- | ----------- | --------------- |
| Ephemeral      | 临时创建，任务结束销毁 | 一次性分析、轻量任务      |
| Persistent     | 长期保留工作目录和配置 | 长程任务、持续工作       |
| Snapshot-based | 从模板或检查点恢复   | 周期性任务、故障恢复      |
| Warm Pool      | 预热环境，快速分配   | 高频任务、低延迟要求      |
| Shared Service | 授权共享部分服务    | 多 Agent 协作、公共服务 |

这里必须区分环境复用和权限复用。

Workspace 可以复用基础镜像、软件安装和无敏感数据的环境缓存，但不能因为复用同一个 Workspace 就自动继承上一个任务的授权。

每次新任务都必须重新进行权限裁决。

对于企业环境，还需要明确哪些状态允许跨任务保留，哪些数据必须在任务结束后清理。

## 十、核心数据模型和 API 设计

为了让 Managed Workspace 成为独立的基础设施产品，我建议建立统一的 Workspace API。

首先定义 Workspace Request：

```typescript
interface WorkspaceRequest {
  organization: {
    orgId: string;
    policyVersion: string;
  };

  user: {
    userId: string;
    delegationId: string;
  };

  agent: {
    agentId: string;
    identityId: string;
  };

  task: {
    taskId: string;
    skillId: string;
    requirements: string[];
    riskLevel: string;
  };
}
// generated by hugo AI
```

Workspace Policy Engine 根据上述上下文生成 Workspace Decision：

```typescript
interface WorkspaceDecision {
  templateId: string;

  runtime: string;

  capabilities: string[];

  permissions: string[];

  networkPolicy: string;

  dataScope: string[];

  resourceProfile: string;

  persistencePolicy: string;

  expiresAt: string;

  policyVersion: string;
}
// generated by hugo AI
```

再由 Workspace Provisioner 负责环境交付。

核心 API 可以设计为：

```typescript
interface WorkspaceService {
  plan(request: WorkspaceRequest): Promise<WorkspaceDecision>;

  create(
    decision: WorkspaceDecision
  ): Promise<WorkspaceHandle>;

  get(id: string): Promise<WorkspaceStatus>;

  suspend(id: string): Promise<void>;

  snapshot(id: string): Promise<SnapshotHandle>;

  restore(
    snapshotId: string
  ): Promise<WorkspaceHandle>;

  destroy(id: string): Promise<void>;
}
// generated by hugo AI
```

生产实现还需要处理异步状态机、幂等性、并发控制、错误恢复、租户隔离、资源配额和审计。

这里的关键不是 API 的具体形式，而是明确三个独立职责：

- Policy Engine：决定允许什么。
- Workspace Planner：决定如何交付。
- Workspace Provisioner：负责实际创建和管理。

这三个组件共同构成 Dynamic Workspace Delivery。

## 十一、建设路径：先统一抽象，再逐步扩展环境

不建议一开始就建设一个覆盖所有操作系统和专业软件的超级沙箱平台。

应该分阶段推进。

### Phase 1：统一 Workspace 抽象

优先完成：

- Workspace API。
- Workspace Spec。
- Template Registry。
- Linux 和 Browser 两类环境。
- 创建、销毁、持久化和快照。
- 与 Agent Runtime 解耦。
- 基础成本和资源监控。

目标：让 Agent 不再直接依赖某种固定容器。

### Phase 2：动态交付和异构环境

增加：

- Organization / User / Agent / Task 策略模型。
- Workspace Policy Engine。
- Windows GUI。
- Office 和专业软件预装。
- 浏览器登录态管理。
- Snapshot & Restore。
- 多 Workspace 管理。
- 长程任务恢复。
- Agent 间环境共享。

目标：让 Agent 能够承担真实的跨软件工作。

### Phase 3：企业级 Workspace 生态

增加：

- 企业自定义 Workspace。
- 私有网络和内部软件连接。
- 企业级环境模板市场。
- Skill 与 Workspace 自动匹配。
- 跨云资源调度。
- 多 Agent 协作执行。
- 完整的资源计量和商业化体系。

目标：让企业可以为不同岗位、不同业务和不同数字员工定义自己的执行环境。

## 十二、最后的判断：Managed Agent 的竞争力在于交付工作能力

我认为未来企业 Agent 基础设施会经历三次重要的抽象升级：

第一阶段，解决 Agent 如何调用模型和工具，对应 Model Runtime。

第二阶段，解决 Agent 如何持续运行、管理状态和执行长程任务，对应 Agent Runtime。

第三阶段，解决 Agent 如何获得完成真实工作的完整环境，对应 Managed Workspace。

对于小钉来说，这不是一个纯粹的基础设施升级问题，而是产品能力边界的问题。

如果 Agent 只能运行在一个固定的 Linux 容器里，它的工作能力就会受到这个容器的限制。

如果 Agent 可以动态获得浏览器、桌面、Office、IDE、GPU 和企业私有软件环境，它就有机会从一个会调用工具的聊天机器人，真正演进为一个能够承担岗位职责的数字员工。

因此，我认为：

**未来 Managed Agent Infrastructure 的核心竞争力，不是托管多少个 Agent，而是能够以多低的成本，为任意组织、任意用户、任意 Agent、任意任务，动态交付正确的执行环境，并保证任务持续可靠地完成。**

这里有一个值得长期坚持的架构原则：

- Agent 是身份和工作目标的载体。
- Skill 是能力的载体。
- Workspace 是执行能力的载体。
- Harness 是可靠执行的机制。
- Control Plane 是管理和调度的载体。
- Context Compiler 是企业工作上下文的编译系统。

这几个部分解耦，才能支撑一个开放、多样化、可规模化的企业数字员工体系。

小钉要建设的，不只是一个更聪明的 Agent，而是一套能够持续发现工作、组织能力、动态交付执行环境，并最终对工作结果负责的系统。

**从 Agent Runtime 到 Managed Workspace，从固定沙箱到动态工作环境交付。这不仅是基础设施的演进，更是企业数字员工真正走向规模化的前提。**

## 十三、三个值得长期坚持的技术判断

这篇文章最重要的不是某个 API，而是以下三个架构决策：

1. **组织、用户、Agent、任务四维决策。** 这是动态 Workspace 交付的核心策略模型。
2. **Control Plane、Runtime、Workspace 解耦。** 防止 Agent 生命周期被容器生命周期绑架。
3. **Skill 声明环境依赖。** 让能力生态可以自动匹配执行环境。

另外，我建议未来把 `Dynamic Workspace Delivery` 作为一个独立技术方向，甚至独立产品模块来建设，而不是把它当成 Managed Agent 内部的沙箱管理功能。

它将决定小钉未来能够调度多少种 Agent、支持多少种工作场景，以及数字员工能否真正进入企业的核心业务流程。

如果你也在建设 Agent 基础设施，你的执行环境卡在哪一层？欢迎留言讨论。

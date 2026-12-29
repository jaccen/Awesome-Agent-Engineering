# AI Agent 核心研究领域图谱

> 初编于 2026-10-28，补充于 2026-12-29 · 用途：Awesome-Agent-Engineering 研究方向锚定与论文检索入口
> 核实说明见文末「引用核实与使用约定」

## 0. 为什么 Agent 是一个独立的研究体系

这份图谱按系统组件和研究问题组织文献。研究一个智能体系统时，可以先从决定任务成败的部分入手，如观察环境、选择动作或跨步骤保留状态，再据此找对照方法和评测任务。

图谱按 16 个研究问题组织。第 16 节讨论代码与软件工程。每节的近期阅读示例链接到原文，覆盖范围见[本轮核验记录](../docs/reviewed-updates-2026-12-29.md)。

---

## 1. Agent 基础架构与编排（Foundation & Orchestration）

**近期阅读**　[RSI-Galaxy](https://arxiv.org/abs/2612.41368)（预印本）。固定执行循环后，提示、规划、工具和记忆分别如何改变任务行为？

**定义**：研究单/多智能体的结构组织方式，包括推理-行动循环、角色分工、任务调度，以及"编排（Orchestration）"与"多智能体（Multi-Agent）"的边界。

**核心研究点**：
- 单智能体架构：ReAct 循环、Plan-Execute、Reflexion 闭环
- 多智能体系统（MAS）：角色生成、通信拓扑、协作 vs 对抗
- 编排范式：主控 agent 拆解-分发-汇总，与对等多智能体的适用边界
- 执行框架 / Harness：任务可靠性对外层基础设施的依赖

**代表性论文**：
- ReAct: Synergizing Reasoning and Acting in Language Models. Yao et al. ICLR 2023. `[核实]`
- A Survey on LLM-based Multi-Agent System: Recent Advances and New Frontiers in Application. 哈工大 SCIR. arXiv:2412.17481, 2024. `[核实]`
- Harness for Large Language Model Agents: A Survey. 2026. `[核实]`
- Generative Agents: Interactive Simulacra of Human Behavior. Park et al. UIST 2023 (Best Paper). `[公认]`
- MetaGPT: Meta Programming for Multi-Agent Collaborative Framework. Hong et al. ICLR 2024. `[公认]`
- AutoGen: Enabling Next-Gen LLM Applications via Multi-Agent Conversation. Wu et al. Microsoft, arXiv:2308.08155, 2023. `[公认]`
- CAMEL: Communicative Agents for "Mind" Exploration of Large Scale Language Model Society. Li et al. NeurIPS 2023. `[核实]`

---

## 2. 意图识别与任务规划（Intent Recognition & Planning）

**近期阅读**　[Talk2Switch](https://arxiv.org/abs/2612.37610)（预印本）。用户改变目标后，要分开记录新目标是否达成、执行约束是否满足。

**定义**：把用户模糊需求转化为可执行目标序列的过程，含意图理解、目标分解、动作规划。

**核心研究点**：
- 意图理解与槽位填充（承接自对话系统，在 Agent 中作为规划前置）
- 目标分解（Goal Decomposition）：复杂任务→子任务树
- 任务规划（Task Planning）：符号规划、LLM-as-Planner、混合规划
- 思维树 / 思维图（Tree/Graph of Thoughts）：搜索式规划
- 开放式探索规划（如 Minecraft 长程任务）

**代表性论文**：
- ReAct: Synergizing Reasoning and Acting in Language Models. ICLR 2023. `[核实]`
- Tree of Thoughts: Deliberate Problem Solving with Large Language Models. Yao et al. NeurIPS 2023. `[公认]`
- Voyager: An Open-Ended Embodied Agent with Large Language Models. Wang et al. NVIDIA, arXiv:2305.16291, 2023. `[公认]`
- LLM+P: Empowering Large Language Models with Optimal Planning Proficiency. Liu et al. arXiv:2304.11477, 2023. `[公认]`
- HuggingGPT: Solving AI Tasks with ChatGPT and its Friends in Hugging Face. Shen et al. NeurIPS 2023. `[公认]`

> 对话中的意图分类和任务执行中的目标修订可以分别测试。前者看初始目标是否识别正确，后者还要看条件变化后是否停掉过时的行动。

---

## 3. 推理与反思（Reasoning & Reflection）

**近期阅读**　[GCL-MAD](https://arxiv.org/abs/2612.41017)（预印本）。把分歧定位到假设或边界条件后，可与交换整段推理的方案比较。

**定义**：研究智能体的多步推理能力与基于反馈的自我纠错机制。

**核心研究点**：
- 链式/树式/图式推理（CoT/ToT/GoT）
- 自我反思与经验回放（self-reflection）
- 语言强化学习（verbal reinforcement）：以自然语言反馈替代梯度更新
- 自迭代精炼（self-refine）

**代表性论文**：
- Chain-of-Thought Prompting Elicits Reasoning in Large Language Models. Wei et al. NeurIPS 2022. `[公认]`
- ReAct: Synergizing Reasoning and Acting in Language Models. ICLR 2023. `[核实]`
- Reflexion: Language Agents with Verbal Reinforcement Learning. Shinn et al. NeurIPS 2023. arXiv:2303.11366. `[核实]`
- Self-Refine: Iterative Refinement with Self-Feedback. Madaan et al. NeurIPS 2023. `[公认]`

---

## 4. 记忆系统（Memory Systems）

**近期阅读**　[Beyond Recall](https://arxiv.org/abs/2612.18117)（预印本）。跨会话评测应分开检查能否取回全部证据，以及取回后能否答对。

**定义**：研究智能体如何存储、组织、检索、更新与遗忘信息，使其具备跨会话一致性与长期记忆。

**核心研究点**：
- 记忆分层：短期/工作记忆 vs 长期记忆（语义/情景/程序性）
- 记忆表示：向量库、知识图谱、时序图（如 Zep/Graphiti）
- 记忆生命周期：写入→检索→更新→遗忘（艾宾浩斯曲线启发）
- 记忆治理：隐私、删除权（GDPR 被遗忘权）、审计、记忆可擦除性
- 记忆架构工程化：Mem0、Letta、LangMem、MemOS 等

**代表性论文**：
- MemoryBank: Enhancing Large Language Models with Long-Term Memory. AAAI 2024. https://ojs.aaai.org/index.php/AAAI/article/view/29946 `[核实]`
- MemGPT: Towards LLMs as Operating Systems. Packer et al. arXiv:2310.08560, 2023. `[公认]`
- Memory in the Age of AI Agents: A Survey. NUS & 人大 & 复旦 & 北大, 2025. `[核实]`
- Adaptation of Agentic AI: A Survey of Post-Training, Memory, and Skills. UIUC, 2026-03. `[核实]`
- 十大主流记忆架构综述（A-MEM / MemoryBank / MemGPT / Memθ / Memθᵍ / MemoChat / Zep / MemTree / MemoryOS / MemOS）. 2026. `[核实]`

---

## 5. 工具使用与函数调用（Tool Use & Function Calling）

**近期阅读**　[Interrogate, Then Read](https://arxiv.org/abs/2612.38798)（预印本）。先按需查询工具返回值。对照时同时记录读取成本、遗漏字段和额外轮次。

**定义**：研究智能体理解、选择、调用与组合外部工具/API 的能力，以及让模型自主学会使用工具的训练方法。

**核心研究点**：
- 工具调用（function calling）：基于 schema 的结构化调用
- 工具学习（tool learning）：训练模型掌握大规模 API
- 工具组合 / API 编排：多工具链式调用
- 工具创建（tool making）：智能体自造工具

**代表性论文**：
- Toolformer: Language Models Can Teach Themselves to Use Tools. Schick et al. NeurIPS 2023. `[公认]`
- Gorilla: Large Language Model Connected with Massive APIs. Patil et al. UC Berkeley, arXiv:2305.15334, 2023. `[公认]`
- ToolLLM: Facilitating Large Language Models to Master 16000+ Real-world APIs. Qin et al. ICLR 2024. `[公认]`
- HuggingGPT: Solving AI Tasks with ChatGPT and its Friends in Hugging Face. NeurIPS 2023. `[公认]`

---

## 6. 感知与多模态（Perception & Multimodality）

**近期阅读**　[PrefGUI-Bench](https://arxiv.org/abs/2612.20095)（预印本）。观察用户历史后，哪些事实应进入最终消息，哪些应忽略？

**定义**：研究智能体对视觉、GUI、网页、音频等多模态环境的感知与理解，是 Web/GUI Agent 的基础。

**核心研究点**：
- 视觉感知：截图理解、UI 元素定位
- 多模态融合：视觉-语言-动作
- GUI/Web 感知：DOM/像素级页面理解
- 具身感知：3D 场景与空间感知

**代表性论文**
- WebGPT: Browser-assisted question-answering with human feedback. OpenAI, arXiv:2112.09332, 2021. `[公认]`
- CogAgent: A Visual Language Model for GUI Agents. Tsinghua, 2023. `[公认]`
- AppAgent: Multimodal Agents as Smartphone Users. 2023. `[公认]`
- SeeAct: GPT-4V(ision) as a Generalist Web Agent. 2024. `[公认]`

---

## 7. 世界模型与仿真（World Models & Simulation）

**近期阅读**　[SplatWorlds](https://arxiv.org/abs/2612.40948)（预印本）。分别改变静态环境外观和机器人交互，有助于区分视觉泛化与控制变化。

**定义**：研究智能体内部对环境的建模与状态预测能力，使其能在"想象"中规划与学习。

**核心研究点**：
- 环境建模与状态预测（action-conditioned prediction）
- 生成式世界模型（视频生成路线）vs 潜空间预测（JEPA 路线）
- 长时序一致性与 OOD 物理泛化
- 可交互仿真环境

**代表性论文**：
- World Models. Ha & Schmidhuber. NeurIPS 2018. `[公认]`
- Dreamer V3. Hafner et al. 2023. `[公认]`
- A Path Towards Autonomous Machine Intelligence / V-JEPA. LeCun et al. Meta, 2024. `[公认]`
- Genie: A Generative Interactive Environment. DeepMind, 2024. `[公认]`

> 注：李飞飞近期撰文指出"世界模型"已成为 AI 领域最被过度使用的术语之一，研究时需精确定义所指路线。

---

## 8. 具身智能与机器人（Embodied Intelligence & Robotics）

**近期阅读**　[CRANE](https://arxiv.org/abs/2612.42946)（预印本）。区分视觉语言模型提供的高层动作与确定性控制器承担的运动计算。

**定义**：研究有身体、与物理世界交互的智能体，含机器人控制、导航、操作。

**核心研究点**：
- 视觉-语言-动作模型（VLA）
- 具身导航与操作
- 长程任务规划（开放世界）
- 空间智能与 3D 场景理解

**代表性论文**：
- Voyager: An Open-Ended Embodied Agent with Large Language Models. NVIDIA, arXiv:2305.16291, 2023. `[公认]`
- RT-2: Vision-Language-Action Models Transfer Web Knowledge to Robotic Control. Google DeepMind, 2023. `[公认]`
- PaLM-E: An Embodied Multimodal Language Model. Google, 2023. `[公认]`
- SayCan: Do As I Can, Not As I Say. Google, 2022. `[公认]`

---

## 9. 学习与自我进化（Learning & Self-Evolution）

**近期阅读**　[RSIBench](https://arxiv.org/abs/2612.41450)（预印本）。固定模型权重，记录执行框架每轮修改及其在保留任务上的表现。

**定义**：研究智能体如何通过经验持续改进，含在线学习、强化学习、自我奖励与后训练。

**核心研究点**：
- 语言强化学习（verbal RL）
- 自我奖励（self-rewarding）/ 自我改进
- 后训练（post-training）对 Agent 行为的塑造
- 技能习得与复用（skill learning）

**代表性论文**：
- Reflexion: Language Agents with Verbal Reinforcement Learning. NeurIPS 2023. `[核实]`
- Self-Rewarding Language Models. Meta, 2024. `[公认]`
- Adaptation of Agentic AI: A Survey of Post-Training, Memory, and Skills. UIUC, 2026-03. `[核实]`

---

## 10. 对齐、安全与可控性（Alignment, Safety & Controllability）

**近期阅读**　[Cyrene](https://arxiv.org/abs/2612.42782)（预印本）。压缩上下文后，既要检查是否保留规则，也要检查实际工具调用是否遵守规则。

**定义**：研究让智能体行为符合人类价值、可控、可审计、可防御攻击的方法。Agent 获得数据库写入、API 调用等高危权限后，安全已成为生产级强制准入问题。

**核心研究点**：
- 价值对齐（RLHF / RLAIF）
- 安全护栏（guardrails）与形式化验证
- 红队测试（red teaming）
- 提示注入 / 越狱攻击防御
- Agent 权限治理与内部威胁建模

**代表性论文与框架**：
- NIST AI Risk Management Framework (AI RMF). `[核实]`
- garak: NVIDIA 大模型与 Agent 安全探测工具. `[核实]`
- 微软安全框架：将 AI Agent 视为内部威胁. 2026-10. `[核实]`
- LITMUS: 智能体行为越狱评测基准. 南航, NeurIPS 2026 Oral. `[核实]`
- InjecAgent / AgentDojo: 提示注入鲁棒性评测. `[公认]`

---

## 11. 评估与基准（Evaluation & Benchmarks）

**近期阅读**　[How Much of Agent-Benchmark Progress Is Certifiable?](https://arxiv.org/abs/2612.36344)（预印本）。同一环境的新任务与全新环境的泛化需要分别报告，并披露筛选方案的过程。

**定义**：研究如何系统、可复现地评测智能体能力，是衡量一切进步的标尺。

**核心研究点**：
- 多环境能力评测（操作系统、数据库、Web、游戏）
- 长程任务与可靠性评测
- 安全/越狱专项评测
- 评测的可复现性与污染控制

**GUI Agent 评测实践**

先按任务环境选择基准。网页流程可用 WebArena，依赖视觉线索的网页任务可用 VisualWebArena，桌面和跨应用操作可用 OSWorld。选型指南比较了三者的评分方式和运行条件，并附有浏览器评测复现示例。 [中文选型指南](../docs/gui-agent-benchmarks-cn.md) · [English guide](../docs/gui-agent-benchmarks.md)

确定基准后，复制模板，先记录任务 ID、环境版本、动作预算和成功条件，再填写逐任务结果与失败轨迹。 [双语评测模板](../docs/gui-agent-eval-template.md)

**代表性论文**：
- AgentBench: Evaluating LLMs as Agents. 清华, ICLR 2024. `[核实]`
- SWE-bench: Can Language Models Resolve Real-World GitHub Issues? 2023. `[公认]`
- WebArena: A Realistic Web Environment for Building Autonomous Agents. 2023. `[公认]`
- GAIA: A Benchmark for General AI Assistants. Meta, 2023. `[公认]`
- LITMUS: 智能体行为越狱评测基准. NeurIPS 2026. `[核实]`

---

### 多模态 Agent 的交互与评测

[Durante 等的 Agent AI 综述（§3–4、§6.2.2、§8–9）](https://arxiv.org/html/2401.03568v2) 提供了横跨感知、执行和学习的分类视角。整理方法条目时，可对照以下维度，并按实际系统填写反馈来源和更新对象。

| 路线 | 典型输入与动作 | 反馈来源 | 更新对象 |
|---|---|---|---|
| 模型编排 | 截图、语言或结构化状态 → 工具或环境动作 | 工具回执、环境状态、人工纠正 | 当前计划与运行状态 |
| 推理时适应 | 观测和历史轨迹 → 重规划或技能调用 | 执行结果与任务断言 | 上下文、记忆或技能库，按实现区分 |
| 策略训练 | 多模态观测 → 离散动作、连续控制或动作序列 | 专家示范、环境奖励或人类偏好 | 策略参数 |

评测时区分多模态理解、单体执行和多体协作。VideoAnalytica 在综述中用于视频检索和问答。CuisineWorld 关注共享环境中的任务调度与协作效率，可与已收录的 MindAgent 交叉索引。入库时分别核实任务数据、评测代码与榜单状态。[原文 §9](https://arxiv.org/html/2401.03568v2#S9) · [MindAgent 项目页](https://mindagent.github.io/)

执行类评测参照[环境交互运行记录](../skills/agent-research-pipeline/references/experiment-template.md#41-环境交互运行记录)，用环境证据判断任务是否完成。

---

## 12. 通信与互操作协议（Communication & Interoperability）

**近期阅读**　[ELPAC](https://arxiv.org/abs/2612.39676)（预印本）。联合报告发送端长度、接收端处理开销与解码成本，区分通信效率和协议兼容性。

**定义**：研究智能体之间、智能体与工具/UI 之间的标准化通信。应分别检查检索遗漏、证据冲突与生成阶段对证据的误用。

**核心研究点**：
- Agent ↔ Agent 通信（A2A）
- Agent ↔ 工具通信（MCP）
- Agent ↔ UI 通信（A2UI）
- 互操作性与协议治理

**代表性协议**：
- MCP: Model Context Protocol. Anthropic, 2024-11（已移交 Linux 基金会 Agentic AI 基金会）. `[核实]`
- A2A Protocol。智能体之间的通信协议。[官方规范](https://a2a-protocol.org/latest/)
- A2UI Protocol。由消息描述并呈现用户界面的协议。[官方规范](https://a2ui.org/)

---

## 13. 知识工程、本体与 RAG（Knowledge Engineering, Ontology & RAG）

**近期阅读**　[ACDC](https://arxiv.org/abs/2612.40937)（预印本）。对照工程设计变量与原始需求，检查从知识图谱取回的依据。

**定义**：研究如何为智能体构建结构化、可推理、可重用的知识底座，覆盖本体工程、知识图谱与检索增强生成。应分别检查检索遗漏、证据冲突与生成阶段对证据的误用。

**核心研究点**：
- 本体工程（Ontology Engineering）：本体建模六要素、本体构建与维护、本体驱动让 AI 看懂企业业务
- 知识表示与推理（Knowledge Representation & Reasoning）：OWL/RDF、描述逻辑、本体推理
- 知识图谱（Knowledge Graph）：构建、表示、推理、与 LLM 互增强
- 神经符号推理（Neuro-Symbolic Reasoning）：LLM 生成 + 符号系统验证，可验证可解释推理链
- 场景图与空间本体（Scene Graph & Spatial Ontology）：3D/空间场景的结构化表示（与 3DGS/具身主线交汇）
- 检索增强生成（RAG）：朴素 RAG → 三路检索 + RRF → GraphRAG → 本体驱动 RAG
- LLM 辅助本体/知识图谱构建（LLM for KG construction）

**代表性论文与标准**：
- A Translation Approach to Portable Ontology Specifications. Gruber, Knowledge Acquisition, 1993.（本体经典定义）`[公认]`
- OWL Web Ontology Language: Reference / RDF. W3C 标准, McGuinness et al. `[公认]`
- A Survey on Knowledge Graphs: Representation, Acquisition, and Applications. Ji et al. IEEE TKDE, 2022. `[公认]`
- Reasoning over Knowledge Graphs: A Survey. Huang et al. IEEE TKDE. `[公认]`
- Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks. Lewis et al. NeurIPS 2020. `[公认]`
- Self-RAG: Learning to Retrieve, Generate, and Critique through Self-Reflection. 2023. `[公认]`
- GraphRAG. Microsoft, 2024. `[公认]`
- LLM Symbolic Reasoning 综述：迈向可验证、可解释、更可信的大模型推理范式. 2025-12. `[核实]`
- Neuro-Symbolic KG Construction via Ontology-grounded Correction. arXiv, 2026-10. `[核实]`

> 说明：本体在 LLM 时代有两条新研究路径值得深耕——(1) 用 LLM 自动构建本体/知识图谱，降低本体工程的人工成本；(2) 用本体为 LLM 提供结构化 ground 与可验证推理约束，缓解幻觉。

---

## 14. 人机协作与交互（Human-Agent Collaboration）

**近期阅读**　[EvolvingResearch](https://arxiv.org/abs/2612.41016)（预印本）。记录每轮用户新增要求与失效要求，按当轮评分规则比较研究结果。

**定义**：研究人与智能体的协同模式，含可解释性、信任、对话管理与拟人化仿真。

**核心研究点**：
- 人机协同决策
- 可解释性与信任
- 对话管理
- 拟人化智能体仿真

**代表性论文**：
- Generative Agents: Interactive Simulacra of Human Behavior. Park et al. UIST 2023. `[公认]`
- Generative Agent Simulations of 1,000 People. Park et al. 2024. `[核实]`

---

## 15. Agent 工程化与生产部署（Agent Engineering & Deployment）

**近期阅读**　[PeakShift](https://arxiv.org/abs/2612.38940)（预印本）。并发执行时同时记录主机内存峰值、吞吐和等待时长。

**定义**：研究从研究原型到生产系统的工程方法，含可靠性、可观测性、成本与落地方法论。

**核心研究点**：
- 执行框架（Harness）与可靠性
- 可观测性、成本控制、优雅降级
- 工程框架（LangChain / AutoGen / CrewAI / Letta）
- 行业落地方法论与 ROI 量化

**代表性文献**：
- Harness for Large Language Model Agents: A Survey. 2026. `[核实]`
- 工程框架：LangChain、AutoGen、CrewAI、Letta（开源生态，非论文）. `[公认]`

---

## 16. 代码与软件工程（Code & Software Agents）

**定义**　智能体在代码库、终端或图形界面中理解需求、修改软件并检验行为。要先说明允许查看哪些文件、测试和历史记录，以及修改必须保留哪些旧行为。

| 待回答的问题 | 研究入口 | 可核对的结果 |
| --- | --- | --- |
| 文件操作界面是否影响修复？ | [SWE-agent，NeurIPS 2024](https://proceedings.neurips.cc/paper_files/paper/2024/hash/5a7c947568c1b1328ccc5230172e1e7c-Abstract-Conference.html) | 固定模型与任务，比较接口变化后的解决率、步数和无效操作。 |
| 补丁是否引入回归？ | [Repair-the-Repair](https://arxiv.org/abs/2612.41320) | 分开报告原缺陷是否仍被修复和新增回归是否消失。 |
| 需求改变后哪些测试仍有效？ | [3DGameAgentBench](https://arxiv.org/abs/2612.41291) | 保存每一版的有效需求，在相应版本上回放测试。 |
| 账单差异来自哪里？ | [Context Has a Price](https://arxiv.org/abs/2611.22238) | 分列缓存输入、未缓存输入和输出量，按同一价格表重算。 |

---

## 核心期刊与会议（投稿/检索入口）

### 顶级会议（Agent 论文主要去向）
| 会议 | 全称 | 领域侧重 |
|---|---|---|
| **NeurIPS** | Annual Conf. on Neural Information Processing Systems | Agent 推理/学习/多智能体主战场 |
| **ICLR** | Int'l Conf. on Learning Representations | Agent 架构/规划/工具学习 |
| **ICML** | Int'l Conf. on Machine Learning | Agent 学习/世界模型 |
| **ACL / EMNLP / NAACL** | 计算语言学会议 | 意图识别/记忆/对话/工具 |
| **AAAI** | Association for the Advancement of AI | 记忆/多智能体（MemoryBank 即此） |
| **CVPR / ICCV / ECCV** | 计算机视觉会议 | 具身/多模态/世界模型 |
| **UIST / SIGCHI** | 人机交互会议 | 人机协作/拟人化（Generative Agents 即此） |
| **AAMAS** | Int'l Conf. on Autonomous Agents and Multi-Agent Systems | **Agent 专门会议**，MAS 首选 |
| **IJCAI** | Int'l Joint Conf. on AI | Agent 综合方向 |

### 核心期刊
| 期刊 | 全称 | 侧重 |
|---|---|---|
| **JAIR** | Journal of Artificial Intelligence Research | AI 综合综述 |
| **AIJ** | Artificial Intelligence（Elsevier） | AI 基础理论 |
| **TPAMI** | IEEE Trans. on Pattern Analysis and Machine Intelligence | 多模态/具身/视觉 |
| **TIST** | ACM Trans. on Intelligent Systems and Technology | 智能系统/Agent 应用 |
| **JAAMAS** | Journal of Autonomous Agents and Multi-Agent Systems | **Agent 专门期刊** |
| **Neural Networks** | Elsevier | 世界模型/学习 |
| **Pattern Recognition** | Elsevier | 感知/具身 |

### 中文核心期刊
- 计算机学报、软件学报、计算机研究与发展、自动化学报、图形学学报、中国图象图形学报（3DGS/具身/Agent 交叉）

---

## 引用核实与使用约定

早期条目沿用编制时的 `[核实]` 和 `[公认]` 标记。正式引用前，在论文集或期刊页核实作者、题名、年份和版本。arXiv 首次提交日期只表示预印本时间。引用数值时要回到论文中的表格，确认任务子集、模型版本和运行预算。

[方法库](../data/methods.json)中标记为 `source-review-needed` 的名称只作检索线索。[题录库](../data/papers.json)中 `evidence` 说明已核对的范围，核实题录不代表复现了结果。

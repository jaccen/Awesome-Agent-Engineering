# 2026-12-06 知识库更新

复核了六个知识库的入库条目。论文候选来自 [12 月 1–6 日的 arXiv 发现报告](../reports/arxiv-daily/)，以 arXiv 官方返回的标识符、题名、提交日期及摘要为准。框架和行业线索同时参考了 [11 月 30 日的周报](../reports/weekly-trending/2026-11-30.md)，并回查项目仓库、部署公告或融资公告。

| 知识库 | 本次新增 | 更新后记录数 |
|---|---:|---:|
| [方法](../data/methods.json) | +14 | 309 |
| [论文](../data/papers.json) | +21 | 1,603 |
| [框架与工具](../data/frameworks.json) | +3 | 62 |
| [行业案例](../data/industries.json) | +3 | 109 |
| [创业公司与产品](../data/startups.json) | +3 | 60 |
| [评测基准](../data/benchmarks.json) | +3 | 54 |
| 合计 | +47 | 2,197 |

合计按六个 JSON 主数组的记录数求和。同一工作可同时在论文库、方法库或基准库中出现。行业库包含 109 个案例，覆盖 17 个领域，其中 101 个标记为生产部署。论文库的 1,603 条记录中，有 738 条的 `published` 字段标注为 2026 年。

## 方法与模型

本轮方法更新覆盖现有 12 个类别。Next-WAM 的代码和模型检查点在论文中标为后续公开，本轮依据预印本收录模型方法。[Next-WAM 原文](https://arxiv.org/abs/2612.05971)

| 方法 | 类别 | 摘要核验内容 |
|---|---|---|
| [EmbodiedBrain](https://arxiv.org/abs/2611.39655) | Foundation & Architecture | A 3D visual harness with model-managed memory, a joint action space, and pluggable task interfaces. |
| [LAPA](https://arxiv.org/abs/2612.04158) | Planning & Reasoning | Adapts hierarchical world-model planning to predict where its own low-level controller will land. |
| [RectifyFlow](https://arxiv.org/abs/2612.01860) | Tool Use & Function Calling | Plans tool workflows in the cloud and selectively revises plans during local execution. |
| [SHARK](https://arxiv.org/abs/2612.05225) | Tool Use & Function Calling | A sequential head shares the executor backbone to propose roadmaps for evolving toolkits. |
| [S²Mem](https://arxiv.org/abs/2612.06133) | Memory & Context | Retains fleeting visual cues in multi-scale event memory for vision-language-action policies. |
| [ESTA-Mem](https://arxiv.org/abs/2612.05939) | Multi-Agent Systems | Compiles multi-agent visual reasoning trajectories into typed, auditable evidence records. |
| [Compose](https://arxiv.org/abs/2612.06202) | Code & Software Agents | Coordinates repository-specific coding agents and groups migration diffs and validation evidence for review. |
| [Next-WAM](https://arxiv.org/abs/2612.05971) | Embodied & Robotics Agents | Combines subtask guidance, future-view prediction, and continuous action generation for manipulation. |
| [CALICO](https://arxiv.org/abs/2612.03945) | World Models & Simulation | Propagates pairwise-calibrated errors when composing world models for risk-aware planning. |
| [SparseGUI](https://arxiv.org/abs/2612.02762) | Web & GUI Agents | Selects relevant screenshot tokens at decode time while retaining full-resolution interaction history. |
| [TutorialGUI](https://arxiv.org/abs/2611.41263) | Web & GUI Agents | Converts official software tutorials into reusable GUI skills through replay and exploration. |
| [CARE-VLA](https://arxiv.org/abs/2612.05148) | Knowledge & RAG Agents | Retrieves context-matched execution records as evidence for a frozen robot planner. |
| [PrismGuard](https://arxiv.org/abs/2612.06137) | Safety, Alignment & Evaluation | Tracks agent task state and scores structured risk signals before tool execution. |
| [RACE](https://arxiv.org/abs/2612.03366) | Agent Frameworks & Infrastructure | Maintains agent playbooks through rule-level utility estimation and gated edits. |

## 论文题录

| arXiv | 题名 | 首次提交日期 |
|---|---|---|
| [2611.39550](https://arxiv.org/abs/2611.39550) | A Subgoal-driven RL Framework for Improving Long-Horizon Web Agents | 2026-11-29 |
| [2611.39655](https://arxiv.org/abs/2611.39655) | EmbodiedBrain: 3D Visual Harness for Embodied Agents | 2026-11-29 |
| [2611.41263](https://arxiv.org/abs/2611.41263) | TutorialGUI: Towards Generalizable GUI Agents via Tutorial-Driven Skill Learning | 2026-11-30 |
| [2612.01134](https://arxiv.org/abs/2612.01134) | Agent-R: Making More Evidence Matter in Agentic Multi-Path Recommendation | 2026-12-01 |
| [2612.01860](https://arxiv.org/abs/2612.01860) | RectifyFlow: Plan Upfront, Rectify Selectively for Cost-Efficient Edge-Cloud Tool-Using Agents | 2026-12-01 |
| [2612.02762](https://arxiv.org/abs/2612.02762) | SparseGUI: Accelerating Long-Horizon GUI Agents with Learned Sparse Attention | 2026-12-01 |
| [2612.03366](https://arxiv.org/abs/2612.03366) | RACE: Rule-evolving Agentic Context Engineering | 2026-12-02 |
| [2612.03945](https://arxiv.org/abs/2612.03945) | CALICO: Why Planning Agents Become Overconfident When Composing Heterogeneous World Models | 2026-12-02 |
| [2612.04158](https://arxiv.org/abs/2612.04158) | Plan Where You Land: Closed-Loop Adaptation for Hierarchical World Models | 2026-12-02 |
| [2612.04598](https://arxiv.org/abs/2612.04598) | AudioAgentBench: Evaluating Multi-Turn Voice Agents on Real-World Tasks | 2026-12-02 |
| [2612.04946](https://arxiv.org/abs/2612.04946) | Predict the Product, Not the Observation: Product-Level World Models for Coding Agents | 2026-12-03 |
| [2612.05071](https://arxiv.org/abs/2612.05071) | Are They Really Multi-Agent? Architectures, Claims, and Containers in LangGraph Systems | 2026-12-03 |
| [2612.05148](https://arxiv.org/abs/2612.05148) | CARE-VLA: Context-Aware Retrieval of Execution Experience for Agentic VLA Planning | 2026-12-03 |
| [2612.05225](https://arxiv.org/abs/2612.05225) | SHARK: A Sequential Head for Agentic Roadmaps over Evolving ToolKits | 2026-12-03 |
| [2612.05657](https://arxiv.org/abs/2612.05657) | HarnessTax: How Much Does the Harness Matter for Coding Agents? | 2026-12-03 |
| [2612.05702](https://arxiv.org/abs/2612.05702) | A Survey for LLM Agent Trajectory Analysis: From Failure Attribution to Enhancement | 2026-12-03 |
| [2612.05939](https://arxiv.org/abs/2612.05939) | ESTA-Mem: Compiling Multi-Agent Trajectories into Auditable Memory for High-Resolution Visual Reasoning | 2026-12-03 |
| [2612.05971](https://arxiv.org/abs/2612.05971) | Next-WAM: Any-to-any World Action Model for Robotic Manipulation | 2026-12-03 |
| [2612.06133](https://arxiv.org/abs/2612.06133) | S$^2$Mem: From Sparse Cues to Decision-Relevant Memory in Vision-Language-Action Models | 2026-12-03 |
| [2612.06137](https://arxiv.org/abs/2612.06137) | Signals, Not Verdicts: Stateful Runtime Protection for Tool-Using Agents | 2026-12-03 |
| [2612.06202](https://arxiv.org/abs/2612.06202) | Compose: Orchestrating Coding Agents for Large-Scale Multi-Repository Code Migrations | 2026-12-03 |

## 框架与工具

- **Paperclip**。Self-hosted control plane for agent task assignment, spend tracking, and approval gates。[原始来源](https://github.com/paperclipai/paperclip)
- **Strands Harness SDK**。Python and TypeScript SDK for building agent harnesses with a provider-independent runtime。[原始来源](https://github.com/strands-agents/harness-sdk)
- **Pydantic AI**。Python agent framework with typed tools, output validation, and multiple model providers。[原始来源](https://github.com/pydantic/pydantic-ai)

## 行业案例

- **DBS Corporate Credit Assessment Agents**。智能体整合内部和公开资料，生成由信贷人员审阅的企业授信备忘录草稿。[原始来源](https://www.dbs.com/newsroom/DBS_scales_agentic_AI_to_transform_way_of_working_for_corporate_bankers_freeing_up_time_for_more_strategic_client_engagements)
- **Ingram Micro Xvantage Virtual DBA**。Cloud Run 智能体调用 Virtual DBA，诊断 Xvantage 的数据库问题并优化 SQL。[原始来源](https://cloud.google.com/customers/ingrammicro-alloydb)
- **AskBosch Gemini Enterprise**。博世员工通过内部 AskBosch 平台部署 Gemini Enterprise 智能体。[原始来源](https://cloud.google.com/blog/topics/google-cloud-next/welcome-to-google-cloud-next26)

## 创业公司与产品

- **Traversal**。面向故障调查、根因分析和修复流程的 AI 站点可靠性工程智能体。公司于 2026-11-03 公布 120 百万美元融资，轮次为 Series B。[原始来源](https://www.traversal.com/blog/traversal-series-b-120-million-ai-sre)
- **Finpilot**。用于机构投资研究、文档分析与周期性工作流的智能体。公司于 2026-11-04 公布 10 百万美元融资，轮次为 Series A。[原始来源](https://finpilot.ai/blog/finpilot-raises-10m-series-a)
- **Nebuly**。跨供应商分析企业 AI 智能体的使用情况、任务结果和经济价值。公司于 2026-11-12 公布 21 百万美元融资，轮次为 Series A。[原始来源](https://www.nebuly.com/blog/nebuly-raises-21m-series-a)

## 评测基准

- **AudioAgentBench**。使用固定音频轨迹评估多轮语音任务中的工具调用、状态跟踪与纠错。[原始来源](https://arxiv.org/abs/2612.04598)
- **WorkflowArena**。评估可执行多智能体工作流的交付成果和运行时任务委派。[原始来源](https://lab.einsia.ai/workflowarena/)
- **Agents' Last Exam**。使用可核查的成功标准评估智能体完成专业工作流的能力。[原始来源](https://agents-last-exam.org/)

## 部署安全与证据范围

AWS 于 12 月 1 日发布 Greenlight 预览。它在 AgentCore Gateway 或 Strands Box 执行人工审定的工具调用策略。这条托管服务发布收录在部署资料中，六库的本次入库合计只统计 JSON 记录。[AWS 官方发布](https://aws.amazon.com/about-aws/whats-new/2026/12/aws-greenlight-preview/)

核验范围包括题录及摘要、仓库与许可证、公开部署陈述、发行人公布的融资轮次和基准定义。历史条目沿用各自的来源与核验状态。论文结果、部署成效和榜单分数未做独立复现。未入选的发现条目继续保留在扫描报告中。

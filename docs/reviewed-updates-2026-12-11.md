# 2026-12-11 知识库更新

本轮检查 12 月 5–11 日（UTC）的论文首次提交，收录截至北京时间 12 月 11 日可查的条目。框架版本以本次读取的官方发布页为准，产业和融资记录包含前期遗漏的公告。

| 知识库 | 新增 | 更新后记录数 |
| --- | ---: | ---: |
| [方法](../data/methods.json) | 52 | 361 |
| [论文](../data/papers.json) | 77 | 1,680 |
| [框架与工具](../data/frameworks.json) | 0 | 62 |
| [行业案例](../data/industries.json) | 4 | 113 |
| [创业公司与产品](../data/startups.json) | 4 | 64 |
| [评测基准](../data/benchmarks.json) | 18 | 72 |
| 合计 | 155 | 2,352 |

合计按库计算。同一工作可同时作为论文和方法或评测基准收录。工程项目版本核对记录列于下文。上表以仓库实际入库记录为准。本轮也补查了此前标记待核验的方法。

## 论文与方法

从日报归档取得 237 个与现有库去重后的编号，并通过 arXiv 官方 API 全部重取。针对记忆、交互、感知、持续学习、工程和科学智能体等方向补查 7 组查询，增加 37 条不同题录。对 274 条题录按研究范围筛选，逐条核对入选论文的摘要。编号、标题、提交日期和一手摘要都有出处。论文记录保留简要内容与来源链接。[候选与收录清单](../reports/daily-updates/2026-12-11-source-review.json)

| 主题 | 本次纳入论文 |
| --- | ---: |
| Safety, Alignment & Evaluation | 13 |
| Embodied & Robotics Agents | 9 |
| World Models & Simulation | 8 |
| Code & Software Agents | 7 |
| Memory & Context | 7 |
| Multi-Agent Systems | 6 |
| Web & GUI Agents | 6 |
| Agent Frameworks & Infrastructure | 5 |
| Foundation & Architecture | 5 |
| Knowledge & RAG Agents | 4 |
| Tool Use & Function Calling | 3 |
| Planning & Reasoning | 3 |
| Human-Agent Collaboration | 1 |

代表工作包括从历史轨迹恢复压缩上下文的 [Context Bookmarking](https://arxiv.org/abs/2612.12493)、利用预测压缩指导会话调度的 [CARTA](https://arxiv.org/abs/2612.14381)，以及比较代码模式与原生工具调用计费的[跨供应商研究](https://arxiv.org/abs/2612.15434)。

模型补录 [Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B) 和 [Amazon Ergo](https://www.aboutamazon.com/amazon-ergo)。OpenFrogNano 按预印本收录。

此前待核验条目中，本轮补齐以下 8 条的出处。还有 66 条保留待核验状态。

- [Helix (Figure)](https://www.figure.ai/news/helix)
- [NVIDIA GR00T-N1.5](https://huggingface.co/nvidia/GR00T-N1.5-3B)
- [AGENTS](https://arxiv.org/abs/2309.07870)
- [SelfCheckGPT](https://aclanthology.org/2023.emnlp-main.557/)
- [AgentOps](https://github.com/AgentOps-AI/agentops)
- [ToolLearning](https://arxiv.org/abs/2405.17935)
- [MMInA](https://arxiv.org/abs/2404.09992)
- [UFO2](https://www.microsoft.com/en-us/research/publication/ufo2-the-desktop-agentos/)

## 工程项目和组件版本

| 项目 | 核验版本 | 变更 |
| --- | --- | --- |
| [OpenAI Agents SDK (Python)](https://github.com/openai/openai-agents-python/releases/tag/v0.27.0) | `v0.27.0` | Adds call IDs to realtime tool events and tracing. Closes MCP connections in reverse order after a retry. |
| [Microsoft Agent Framework](https://github.com/microsoft/agent-framework/releases/tag/python-1.27.0) | `python-1.27.0` | Preserves MCP information-flow labels and rejects absolute file checkpoint identifiers. |
| [OpenClaw](https://github.com/openclaw/openclaw/releases/tag/v2026.12.8) | `v2026.12.8` | Gateway release with published package and tag-pinned release verification records. |
| [OpenCode](https://github.com/anomalyco/opencode/releases/tag/v2.5.1) | `v2.5.1` | Keeps model and agent picker state in sync across clients and improves desktop tab updates. |
| [AgentScope](https://github.com/agentscope-ai/agentscope/releases/tag/v2.0.13) | `v2.0.13` | Adds Qwen4-Max and Kimi-K3.1-Pro DashScope model cards and fixes retrieval document handling. |
| [Hermes Agent](https://github.com/NousResearch/hermes-agent/releases/tag/v1.0.1) | `v1.0.1` | Stable patch for the CLI, desktop distribution, Docker and Hermes Cloud. |
| [Pydantic AI](https://github.com/pydantic/pydantic-ai/releases/tag/v2.80.0) | `v2.80.0` | Adds history-processing hooks and ships fixes for browser egress and tool data handling. |
| [LangGraph 核心](https://github.com/langchain-ai/langgraph/releases/tag/1.3.1) | `1.3.1` | Avoids redundant message copies and maintains a message ID index across supersteps. |
| [LangGraph CLI](https://github.com/langchain-ai/langgraph/releases/tag/cli%3D%3D0.5.1) | `cli==0.5.1` | The inmem extra now requires langgraph-api 0.20.1 or newer. Data-plane image commands honor the server type. |
| [DeerFlow](https://github.com/bytedance/deer-flow/releases/tag/v2.2.0) | `v2.2.0` | Adds scheduled workflows and supports running gateway subsystems across multiple instances. |

CrewAI 官方最新发布页仍指向已入库的 [1.15.51](https://github.com/crewAIInc/crewAI/releases/tag/1.15.51)。LangGraph CLI 独立记录组件版本。Microsoft Agent Framework 本次核对 Python 发行。GitHub API 返回限流，以官方发布页核对版本与发布时间。

## 行业案例与创业项目

- Northern Trust client onboarding agent。为 Front Office Solutions 平台的机构客户开户流程准备数据。 [production](https://news.microsoft.com/source/2026/11/09/northern-trust-and-microsoft-frontier-company-collaborate-to-transform-client-onboarding-through-ai)
- Pushpay Jean-Paul。回答产品问题并分析销售通话。写入业务系统前需由员工确认。 [production](https://aws.amazon.com/blogs/apn/running-snaplogic-jean-paul-in-production-on-amazon-bedrock/)
- Microsoft HR Frontier Tuning。使用遵循企业政策的模拟工作流，对复杂人力资源任务的智能体进行调优和评估。 [evaluation](https://www.microsoft.com/insidetrack/blog/tuning-ai-agents-for-complex-hr-work-at-microsoft/)
- Broker WorkBench agent-assisted delivery。项目团队报告了如何用编码智能体实现并验证保险软件改动。 [experience-report](https://arxiv.org/abs/2612.15607)

- GovAI。为地方政府提供员工报告、记录请求和无障碍修订智能体。 $10M Series A (announced 2026-12-02)。[公告](https://govai.com/press/govai-series-a-and-agents/)
- Concept。开发 Operator，一款根据公司目标及分配的工具开展工作的智能体。 $18M Seed (announced 2026-12-08)。[公告](https://www.fidelity.com/news/article/technology/202612081200BIZWIRE_USPR_____20261208_BW948158)
- Reflexivity。为机构用户提供智能体辅助的投资研究和数据接入。 $52M Series C (announced 2026-12-08)。[公告](https://www.globenewswire.com/news-release/2026/12/08/3416937/0/en/reflexivity-raises-52-million-series-c-led-by-lseg.html)
- Punctua。为企业部署 Claude 工作流提供工程团队和部署工具。 Funding announced 2026-12-09; amount and stage undisclosed。[公告](https://venturebeat.com/business/punctua-launches-to-put-claude-to-work-inside-the-worlds-largest-enterprises)

GovAI 公告给出的本轮融资为 1,000 万美元，累计融资为 1,800 万美元。Punctua 公告未列金额与轮次。

## 评测与数据可用性

| 基准 | 领域 |
| --- | --- |
| [CATCH](https://arxiv.org/abs/2612.15367) | General Agent |
| [Robot Daily Exam](https://arxiv.org/abs/2612.15352) | Embodied Agent |
| [RoboExam](https://arxiv.org/abs/2612.15228) | Embodied Agent |
| [FairACT](https://arxiv.org/abs/2612.14847) | Safety |
| [DuplexWorld-Omni](https://arxiv.org/abs/2612.14354) | Tool-User Interaction |
| [TWMI-Bench](https://arxiv.org/abs/2612.13699) | Multimodal Knowledge Work |
| [VLA-HIL](https://arxiv.org/abs/2612.13613) | Embodied Agent |
| [PrototypeBench](https://arxiv.org/abs/2612.13404) | Embodied Agent |
| [Spec2Repo](https://arxiv.org/abs/2612.13254) | Software Engineering |
| [WorldTruth](https://arxiv.org/abs/2612.11851) | Embodied Agent |
| [WebArena-Drift](https://arxiv.org/abs/2612.11614) | Web Agent |
| [Humanoid World](https://arxiv.org/abs/2612.11498) | Embodied Agent |
| [ClickWise](https://arxiv.org/abs/2612.11116) | Web Agent |
| [AutoResearch Arena](https://arxiv.org/abs/2612.10395) | Research Agent |
| [HER-Bench](https://arxiv.org/abs/2612.09903) | Research Agent |
| [Lab-Games](https://arxiv.org/abs/2612.09581) | Research Agent |
| [DemoShift-Bench](https://arxiv.org/abs/2612.08887) | Embodied Agent |
| [Gray Swan Reward Hacking](https://grayswan.ai/hazards/methodology) | Safety |

核对了 [ClickWise 数据卡](https://huggingface.co/datasets/yoonsik-park/clickwise)及其代码。标注采用 CC BY 4.0，截图仅限研究用途。[DuplexWorld-Omni](https://huggingface.co/datasets/CentificResearchLab/duplex-world-omni)的数据卡声明 MIT，随附的第三方资源适用各自条款。[HER-Bench](https://github.com/kekekawaii2839/her-bench)公开了代码仓库，数据包尚未下载核验。[Spec2Repo](https://openenvision.org/Spec2Repo/)公开了项目页和榜单，项目页标记代码待发布。另核对了 [EmiliaDuplex](https://huggingface.co/datasets/AmphionLive/EmiliaDuplex)和 [CoWorld](https://huggingface.co/datasets/Chandler-Shen/CoWorld)的访问条件，分别需要自动审批和人工审批。

历史基准补齐了正式出处。[BigCodeBench，ICLR 2025](https://proceedings.iclr.cc/paper_files/paper/2025/hash/a6a90bcc2aa470c3871b2d39a67d26e8-Abstract-Conference.html) · [VLABench，ICCV 2025](https://openaccess.thecvf.com/content/ICCV2025/html/Zhang_VLABench_A_Large-Scale_Benchmark_for_Language-Conditioned_Robotics_Manipulation_with_Long-Horizon_ICCV_2025_paper.html)

本轮核查覆盖任务定义、题录、数据卡和发布页。基准运行、指标复现、数据包完整性和正式发表去向另依具体记录。

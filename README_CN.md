# Awesome Agent Engineering

这里整理 AI 智能体相关的论文、评测基准、工具和应用案例。下表是各目录的入口。

[English](README.md) · 中文 · [核验更新](https://github.com/jaccen/Awesome-Agent-Engineering/releases)

[12 月 29 日核验更新](docs/reviewed-updates-2026-12-29.md) · [部署检查](docs/deployment-security-2026-12-29.md) · [审核范围与待办](reports/daily-updates/2026-12-29.md)

## 总览

| 模块 | 可以解决什么问题 | 从这里开始 |
| --- | --- | --- |
| [研究](#研究) | 有哪些相关论文、代表方法和可对照的基线？ | [Agent 研究图谱](references/agent-research-areas.md) |
| [评测](#评测) | 哪个 benchmark 能测到我关心的能力？ | [GUI Agent 评测选型与模板](docs/gui-agent-benchmarks-cn.md) |
| [工程](#工程) | 哪些框架和组件能满足实现与部署需求？ | [框架与工具](#框架与工具) |
| [产业与生态](#产业与生态) | 哪些场景已经落地？有哪些产品可参考？ | [行业案例](docs/industries.md) · [产品目录](docs/startups.md) |
| [GPT-6.3 Astra 专栏](docs/gpt-6.3-astra-cn.md) | 哪些作品值得看？如何复用做法、检验效果？ | [在线浏览 Astra Lab](https://jaccen.github.io/Awesome-Agent-Engineering/) · [湖上晚归](docs/gpt-6.3-astra-cn.md#hushang-wangui) · [案例画廊](docs/gpt-6.3-astra-cn.md#gallery) · [多智能体短片](docs/gpt-6.3-astra-cn.md#lanternfall) · [作品投稿](https://github.com/jaccen/Awesome-Agent-Engineering/issues/new?template=astra.yml) |

## 研究

可按[研究图谱](references/agent-research-areas.md)找代表工作，或在[论文与技术资料索引](data/papers.json)中查找条目。引用前请查看出处和核验状态。

### 学术研究 — 方法库

<details>
<summary>方法分类与研究资料</summary>

<!-- kb:methods -->415<!-- /kb --> 条方法与项目记录，分为 <!-- kb:methods-categories -->12<!-- /kb --> 类。

| 类别 | 数量 | 代表方法 |
|------|------|----------|
| 基础架构 | <!-- kb:methods/Foundation & Architecture -->50<!-- /kb --> | ReAct、Reflexion、Toolformer、Voyager、MetaGPT、DuplexOne |
| 规划与推理 | <!-- kb:methods/Planning & Reasoning -->23<!-- /kb --> | Chain-of-Thought、Tree of Thoughts、LLM+P、Intent2Query |
| 工具使用 | <!-- kb:methods/Tool Use & Function Calling -->28<!-- /kb --> | Gorilla、ToolLLM、ToolPlanner、ToolNet、API-Bank |
| 记忆与上下文 | <!-- kb:methods/Memory & Context -->31<!-- /kb --> | MemGPT、Mem0、A-MEM、Cyrene、WeaveMem、Remnant |
| 多智能体系统 | <!-- kb:methods/Multi-Agent Systems -->33<!-- /kb --> | AgentScope、AgentVerse、Ramulus、ProcEvo、RoMem |
| 代码与软件 Agent | <!-- kb:methods/Code & Software Agents -->38<!-- /kb --> | SWE-agent、OpenHands、Agentless、CodeAct、Hinge |
| 具身与机器人 Agent | <!-- kb:methods/Embodied & Robotics Agents -->45<!-- /kb --> | OpenVLA、RDT-1B、CRANE、GroundedRUA、π1 |
| 世界模型与仿真 | <!-- kb:methods/World Models & Simulation -->38<!-- /kb --> | DreamerV3、Genie、World2Code、SplatWorlds、Trace2World |
| Web 与 GUI Agent | <!-- kb:methods/Web & GUI Agents -->45<!-- /kb --> | Mind2Web、WebArena、OSWorld、Browser Use、ColorGUI |
| 知识与 RAG Agent | <!-- kb:methods/Knowledge & RAG Agents -->25<!-- /kb --> | GraphRAG、RAPTOR、LightRAG、Agentic-DocVQA、PaperTrail |
| 安全对齐与评估 | <!-- kb:methods/Safety, Alignment & Evaluation -->28<!-- /kb --> | GAIA、AgentBench、Agent-SafetyBench、AgentDAM、DiffScope |
| 框架与基础设施 | <!-- kb:methods/Agent Frameworks & Infrastructure -->31<!-- /kb --> | LangChain、LangGraph、PydanticAI、BenchSage、PeakShift |

其中 <!-- kb:methods-unverified -->56<!-- /kb --> 条历史方法仍待核对来源。引用时请排除标为 `source-review-needed` 的记录。

[方法库](data/methods.json) · [研究图谱](references/agent-research-areas.md) · [科研审阅分工](references/agent-research-expert-team.md)

</details>

<a name="ai-技能"></a>

### agent-research-pipeline

[科研技能](skills/agent-research-pipeline/SKILL.md)包括选题、文献检索、实验设计和审稿自查。可直接使用[实验模板](skills/agent-research-pipeline/references/experiment-template.md)，或查看[写作案例](skills/agent-research-pipeline/references/top-paper-samples/)、[写作指南](skills/agent-research-pipeline/references/writing-style-guide.md)和[投稿入口](skills/agent-research-pipeline/references/venues.md)。投稿要求以当届官方通知为准。

[CLAUDE.md](CLAUDE.md)和 [Cursor 规则](.cursor/rules/agent-research.mdc)记录了各自的项目指令。

## 评测

先明确要验证的能力，再核对任务和成功条件。普通网页工作流优先看 **WebArena**，依赖网页视觉线索的任务看 **VisualWebArena**，涉及桌面和跨应用操作的任务看 **OSWorld**。

[对比 WebArena、VisualWebArena 和 OSWorld](docs/gui-agent-benchmarks-cn.md) · [复制评测模板](docs/gui-agent-eval-template.md) · [复现 MiniWoB++ 跑测](docs/gui-agent-benchmarks-cn.md#跑一次可复现的浏览器评测) · [浏览完整评测库](data/benchmarks.json)

### 评测基准

<details>
<summary>各类评测基准</summary>

**<!-- kb:benchmarks -->92<!-- /kb --> 个评测基准**，按任务类型查看。

| 任务类型 | 代表基准 |
|--------|-----------|
| 通用 Agent | GAIA, AgentBench, MINT-Bench, Agent Planning Benchmark (APB) |
| 软件工程 | SWE-bench, SWE-bench Verified, HumanEval, MBPP, LiveCodeBench, BigCodeBench, Senior SWE-bench, Repair-the-Repair |
| 网页与 GUI | Mind2Web、WebArena、OSWorld、WebShop、VisualWebArena、AndroidArena、PrefGUI-Bench |
| 工具使用 | ToolBench, API-Bank, Tau-Bench |
| 具身 Agent | VLABench, CALVIN, RoboCasa, LIBERO, ALFRED |
| 安全 | Agent-SafetyBench, AdvBench, HarmBench, AgentDAM, AILuminate Agentic Security 1.0 |
| 科研 Agent | MLAgentBench, MLE-Bench, EvolvingResearch, AutoResearch Arena |
| 数据科学 | DS-1000 |
| 多 Agent 编排 | WorkflowArena, SwarmZoo |
| 工具与用户交互 | AudioAgentBench |
| 专业工作流 | Agents’ Last Exam, TheAgentCompany, CADFlow |
| 多模态知识工作 | MKA, Beyond Recall, LifeTrail |

会议与原始链接见 [评测基准数据](data/benchmarks.json)。

</details>

## 工程

[部署前核对依赖版本和共享权限](docs/deployment-security-2026-12-29.md) · [框架版本与归档状态](docs/reviewed-updates-2026-12-29.md#engineering)

先确定需求落在哪一层，例如编排、记忆或可观测性。用 [框架与工具库](data/frameworks.json) 筛选候选方案，再在相同的 [评测条件](#评测) 下比较。

<a name="产业落地--框架与基准"></a>

### 框架与工具

<details>
<summary>按层查看框架与工具</summary>

**<!-- kb:frameworks -->80<!-- /kb --> 个框架与工具**，按工程层级查看。

| 层级 | 框架 |
|------|------|
| 编排 | LangChain、LangGraph、AutoGen（已归档）、CrewAI、AgentScope、OpenAI Agents SDK、Microsoft Agent Framework、Google ADK、DSPy、smolagents、Pydantic AI、Strands Harness SDK、Paperclip |
| RAG | LlamaIndex、Haystack、RAGFlow、Dify、AnythingLLM |
| 代码 Agent | OpenHands、SWE-agent、Aider、Cline、OpenCode、Codex CLI、Pi、DeerFlow |
| Web 自动化 | Browser Use、Playwright、Crawl4AI、Firecrawl |
| 记忆 | Mem0、Letta、Graphiti、Headroom |
| 工具与 MCP | MCP、MCP Registry、MCP Reference Servers、Playwright MCP、Chrome DevTools MCP、Context7、Composio |
| 推理服务 | vLLM、Ollama、LiteLLM |
| 可观测性 | Phoenix、LangSmith、Langfuse、Helicone |
| 安全 | Guardrails AI、NeMo Guardrails、Llama Guard |
| 界面 | Open WebUI、LibreChat、LobeHub |
| 通用智能体 | Goose、Hermes Agent、Nanobot、OpenClaw |

</details>

## 产业与生态

在 [行业案例](docs/industries.md) 里找相近流程并核对部署状态，在 [创业公司与产品目录](docs/startups.md) 里按类别找产品。把案例里的运行条件带回自己的 [工程选型](#工程)。

### 行业应用与产品

<details>
<summary>按领域查看行业案例</summary>

**<!-- kb:industries -->125<!-- /kb --> 条行业记录**，覆盖 <!-- kb:industries-domains -->17<!-- /kb --> 个领域，其中 <!-- kb:industries-production -->50<!-- /kb --> 条有来源报告的实际使用或上线记录。该数字不代表目前仍在运行，也不代表已验证收益。

| 领域 | 数量 | 亮点 |
|------|------|------|
| 金融 | <!-- kb:industries/Finance -->15<!-- /kb --> | 摩根大通 COiN、Klarna AI、DBS 企业授信评估智能体 |
| 医疗 | <!-- kb:industries/Healthcare -->10<!-- /kb --> | Nuance DAX、Epic Art、Hippocratic AI、Nabla |
| 政务 | <!-- kb:industries/Government -->11<!-- /kb --> | 新加坡 VICA、哈尔滨智聊通办、英国 GOV.UK Chat |
| 制造 | <!-- kb:industries/Manufacturing -->9<!-- /kb --> | 西门子 Industrial Copilot、NVIDIA Omniverse、AskBosch Gemini Enterprise |
| 法律 | <!-- kb:industries/Legal -->7<!-- /kb --> | Harvey AI、Lexis+ AI、CoCounsel |
| 教育 | <!-- kb:industries/Education -->7<!-- /kb --> | Khanmigo、Duolingo Max、松鼠 AI |
| 客服 | <!-- kb:industries/Customer Service -->9<!-- /kb --> | Salesforce Einstein、Zendesk AI、Sierra AI |
| RPA | <!-- kb:industries/RPA & Automation -->6<!-- /kb --> | UiPath AI Center、Automation Anywhere、微软 Copilot Studio |
| 零售电商 | <!-- kb:industries/Retail & E-commerce -->6<!-- /kb --> | Alexa for Shopping、Shopify Sidekick、淘宝千问购物助手 |
| 研发 | <!-- kb:industries/Research & Development -->6<!-- /kb --> | AlphaFold Server、Sakana AI Scientist、OpenAI o1 评估 |
| 人力 | <!-- kb:industries/Human Resources -->5<!-- /kb --> | Workday AI、Eightfold AI |
| IT 运维 | <!-- kb:industries/IT Operations -->10<!-- /kb --> | PagerDuty AIOps、Datadog AI、WEX MCP Gateway、Zuora CRE agent |
| 物流 | <!-- kb:industries/Logistics -->5<!-- /kb --> | Maersk StarConnect、Flexport AI、DHL Supply Chain |
| 房地产 | <!-- kb:industries/Real Estate -->4<!-- /kb --> | Zillow Zestimate、Redfin AI、Compass AI |
| 媒体内容 | <!-- kb:industries/Media & Content -->5<!-- /kb --> | Adobe Firefly、Jasper AI、Synthesia、Canva |
| 电信 | <!-- kb:industries/Telecommunications -->6<!-- /kb --> | 广东电信 10000 号、SK Telecom A.、Ask AT&T、mobilezone |
| 能源 | <!-- kb:industries/Energy -->4<!-- /kb --> | Google DeepMind 数据中心冷却、壳牌、GS Caltex、Enel |

完整数据见 [`data/industries.json`](data/industries.json)。

</details>

### 创业公司与产品

<details>
<summary>按类别查看创业公司与产品</summary>

**<!-- kb:startups -->72<!-- /kb --> 条创业公司与产品记录**，涵盖基础模型到机器人。以下为部分分类，[完整目录](docs/startups.md)列出全部分类。

| 分类 | 数量 | 代表公司 |
|------|------|----------|
| 基础模型 | <!-- kb:startups/Foundation Models -->12<!-- /kb --> | OpenAI、Anthropic、xAI、Mistral AI、DeepSeek |
| 代码 Agent | <!-- kb:startups/Code Agents -->8<!-- /kb --> | Cognition（Devin）、Anysphere（Cursor）、Amp |
| 客服 Agent | <!-- kb:startups/Customer Service Agents -->4<!-- /kb --> | Sierra AI、Decagon、Forethought |
| 行动 Agent | <!-- kb:startups/Action Agents -->3<!-- /kb --> | Adept AI、MultiOn AI、Imbue |
| Agent 记忆 | <!-- kb:startups/Agent Memory -->3<!-- /kb --> | Mem0、Zep、Letta |
| 基础设施 | <!-- kb:startups/Agent Infrastructure -->10<!-- /kb --> | LangChain、CrewAI、LlamaIndex、Langfuse、Daytona |
| 机器人 Agent | <!-- kb:startups/Robotics Agents -->6<!-- /kb --> | Physical Intelligence、Figure AI、1X |
| 自动驾驶与自主任务 | <!-- kb:startups/Autonomous Agents -->3<!-- /kb --> | Wayve、Waabi、Manus |
| 角色 Agent | <!-- kb:startups/Character Agents -->2<!-- /kb --> | Inworld AI、Character.AI |

完整数据见 [`data/startups.json`](data/startups.json)。

</details>

### 配套专著

[《AI 落地工程：从数据治理到超级智能体》](https://jaccen.github.io/AI-deployment-engineering/)是独立维护的书稿，讨论数据治理、知识工程和智能体部署。本仓库通过 [`deployment-book/`](deployment-book/) 固定一个版本。

```bash
git submodule update --init --recursive
```

## 数据与维护

在 [GitHub Releases](https://github.com/jaccen/Awesome-Agent-Engineering/releases) 查看核验更新。选择 **Watch → Custom → Releases** 订阅发布通知。点 Star 可以把仓库留到下次做评测时使用。

六个知识库共有 <!-- kb:total -->2564<!-- /kb --> 条机器可读 JSON 记录，部分条目出现在多个库。定期扫描用于发现候选条目，由维护者核对来源后收录。可查阅 [12 月 29 日更新](docs/reviewed-updates-2026-12-29.md)、[准确性核查记录](docs/accuracy-audit-2026-12-11.md)和[更新日志](changelog/)。

### 快速开始

```bash
git clone https://github.com/jaccen/Awesome-Agent-Engineering.git
cd Awesome-Agent-Engineering
python -c "import json; from pathlib import Path; data=json.loads(Path('data/methods.json').read_text(encoding='utf-8')); print(*[m['name'] for m in data['methods'] if m['category'] == 'Web & GUI Agents'], sep=chr(10))"
python -m json.tool reports/weekly-trending/latest.json
python scripts/validate_kb.py
```

### 自动更新流水线

<details>
<summary>发现计划与校验命令</summary>

两个 GitHub Actions 工作流运行下列扫描。

| 扫描 | 频率 | 数据源 | 输出 |
|------|------|--------|------|
| **arXiv 发现** | 每日（北京时间 06:00 / UTC 22:00） | 8 组 arXiv 查询 | `reports/arxiv-daily/` |
| **GitHub 仓库** | 每周一（UTC 06:00） | GitHub Search API，7 个 Agent 相关查询，筛选近期更新且总 star 数达到各查询门槛的仓库 | `reports/weekly-trending/` |
| **Hugging Face 模型** | 每周一（北京时间 14:00） | 按标签查询，使用 Hub 的趋势分数排序 | `reports/weekly-trending/` |

扫描结果写入报告目录。收录条目时再核对来源。

```bash
# 手动运行扫描
python scripts/daily_arxiv_scan.py 3 --output-dir .temp/arxiv  # 扫描最近 3 天的 arXiv
python scripts/review_arxiv_candidates.py --limit 5 --output-dir .temp/review
python scripts/weekly_industry_scan.py --output-dir .temp/weekly  # 扫描 GitHub + HuggingFace 趋势
python scripts/validate_kb.py               # 校验全部六个知识库
```

</details>

### 科研检索工具

<details>
<summary>检索工具与使用说明</summary>

查看 [科研检索集成说明](integrations/research-tools/README.md)，了解 scholar-mcp、scihub-cli 和 research-fetch-skill 的安装方式、使用示例及核验状态。

</details>

## 贡献

新增或更正条目时请附原始来源。提交步骤见[贡献指南](CONTRIBUTING.md)。

## 许可证

[Apache-2.0](LICENSE) 适用于本项目以该许可证发布的材料。引用和随附的第三方材料按各自权利声明使用。[数据产品登记说明](docs/data-registration.md#数据产品登记)。

审核收录记录：[2026-10-30](docs/reviewed-updates-2026-10-30.md) | [2026-11-06](changelog/2026-11-06.md) | [2026-11-15](docs/reviewed-updates-2026-11-15.md) | [2026-12-06](docs/reviewed-updates-2026-12-06.md) | [2026-12-11](docs/reviewed-updates-2026-12-11.md) | [2026-12-29](docs/reviewed-updates-2026-12-29.md).

相关项目 · [Awesome-Gaussian-Skills](https://github.com/jaccen/Awesome-Gaussian-Skills)

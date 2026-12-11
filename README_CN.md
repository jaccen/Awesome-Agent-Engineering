# Awesome Agent Engineering

从相关论文和方法出发，选评测基准、比较实现方案，再用产业案例判断落地条件。仓库收录研究、评测、工程和产业资料，并提供原始来源。

[English](README.md) · 中文

## 总览

| 模块 | 可以解决什么问题 | 从这里开始 |
| --- | --- | --- |
| [研究](#研究) | 有哪些相关论文、代表方法和可对照的基线？ | [Agent 研究图谱](references/agent-research-areas.md) |
| [评测](#评测) | 哪个 benchmark 能测到我关心的能力？ | [GUI Agent 评测选型](docs/gui-agent-benchmarks-cn.md) |
| [工程](#工程) | 哪些框架和组件能满足实现与部署需求？ | [框架与工具](#框架与工具) |
| [产业与生态](#产业与生态) | 哪些场景已经落地？有哪些产品可参考？ | [行业案例](docs/industries.md) · [产品目录](docs/startups.md) |

研究用于界定能力和基线，评测把问题转成可检验的任务，工程提供可在同一条件下比较的实现。产业案例补充解释评测结果时需要考虑的部署条件。

## 研究

先用 [Agent 研究图谱](references/agent-research-areas.md) 定位代表工作，再到 [论文库](data/papers.json) 查原始来源和核验状态。[科研技能](#agent-research-pipeline) 提供文献检索流程和实验设计模板。

### 学术研究 — 方法库

<details>
<summary>方法分类与研究资料</summary>

**<!-- kb:methods -->309<!-- /kb --> 个已验证方法**，<!-- kb:methods-categories -->12<!-- /kb --> 个类别，覆盖 Agent 研究全栈：

| 类别 | 数量 | 代表方法 |
|------|------|----------|
| 基础架构 | <!-- kb:methods/Foundation & Architecture -->34<!-- /kb --> | ReAct、Reflexion、AutoGPT、Toolformer、Voyager、MetaGPT、AutoGen |
| 规划与推理 | <!-- kb:methods/Planning & Reasoning -->19<!-- /kb --> | Chain-of-Thought、Tree of Thoughts、LLM+P、Self-Refine |
| 工具使用 | <!-- kb:methods/Tool Use & Function Calling -->24<!-- /kb --> | Gorilla、ToolLLM、ToolkenGPT、AnyTool |
| 记忆与上下文 | <!-- kb:methods/Memory & Context -->19<!-- /kb --> | MemGPT、Mem0、Letta、A-MEM、CoALA |
| 多智能体系统 | <!-- kb:methods/Multi-Agent Systems -->24<!-- /kb --> | ChatDev、AgentVerse、MoA、AgentScope、Camel-AI OWL |
| 代码与软件 Agent | <!-- kb:methods/Code & Software Agents -->35<!-- /kb --> | SWE-agent、Devin、OpenHands、Agentless、SWE-bench |
| 具身与机器人 Agent | <!-- kb:methods/Embodied & Robotics Agents -->35<!-- /kb --> | RT-1/2、OpenVLA、π0、GR00T N1、RDT-1B |
| 世界模型与仿真 | <!-- kb:methods/World Models & Simulation -->23<!-- /kb --> | DreamerV3、Genie、DIAMOND、Sora、Oasis |
| Web 与 GUI Agent | <!-- kb:methods/Web & GUI Agents -->40<!-- /kb --> | Mind2Web、WebArena、OSWorld、Browser Use、OmniParser |
| 知识与 RAG Agent | <!-- kb:methods/Knowledge & RAG Agents -->16<!-- /kb --> | RAG、Self-RAG、GraphRAG、RAPTOR、LightRAG |
| 安全对齐与评估 | <!-- kb:methods/Safety, Alignment & Evaluation -->20<!-- /kb --> | GAIA、AgentBench、ToolEmu、InjecAgent |
| 框架与基础设施 | <!-- kb:methods/Agent Frameworks & Infrastructure -->20<!-- /kb --> | LangChain、LangGraph、AutoGen、Swarm、Smolagents, Pydantic AI, Strands Harness SDK, Paperclip |

完整数据见 [`data/methods.json`](data/methods.json)。

<details>
<summary><b>研究图谱与科研专家团 →</b></summary>

- **[`references/agent-research-areas.md`](references/agent-research-areas.md)** — AI/Agent 16 个核心研究领域（意图识别、记忆、规划、工具使用、世界模型、知识工程与本体等），含代表性论文与 venue 核实
- **[`references/agent-research-expert-team.md`](references/agent-research-expert-team.md)** — AI/Agent 论文科研专家团：9 角色（R1-R9）覆盖选题评估、实验设计、写作、审稿、投稿检查；含已核实期刊论文与投稿速查表

</details>

</details>

<a name="ai-技能"></a>

### agent-research-pipeline

<details>
<summary>科研技能流程与资源</summary>

**位置：** [`skills/agent-research-pipeline/`](skills/agent-research-pipeline/)

面向 AI/Agent 论文的一站式科研辅导，覆盖全生命周期 8 阶段：

| 阶段 | 职责 |
|---|---|
| 1. 选题评估 | 五维评估 + 致命伤审计 + 可行性检查 |
| 2. 论文骨架 | 思维模板七格 + 四点自洽检查 |
| 3. 文献检索 | 多源检索（arXiv/Scholar/GitHub/HF）+ 知识库查询 + 引用核实 |
| 4. 绘图制表 | 三核心图设计 + 工具选型 + 质量检查 |
| 5. 实验设计 | 假设→实验矩阵→指标→基准→消融设计 |
| 6. 数据分析 | 统计报告 + 可视化 + 归因分析 |
| 7a. 润色 | 语法 + 术语 + 去AI味 + claim校准 |
| 7b. 审稿自查 | 三身份交叉审查 + 33条拒稿规律 |
| 8. 返修改稿 | 逐条回复策略 + Cover Letter + Marked Manuscript |

**知识库挂接：** 查询 `data/methods.json`（<!-- kb:methods -->309<!-- /kb -->）、`data/frameworks.json`（<!-- kb:frameworks -->62<!-- /kb -->）、`data/benchmarks.json`（<!-- kb:benchmarks -->54<!-- /kb -->）、`data/papers.json`（<!-- kb:papers -->1603<!-- /kb --> 篇论文）及 `references/agent-research-areas.md`（16 领域），确保每个回答有据可查。

**内置参考文件：**
- [`references/writing-style-guide.md`](skills/agent-research-pipeline/references/writing-style-guide.md) — 顶刊写作风格指南（基于 6 篇高影响论文源码逐篇分析：Abstract 五句模板、引言三驱动、贡献声明三格式、四类论文模板速查）
- [`references/top-paper-samples/`](skills/agent-research-pipeline/references/top-paper-samples/) — 6 篇典范论文 PDF + LaTeX 源码（Transformer/CoT/ReAct/Toolformer/3DGS/Generative Agents，均经 arXiv 官方核实）
- [`paper-database.md`](skills/agent-research-pipeline/references/paper-database.md) — 16 子领域精选论文（含 7 个 GitHub 策展项目共收的 133 篇高影响力论文；NeurIPS 2026 EvoMemBench/LITMUS、ICLR 2026 LightMem、AAMAS 2026 μACP 等）
- [`references/venues.md`](skills/agent-research-pipeline/references/venues.md) — 15 顶会 + 20 期刊，含 CCF 分级、页数、截稿、审稿偏好
- [`references/experiment-template.md`](skills/agent-research-pipeline/references/experiment-template.md) — 可直接填充的实验模板（贡献-实验映射、消融设计、多种子统计、negative results、投稿前自检清单）
- [`data/papers.json`](data/papers.json) — 机器可读论文库（<!-- kb:papers -->1603<!-- /kb --> 篇，标题、出处、核实状态和分类）

**编辑器集成：** [`CLAUDE.md`](CLAUDE.md)（Claude Code/通用 AI 项目指令）与 [`.cursor/rules/agent-research.mdc`](.cursor/rules/agent-research.mdc)（Cursor 自动激活规则）已配置，在 VS Code/Cursor 中编辑论文相关文件时自动加载本技能指引。

</details>

## 评测

先明确要验证的能力，再核对任务和成功条件。普通网页工作流优先看 **WebArena**，依赖网页视觉线索的任务看 **VisualWebArena**，涉及桌面和跨应用操作的任务看 **OSWorld**。

[查看三套基准的对比与选型例子](docs/gui-agent-benchmarks-cn.md) · [浏览完整评测库](data/benchmarks.json)

### 评测基准

<details>
<summary>各类评测基准</summary>

**<!-- kb:benchmarks -->54<!-- /kb --> 个评测基准**，按任务类型查看。

| 任务类型 | 代表基准 |
|--------|-----------|
| 通用 Agent | GAIA, AgentBench, MINT-Bench, AgentBench-Multi |
| 软件工程 | SWE-bench, SWE-bench Verified, HumanEval, MBPP, LiveCodeBench, BigCodeBench, MLE-Bench |
| 网页 Agent | Mind2Web, WebArena, OSWorld, WebShop, VisualWebArena, WorkArena, GUI-World |
| 工具使用 | ToolBench, API-Bank, Tau-Bench |
| 具身 Agent | VLABench, CALVIN, RoboCasa, LIBERO, ALFRED |
| 安全 | Agent-SafetyBench, AdvBench, HarmBench, InjecAgent, GreyZone |
| 科研 Agent | MLAgentBench, DS-1000, TheAgentCompany |
| 多 Agent 编排 | WorkflowArena |
| 工具与用户交互 | AudioAgentBench |
| 专业工作流 | Agents’ Last Exam |
| 多模态知识工作 | MKA (Multimodal Knowledge Agent) |

会议与原始链接见 [评测基准数据](data/benchmarks.json)。

</details>

## 工程

先确定需求落在哪一层，例如编排、记忆或可观测性。用 [框架与工具库](data/frameworks.json) 筛选候选方案，再在相同的 [评测条件](#评测) 下比较。

<a name="产业落地--框架与基准"></a>

### 框架与工具

<details>
<summary>按层查看框架与工具</summary>

**<!-- kb:frameworks -->62<!-- /kb --> 个框架与工具**，按工程层级查看。

| 层级 | 框架 |
|------|------|
| 编排 | LangChain、LangGraph、AutoGen、CrewAI、DSPy、Swarm、Pydantic AI、Strands Harness SDK、Paperclip |
| RAG | LlamaIndex、Haystack、RAGFlow、Dify、AnythingLLM |
| 代码 Agent | OpenHands、SWE-agent、Aider、Cline、DeerFlow |
| Web 自动化 | Browser Use、Playwright、Crawl4AI、Firecrawl |
| 记忆 | Mem0、Letta、Zep |
| 工具与 MCP | MCP、Composio |
| 推理服务 | vLLM、Ollama、LiteLLM |
| 可观测性 | Phoenix、LangSmith、Helicone |
| 安全 | Guardrails AI、NeMo Guardrails、Llama Guard |
| 界面 | OpenWebUI、LibreChat、LobeChat |

</details>

## 产业与生态

在 [行业案例](docs/industries.md) 里找相近流程并核对部署状态，在 [创业公司与产品目录](docs/startups.md) 里按类别找产品。把案例里的运行条件带回自己的 [工程选型](#工程)。

### 行业应用 — 真实部署

<details>
<summary>按领域查看行业案例</summary>

**<!-- kb:industries -->109<!-- /kb --> 个行业案例**，覆盖 <!-- kb:industries-domains -->17<!-- /kb --> 个领域，其中 <!-- kb:industries-production -->101<!-- /kb --> 个标记为生产部署。

| 领域 | 数量 | 亮点 |
|------|------|------|
| 金融 | <!-- kb:industries/Finance -->12<!-- /kb --> | 摩根大通 COiN、Klarna AI、DBS 企业授信评估智能体 |
| 医疗 | <!-- kb:industries/Healthcare -->10<!-- /kb --> | Nuance DAX、Epic AI Hub、Hippocratic AI、Nabla |
| 政务 | <!-- kb:industries/Government -->8<!-- /kb --> | 新加坡 GovGPT、英国 GOV.UK Chat、爱沙尼亚 Burokratt |
| 制造 | <!-- kb:industries/Manufacturing -->9<!-- /kb --> | 西门子 Industrial Copilot、NVIDIA Omniverse、AskBosch Gemini Enterprise |
| 法律 | <!-- kb:industries/Legal -->7<!-- /kb --> | Harvey AI、Lexis+ AI、Casetext CoCounsel |
| 教育 | <!-- kb:industries/Education -->7<!-- /kb --> | Khanmigo、Duolingo Max、松鼠 AI |
| 客服 | <!-- kb:industries/Customer Service -->7<!-- /kb --> | Salesforce Einstein、Zendesk AI、Sierra AI |
| RPA | <!-- kb:industries/RPA & Automation -->6<!-- /kb --> | UiPath AI Center、Automation Anywhere、微软 Copilot Studio |
| 零售电商 | <!-- kb:industries/Retail & E-commerce -->5<!-- /kb --> | Amazon Rufus、Shopify Sidekick、阿里通义千问 |
| 研发 | <!-- kb:industries/Research & Development -->6<!-- /kb --> | DeepMind AlphaFold、Sakana AI Scientist、OpenAI o 系列 |
| 人力 | <!-- kb:industries/Human Resources -->4<!-- /kb --> | Workday AI、Eightfold AI |
| IT 运维 | <!-- kb:industries/IT Operations -->6<!-- /kb --> | PagerDuty AIOps、Datadog AI、Ingram Micro Xvantage Virtual DBA |
| 物流 | <!-- kb:industries/Logistics -->5<!-- /kb --> | 马士基 AI、Flexport AI、DHL AI |
| 房地产 | <!-- kb:industries/Real Estate -->4<!-- /kb --> | Zillow AI、Redfin AI、Compass AI |
| 媒体内容 | <!-- kb:industries/Media & Content -->5<!-- /kb --> | Adobe Firefly、Jasper AI、Synthesia、Canva |
| 电信 | <!-- kb:industries/Telecommunications -->5<!-- /kb --> | 中国电信 TeleAgent、SK Telecom、BT、AT&T |
| 能源 | <!-- kb:industries/Energy -->3<!-- /kb --> | Google DeepMind 电网（降耗40%）、壳牌、Enel |

完整数据见 [`data/industries.json`](data/industries.json)。

</details>

### 创意创业 — 创业公司库

<details>
<summary>按类别查看创业公司与产品</summary>

**<!-- kb:startups -->60<!-- /kb --> 条创业公司与产品记录**，涵盖基础模型到机器人。以下为部分分类，[完整目录](docs/startups.md)列出全部分类。

| 分类 | 数量 | 代表公司 |
|------|------|----------|
| 基础模型 | <!-- kb:startups/Foundation Models -->12<!-- /kb --> | OpenAI、Anthropic、xAI、Mistral AI、DeepSeek |
| 代码 Agent | <!-- kb:startups/Code Agents -->7<!-- /kb --> | Cognition（Devin）、Anysphere（Cursor）、Magic.dev |
| 客服 Agent | <!-- kb:startups/Customer Service Agents -->4<!-- /kb --> | Sierra AI、Decagon、Forethought |
| 行动 Agent | <!-- kb:startups/Action Agents -->3<!-- /kb --> | Adept AI、MultiOn AI、Imbue |
| Agent 记忆 | <!-- kb:startups/Agent Memory -->3<!-- /kb --> | Mem0、Zep、Letta |
| 基础设施 | <!-- kb:startups/Agent Infrastructure -->6<!-- /kb --> | LangChain、CrewAI、LlamaIndex、Nebuly |
| 机器人 Agent | <!-- kb:startups/Robotics Agents -->6<!-- /kb --> | Physical Intelligence、Figure AI、1X |
| 自动驾驶 | <!-- kb:startups/Autonomous Agents -->3<!-- /kb --> | Wayve、Waabi |
| 角色 Agent | <!-- kb:startups/Character Agents -->2<!-- /kb --> | Inworld AI、Replika、Character.AI |

完整数据见 [`data/startups.json`](data/startups.json)。

</details>

### 配套专著

<details>
<summary>配套专著与阅读入口</summary>

本仓库以 git submodule 形式挂载了配套专著 **《AI 落地工程：从数据治理到超级智能体》**，路径为 [`deployment-book/`](deployment-book/)。

它是知识库背后的方法论主轴——双卷 16 章（约 35 万字），覆盖 AI 落地全栈：

```
数据治理 → 知识工程 → 智能体工程 → FDE → 产业实战
```

- **上卷《数据与知识底座》（第 1–8 章）**：AI 落地鸿沟、数据治理成熟度、RAG 工程化、LLM Wiki、**本体驱动（第 7 章）**、GraphRAG 混合架构
- **下卷《智能体与落地交付》（第 9–16 章）**：Agent 架构设计、多 Agent 协作、**超级智能体（第 11 章）**、FDE 方法论、部署与运营、政务/金融/制造实战

专著的"知识工程"主线（本体 → RAG → GraphRAG）直接对应 [`references/agent-research-areas.md`](references/agent-research-areas.md) 研究图谱第 13 节（知识工程、本体与 RAG）。

```bash
# 克隆时一并拉取子模块
git clone --recurse-submodules https://github.com/jaccen/Awesome-Agent-Engineering.git

# 已克隆的仓库，单独拉取子模块
git submodule update --init --recursive
```

> 专著仓库独立维护于 [jaccen/AI-deployment-engineering](https://github.com/jaccen/AI-deployment-engineering)，在线阅读地址 [jaccen.github.io/AI-deployment-engineering](https://jaccen.github.io/AI-deployment-engineering/)。

</details>

## 数据与维护

六个知识库共有 <!-- kb:total -->2197<!-- /kb --> 条机器可读 JSON 记录，部分条目出现在多个库。定期扫描用于发现候选条目，由维护者核对来源后收录。可查阅 [最近审核收录记录](docs/reviewed-updates-2026-12-06.md) 和 [更新日志](changelog/)。

### 快速开始

<details>
<summary>本地安装与数据查询</summary>

```bash
git clone https://github.com/jaccen/Awesome-Agent-Engineering.git
cd Awesome-Agent-Engineering

# 查看知识库
python -c "
import json
data = json.load(open('data/methods.json'))
for m in data['methods']:
    if 'Web & GUI' in m['category']:
        print(f\"  {m['name']} ({m['venue']}) — {m['desc'][:80]}\")
"

# 查看本周趋势
cat reports/weekly-trending/latest.json | python -m json.tool
```

</details>

### 自动更新流水线

<details>
<summary>发现计划与校验命令</summary>

本仓库永不过时。三套自动扫描保持持续更新：

| 扫描 | 频率 | 数据源 | 输出 |
|------|------|--------|------|
| **arXiv 发现** | 每日（北京时间 06:00 / UTC 22:00） | 8 个 arXiv 查询族，覆盖 Agent 全景 | `reports/arxiv-daily/` |
| **GitHub 趋势** | 每周一（UTC 06:00） | GitHub Search API，7 个 Agent 相关查询，star 门槛按查询分别为 >30、>50 或 >100 | `reports/weekly-trending/` |
| **HuggingFace 趋势** | 每周一（UTC 06:00） | HF API，按周点赞排序的 Agent/VLA/RAG 模型 | `reports/weekly-trending/` |

所有扫描通过 **GitHub Actions CI** 运行，自动提交报告。候选条目需审核后方可纳入知识库——不自动收录未经验证的条目。

```bash
# 手动运行扫描
python scripts/daily_arxiv_scan.py 3        # 扫描最近 3 天的 arXiv
python scripts/weekly_industry_scan.py      # 扫描 GitHub + HuggingFace 趋势
python scripts/validate_kb.py               # 校验全部六个知识库
```

</details>

### 科研检索工具

<details>
<summary>检索工具与使用说明</summary>

查看 [科研检索集成说明](integrations/research-tools/README.md)，了解 scholar-mcp、scihub-cli 和 research-fetch-skill 的安装方式、使用示例及核验状态。

</details>

## 贡献

欢迎贡献！详见 [`CONTRIBUTING.md`](CONTRIBUTING.md)。

**核心原则：** 每个条目必须可验证。我们遵循证据协议（A1–A5）——方法名必须是论文自述的，arXiv ID 必须可访问，GitHub 链接必须有效。不编造。

## 许可证

[Apache License 2.0](LICENSE) — 商业和非商业均可免费使用。

审核收录记录：[2026-10-30](docs/reviewed-updates-2026-10-30.md) | [2026-11-06](changelog/2026-11-06.md) | [2026-11-15](docs/reviewed-updates-2026-11-15.md) | [2026-12-06](docs/reviewed-updates-2026-12-06.md).

相关项目 · [Awesome-Gaussian-Skills](https://github.com/jaccen/Awesome-Gaussian-Skills)

<details>
<summary>数据知识产权登记证书</summary>

<img src="./%E8%AF%81%E4%B9%A6.png" alt="数据知识产权登记证书" width="360">

</details>

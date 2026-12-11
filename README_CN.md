
<div align="center">

# Awesome Agent Engineering

### 面向 AI Agent 研究与工程的评测基准、论文和工具

**[GUI Agent 评测选型](docs/gui-agent-benchmarks-cn.md)** · [查看研究图谱](references/agent-research-areas.md) · [使用科研技能](#agent-research-pipeline)

对照 WebArena、VisualWebArena 和 OSWorld 的任务、评分方式与运行条件。

[![License](https://img.shields.io/badge/License-Apache%202.0-blue.svg)](LICENSE)
[![方法数](https://img.shields.io/badge/方法-309-9cf.svg)](data/methods.json) <!-- kb-badge:methods -->
[![框架数](https://img.shields.io/badge/框架-62-green.svg)](data/frameworks.json) <!-- kb-badge:frameworks -->
[![行业案例](https://img.shields.io/badge/行业案例-109-orange.svg)](data/industries.json) <!-- kb-badge:industries -->
[![创业公司](https://img.shields.io/badge/创业公司-60-red.svg)](data/startups.json) <!-- kb-badge:startups -->
[![基准测试](https://img.shields.io/badge/基准测试-54-purple.svg)](data/benchmarks.json) <!-- kb-badge:benchmarks -->
[![论文库](https://img.shields.io/badge/论文-1603-ff69b4.svg)](data/papers.json) <!-- kb-badge:papers -->
[![自动更新](https://img.shields.io/badge/自动更新-每日-brightgreen.svg)](reports/arxiv-daily/)
[![欢迎PR](https://img.shields.io/badge/欢迎PR-Contributing-brightgreen.svg)](CONTRIBUTING.md)

[English](README.md) | [中文](README_CN.md)

<img src="./%E8%AF%81%E4%B9%A6.png" alt="证书" width="360">

</div>

## 关于

**Awesome Agent Engineering** 是一个会自己更新的 AI Agent 生态知识中枢，覆盖 LLM 智能体、多智能体系统、自主智能体、具身智能（VLA）、智能体记忆、工具调用、智能体评测与基准、智能体安全等方向。

GitHub Actions 每日通过 8 组 arXiv 查询发现论文，每周扫描 GitHub 与 Hugging Face 的趋势项目。候选经过来源核验后纳入知识库。

**仓库内容**
- 📚 <!-- kb:methods -->309<!-- /kb --> 个学术 Agent 方法，覆盖 <!-- kb:methods-categories -->12<!-- /kb --> 个类别
- 📝 <!-- kb:papers -->1,603<!-- /kb --> 篇论文记录（其中 <!-- kb:papers-published-2026 -->738<!-- /kb --> 篇标有 2026 年发布日期）
- 🏗️ <!-- kb:frameworks -->62<!-- /kb --> 个智能体框架与部署工具
- 🏭 <!-- kb:industries -->109<!-- /kb --> 个行业案例，覆盖 <!-- kb:industries-domains -->17<!-- /kb --> 个领域
- 🚀 <!-- kb:startups -->60<!-- /kb --> 条智能体创业公司与产品记录
- 📊 <!-- kb:benchmarks -->54<!-- /kb --> 个评测基准（SWE-bench、GAIA、WebArena、OSWorld、AgentBench、LITMUS、EvoMemBench 等）

所有条目均为机器可读 JSON，含证据链——不编造名称，不放死链。内置**科研全流程技能**，覆盖论文全生命周期：选题评估 → 骨架 → 文献 → 绘图 → 实验 → 分析 → 审稿 → 返修。

⭐ **Star** 收藏。👁️ **Watch** 获取每日 Agent 更新。

## 为什么是这个仓库？

其他 awesome-list 只给你论文标题。**我们给你一个会自己更新的活知识库。**

Agent 生态发展极快——每天都有新论文，每周都有新框架，每月都有新创业公司。静态列表几周就过时了。本仓库不同：

| 你的需求 | 静态列表 | 本仓库 |
|----------|---------|--------|
| 最新 Agent 论文 | 依赖人工维护 | **每日 arXiv 扫描** — 8 个查询族自动发现 |
| 对比框架 | 开 10 个标签页 | <!-- kb:frameworks -->62<!-- /kb --> 个框架，含 star 数、许可证、语言、一句话描述 |
| 找行业案例 | 博客文章 | <!-- kb:industries -->109<!-- /kb --> 个行业案例，覆盖 <!-- kb:industries-domains -->17<!-- /kb --> 个行业，含状态和组织 |
| 追踪创业公司 | Crunchbase 订阅 | <!-- kb:startups -->60<!-- /kb --> 条创业公司与产品记录，含分类与可核实的融资信息 |
| 选基准测试 | 靠猜 | <!-- kb:benchmarks -->54<!-- /kb --> 个基准，含领域、会议和测试内容 |
| 保持最新 | 手动提 PR | **GitHub Actions CI** 每日运行，自动提交 |

**<!-- kb:total -->2197<!-- /kb --> 条记录**为六个知识库的记录数之和。同一项目或论文可出现在多个库中。

## 四大板块

| 板块 | 条目数 | 内容 |
|------|--------|------|
| **学术研究** | <!-- kb:methods -->309<!-- /kb --> + <!-- kb:papers -->1603<!-- /kb --> | Agent 论文方法库（<!-- kb:methods-categories -->12<!-- /kb --> 类别）+ 论文题录 |
| **行业应用** | <!-- kb:industries -->109<!-- /kb --> | 行业案例，<!-- kb:industries-domains -->17<!-- /kb --> 个领域 · [📖 浏览全部案例](docs/industries.md) |
| **创意创业** | <!-- kb:startups -->60<!-- /kb --> | 创业公司与产品库，<!-- kb:startups-categories -->18<!-- /kb --> 个分类 · [📖 浏览全部公司](docs/startups.md) |
| **产业落地** | <!-- kb:frameworks -->62<!-- /kb --> + <!-- kb:benchmarks -->54<!-- /kb --> | 框架工具 + 评测基准，从编排到可观测性 |

## 知识库一览

[2026-12-06 审核记录](docs/reviewed-updates-2026-12-06.md)汇总六库新增内容、原始来源和核验范围。

| 知识库 | 数量 | 数据文件 | 说明 |
|--------|------|----------|------|
| **方法库** | <!-- kb:methods -->309<!-- /kb --> | `data/methods.json` | 学术 Agent 论文 — <!-- kb:methods-categories -->12<!-- /kb --> 个类别 |
| **论文库** | <!-- kb:papers -->1603<!-- /kb --> | `data/papers.json` | 论文记录，包含来源与核实状态，<!-- kb:papers-published-2026 -->738<!-- /kb --> 篇标有 2026 年发布日期 |
| **框架库** | <!-- kb:frameworks -->62<!-- /kb --> | `data/frameworks.json` | Agent 框架与部署工具 — 编排/记忆/工具/可观测性 |
| **行业库** | <!-- kb:industries -->109<!-- /kb --> | `data/industries.json` | 行业案例 — <!-- kb:industries-domains -->17<!-- /kb --> 个领域 · [📖 浏览](docs/industries.md) |
| **创业库** | <!-- kb:startups -->60<!-- /kb --> | `data/startups.json` | 创业公司与产品 — <!-- kb:startups-categories -->18<!-- /kb --> 个分类 · [📖 浏览](docs/startups.md) |
| **基准库** | <!-- kb:benchmarks -->54<!-- /kb --> | `data/benchmarks.json` | 评测基准 — SWE-bench/GAIA/WebArena 等 |

**所有条目均为机器可读 JSON**，而非单纯的 Markdown 表格。可以直接构建工具、仪表盘和 Agent 来消费这些知识。

### 📖 直观浏览

无需打开 JSON，直接看介绍和链接：

- 🏭 **[行业应用案例库](docs/industries.md)** — <!-- kb:industries -->109<!-- /kb --> 个案例横跨 <!-- kb:industries-domains -->17<!-- /kb --> 个领域，含组织、简介、状态和可用的官网链接
- 🚀 **[创业公司雷达](docs/startups.md)** — <!-- kb:startups -->60<!-- /kb --> 条创业公司与产品记录，含可核实的成立年份、融资信息、介绍与官网

精选预览：

| 案例 | 领域 | 做什么 |
|---|---|---|
| [JPMorgan COiN](https://www.jpmorgan.com/) | 🏦 金融 | 秒级审查商业贷款合同，替代 36 万小时律师工时 |
| [Morgan Stanley AI](https://www.morganstanley.com/) | 🏦 金融 | GPT-4 驱动的 1.6 万名财富顾问助手 |
| [Med-PaLM](https://sites.research.google/med-palm) | 🏥 医疗 | 医疗 LLM：USMLE 风格问答与临床推理 |
| [Siemens Industrial Copilot](https://www.siemens.com/) | 🏭 制造 | 工程师 PLC 代码生成与维护指导 |
| [Estonia Burokratt](https://www.kratid.ee/) | 🏛️ 政务 | 公民AI助手：语音交互，覆盖30+政府机构 |
| [Deutsche Telekom AI](https://www.telekom.com/) | 📡 电信 | 网络优化与容量规划智能体 |

| 公司 | 分类 | 融资 | 在做什么 |
|---|---|---|---|
| [Anthropic](https://www.anthropic.com/) | 基础模型 | $60B+ | Claude：宪法 AI 与计算机使用 |
| [Anysphere](https://cursor.com/) | 代码智能体 | $10B+ | Cursor：Agent 模式 AI 优先代码编辑器 |
| [Cognition](https://cognition.ai/) | 代码智能体 | $2B+ | Devin：首个自主 AI 软件工程师 |
| [Glean](https://www.glean.com/) | 企业搜索 | $4.6B+ | 连接全公司应用的企业 AI 搜索 |
| [Figure AI](https://www.figure.ai/) | 机器人 | $675M+ | OpenAI 驱动推理的人形机器人 |
| [Harvey](https://www.harvey.ai/) | 法律 | $1B+ | 顶级律所 AI：合同分析、尽职调查 |

## 自动更新流水线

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

## 快速开始

打开 [GUI Agent 评测选型](docs/gui-agent-benchmarks-cn.md)，先看选型例子。如果浏览器助手需要按参考图找商品，先看 VisualWebArena。如果流程还要操作本地文件和桌面应用，再加 OSWorld 来检验这段能力。

也可以在本地查询知识库。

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

## 学术研究 — 方法库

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

## 行业应用 — 真实部署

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

## 创意创业 — 创业公司库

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

## 产业落地 — 框架与基准

**<!-- kb:frameworks -->62<!-- /kb --> 个框架与工具** + **<!-- kb:benchmarks -->54<!-- /kb --> 个评测基准**：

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

## 配套专著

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

## AI 技能

本仓库内置一个覆盖 Agent 科研全流程的 AI 技能：

### agent-research-pipeline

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

## 贡献

欢迎贡献！详见 [`CONTRIBUTING.md`](CONTRIBUTING.md)。

**核心原则：** 每个条目必须可验证。我们遵循证据协议（A1–A5）——方法名必须是论文自述的，arXiv ID 必须可访问，GitHub 链接必须有效。不编造。

## 许可证

[Apache License 2.0](LICENSE) — 商业和非商业均可免费使用。

---

<div align="center">

**如果这个仓库对你有帮助，请点个 Star。Watch 可获取每日 Agent 更新。**

与 [Awesome-Gaussian-Skills](https://github.com/jaccen/Awesome-Gaussian-Skills) 同一理念——活的知识库，而非静态列表。

</div>

审核收录记录：[2026-10-30](docs/reviewed-updates-2026-10-30.md) | [2026-11-06](changelog/2026-11-06.md) | [2026-11-15](docs/reviewed-updates-2026-11-15.md) | [2026-12-06](docs/reviewed-updates-2026-12-06.md).

## Research retrieval tools / 科研检索工具

Pinned integrations for scholar-mcp (discovery and citation tools), scihub-cli (batch full-text downloads), and research-fetch-skill (web/video/PDF materials) are available through `python scripts/research_tools.py`. See [setup, usage and validation](integrations/research-tools/README.md). Installation and live coverage are reported separately; retrieved candidates require review before knowledge-base admission.

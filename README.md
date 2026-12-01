
<div align="center">

# Awesome Agent Engineering

### The AI Agent Knowledge Hub — 2150 Entries, Auto-Updated Daily with Latest Papers & Projects

**From research papers to production deployment. From startup ideas to industry playbooks. One repo, the entire Agent ecosystem — refreshed every day.**

[![License](https://img.shields.io/badge/License-Apache%202.0-blue.svg)](LICENSE)
[![Methods](https://img.shields.io/badge/Methods-295-9cf.svg)](data/methods.json)
[![Frameworks](https://img.shields.io/badge/Frameworks-59-green.svg)](data/frameworks.json)
[![Industries](https://img.shields.io/badge/Industries-106-orange.svg)](data/industries.json)
[![Startups](https://img.shields.io/badge/Startups-57-red.svg)](data/startups.json)
[![Benchmarks](https://img.shields.io/badge/Benchmarks-51-purple.svg)](data/benchmarks.json)
[![Papers](https://img.shields.io/badge/Papers-1582-ff69b4.svg)](data/papers.json)
[![Auto-Update](https://img.shields.io/badge/Auto_Update-Daily-brightgreen.svg)](reports/arxiv-daily/)
[![PRs Welcome](https://img.shields.io/badge/PRs-Welcome-brightgreen.svg)](CONTRIBUTING.md)

[English](README.md) | [中文](README_CN.md)

<img src="./%E8%AF%81%E4%B9%A6.png" alt="Certificate" width="360">

</div>

<details>
<summary><b>Table of Contents</b></summary>

- [Why This Repo?](#why-this-repo)
- [The Four Domains](#the-four-domains)
- [Knowledge Base at a Glance](#knowledge-base-at-a-glance)
- [Auto-Update Pipeline](#auto-update-pipeline)
- [Quick Start](#quick-start)
- [Research — Academic Methods](#research--academic-methods)
- [Industry — Real-World Applications](#industry--real-world-applications)
- [Startup — Innovation & Business](#startup--innovation--business)
- [Deployment — Frameworks & Infrastructure](#deployment--frameworks--infrastructure)
- [Benchmarks — Evaluation](#benchmarks--evaluation)
- [What's New](#whats-new)
- [Roadmap](#roadmap)
- [Contributing](#contributing)
- [License](#license)

</details>

## About

**Awesome Agent Engineering** is a living, auto-updated knowledge hub for the AI Agent ecosystem — covering LLM agents, multi-agent systems, autonomous agents, embodied AI (VLA), agent memory, tool use, agent evaluation & benchmarks, and agent safety.

Unlike static awesome-lists, this repo **automatically discovers new papers and projects every day** via scheduled GitHub Actions: a daily arXiv scan (8 query families) and a weekly GitHub / HuggingFace trending scan surface the latest research, frameworks and tools, so the knowledge base stays current without manual curation.

**What's inside (auto-updated):**
- 📚 295 academic Agent methods across 12 categories
- 📝 1,582 verified papers with official arXiv titles (717 from 2026, batch-verified via arXiv API)
- 🏗️ 59 open-source agent frameworks
- 🏭 106 real-world industry deployments across 17+ domains
- 🚀 57 funded agent startups
- 📊 51 evaluation benchmarks (SWE-bench, GAIA, WebArena, OSWorld, AgentBench, LITMUS, EvoMemBench …)

Every entry is machine-readable JSON with an evidence trail — no fabrication, no dead links. A built-in **research pipeline skill** guides the full paper lifecycle: idea evaluation → skeleton → literature → figures → experiments → analysis → review → rebuttal.

⭐ **Star** to bookmark. 👁️ **Watch** to receive daily Agent updates.

## Why This Repo?

Other awesome lists give you paper titles. **We give you a living knowledge base that updates itself.**

The Agent ecosystem moves fast — new papers daily, new frameworks weekly, new startups monthly. Static lists go stale in weeks. This repo is different:

| What You Need | Static Lists | This Repo |
|---------------|-------------|-----------|
| Latest Agent papers | Last updated 3 months ago | **Daily arXiv scan** — 8 query families, auto-discovered |
| Compare frameworks | Open 10 tabs | 59 frameworks with stars, license, language, one-line description |
| Find industry cases | Blog posts | 106 real deployments across 17 industries, with status and org |
| Track startups | Crunchbase subscription | 57 funded companies with funding, category, and description |
| Pick a benchmark | Guess | 51 benchmarks with domain, venue, and what they test |
| Keep it current | Manual PRs | **GitHub Actions CI** runs daily, commits automatically |

**2150 verified entries** with a 1582-paper database, each with an evidence trail. No fabricated names, no dead links, no marketing fluff.

## The Four Domains

```
┌─────────────────────────────────────────────────────────────┐
│                  AWESOME AGENT ENGINEERING                    │
│                                                              │
│  ┌──────────┐  ┌──────────┐  ┌──────────┐  ┌──────────┐    │
│  │ RESEARCH │  │ INDUSTRY │  │ STARTUP  │  │DEPLOYMENT│    │
│  │          │  │          │  │          │  │          │    │
│  │ 280      │  │ 106      │  │ 57       │  │ 59       │    │
│  │ methods  │  │ cases    │  │ companies│  │frameworks│    │
│  │ 12 cats  │  │ 17 doms  │  │ 18 cats  │  │ + 41     │    │
│  │          │  │          │  │          │  │benchmarks│    │
│  └────┬─────┘  └────┬─────┘  └────┬─────┘  └────┬─────┘    │
│       │             │             │             │           │
│       └─────────────┴─────────────┴─────────────┘           │
│                         │                                    │
│                  ┌──────┴──────┐                             │
│                  │  AUTO-UPDATE │                             │
│                  │   PIPELINE   │                             │
│                  │             │                             │
│                  │ Daily arXiv │                             │
│                  │ Weekly GH   │                             │
│                  │ Weekly HF   │                             │
│                  └─────────────┘                             │
└─────────────────────────────────────────────────────────────┘
```

## Knowledge Base at a Glance

| Knowledge Base | Count | Source File | Description |
|----------------|-------|-------------|-------------|
| **Methods** | 295 | `data/methods.json` | Academic Agent papers — 12 categories from Foundation to Safety |
| **Papers** | 1582 | `data/papers.json` | Verified papers with official arXiv titles — 717 from 2026, batch-verified |
| **Frameworks** | 59 | `data/frameworks.json` | OSS agent frameworks — orchestration, memory, tools, observability |
| **Industries** | 106 | `data/industries.json` | Real-world deployments — 17 domains from Finance to Energy · [📖 Browse](docs/industries.md) |
| **Startups** | 57 | `data/startups.json` | Funded companies — 18 categories from Foundation Models to Robotics · [📖 Browse](docs/startups.md) |
| **Benchmarks** | 51 | `data/benchmarks.json` | Evaluation suites — SWE-bench, GAIA, WebArena, OSWorld, and more |

**Every entry is machine-readable JSON** — not just markdown tables. Build tools, dashboards, and agents that consume this knowledge directly.

### 📖 Browsable Highlights

Full browsable lists with intros and links — no need to open the JSON:

- 🏭 **[Industry Deployments](docs/industries.md)** — 106 cases across 17 domains, each with organization, one-line intro, status badge, and official website
- 🚀 **[Startup Radar](docs/startups.md)** — 57 funded companies, each with founding year, funding, one-line intro, and website

Sample of what you'll find:

Sample of what you'll find:

| Case | Domain | What it does |
|---|---|---|
| [JPMorgan COiN](https://www.jpmorgan.com/) | 🏦 Finance | Reviews commercial loan agreements in seconds instead of 360k hours of lawyer time |
| [Morgan Stanley AI](https://www.morganstanley.com/) | 🏦 Finance | GPT-4-powered assistant for 16k+ wealth advisors |
| [Med-PaLM](https://sites.research.google/med-palm) | 🏥 Healthcare | Medical LLM: USMLE-style Q&A and clinical reasoning |
| [Siemens Industrial Copilot](https://www.siemens.com/) | 🏭 Manufacturing | PLC code generation and maintenance guidance for engineers |
| [Estonia Burokratt](https://www.kratid.ee/) | 🏛️ Government | Citizen AI assistant: voice-based proactive services across 30+ agencies |
| [Deutsche Telekom AI](https://www.telekom.com/) | 📡 Telecom | Network optimization and capacity planning agent |

| Company | Category | Funding | What they build |
|---|---|---|---|
| [Anthropic](https://www.anthropic.com/) | Foundation Models | $60B+ | Claude with constitutional AI and computer use |
| [Anysphere](https://cursor.com/) | Code Agents | $10B+ | Cursor: AI-first code editor with agent mode |
| [Cognition](https://cognition.ai/) | Code Agents | $2B+ | Devin: first autonomous AI software engineer |
| [Glean](https://www.glean.com/) | Enterprise Search | $4.6B+ | Enterprise AI search connecting all company apps |
| [Figure AI](https://www.figure.ai/) | Robotics | $675M+ | Humanoid robots with OpenAI-powered reasoning |
| [Harvey](https://www.harvey.ai/) | Legal | $1B+ | AI for Big Law: contract analysis, due diligence |

## Auto-Update Pipeline

This repo never goes stale. Three automated scans keep it current:

| Scan | Frequency | Sources | Output |
|------|-----------|---------|--------|
| **arXiv Discovery** | Daily (UTC 06:00) | 8 arXiv query families covering the full Agent landscape | `reports/arxiv-daily/YYYY-MM-DD.md` |
| **GitHub Trending** | Weekly (Mon UTC 06:00) | GitHub Search API — 7 agent-related queries, stars > 50 | `reports/weekly-trending/YYYY-MM-DD.md` |
| **HuggingFace Trending** | Weekly (Mon UTC 06:00) | HF API — agent/tool-use/VLA/RAG models sorted by weekly likes | `reports/weekly-trending/YYYY-MM-DD.md` |

All scans run via **GitHub Actions CI** and commit reports automatically. Candidates are flagged for review before admission to the knowledge base — no auto-admission without verification.

```bash
# Run scans manually
python scripts/daily_arxiv_scan.py 3        # scan last 3 days of arXiv
python scripts/weekly_industry_scan.py      # scan GitHub + HuggingFace trending
python scripts/validate_kb.py               # validate all 5 knowledge bases
```

## Quick Start

```bash
git clone https://github.com/your-username/Awesome-Agent-Engineering.git
cd Awesome-Agent-Engineering

# Explore the knowledge bases
cat data/methods.json | python -m json.tool | head -50

# Find all web/GUI agent methods
python -c "
import json
data = json.load(open('data/methods.json'))
for m in data['methods']:
    if 'Web & GUI' in m['category']:
        print(f\"  {m['name']} ({m['venue']}) — {m['desc'][:80]}\")
"

# Check what's trending this week
cat reports/weekly-trending/latest.json | python -m json.tool
```

## Research — Academic Methods

**295 verified methods** across 12 categories, covering the full Agent research stack:

| Category | Count | Key Methods |
|----------|-------|-------------|
| Foundation & Architecture | 33 | ReAct, Reflexion, AutoGPT, Toolformer, Voyager, MetaGPT, AutoGen |
| Planning & Reasoning | 18 | Chain-of-Thought, Tree of Thoughts, LLM+P, Self-Refine, AdaPlanner |
| Tool Use & Function Calling | 22 | Gorilla, ToolLLM, ToolkenGPT, AnyTool, ToolACE |
| Memory & Context | 18 | MemGPT, Mem0, Letta, A-MEM, CoALA, Infini-attention |
| Multi-Agent Systems | 23 | ChatDev, AgentVerse, MoA, AgentScope, EvoAgent, Camel-AI OWL |
| Code & Software Agents | 34 | SWE-agent, Devin, OpenHands, Agentless, SWE-bench, CodeAct |
| Embodied & Robotics Agents | 34 | RT-1/2, OpenVLA, π0, GR00T N1, RDT-1B, DiffusionPolicy |
| World Models & Simulation | 22 | DreamerV3, Genie, DIAMOND, Sora, Oasis, GameNGen |
| Web & GUI Agents | 38 | Mind2Web, WebArena, OSWorld, Browser Use, OmniParser, SeeClick |
| Knowledge & RAG Agents | 15 | RAG, Self-RAG, GraphRAG, RAPTOR, LightRAG, MemoRAG |
| Safety, Alignment & Evaluation | 19 | GAIA, AgentBench, ToolEmu, InjecAgent, Agent-SafetyBench |
| Agent Frameworks & Infrastructure | 19 | LangChain, LangGraph, AutoGen, Swarm, Smolagents, A2A-Protocol |

<details>
<summary><b>Browse all 295 methods →</b></summary>

See [`data/methods.json`](data/methods.json) for the full machine-readable database, or [`references/agent-research-areas.md`](references/agent-research-areas.md) for a browsable markdown table.

</details>

<details>
<summary><b>Research map & expert team →</b></summary>

- **[`references/agent-research-areas.md`](references/agent-research-areas.md)** — 16 core research areas of AI/Agent (intent recognition, memory, planning, tool use, world models, knowledge engineering & ontology, etc.) with representative papers and venue verification
- **[`references/agent-research-expert-team.md`](references/agent-research-expert-team.md)** — Research expert team for AI/Agent papers: 9 roles (R1–R9) covering idea evaluation, experiment design, writing, review, and venue check; with verified journal papers and a journal/conference submission cheat sheet

</details>

## Industry — Real-World Applications

**106 real-world deployments** across 17 industries — not demos, not concepts, but production systems:

| Domain | Count | Highlights |
|--------|-------|------------|
| Finance | 11 | JPMorgan COiN, Klarna AI (2.3M conversations/month), BloombergGPT |
| Healthcare | 12 | Nuance DAX, Epic AI Hub, Hippocratic AI, Nabla Copilot |
| Government | 8 | Singapore GovGPT, UK GOV.UK Chat, Estonia Burokratt |
| Manufacturing | 8 | Siemens Industrial Copilot, NVIDIA Omniverse, BMW AI Production |
| Legal | 7 | Harvey AI, Lexis+ AI, Casetext CoCounsel, Robin AI |
| Education | 8 | Khanmigo, Duolingo Max, Squirrel AI, BYJU'S |
| Customer Service | 8 | Salesforce Einstein, Zendesk AI, Intercom Fin, Sierra AI |
| RPA & Automation | 6 | UiPath AI Center, Automation Anywhere, Microsoft Copilot Studio |
| Retail & E-commerce | 5 | Amazon Rufus, Shopify Sidekick, Alibaba Tongyi Qianwen |
| Research & Development | 6 | DeepMind AlphaFold, Sakana AI Scientist, OpenAI o-series |
| Human Resources | 4 | Workday AI, Eightfold AI, Paradox Olivia |
| IT Operations | 5 | PagerDuty AIOps, Datadog AI, New Relic AI |
| Logistics | 5 | Maersk AI Route, Flexport AI, Amazon Logistics, DHL AI |
| Real Estate | 4 | Zillow AI, Redfin AI, Compass AI, JLL AI |
| Media & Content | 6 | Adobe Firefly, Jasper AI, Synthesia, Canva Magic Studio |
| Telecommunications | 5 | 中国电信 TeleAgent, SK Telecom, BT, AT&T, Deutsche Telekom |
| Energy | 3 | Google DeepMind Grid (40% energy reduction), Shell, Enel |

<details>
<summary><b>Browse all 106 industry cases →</b></summary>

See [`data/industries.json`](data/industries.json) for the full database.

</details>

## Startup — Innovation & Business

**57 funded companies** building the Agent economy — from foundation models to robotics:

| Category | Count | Notable Companies |
|----------|-------|-------------------|
| Foundation Models | 7 | OpenAI, Anthropic, xAI, Mistral AI, DeepSeek, Cohere, AI21 Labs |
| Code Agents | 7 | Cognition (Devin), Anysphere (Cursor), Magic.dev, Codeium, Replit |
| Customer Service Agents | 4 | Sierra AI, Decagon, Forethought, Aisera |
| Action Agents | 3 | Adept AI, MultiOn AI, Imbue |
| Agent Memory | 3 | Mem0, Zep, Letta |
| Agent Infrastructure | 3 | LangChain, CrewAI, LlamaIndex |
| Robotics Agents | 5 | Physical Intelligence, Skild AI, Figure AI, 1X, Sanctuary AI |
| Autonomous Agents | 2 | Wayve, Waabi |
| Character Agents | 3 | Inworld AI, Replika, Character.AI |
| Healthcare Agents | 2 | Hippocratic AI, Glass Health |
| Legal Agents | 1 | Harvey |
| Web Agents | 2 | Browser Use, Crawl4AI |

See [`data/startups.json`](data/startups.json) for funding details and descriptions.

## Deployment — Frameworks & Infrastructure

**59 open-source frameworks** for building, deploying, and monitoring Agent systems:

| Layer | Frameworks |
|-------|-----------|
| **Orchestration** | LangChain, LangGraph, AutoGen, CrewAI, Semantic Kernel, DSPy, Swarm, Smolagents |
| **RAG & Data** | LlamaIndex, Haystack, RAGFlow, Dify, FastGPT, AnythingLLM, Unstructured |
| **Coding Agents** | OpenHands, SWE-agent, Aider, Cursor, Replit, Cline, DeerFlow |
| **Web Automation** | Browser Use, Playwright, Crawl4AI, Firecrawl, SearXNG, Tavily |
| **Memory** | Mem0, Letta, Zep |
| **Tools & MCP** | MCP, MCP Server Registry, Composio, CrewAI Tools |
| **Serving** | vLLM, Ollama, LiteLLM |
| **Observability** | Phoenix, LangSmith, Helicone, Braintrust |
| **Safety** | Guardrails AI, NeMo Guardrails, Llama Guard |
| **UI** | OpenWebUI, LibreChat, LobeChat, Flowise, n8n |
| **General-Purpose Agents** | Goose, Nanobot |

See [`data/frameworks.json`](data/frameworks.json) for stars, license, and language details.

## Benchmarks — Evaluation

**51 benchmarks** for evaluating Agent capabilities across domains:

| Domain | Benchmarks |
|--------|-----------|
| General Agent | GAIA, AgentBench, MINT-Bench, AgentBench-Multi |
| Software Engineering | SWE-bench, SWE-bench Verified, HumanEval, MBPP, LiveCodeBench, BigCodeBench, MLE-Bench |
| Web Agent | Mind2Web, WebArena, OSWorld, WebShop, VisualWebArena, WorkArena, GUI-World |
| Tool Use | ToolBench, API-Bank, Tau-Bench |
| Embodied Agent | VLABench, CALVIN, RoboCasa, LIBERO, ALFRED |
| Safety | Agent-SafetyBench, AdvBench, HarmBench, InjecAgent, GreyZone |
| Research Agent | MLAgentBench, DS-1000, TheAgentCompany |
| Multimodal Knowledge Work | MKA (Multimodal Knowledge Agent) |

See [`data/benchmarks.json`](data/benchmarks.json) for venue and URL details.

## What's New

### v0.1.0 — Initial Release (Oct 2026)

**526 verified entries** across 5 knowledge bases:

- **280 academic methods** in 12 categories — from ReAct (2022) to GR00T N1 and π0.5 (2025)
- **59 open-source frameworks** — orchestration, RAG, memory, tools, serving, observability
- **106 industry deployments** across 17 domains — production systems from JPMorgan to Dubai AI Government
- **57 funded startups** — $200B+ in combined funding, from foundation models to robotics
- **34 evaluation benchmarks** — SWE-bench, GAIA, WebArena, OSWorld, and beyond

**Auto-update pipeline operational:**
- Daily arXiv scan (8 query families, Agent-paper discovery)
- Weekly GitHub Trending scan (7 agent-related queries)
- Weekly HuggingFace Trending scan (agent/tool-use/VLA models)
- Knowledge base validation CI (5 JSON files, field + count consistency)

See [`changelog/`](changelog/) for the full history.

## Roadmap

- [x] **Phase 1** — Knowledge base skeleton + 526 seed entries + auto-update scripts
- [ ] **Phase 2** — Interactive web explorer (search, filter, sort 526 entries)
- [x] **Phase 2** — AI-powered Skills: agent-research-pipeline (full 8-stage research lifecycle) → [`skills/agent-research-pipeline/`](skills/agent-research-pipeline/)
- [ ] **Phase 3** — Online book: "Agent Engineering — From Research to Production"
- [ ] **Phase 3** — MCP server (let any AI agent consume this knowledge base)
- [ ] **Phase 3** — Community contributions (PR-based entry submission with auto-validation)

## Companion Book

This repo also ships the companion book **《AI 落地工程：从数据治理到超级智能体》** (*AI Deployment Engineering: From Data Governance to Superintelligent Agents*) as a git submodule, mounted at [`deployment-book/`](deployment-book/).

It is the methodology backbone behind the knowledge base — a two-volume, 16-chapter work (~350K Chinese characters) covering the full AI-landing stack:

```
Data Governance → Knowledge Engineering → Agent Engineering → FDE → Industry Practice
```

- **Volume I (Data & Knowledge Foundation, Ch.1–8)**: the AI adoption gap, data governance maturity, RAG engineering, LLM Wiki, **ontology-driven AI (Ch.7)**, GraphRAG hybrid architectures
- **Volume II (Agents & Delivery, Ch.9–16)**: agent architecture, multi-agent collaboration, **superintelligent agents (Ch.11)**, FDE methodology, deployment & operations, government/finance/manufacturing playbooks

The book's "Knowledge Engineering" arc (ontology → RAG → GraphRAG) directly informs the [`references/agent-research-areas.md`](references/agent-research-areas.md) research map's Section 13 (Knowledge Engineering, Ontology & RAG).

```bash
# Clone with the submodule
git clone --recurse-submodules https://github.com/jaccen2007/Awesome-Agent-Engineering.git

# If already cloned, fetch the submodule
git submodule update --init --recursive
```

> The book repo is independently maintained at [jaccen/AI-deployment-engineering](https://github.com/jaccen/AI-deployment-engineering); online reading is at [jaccen.github.io/AI-deployment-engineering](https://jaccen.github.io/AI-deployment-engineering/).

## AI Skills

This repo ships an AI skill for the full Agent research lifecycle:

### agent-research-pipeline

**Location:** [`skills/agent-research-pipeline/`](skills/agent-research-pipeline/)

A one-stop research assistant for AI/Agent papers, covering the full 8-stage pipeline:

| Stage | What it does |
|---|---|
| 1. Idea Evaluation | Five-dimension assessment + fatal-flaw audit + feasibility check |
| 2. Skeleton | Seven-cell thinking template + four-point self-consistency check |
| 3. Literature | Multi-source search (arXiv/Scholar/GitHub/HF) + knowledge-base query + citation verification |
| 4. Figures & Tables | Three core figure design + tool selection + quality checklist |
| 5. Experiments | Hypothesis → experiment matrix → metrics → benchmarks → ablation design |
| 6. Data Analysis | Statistical reporting + visualization + causal attribution |
| 7a. Polishing | Grammar + terminology + AI-tone removal + claim calibration |
| 7b. Self-Review | Three-role cross-review (reviewer/researcher/expert) + 33 rejection patterns |
| 8. Rebuttal | Per-comment response strategy + cover letter + marked manuscript |

**Knowledge base integration:** queries `data/methods.json` (295), `data/frameworks.json` (59), `data/benchmarks.json` (51), `data/papers.json` (1582 papers), and `references/agent-research-areas.md` (16 areas) to ground every answer in verified data.

**Bundled references:**
- [`references/writing-style-guide.md`](skills/agent-research-pipeline/references/writing-style-guide.md) — Top-venue writing style guide (distilled from source-level analysis of 6 high-impact papers: abstract template, intro logic chains, contribution formats, type-specific templates)
- [`references/top-paper-samples/`](skills/agent-research-pipeline/references/top-paper-samples/) — 6 exemplar papers (PDF + LaTeX source; Transformer/CoT/ReAct/Toolformer/3DGS/Generative Agents, all arXiv-verified)
- [`references/paper-database.md`](skills/agent-research-pipeline/references/paper-database.md) — curated papers across 16 sub-areas (featured 133 co-cited by 7 GitHub curation lists; NeurIPS 2026 EvoMemBench/LITMUS, ICLR 2026 LightMem, AAMAS 2026 μACP, and more)
- [`references/venues.md`](skills/agent-research-pipeline/references/venues.md) — 15 top conferences + 20 journals with CCF ranking, page limits, deadlines, and review preferences
- [`references/experiment-template.md`](skills/agent-research-pipeline/references/experiment-template.md) — Fill-in experiment template (contribution-experiment mapping, ablation design, multi-seed statistics, negative results, pre-submission checklist)
- [`data/papers.json`](data/papers.json) — Machine-readable paper database (1582 papers with official arXiv titles/venue/verification status/categories)

**Editor integration:** [`CLAUDE.md`](CLAUDE.md) (Claude Code / generic AI project instructions) and [`.cursor/rules/agent-research.mdc`](.cursor/rules/agent-research.mdc) (Cursor auto-activate rule) are configured to load this skill automatically when editing paper-related files in VS Code/Cursor.

## Contributing

We welcome contributions! See [`CONTRIBUTING.md`](CONTRIBUTING.md) for the full guide.

**Key principle:** Every entry must be verifiable. We follow an evidence protocol (A1–A5) — method names must be self-stated, arXiv IDs must resolve, GitHub URLs must be live. No fabrication.

```bash
# Validate your changes before submitting
python scripts/validate_kb.py
```

## License

[Apache License 2.0](LICENSE) — free for commercial and non-commercial use.

---

<div align="center">

**Star this repo if it helped you. Watch it to get daily Agent updates.**

Built with the same philosophy as [Awesome-Gaussian-Skills](https://github.com/jaccen/Awesome-Gaussian-Skills) — living knowledge bases, not static lists.

</div>

Reviewed additions: [2026-10-29](docs/reviewed-updates-2026-10-29.md) | [2026-10-30](docs/reviewed-updates-2026-10-30.md) | [2026-11-06](docs/reviewed-updates-2026-11-06.md) | [2026-11-15](docs/reviewed-updates-2026-11-15.md).

## Research retrieval tools / 科研检索工具

Pinned integrations for scholar-mcp (discovery and citation tools), scihub-cli (batch full-text downloads), and research-fetch-skill (web/video/PDF materials) are available through `python scripts/research_tools.py`. See [setup, usage and validation](integrations/research-tools/README.md). Installation and live coverage are reported separately; retrieved candidates require review before knowledge-base admission.

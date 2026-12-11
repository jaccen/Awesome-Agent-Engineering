# Awesome Agent Engineering

Choose what to study, how to evaluate it, and what to build with. The knowledge base connects Agent papers, benchmarks, engineering tools, and deployment cases with their sources.

English · [中文](README_CN.md)

## Overview

| Area | What you can decide | Start here |
| --- | --- | --- |
| [Research](#research) | Which papers, methods, and baselines belong in your study? | [Agent research map](references/agent-research-areas.md) |
| [Evaluation](#evaluation) | Which benchmark measures the capability you need to test? | [GUI agent benchmark guide](docs/gui-agent-benchmarks.md) |
| [Engineering](#engineering) | Which components fit your execution and deployment needs? | [Frameworks and tools](#deployment--frameworks--infrastructure) |
| [Industry and Ecosystem](#industry-and-ecosystem) | Which applications have been deployed, and what products are available? | [Deployment cases](docs/industries.md) · [Product catalog](docs/startups.md) |

Research helps define the capability and baselines. Evaluation turns the question into a test. Engineering supplies the components you can compare under that test. Industry cases help identify deployment conditions to account for when interpreting the results.

## Research

Use the [research map](references/agent-research-areas.md) to find representative work, then check sources and verification status in the [paper database](data/papers.json). The [research skill](#agent-research-pipeline) includes an experiment template and a literature workflow.

### Research — Academic Methods

<details>
<summary>Method categories and research resources</summary>

**<!-- kb:methods -->309<!-- /kb --> verified methods** across <!-- kb:methods-categories -->12<!-- /kb --> categories, covering the full Agent research stack:

| Category | Count | Key Methods |
|----------|-------|-------------|
| Foundation & Architecture | <!-- kb:methods/Foundation & Architecture -->34<!-- /kb --> | ReAct, Reflexion, AutoGPT, Toolformer, Voyager, MetaGPT, AutoGen |
| Planning & Reasoning | <!-- kb:methods/Planning & Reasoning -->19<!-- /kb --> | Chain-of-Thought, Tree of Thoughts, LLM+P, Self-Refine, AdaPlanner |
| Tool Use & Function Calling | <!-- kb:methods/Tool Use & Function Calling -->24<!-- /kb --> | Gorilla, ToolLLM, ToolkenGPT, AnyTool, ToolACE |
| Memory & Context | <!-- kb:methods/Memory & Context -->19<!-- /kb --> | MemGPT, Mem0, Letta, A-MEM, CoALA, Infini-attention |
| Multi-Agent Systems | <!-- kb:methods/Multi-Agent Systems -->24<!-- /kb --> | ChatDev, AgentVerse, MoA, AgentScope, EvoAgent, Camel-AI OWL |
| Code & Software Agents | <!-- kb:methods/Code & Software Agents -->35<!-- /kb --> | SWE-agent, Devin, OpenHands, Agentless, SWE-bench, CodeAct |
| Embodied & Robotics Agents | <!-- kb:methods/Embodied & Robotics Agents -->35<!-- /kb --> | RT-1/2, OpenVLA, π0, GR00T N1, RDT-1B, DiffusionPolicy |
| World Models & Simulation | <!-- kb:methods/World Models & Simulation -->23<!-- /kb --> | DreamerV3, Genie, DIAMOND, Sora, Oasis, GameNGen |
| Web & GUI Agents | <!-- kb:methods/Web & GUI Agents -->40<!-- /kb --> | Mind2Web, WebArena, OSWorld, Browser Use, OmniParser, SeeClick |
| Knowledge & RAG Agents | <!-- kb:methods/Knowledge & RAG Agents -->16<!-- /kb --> | RAG, Self-RAG, GraphRAG, RAPTOR, LightRAG, MemoRAG |
| Safety, Alignment & Evaluation | <!-- kb:methods/Safety, Alignment & Evaluation -->20<!-- /kb --> | GAIA, AgentBench, ToolEmu, InjecAgent, Agent-SafetyBench |
| Agent Frameworks & Infrastructure | <!-- kb:methods/Agent Frameworks & Infrastructure -->20<!-- /kb --> | LangChain, LangGraph, AutoGen, Swarm, Smolagents, A2A-Protocol |

<details>
<summary><b>Browse all <!-- kb:methods -->309<!-- /kb --> methods →</b></summary>

See [`data/methods.json`](data/methods.json) for the full machine-readable database, or [`references/agent-research-areas.md`](references/agent-research-areas.md) for a browsable markdown table.

</details>

<details>
<summary><b>Research map & expert team →</b></summary>

- **[`references/agent-research-areas.md`](references/agent-research-areas.md)** — 16 core research areas of AI/Agent (intent recognition, memory, planning, tool use, world models, knowledge engineering & ontology, etc.) with representative papers and venue verification
- **[`references/agent-research-expert-team.md`](references/agent-research-expert-team.md)** — Research expert team for AI/Agent papers: 9 roles (R1–R9) covering idea evaluation, experiment design, writing, review, and venue check; with verified journal papers and a journal/conference submission cheat sheet

</details>

</details>

<a name="ai-skills"></a>

### agent-research-pipeline

<details>
<summary>Research skill workflow and resources</summary>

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

**Knowledge base integration:** queries `data/methods.json` (<!-- kb:methods -->309<!-- /kb -->), `data/frameworks.json` (<!-- kb:frameworks -->62<!-- /kb -->), `data/benchmarks.json` (<!-- kb:benchmarks -->54<!-- /kb -->), `data/papers.json` (<!-- kb:papers -->1603<!-- /kb --> papers), and `references/agent-research-areas.md` (16 areas) to ground every answer in verified data.

**Bundled references:**
- [`references/writing-style-guide.md`](skills/agent-research-pipeline/references/writing-style-guide.md) — Top-venue writing style guide (distilled from source-level analysis of 6 high-impact papers: abstract template, intro logic chains, contribution formats, type-specific templates)
- [`references/top-paper-samples/`](skills/agent-research-pipeline/references/top-paper-samples/) — 6 exemplar papers (PDF + LaTeX source; Transformer/CoT/ReAct/Toolformer/3DGS/Generative Agents, all arXiv-verified)
- [`paper-database.md`](skills/agent-research-pipeline/references/paper-database.md) — curated papers across 16 sub-areas (featured 133 co-cited by 7 GitHub curation lists; NeurIPS 2026 EvoMemBench/LITMUS, ICLR 2026 LightMem, AAMAS 2026 μACP, and more)
- [`references/venues.md`](skills/agent-research-pipeline/references/venues.md) — 15 top conferences + 20 journals with CCF ranking, page limits, deadlines, and review preferences
- [`references/experiment-template.md`](skills/agent-research-pipeline/references/experiment-template.md) — Fill-in experiment template (contribution-experiment mapping, ablation design, multi-seed statistics, negative results, pre-submission checklist)
- [`data/papers.json`](data/papers.json) — Machine-readable paper database (<!-- kb:papers -->1603<!-- /kb --> papers with titles, venues, verification status, and categories)

**Editor integration:** [`CLAUDE.md`](CLAUDE.md) (Claude Code / generic AI project instructions) and [`.cursor/rules/agent-research.mdc`](.cursor/rules/agent-research.mdc) (Cursor auto-activate rule) are configured to load this skill automatically when editing paper-related files in VS Code/Cursor.

</details>

## Evaluation

Choose a benchmark whose tasks and success criteria match your claim. For browser workflows start with **WebArena**. For browser tasks that depend on visual evidence, look at **VisualWebArena**. For desktop and cross-application workflows, look at **OSWorld**.

[Compare the three benchmarks and read the worked example](docs/gui-agent-benchmarks.md) · [Browse all benchmarks](data/benchmarks.json)

### Benchmarks — Evaluation

<details>
<summary>Benchmark categories</summary>

**<!-- kb:benchmarks -->54<!-- /kb --> benchmarks** for evaluating Agent capabilities across domains:

| Domain | Benchmarks |
|--------|-----------|
| General Agent | GAIA, AgentBench, MINT-Bench, AgentBench-Multi |
| Software Engineering | SWE-bench, SWE-bench Verified, HumanEval, MBPP, LiveCodeBench, BigCodeBench, MLE-Bench |
| Web Agent | Mind2Web, WebArena, OSWorld, WebShop, VisualWebArena, WorkArena, GUI-World |
| Tool Use | ToolBench, API-Bank, Tau-Bench |
| Embodied Agent | VLABench, CALVIN, RoboCasa, LIBERO, ALFRED |
| Safety | Agent-SafetyBench, AdvBench, HarmBench, InjecAgent, GreyZone |
| Research Agent | MLAgentBench, DS-1000, TheAgentCompany |
| Multi-Agent Orchestration | WorkflowArena |
| Tool-User Interaction | AudioAgentBench |
| Professional Workflows | Agents’ Last Exam |
| Multimodal Knowledge Work | MKA (Multimodal Knowledge Agent) |

See [`data/benchmarks.json`](data/benchmarks.json) for venue and URL details.

</details>

## Engineering

Identify the component that handles your requirement, such as orchestration, memory, or observability. Use the [framework catalog](data/frameworks.json) to shortlist implementations, then compare them under the same [evaluation conditions](#evaluation).

### Deployment — Frameworks & Infrastructure

<details>
<summary>Frameworks by layer</summary>

**<!-- kb:frameworks -->62<!-- /kb --> frameworks and tools** for building, deploying, and monitoring Agent systems:

| Layer | Frameworks |
|-------|-----------|
| **Orchestration** | LangChain, LangGraph, AutoGen, CrewAI, Semantic Kernel, DSPy, Swarm, Smolagents, Pydantic AI, Strands Harness SDK, Paperclip |
| **RAG & Data** | LlamaIndex, Haystack, RAGFlow, Dify, FastGPT, AnythingLLM, Unstructured |
| **Coding Agents** | OpenHands, SWE-agent, Aider, Cline, DeerFlow |
| **Web Automation** | Browser Use, Playwright, Crawl4AI, Firecrawl, SearXNG, Tavily |
| **Memory** | Mem0, Letta, Zep |
| **Tools & MCP** | MCP, MCP Server Registry, Composio, CrewAI Tools |
| **Serving** | vLLM, Ollama, LiteLLM |
| **Observability** | Phoenix, LangSmith, Helicone, Braintrust |
| **Safety** | Guardrails AI, NeMo Guardrails, Llama Guard |
| **UI** | OpenWebUI, LibreChat, LobeChat, Flowise, n8n |
| **General-Purpose Agents** | Goose, Nanobot |

See [`data/frameworks.json`](data/frameworks.json) for stars, license, and language details.

</details>

## Industry and Ecosystem

Use [deployment cases](docs/industries.md) to look for comparable workflows and check their reported status. Use the [startup and product catalog](docs/startups.md) to find products by category. Apply the deployment conditions you find to your own [engineering choices](#engineering).

### Industry — Real-World Applications

<details>
<summary>Industry cases by domain</summary>

**<!-- kb:industries -->109<!-- /kb --> industry cases** across <!-- kb:industries-domains -->17<!-- /kb --> domains, including <!-- kb:industries-production -->101<!-- /kb --> marked as production.

| Domain | Count | Highlights |
|--------|-------|------------|
| Finance | <!-- kb:industries/Finance -->12<!-- /kb --> | JPMorgan COiN, Klarna AI, DBS Corporate Credit Assessment Agents |
| Healthcare | <!-- kb:industries/Healthcare -->10<!-- /kb --> | Nuance DAX, Epic AI Hub, Hippocratic AI, Nabla Copilot |
| Government | <!-- kb:industries/Government -->8<!-- /kb --> | Singapore GovGPT, UK GOV.UK Chat, Estonia Burokratt |
| Manufacturing | <!-- kb:industries/Manufacturing -->9<!-- /kb --> | Siemens Industrial Copilot, NVIDIA Omniverse, AskBosch Gemini Enterprise |
| Legal | <!-- kb:industries/Legal -->7<!-- /kb --> | Harvey AI, Lexis+ AI, Casetext CoCounsel, Robin AI |
| Education | <!-- kb:industries/Education -->7<!-- /kb --> | Khanmigo, Duolingo Max, Squirrel AI, BYJU'S |
| Customer Service | <!-- kb:industries/Customer Service -->7<!-- /kb --> | Salesforce Einstein, Zendesk AI, Intercom Fin, Sierra AI |
| RPA & Automation | <!-- kb:industries/RPA & Automation -->6<!-- /kb --> | UiPath AI Center, Automation Anywhere, Microsoft Copilot Studio |
| Retail & E-commerce | <!-- kb:industries/Retail & E-commerce -->5<!-- /kb --> | Amazon Rufus, Shopify Sidekick, Alibaba Tongyi Qianwen |
| Research & Development | <!-- kb:industries/Research & Development -->6<!-- /kb --> | DeepMind AlphaFold, Sakana AI Scientist, OpenAI o-series |
| Human Resources | <!-- kb:industries/Human Resources -->4<!-- /kb --> | Workday AI, Eightfold AI, Paradox Olivia |
| IT Operations | <!-- kb:industries/IT Operations -->6<!-- /kb --> | PagerDuty AIOps, Datadog AI, Ingram Micro Xvantage Virtual DBA |
| Logistics | <!-- kb:industries/Logistics -->5<!-- /kb --> | Maersk AI Route, Flexport AI, Amazon Logistics, DHL AI |
| Real Estate | <!-- kb:industries/Real Estate -->4<!-- /kb --> | Zillow AI, Redfin AI, Compass AI, JLL AI |
| Media & Content | <!-- kb:industries/Media & Content -->5<!-- /kb --> | Adobe Firefly, Jasper AI, Synthesia, Canva Magic Studio |
| Telecommunications | <!-- kb:industries/Telecommunications -->5<!-- /kb --> | 中国电信 TeleAgent, SK Telecom, BT, AT&T, Deutsche Telekom |
| Energy | <!-- kb:industries/Energy -->3<!-- /kb --> | Google DeepMind Grid (40% energy reduction), Shell, Enel |

<details>
<summary><b>Browse all <!-- kb:industries -->109<!-- /kb --> industry cases →</b></summary>

See [`data/industries.json`](data/industries.json) for the full database.

</details>

</details>

### Startup — Innovation & Business

<details>
<summary>Startups and products by category</summary>

**<!-- kb:startups -->60<!-- /kb --> startup and product records** — selected categories below, with a [complete catalog](docs/startups.md).

| Category | Count | Notable Companies |
|----------|-------|-------------------|
| Foundation Models | <!-- kb:startups/Foundation Models -->12<!-- /kb --> | OpenAI, Anthropic, xAI, Mistral AI, DeepSeek, Cohere, AI21 Labs |
| Code Agents | <!-- kb:startups/Code Agents -->7<!-- /kb --> | Cognition (Devin), Anysphere (Cursor), Magic.dev, Codeium, Replit |
| Customer Service Agents | <!-- kb:startups/Customer Service Agents -->4<!-- /kb --> | Sierra AI, Decagon, Forethought, Aisera |
| Action Agents | <!-- kb:startups/Action Agents -->3<!-- /kb --> | Adept AI, MultiOn AI, Imbue |
| Agent Memory | <!-- kb:startups/Agent Memory -->3<!-- /kb --> | Mem0, Zep, Letta |
| Agent Infrastructure | <!-- kb:startups/Agent Infrastructure -->6<!-- /kb --> | LangChain, CrewAI, LlamaIndex, Nebuly |
| Robotics Agents | <!-- kb:startups/Robotics Agents -->6<!-- /kb --> | Physical Intelligence, Skild AI, Figure AI, 1X, Sanctuary AI |
| Autonomous Agents | <!-- kb:startups/Autonomous Agents -->3<!-- /kb --> | Wayve, Waabi |
| Character Agents | <!-- kb:startups/Character Agents -->2<!-- /kb --> | Inworld AI, Replika, Character.AI |
| Healthcare Agents | <!-- kb:startups/Healthcare Agents -->3<!-- /kb --> | Hippocratic AI, Glass Health |
| Legal Agents | <!-- kb:startups/Legal Agents -->1<!-- /kb --> | Harvey |
| Web Agents | <!-- kb:startups/Web Agents -->2<!-- /kb --> | Browser Use, Crawl4AI |

See [`data/startups.json`](data/startups.json) for funding details and descriptions.

</details>

### Companion Book

<details>
<summary>Companion book and reading links</summary>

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
git clone --recurse-submodules https://github.com/jaccen/Awesome-Agent-Engineering.git

# If already cloned, fetch the submodule
git submodule update --init --recursive
```

> The book repo is independently maintained at [jaccen/AI-deployment-engineering](https://github.com/jaccen/AI-deployment-engineering); online reading is at [jaccen.github.io/AI-deployment-engineering](https://jaccen.github.io/AI-deployment-engineering/).

</details>

## Data and Maintenance

The six datasets contain <!-- kb:total -->2197<!-- /kb --> records in machine-readable JSON. Records can overlap across datasets. Scheduled scans surface candidates for source review. See the [latest reviewed additions](docs/reviewed-updates-2026-12-06.md) and [change history](changelog/).

### Quick Start

<details>
<summary>Local setup and sample queries</summary>

```bash
git clone https://github.com/jaccen/Awesome-Agent-Engineering.git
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

</details>

### Auto-Update Pipeline

<details>
<summary>Discovery schedule and validation commands</summary>

Three scheduled scans surface candidates for review.

| Scan | Frequency | Sources | Output |
|------|-----------|---------|--------|
| **arXiv Discovery** | Daily (UTC 22:00) | 8 arXiv query families covering the full Agent landscape | `reports/arxiv-daily/YYYY-MM-DD.md` |
| **GitHub Trending** | Weekly (Mon UTC 06:00) | GitHub Search API — 7 agent-related queries with thresholds of >30, >50, or >100 stars | `reports/weekly-trending/YYYY-MM-DD.md` |
| **HuggingFace Trending** | Weekly (Mon UTC 06:00) | HF API — agent/tool-use/VLA/RAG models sorted by weekly likes | `reports/weekly-trending/YYYY-MM-DD.md` |

All scans run via **GitHub Actions CI** and commit reports automatically. Candidates are flagged for review before admission to the knowledge base — no auto-admission without verification.

```bash
# Run scans manually
python scripts/daily_arxiv_scan.py 3        # scan last 3 days of arXiv
python scripts/weekly_industry_scan.py      # scan GitHub + HuggingFace trending
python scripts/validate_kb.py               # validate all six knowledge bases
```

</details>

### Research retrieval tools / 科研检索工具

<details>
<summary>Retrieval integrations and setup</summary>

Pinned integrations for scholar-mcp (discovery and citation tools), scihub-cli (batch full-text downloads), and research-fetch-skill (web/video/PDF materials) are available through `python scripts/research_tools.py`. See [setup, usage and validation](integrations/research-tools/README.md). Installation and live coverage are reported separately; retrieved candidates require review before knowledge-base admission.

</details>

### Roadmap

<details>
<summary>Project roadmap</summary>

- [x] **Phase 1** — Knowledge base skeleton + auto-update scripts
- [ ] **Phase 2** — Interactive web explorer (search, filter, sort entries)
- [x] **Phase 2** — AI-powered Skills: agent-research-pipeline (full 8-stage research lifecycle) → [`skills/agent-research-pipeline/`](skills/agent-research-pipeline/)
- [ ] **Phase 3** — Online book: "Agent Engineering — From Research to Production"
- [ ] **Phase 3** — MCP server (let any AI agent consume this knowledge base)
- [ ] **Phase 3** — Community contributions (PR-based entry submission with auto-validation)

</details>

## Contributing

We welcome contributions! See [`CONTRIBUTING.md`](CONTRIBUTING.md) for the full guide.

**Key principle:** Every entry must be verifiable. We follow an evidence protocol (A1–A5) — method names must be self-stated, arXiv IDs must resolve, GitHub URLs must be live. No fabrication.

```bash
# Validate your changes before submitting
python scripts/validate_kb.py
```

## License

[Apache License 2.0](LICENSE) — free for commercial and non-commercial use.

Reviewed additions: [2026-10-30](docs/reviewed-updates-2026-10-30.md) | [2026-11-06](changelog/2026-11-06.md) | [2026-11-15](docs/reviewed-updates-2026-11-15.md) | [2026-12-06](docs/reviewed-updates-2026-12-06.md).

Related project · [Awesome-Gaussian-Skills](https://github.com/jaccen/Awesome-Gaussian-Skills)

<details>
<summary>Data intellectual property registration certificate</summary>

<img src="./%E8%AF%81%E4%B9%A6.png" alt="Data intellectual property registration certificate" width="360">

</details>

# Awesome Agent Engineering

A reference for AI agent research and engineering, with catalogs of papers, benchmarks, tools, and industry cases.

English · [中文](README_CN.md) · [Releases](https://github.com/jaccen/Awesome-Agent-Engineering/releases)

## Overview

| Area | What you can decide | Start here |
| --- | --- | --- |
| [Research](#research) | Which papers, methods, and baselines belong in your study? | [Agent research map](references/agent-research-areas.md) |
| [Evaluation](#evaluation) | Which benchmark measures the capability you need to test? | [GUI agent benchmarks and run template](docs/gui-agent-benchmarks.md) |
| [Engineering](#engineering) | Which components fit your execution and deployment needs? | [Frameworks and tools](#deployment--frameworks--infrastructure) |
| [Industry and Ecosystem](#industry-and-ecosystem) | Which applications have been deployed, and what products are available? | [Deployment cases](docs/industries.md) · [Product catalog](docs/startups.md) |
| [GPT-6.3 Astra showcase](docs/gpt-6.3-astra.md) | What did people build, and how can you test the results? | [Open Astra Lab](https://jaccen.github.io/Awesome-Agent-Engineering/?lang=en) · [An Evening on West Lake](docs/gpt-6.3-astra.md#hushang-wangui) · [Gallery](docs/gpt-6.3-astra.md#gallery) · [Multi-agent filmmaking](docs/gpt-6.3-astra.md#lanternfall) · [Submit a project](https://github.com/jaccen/Awesome-Agent-Engineering/issues/new?template=astra.yml) |

## Research

Start with the [research map](references/agent-research-areas.md) or search the [paper and technical reference index](data/papers.json). Check each record’s source and verification status before citing it.

### Research — Academic Methods

<details>
<summary>Method categories and research resources</summary>

<!-- kb:methods -->361<!-- /kb --> method and project records in <!-- kb:methods-categories -->12<!-- /kb --> categories.

| Category | Count | Key Methods |
|----------|-------|-------------|
| Foundation & Architecture | <!-- kb:methods/Foundation & Architecture -->41<!-- /kb --> | ReAct, Reflexion, AutoGPT, Toolformer, Voyager, MetaGPT, AutoGen |
| Planning & Reasoning | <!-- kb:methods/Planning & Reasoning -->22<!-- /kb --> | Chain-of-Thought, Tree of Thoughts, LLM+P, Self-Refine, AdaPlanner |
| Tool Use & Function Calling | <!-- kb:methods/Tool Use & Function Calling -->26<!-- /kb --> | Gorilla, ToolLLM, ToolkenGPT, AnyTool, ToolACE |
| Memory & Context | <!-- kb:methods/Memory & Context -->25<!-- /kb --> | MemGPT, Mem0, Letta, A-MEM, CoALA, Infini-attention |
| Multi-Agent Systems | <!-- kb:methods/Multi-Agent Systems -->28<!-- /kb --> | ChatDev, AgentVerse, MoA, AgentScope, EvoAgent, Camel-AI OWL |
| Code & Software Agents | <!-- kb:methods/Code & Software Agents -->37<!-- /kb --> | SWE-agent, Devin, OpenHands, Agentless, SWE-bench, CodeAct |
| Embodied & Robotics Agents | <!-- kb:methods/Embodied & Robotics Agents -->39<!-- /kb --> | RT-1/2, OpenVLA, π0, GR00T N1, RDT-1B, DiffusionPolicy |
| World Models & Simulation | <!-- kb:methods/World Models & Simulation -->30<!-- /kb --> | DreamerV3, Genie, DIAMOND, Sora, Oasis, GameNGen |
| Web & GUI Agents | <!-- kb:methods/Web & GUI Agents -->45<!-- /kb --> | Mind2Web, WebArena, OSWorld, Browser Use, OmniParser, SeeClick |
| Knowledge & RAG Agents | <!-- kb:methods/Knowledge & RAG Agents -->20<!-- /kb --> | RAG, Self-RAG, GraphRAG, RAPTOR, LightRAG, MemoRAG |
| Safety, Alignment & Evaluation | <!-- kb:methods/Safety, Alignment & Evaluation -->23<!-- /kb --> | GAIA, AgentBench, ToolEmu, InjecAgent, Agent-SafetyBench |
| Agent Frameworks & Infrastructure | <!-- kb:methods/Agent Frameworks & Infrastructure -->25<!-- /kb --> | LangChain, LangGraph, AutoGen, Swarm, Smolagents, A2A-Protocol |

[Method catalog](data/methods.json) · [Research map](references/agent-research-areas.md) · [Research review roles](references/agent-research-expert-team.md)

</details>

<a name="ai-skills"></a>

### agent-research-pipeline

The [research skill](skills/agent-research-pipeline/SKILL.md) covers study design, literature search, writing, and manuscript review. It includes an [experiment template](skills/agent-research-pipeline/references/experiment-template.md), [paper examples](skills/agent-research-pipeline/references/top-paper-samples/), a [writing guide](skills/agent-research-pipeline/references/writing-style-guide.md), and [venue references](skills/agent-research-pipeline/references/venues.md). Check the venue's current call for submission requirements.

Project instructions are available for [Claude Code](CLAUDE.md) and [Cursor](.cursor/rules/agent-research.mdc).

## Evaluation

Choose a benchmark whose tasks and success criteria match your claim. For browser workflows start with **WebArena**. For browser tasks that depend on visual evidence, look at **VisualWebArena**. For desktop and cross-application workflows, look at **OSWorld**.

[Compare WebArena, VisualWebArena, and OSWorld](docs/gui-agent-benchmarks.md) · [Copy the evaluation template](docs/gui-agent-eval-template.md) · [Reproduce the MiniWoB++ run](docs/gui-agent-benchmarks.md#reproduce-a-small-browser-evaluation) · [Browse all benchmarks](data/benchmarks.json)

### Benchmarks — Evaluation

<details>
<summary>Benchmark categories</summary>

**<!-- kb:benchmarks -->73<!-- /kb --> benchmarks** for evaluating Agent capabilities across domains:

| Domain | Benchmarks |
|--------|-----------|
| General Agent | GAIA, AgentBench, MINT-Bench, AgentBench-Multi |
| Software Engineering | SWE-bench, SWE-bench Verified, HumanEval, MBPP, LiveCodeBench, BigCodeBench, MLE-Bench |
| Web and GUI | Mind2Web, WebArena, OSWorld, WebShop, VisualWebArena, WorkArena, GUI-World |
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

**<!-- kb:frameworks -->67<!-- /kb --> frameworks and tools** for building, deploying, and monitoring Agent systems:

| Layer | Frameworks |
|-------|-----------|
| **Orchestration** | LangChain, LangGraph, AutoGen, CrewAI, AgentScope, OpenAI Agents SDK, Microsoft Agent Framework, Semantic Kernel, DSPy, Swarm, Smolagents, Pydantic AI, Strands Harness SDK, Paperclip |
| **RAG & Data** | LlamaIndex, Haystack, RAGFlow, Dify, FastGPT, AnythingLLM, Unstructured |
| **Coding Agents** | OpenHands, SWE-agent, Aider, Cline, OpenCode, DeerFlow |
| **Web Automation** | Browser Use, Playwright, Crawl4AI, Firecrawl, SearXNG, Tavily |
| **Memory** | Mem0, Letta, Zep |
| **Tools & MCP** | MCP, MCP Server Registry, Composio, CrewAI Tools |
| **Serving** | vLLM, Ollama, LiteLLM |
| **Observability** | Phoenix, LangSmith, Helicone, Braintrust |
| **Safety** | Guardrails AI, NeMo Guardrails, Llama Guard |
| **UI** | OpenWebUI, LibreChat, LobeChat, Flowise, n8n |
| **General-Purpose Agents** | Goose, Hermes Agent, Nanobot, OpenClaw |

See [`data/frameworks.json`](data/frameworks.json) for licenses, languages and verified releases where available.

</details>

## Industry and Ecosystem

Use [deployment cases](docs/industries.md) to look for comparable workflows and check their reported status. Use the [startup and product catalog](docs/startups.md) to find products by category. Apply the deployment conditions you find to your own [engineering choices](#engineering).

### Industry — Real-World Applications

<details>
<summary>Industry cases by domain</summary>

**<!-- kb:industries -->113<!-- /kb --> industry cases** across <!-- kb:industries-domains -->17<!-- /kb --> domains, including <!-- kb:industries-production -->102<!-- /kb --> marked as production.

| Domain | Count | Highlights |
|--------|-------|------------|
| Finance | <!-- kb:industries/Finance -->14<!-- /kb --> | JPMorgan COiN, Klarna AI, DBS Corporate Credit Assessment Agents |
| Healthcare | <!-- kb:industries/Healthcare -->10<!-- /kb --> | Nuance DAX, Epic AI Hub, Hippocratic AI, Nabla Copilot |
| Government | <!-- kb:industries/Government -->8<!-- /kb --> | Singapore GovGPT, UK GOV.UK Chat, Estonia Burokratt |
| Manufacturing | <!-- kb:industries/Manufacturing -->9<!-- /kb --> | Siemens Industrial Copilot, NVIDIA Omniverse, AskBosch Gemini Enterprise |
| Legal | <!-- kb:industries/Legal -->7<!-- /kb --> | Harvey AI, Lexis+ AI, Casetext CoCounsel, Robin AI |
| Education | <!-- kb:industries/Education -->7<!-- /kb --> | Khanmigo, Duolingo Max, Squirrel AI, BYJU'S |
| Customer Service | <!-- kb:industries/Customer Service -->8<!-- /kb --> | Salesforce Einstein, Zendesk AI, Intercom Fin, Sierra AI |
| RPA & Automation | <!-- kb:industries/RPA & Automation -->6<!-- /kb --> | UiPath AI Center, Automation Anywhere, Microsoft Copilot Studio |
| Retail & E-commerce | <!-- kb:industries/Retail & E-commerce -->5<!-- /kb --> | Amazon Rufus, Shopify Sidekick, Alibaba Tongyi Qianwen |
| Research & Development | <!-- kb:industries/Research & Development -->6<!-- /kb --> | DeepMind AlphaFold, Sakana AI Scientist, OpenAI o-series |
| Human Resources | <!-- kb:industries/Human Resources -->5<!-- /kb --> | Workday AI, Eightfold AI, Paradox Olivia |
| IT Operations | <!-- kb:industries/IT Operations -->6<!-- /kb --> | PagerDuty AIOps, Datadog AI, Ingram Micro Xvantage Virtual DBA |
| Logistics | <!-- kb:industries/Logistics -->5<!-- /kb --> | Maersk AI Route, Flexport AI, Amazon Logistics, DHL AI |
| Real Estate | <!-- kb:industries/Real Estate -->4<!-- /kb --> | Zillow AI, Redfin AI, Compass AI, JLL AI |
| Media & Content | <!-- kb:industries/Media & Content -->5<!-- /kb --> | Adobe Firefly, Jasper AI, Synthesia, Canva Magic Studio |
| Telecommunications | <!-- kb:industries/Telecommunications -->5<!-- /kb --> | 中国电信 TeleAgent, SK Telecom, BT, AT&T, Deutsche Telekom |
| Energy | <!-- kb:industries/Energy -->3<!-- /kb --> | Google DeepMind data center cooling, Shell, Enel |

</details>

### Startup — Innovation & Business

<details>
<summary>Startups and products by category</summary>

**<!-- kb:startups -->64<!-- /kb --> startup and product records** — selected categories below, with a [complete catalog](docs/startups.md).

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

[AI Deployment Engineering: From Data Governance to Superintelligent Agents](https://jaccen.github.io/AI-deployment-engineering/) is a separately maintained Chinese manuscript on data governance, knowledge engineering, and agent deployment. The [`deployment-book/`](deployment-book/) submodule pins a revision.

```bash
git submodule update --init --recursive
```

## Data and Maintenance

Browse the [reviewed updates](https://github.com/jaccen/Awesome-Agent-Engineering/releases). On GitHub, select **Watch → Custom → Releases** to receive release notifications. Star the repository to save it for your next evaluation.

The six datasets contain <!-- kb:total -->2358<!-- /kb --> records in machine-readable JSON. Records can overlap across datasets. Scheduled scans surface candidates for source review. See the [December 11 update](docs/reviewed-updates-2026-12-11.md), [accuracy audit](docs/accuracy-audit-2026-12-11.md) and [change history](changelog/).

### Quick Start

```bash
git clone https://github.com/jaccen/Awesome-Agent-Engineering.git
cd Awesome-Agent-Engineering
python -c "import json; from pathlib import Path; data=json.loads(Path('data/methods.json').read_text(encoding='utf-8')); print(*[m['name'] for m in data['methods'] if m['category'] == 'Web & GUI Agents'], sep=chr(10))"
python -m json.tool reports/weekly-trending/latest.json
python scripts/validate_kb.py
```

### Auto-Update Pipeline

<details>
<summary>Discovery schedule and validation commands</summary>

Two GitHub Actions workflows run the scans below.

| Scan | Frequency | Sources | Output |
|------|-----------|---------|--------|
| **arXiv Discovery** | Daily (UTC 22:00) | 8 arXiv queries | `reports/arxiv-daily/YYYY-MM-DD.md` |
| **GitHub repositories** | Weekly (Mon UTC 06:00) | GitHub Search API — 7 agent-related queries for recently updated repositories above the query’s star threshold | `reports/weekly-trending/YYYY-MM-DD.md` |
| **Hugging Face models** | Weekly (Mon UTC 06:00) | Hub API, queried by tag and ranked by trending score | `reports/weekly-trending/YYYY-MM-DD.md` |

The scans write candidate reports. Admission to the catalogs requires source review.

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

Include primary sources when adding or correcting entries. See the [contribution guide](CONTRIBUTING.md).

```bash
# Validate your changes before submitting
python scripts/validate_kb.py
```

## License

Project materials released under [Apache-2.0](LICENSE) follow that license. Referenced and bundled third-party materials carry their own terms. [Registration information](docs/data-registration.md#data-product-registration).

Reviewed additions: [2026-10-30](docs/reviewed-updates-2026-10-30.md) | [2026-11-06](changelog/2026-11-06.md) | [2026-11-15](docs/reviewed-updates-2026-11-15.md) | [2026-12-06](docs/reviewed-updates-2026-12-06.md) | [2026-12-11](docs/reviewed-updates-2026-12-11.md).

Related project · [Awesome-Gaussian-Skills](https://github.com/jaccen/Awesome-Gaussian-Skills)

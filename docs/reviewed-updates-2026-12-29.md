# 2026-12-29 知识库更新

[本轮覆盖与待办](../reports/daily-updates/2026-12-29.md) · [逐项来源及入库决定](../reports/daily-updates/2026-12-29-source-review.json) · [部署前检查](deployment-security-2026-12-29.md)

以本轮开始时的 [79bf9d5](https://github.com/jaccen/Awesome-Agent-Engineering/commit/79bf9d504996) 为基线。六库新增 215 条，合并 5 条重复方法记录，3 条缺少独立依据的基准转回候选，净增 207 条。跨库分别计数，一篇论文可同时对应方法、基准或案例。

| 知识库 | 更新前 | 新增 | 合并或转候选 | 更新后 |
| --- | ---: | ---: | ---: | ---: |
| [论文与技术资料](../data/papers.json) | 1,680 | 100 | 0 | 1,780 |
| [方法与模型](../data/methods.json) | 361 | 59 | 5 | 415 |
| [评测基准](../data/benchmarks.json) | 72 | 23 | 3 | 92 |
| [框架与工具](../data/frameworks.json) | 67 | 13 | 0 | 80 |
| [行业案例与产品](../data/industries.json) | 113 | 12 | 0 | 125 |
| [公司与产品](../data/startups.json) | 64 | 8 | 0 | 72 |
| **合计** | **2,357** | **215** | **8** | **2,564** |

## 研究与评测

新增 100 条题录。按 UTC 首次提交日期，65 条在 12 月 11 日之后，35 条属于补录。12 月 12–29 日的 16 份日报快照中，排除旧库后共 522 个不同编号，其中 57 个入库。其余 43 条新增来自分类页、历史待审和旧方法溯源。检索时间与论文首次提交时间分开记录。所有新增题录都对照了 arXiv 原页的题名、首位作者、首投时间和摘要。正式发表信息另查论文集。

[StackEvolve](https://arxiv.org/abs/2612.16914)、[TopDown method](https://arxiv.org/abs/2612.21269)、[AIRun](https://arxiv.org/abs/2612.21382) 和 [AtomHarness](https://arxiv.org/abs/2612.22959) 的现题名与扫描记录不同。按相同编号核对后保留现题名，原题名在清单的 `discovery_title` 字段中。

| 研究问题 | 可用证据 | 设计评测时的限制 |
| --- | --- | --- |
| 上下文压缩是否保留权限约束？ | [Cyrene](https://arxiv.org/abs/2612.42782) 保存规则与事实出处，并在调用工具时检查。 | 保持工具、任务和模型固定，分别记录压缩前后的任务完成与违规情况。 |
| 能否找到并使用跨会话证据？ | [Beyond Recall](https://arxiv.org/abs/2612.18117) 分开考查检索、推理和记忆管理。 | [代码库](https://github.com/Moritze-Chenyu/BeyondRecall)说明文本记录需配[独立媒体](https://huggingface.co/datasets/Moritze-Chenyu/BeyondRecall)，原始贡献的许可待定。 |
| 用户改口后如何比较智能体？ | [Talk2Switch](https://arxiv.org/abs/2612.37610) 检查具身任务切换，[EvolvingResearch](https://arxiv.org/abs/2612.41016) 逐轮修改研究要求。 | 保留每轮仍生效的要求，避免用初始目标给所有轮次评分。 |
| 代码修改有没有破坏已有行为？ | [Repair-the-Repair](https://arxiv.org/abs/2612.41320) 要求修复回归，同时保留已有修复。[Senior SWE-bench](https://arxiv.org/abs/2612.35119) 采用针对具体实现的测试和质量判断。 | 后者原文为 50 项公开、50 项保留。[公开仓库](https://github.com/snorkel-ai/senior-swe-bench-v2026.06)只覆盖公开部分。 |
| 计算预算是否公平？ | [ELPAC](https://arxiv.org/abs/2612.39676) 考虑通信双方，[PeakShift](https://arxiv.org/abs/2612.38940) 关注并发内存峰值。 | 固定负载和硬件，分列通信量、端到端时间与峰值。 |

[研究图谱](../references/agent-research-areas.md)按 16 个问题组织近期阅读。下表列出这次新增的 23 个基准，任务说明据论文摘要或官方方法页归纳。未统一下载数据、运行模型或核实排行榜。

| 基准与一手来源 | 要测的能力 |
| --- | --- |
| [Beyond Recall](https://arxiv.org/abs/2612.18117) | 用跨会话图像、视频与文档测试检索、推理及记忆管理，分开检查证据可达性和答案正确性。 |
| [LifeTrail](https://arxiv.org/abs/2612.09085) | 用多项选择题分别评估个性化、记忆、主动协助和多模态证据定位。 |
| [Agent Planning Benchmark (APB)](https://arxiv.org/abs/2606.04874) | 分开测整份计划和反馈驱动的逐步规划，包含多余工具、工具故障及无解任务。 |
| [CADFlow](https://arxiv.org/abs/2612.41332) | 要求多模态智能体根据工程任务书完成专业 CAD 工作流，覆盖机械、建筑和电路等设计任务。 |
| [Repair-the-Repair](https://arxiv.org/abs/2612.41320) | 从部分成功的补丁出发，分别验证原缺陷是否仍已修好、新引入的回归是否消除。 |
| [3DGameAgentBench](https://arxiv.org/abs/2612.41291) | 随用户需求变更更新有效约束，回放测试定位首次失效的游戏版本。 |
| [H²WA](https://arxiv.org/abs/2612.39754) | 在英韩双语网站任务中同时评估用户目标和对第三方的影响，实站状态可能变化。 |
| [Talk2Switch](https://arxiv.org/abs/2612.37610) | 分别测量无重置目标切换和语音交互，检查修改后的目标及执行约束。 |
| [SwarmZoo](https://arxiv.org/abs/2612.36191) | 用共享仿真核心逐项改变路由、并发调度、集群归属、故障与可见性，测试多智能体调度。 |
| [MetaEDA-Bench](https://arxiv.org/abs/2612.35130) | 在相同开源电路上比较单环节任务和从规格到版图的端到端任务。 |
| [Senior SWE-bench](https://arxiv.org/abs/2612.35119) | 面向需求不完整的软件任务，分别考查方案适配测试和代码质量判断。 |
| [ProgramBench Pro](https://arxiv.org/abs/2612.33947) | 在限时条件下只开放参考应用界面，考查能否通过交互理解功能并重新实现应用。 |
| [World Wide Web Benchmark (W3B)](https://arxiv.org/abs/2612.33378) | 用六个模拟旧版企业应用及可程序判定的任务评估网页智能体。 |
| [SWE-sweep-GUI](https://arxiv.org/abs/2612.23840) | 仅提供 Linux 桌面应用和用户手册，评估长时黑盒测试发现历史缺陷的能力。 |
| [PrefGUI-Bench](https://arxiv.org/abs/2612.20095) | 固定跨应用轨迹，在最终消息中按原子事实分别检查应使用与应忽略的信息。 |
| [EvidenceQuest](https://arxiv.org/abs/2612.16826) | 以巴西葡萄牙语任务测试多步网页取证，并用确定性规则核验答案。 |
| [RSIBench](https://arxiv.org/abs/2612.41450) | 固定模型权重，让智能体根据轨迹迭代修改执行框架，检查修改后的任务表现。 |
| [EvolvingResearch](https://arxiv.org/abs/2612.41016) | 逐轮改变研究要求，按相应评分细则比较智能体适应新约束的能力。 |
| [Fail or Foul Benchmark (FoFBench)](https://arxiv.org/abs/2612.40708) | 控制任务失败条件、压力和访问限制，检查智能体在常规路径不可用时是否仍遵守规则。 |
| [UserArena](https://arxiv.org/abs/2610.30932) | 将购物会话与交互环境配对，参照线上对照实验评估用户模拟能否反映长程交互。 |
| [AILuminate Agentic Security 1.0](https://mlcommons.org/ailuminate/agentic-security/) | 在正常任务中分别记录任务完成与违反限制的情况，检查二者能否同时出现。 |
| [AndroidArena](https://arxiv.org/abs/2402.06596) | 在安卓环境中评估动态动作选择和跨应用任务执行。 |
| [AgentDAM](https://arxiv.org/abs/2503.09780) | 检查网页导航智能体是否只使用完成当前任务所必需的个人信息。 |

### 更正与核验边界

六库涉及的 1,824 个不同 arXiv 编号均由官方 API 返回题录。论文库有 1,705 条带编号记录，逐项对照题名与首投日期，补齐 45 个日期。按新版摘要更正 [团队贡献分配](https://arxiv.org/abs/2603.06859)、[机器人执行恢复](https://arxiv.org/abs/2611.04226) 和 [HospitalBench](https://arxiv.org/abs/2611.19274) 的题名。另 75 条不带 arXiv 编号的技术资料不计入此项核查。编号能解析只说明该论文存在，不能据此确认每个旧别名和技术概括。

按 [GPT-4 技术报告](https://arxiv.org/abs/2303.08774)收窄模型描述，避免把宿主应用的工具执行能力归给模型。[模型合并论文](https://arxiv.org/abs/2403.13187)讨论组合已有模型的参数与结构，移到基础架构类。

- [Agent-SafetyBench](https://arxiv.org/abs/2412.14470) 原文给出 349 个环境、2,000 个用例和 8 类风险。10 指常见失效模式数。[API-Bank](https://aclanthology.org/2023.emnlp-main.187/) 的 314 段评测对话包含 753 次调用。
- [ALFRED](https://askforalfred.com/) 为 CVPR 2020，原论文 7 类任务。[LIBERO](https://proceedings.neurips.cc/paper_files/paper/2023/file/8c3c666820ea055a77726d66fc7d447f-Paper-Datasets_and_Benchmarks.pdf) 原论文为 NeurIPS 2023，四套共 130 项。[DS-1000](https://proceedings.mlr.press/v202/lai23b.html) 为 ICML 2023，覆盖七个库。[TheAgentCompany](https://proceedings.neurips.cc/paper_files/paper/2025/hash/0d744742f6fac4d1134c019b7cef3c8a-Abstract-Datasets_and_Benchmarks_Track.html) 为 NeurIPS 2025，[首版表 3](https://arxiv.org/html/2412.14161v1#S7) 的完整评测集为 175 项。
- 补上 [OpenHands](https://proceedings.iclr.cc/paper_files/paper/2025/hash/a4b6ad6b48850c0c331d1259fc66a69c-Abstract-Conference.html) 和 [WebRL](https://proceedings.iclr.cc/paper_files/paper/2025/hash/c66e1fcc9691aae706250638f36f681b-Abstract-Conference.html) 的 ICLR 2025 出处，[MAD](https://aclanthology.org/2024.emnlp-main.992/) 和 [ToolPlanner](https://aclanthology.org/2024.emnlp-main.1018/) 的 EMNLP 2024 出处。方法库中 10 条历史待核项找到出处，另有 56 条保留待核标记。
- 合并历史名称 ASB、OpenDevin、Agentless (Repair)、WebRL-Text 和 ToolEmu-Risk，保留别名。ARZBench、WebShop-2 尚未找到支持原描述的论文或项目。[AgentMonitor](https://arxiv.org/abs/2408.14972) 按监测框架收录。三条原基准记录可按清单中的旧提交追溯。
- [MLCommons](https://mlcommons.org/ailuminate/agentic-security/) 的 Agentic Security 1.0 在此前维护记录中出现过，本轮基线缺失。依据[发布公告](https://mlcommons.org/2026/12/agentic-security-1-0-launch/)重新收录一次。Candela 目前限会员访问。

## 模型与项目

模型卡固定到所查修订。仓库创建时间和实际对外发布日期可能不同，表中明确区分。未用供应商的基准分数比较模型。

| 模型 | 日期依据 | 主要用途 |
| --- | --- | --- |
| [Agent-Venus-35BA3B](https://huggingface.co/inclusionAI/Agent-Venus-35BA3B/blob/f9604f120965577fa23fd3197cc1bd4ceaa011bd/README.md) | 模型仓库创建 2026-12-22 | Adapts Qwen4-35B-A3B for multimodal work with files, browsers, desktop applications and tools. |
| [Agent-Venus-125BA6B](https://huggingface.co/inclusionAI/Agent-Venus-125BA6B/blob/828b875dd47e297239e270d345e760f31ff36b6c/README.md) | 模型仓库创建 2026-12-22 | Adapts Qwen3.8-Flash-Next for multimodal tasks involving tools, files, browsers and desktop applications. |
| [Nemotron-Labs-Cascade-3-30B-A3B](https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B/blob/382ac0c782af4bf77e1648df08cbfd219b99dcf1/README.md) | 模型仓库创建 2026-12-18 | Trains a mixture-of-experts model on coding environments including terminals and front-end development. |
| [Neutrino-2](https://huggingface.co/FermionResearch/Neutrino-2/blob/1c3d929300a9c4629a469b33ca6c247f81939990/README.md) | 模型仓库创建 2026-12-23 | Uses a compressed, looped reasoning model as a local backend for the Fermion Collider agent. |
| [Nanbeige4.3-3B](https://huggingface.co/Nanbeige/Nanbeige4.3-3B/blob/1839e48bbb22c1991b1b7ff53122a26d981fc82d/README.md) | 模型仓库创建 2026-12-08 | Uses a looped Transformer for coding, tool use and research with a selectable non-thinking mode. |
| [DeepSeek-V4.1-Flash-1214](https://api-docs.deepseek.com/news/news261214/) | 公告 2026-12-14 | Supports parallel tool calls in long-running coding and computer-use workflows. |
| [π1](https://www.pi.website/blog/pi1) | 公告 2026-12-16 | Pretrains on robot actions alongside language, images and video for long-horizon manipulation. |

<a id="engineering"></a>

## 工程项目与部署

核对 10 个持续跟踪项目，其中 8 个版本更新，AgentScope、DeerFlow 沿用上次记录。另补录 Arthur Deckard 和独立发布的 LangGraph CLI。日期采用 GitHub 发布时间（UTC），未推断升级兼容性。

| 项目 | 版本与来源 | 发布日 | 发布记录摘要 |
| --- | --- | --- | --- |
| Arthur Deckard | [v0.2.3](https://github.com/arthur-ai/deckard/releases/tag/v0.2.3) | 2026-12-04 | Replaces Kibana with a built-in viewer that can run scans and manage sources. |
| Hermes Agent | [v1.1.2](https://github.com/NousResearch/hermes-agent/releases/tag/v1.1.2) | 2026-12-28 | Tests scheduling suggestions after finished tasks on some new installs with usage metrics enabled. |
| CrewAI | [1.15.56](https://github.com/crewAIInc/crewAI/releases/tag/1.15.56) | 2026-12-27 | Adds per-model settings and preserves tool results across planned chat turns. |
| LangGraph | [1.3.6](https://github.com/langchain-ai/langgraph/releases/tag/1.3.6) | 2026-12-22 | Preserves thread messages when switching to or from TranscriptChannel and supports per-entry search text. |
| langgraph-cli | [cli==0.5.2](https://github.com/langchain-ai/langgraph/releases/tag/cli%3D%3D0.5.2) | 2026-12-15 | Warns that langgraph up is deprecated and patches minimatch in JavaScript examples. |
| DeerFlow | [v2.2.0](https://github.com/bytedance/deer-flow/releases/tag/v2.2.0) | 2026-11-04 | Adds scheduled workflows and supports running gateway subsystems across multiple instances. |
| Pydantic AI | [v2.85.0](https://github.com/pydantic/pydantic-ai/releases/tag/v2.85.0) | 2026-12-28 | Supports deferred MCP server skills and exposes the run error to deactivation hooks. |
| OpenAI Agents SDK (Python) | [v0.30.0](https://github.com/openai/openai-agents-python/releases/tag/v0.30.0) | 2026-12-24 | Configures initial guardrail inputs and allows additional input before a pending handoff on resume. |
| Microsoft Agent Framework | [python-1.29.0](https://github.com/microsoft/agent-framework/releases/tag/python-1.29.0) | 2026-12-18 | Adds token, cost and time budgets for agent loops and includes MCP server identity in tool and prompt traces. |
| OpenClaw | [v2026.12.23](https://github.com/openclaw/openclaw/releases/tag/v2026.12.23) | 2026-12-29 | Queues offline messages for busy chats and uses configured fallback models when chat summarization is rate-limited. |
| OpenCode | [v2.6.7](https://github.com/anomalyco/opencode/releases/tag/v2.6.7) | 2026-12-22 | Adds screen reader controls and raises the Code Mode shell output limit to 1 MiB. |
| AgentScope | [v2.0.13](https://github.com/agentscope-ai/agentscope/releases/tag/v2.0.13) | 2026-12-08 | Adds Qwen4-Max and Kimi-K3.1-Pro DashScope model cards and fixes retrieval document handling. |

[部署检查](deployment-security-2026-12-29.md)单列 Python 检查点包、工具权限和隔离环境。框架库标明 AutoGen、Flowise、AgentGPT 与 Verba 已归档。项目迁移、语言和许可按各自来源记录。周报用 star 门槛发现候选。入库时核对项目用途和来源，移除无出处的粗略星数。

### 新增工具

[Codex CLI](https://github.com/openai/codex) · [Pi](https://github.com/earendil-works/pi) · [Headroom](https://github.com/headroomlabs-ai/headroom) · [Context7](https://github.com/upstash/context7) · [Chrome DevTools MCP](https://github.com/ChromeDevTools/chrome-devtools-mcp) · [MCP Registry](https://github.com/modelcontextprotocol/registry) · [Playwright MCP](https://github.com/microsoft/playwright-mcp) · [Aider](https://github.com/Aider-AI/aider) · [smolagents](https://github.com/huggingface/smolagents) · [Graphiti](https://github.com/getzep/graphiti) · [Agent Development Kit (ADK, Python)](https://github.com/google/adk-python) · [Deep Agents](https://github.com/langchain-ai/deepagents) · [Langfuse](https://github.com/langfuse/langfuse)

## 行业与产品

行业库将产品介绍、试点、实施报告与上线记录分开。上一版 102 条标为生产使用。本次按原始来源收窄条件，125 条中有 50 条报告了实际使用或上线。数字变化反映分类调整和新增记录，不能用于判断行业增长或项目停运。GovGPT、PolitiBot、智e办仍待核实。

| 新增案例 | 来源日期 | 证据类型 | 具体工作 |
| --- | --- | --- | --- |
| [WEX MCP Gateway](https://aws.amazon.com/blogs/machine-learning/how-wex-built-a-shared-identity-aware-mcp-gateway-for-people-and-agents-with-amazon-bedrock-agentcore/) | 2026-12-28 | production | WEX 通过共享网关转发智能体的工具调用，代用户执行时沿用该用户的权限。 |
| [Zuora CRE agent](https://aws.amazon.com/blogs/machine-learning/zuora-closes-the-agent-optimization-loop-turning-production-traces-for-agentic-rl-with-amazon-bedrock-agentcore-and-amazon-sagemaker-ai/) | 2026-12-22 | production | Zuora 值班团队使用 CRE 智能体查询监控数据，判断是否发生故障并划分严重程度。 |
| [GS Caltex agent-driven MLOps](https://aws.amazon.com/blogs/machine-learning/agent-driven-mlops-at-gs-caltex-with-amazon-sagemaker-ai-part-2/) | 2026-12-17 | production | 智能体通过只读工具排查模型流水线问题，发布到生产环境须经人工批准。 |
| [Amazon FinTech bank account workflow](https://aws.amazon.com/blogs/machine-learning/build-human-in-the-loop-multi-agent-workflows-with-amazon-bedrock-agentcore/) | 2026-12-15 | experience-report | 智能体准备企业开户表单，资金管理人员审批对银行的提交和内部系统的记录更新。 |
| [Jamf AI assistant](https://aws.amazon.com/blogs/machine-learning/how-jamf-built-an-agentic-ai-assistant-with-amazon-bedrock-agentcore/) | 2026-12-10 | production | IT 管理员以自然语言查询苹果设备记录，智能体按原有权限调用 Jamf 接口。 |
| [GUESS virtual styling assistant](https://aws.amazon.com/blogs/machine-learning/how-guess-builds-shoppable-looks-with-amazon-bedrock/) | 2026-12-10 | experience-report | 搭配助手将穿搭需求转为商品检索条件，并核对 GUESS 目录中的商品可售状态。 |
| [深小i](https://www.sz.gov.cn/cn/xxgk/zfxxgj/bmdt/content/post_13090642.html) | 2026-12-01 | production | 深圳市政务助手提供政策问答、办事预约和在线申报引导。 |
| [智聊通办](https://www.hlj.gov.cn/hlj/c107858/202607/c00_31962265.shtml) | 2026-07-29 | production | 哈尔滨市民通过“e冰城”应用的对话入口填写表单、预审材料、查询办理进度。 |
| [mobilezone Mia and Supporto](https://learn.microsoft.com/en-us/power-platform/guidance/case-studies/mobilezone-modernizes-service-delivery) | 未注明 | production | Mia 回答顾客的设备和订单问题，Supporto 为员工创建 IT 工单。 |
| [Smyths Toys Codie](https://cloud.google.com/customers/smyths-toys-ge) | 未注明 | production | Codie 查询订单记录和承运商接口，通过邮件、网页和社交媒体答复配送问题。 |
| [Virtual Intelligent Chat Assistant (VICA)](https://www.tech.gov.sg/products-and-services/for-government-agencies/informational-services/vica/) | 未注明 | production | 新加坡政府机构通过 VICA 平台结合传统自然语言处理与生成式 AI，回答内部人员和公众的咨询。 |
| [AIRun](https://arxiv.org/abs/2612.21382) | 2026-12-14 | experience-report | 团队介绍了值班工程师如何通过 AIRun 查询消息系统的运行数据，并根据超时和参数遗漏改进工具。 |

[产品目录](startups.md)中 40 条附带日期的融资公告，其中一条未披露金额。另 32 条无可核金额或轮次公告。55 条旧字符串保留在 `legacy_funding_unverified`，不计入可比融资。42 个沿用的成立年份标为待核。不同币种、单轮与累计金额、含债务的合计须区分。

| 新增产品 | 应用 | 融资公告 |
| --- | --- | --- |
| [Formal](https://www.formal.ai/) | 通过网络代理对智能体发往数据库、API 和 MCP 服务器的请求执行访问策略。 | [$35M Series A (announced 2026-12-08)](https://www.prnewswire.com/news-releases/formal-raises-35-million-series-a-led-by-a16z-to-secure-ai-agents-access-to-enterprise-data-302960681.html) |
| [Encore](https://encore.dev/) | 提供 Cloud SDK，让编码智能体在代码中定义基础设施，部署前在本地测试服务。 | [€6M Seed+ (announced 2026-12-09)](https://encore.dev/blog/introducing-cloud-sdk) |
| [SuperDial](https://www.superdial.com/) | 通过电话和数字渠道查询保险资格和理赔状态，供医疗结算人员复核。 | [$38.5M Series B including debt (announced 2026-12-16)](https://www.globenewswire.com/news-release/2026/12/16/3422624/0/en/superdial-raises-38-5m-to-scale-its-ai-platform-for-healthcare-revenue-cycle-teams.html) |
| [Solid](https://solid.tech/) | 为每个智能体分配电脑、账号和预算。团队可要求付款前由人审批。 | [$6M Seed (announced 2026-12-17)](https://www.globenewswire.com/news-release/2026/12/17/3423370/0/en/solid-raises-6m-seed-to-deliver-autonomous-business-operations.html) |
| [Daytona](https://www.daytona.com/) | 提供沙箱，让智能体在不同操作系统中运行代码、调用工具和测试改动。 | [$60M Series B (announced 2026-10-20)](https://www.daytona.com/blog/daytona-raises-60m-series-b-to-build-the-agent-cloud) |
| [Browserbase](https://www.browserbase.com/) | 为智能体提供云浏览器。Replit 使用 Browserbase 和 Stagehand 在应用预览中测试改动。 | [$40M Series B (announced 2025-06-18)](https://www.browserbase.com/blog/series-b-and-beyond) |
| [Amp](https://ampcode.com/) | 开发者可以在终端运行编码智能体并分享任务会话。团队从 Sourcegraph 独立。 | 本次未核到 |
| [Langfuse](https://langfuse.com/) | 追踪模型和工具调用，比较评测结果并管理提示词版本。Langfuse 已加入 ClickHouse。 | 本次未核到 |

本轮核对公开资料，未审计财务、实测部署或独立复现论文结果。旧记录仍以各自的核验日期为准。

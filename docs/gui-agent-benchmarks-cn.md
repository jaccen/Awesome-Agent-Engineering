# WebArena、VisualWebArena、OSWorld 怎么选？GUI Agent 评测指南

[English](gui-agent-benchmarks.md) · [复制评测模板](gui-agent-eval-template.md) · [复现一次跑测](#跑一次可复现的浏览器评测) · [完整评测基准库](../data/benchmarks.json)

**先看任务要在哪里完成、凭什么判断成功。** 普通浏览器工作流用 WebArena，任务需要看图辨认网页目标时用 VisualWebArena，任务涉及本地文件、桌面应用或跨应用操作时用 OSWorld。

| Benchmark | 任务环境与原论文规模 | Agent 看什么、做什么 | 如何判定成功 | 运行条件 | 分数的适用边界 |
| --- | --- | --- | --- | --- | --- |
| WebArena | 自托管的购物、CMS、论坛和协作开发网站，以及辅助站点和工具。812 个任务。 | 按描述理解目标，通过配置的页面观察方式浏览、点击或输入。 | 按任务检查答案或站点状态，例如目标仓库内是否出现指定内容。 | 基准站点服务、Playwright 执行器，以及可重复的站点初始状态。 | 结论适用于所测网页工作流。桌面操作能力和视觉输入的增益需要其他证据。 |
| VisualWebArena | 自托管的购物、分类广告和论坛站点。910 个与视觉信息相关的网页任务。 | 根据页面视觉线索操作网页，部分任务还给参考图。其余输入由评测配置决定。 | 按任务检查答案或站点状态，部分任务包含视觉检查。 | VWA 站点镜像或 Docker 服务、Playwright，以及能传递必要视觉信息的观察流程。 | 仍是浏览器任务。将总分与 WebArena 直接相减，会混入任务本身的差异。 |
| OSWorld | 完整计算机环境。原论文报告 369 个任务，覆盖浏览器、桌面应用、系统文件操作和跨应用流程。 | 根据配置接收截图等观察，通过点击、按键等方式操作系统和应用。 | 由评测脚本检查结果文件、应用状态或其他任务产物。 | 受支持的虚拟机或云环境、可重置的系统镜像，以及部分任务所需的账号或依赖。 | 结论依赖所用系统镜像、应用版本和任务集，迁移到其他系统或线上网站需要单独验证。 |

任务数以原论文为准。复现实验时记录具体版本、任务子集，以及是否使用 Verified 版本。 [WebArena 原论文](https://arxiv.org/abs/2307.13854) · [VisualWebArena 原论文](https://aclanthology.org/2024.acl-long.50/) · [OSWorld 原论文](https://arxiv.org/abs/2404.07972)

部署步骤、版本和已知条件请查官方文档。 [WebArena](https://github.com/web-arena-x/webarena) · [VisualWebArena](https://github.com/web-arena-x/visualwebarena) · [OSWorld 与 OSWorld-Verified](https://github.com/xlang-ai/OSWorld) · [WebArena Verified 论文](https://openreview.net/pdf/cf1fee593edb4cce39a6ec98239540f874635b6c.pdf)

如果要区分两种常见的失败，可以加做诊断。ClickWise 测可见控件是否真的能操作。WebArena-Drift 测网站或流程变化后，智能体保存的记忆是否仍然管用。[ClickWise 项目](https://yoonsik-park.github.io/clickwise/) · [WebArena-Drift 论文](https://arxiv.org/abs/2612.11614)

## 一个选型例子

假设你的浏览器助手要按参考图找到对应商品并收藏，先用 **VisualWebArena**。关键能力是把参考图对应到网页中的商品，动作也都发生在浏览器里。如果产品随后还要把结果下载到本地、改名并通过桌面应用发送，再加一组 **OSWorld** 评测，先检查所选任务是否实际覆盖这段流程。

要检验截图有没有帮助，在 **同一批 VisualWebArena 任务** 上对照「可访问性树」和「可访问性树 + 截图」。固定模型、提示策略、动作空间、步数上限、评分器和重置方式。用同一批任务报告成功数和逐任务变化，必要时加上耗时或 token 成本。这样得到的差异才对应当前配置下新增的截图观察。

正式跑分前先挑几道结果明确的任务，检查完成任务能通过、故意失败会被识别、重置能清除上次状态。报告里保留基准版本、任务 ID、观察与动作模式和运行预算。

## 截图记忆与用户偏好

当前页面需要视觉理解，能否据此判断智能体记得之前的画面？先检查原图能否重开、当时保存的文本是否足够。如果两者任一成立，成功可能来自重新查看或文字检索。[GUI 记忆研究](https://arxiv.org/abs/2612.16433)讨论了这个区分。

- **测视觉记忆**时，单列无法重访且文本不足的任务。保持任务、初始状态和动作预算一致，比较仅存文本与额外保存截图，并记录存储和输入成本。
- **测信息选择**时，可用 [PrefGUI-Bench](https://arxiv.org/abs/2612.20095)。它固定到发消息前的轨迹，适合检查应保留的事实和多余披露，无法单独说明完整操作流程是否成功。
- **测跨会话记忆**时，[Beyond Recall](https://github.com/Moritze-Chenyu/BeyondRecall) 需要另配媒体。先检查媒体与任务 ID 的对应关系，报告缺失数量，再分别统计取回完整证据和基于完整证据答对的比例。

## 跑一次可复现的浏览器评测

用[可复制的评测模板](gui-agent-eval-template.md)记录任务 ID、环境版本、动作预算、评分方式和失败轨迹。

我们在本地运行了 [MiniWoB++](https://miniwob.farama.org/) 的 6 个官方任务，用 Playwright 规则脚本读取 DOM 和样式并执行操作。**6 个正例的原始奖励均为 +1，2 个负对照均为 −1**。在 `click-button-sequence` 的 seed 42 中，「先 TWO 再 ONE」虽然点中了两个相同按钮，仍因顺序错误被拒绝。在 `enter-text` 的 seed 29 中，多输入一个字符也会判错。这次结果验证的是浏览器执行到评分器的链路。模型能力、截图理解和跨应用操作需要分别评测。 [运行脚本](../scripts/run_miniwob_smoke.py) · [完整结果和操作轨迹](../reports/evals/miniwob-smoke-2026-12-11.json) · [复现命令](gui-agent-benchmarks.md#reproduce-a-small-browser-evaluation)

每轮上限为 8 个动作。两个负对照复用了对应正例的任务和种子，页面在每轮重新初始化。复跑时优先核对原始奖励，耗时和计时奖励会随运行环境变化。

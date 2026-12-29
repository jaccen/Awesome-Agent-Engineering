# GUI agent benchmarks compared (WebArena, VisualWebArena, and OSWorld)

[中文](gui-agent-benchmarks-cn.md) · [Evaluation template](gui-agent-eval-template.md) · [Reproduce a small run](#reproduce-a-small-browser-evaluation) · [All benchmarks](../data/benchmarks.json)

**Start with the surface where the task must succeed.** Use WebArena for completing browser workflows, VisualWebArena when the browser task depends on visual evidence, and OSWorld when the result requires operating the desktop or local apps.

| Benchmark | Environment and published task count | What the agent observes and does | What determines success | What you need to run it | What the score leaves open |
| --- | --- | --- | --- | --- | --- |
| WebArena | Self-hosted shopping, CMS, forum and collaborative development sites, with supporting sites and tools. 812 tasks. | Interpret an instruction, observe the webpage through the configured representation, and navigate or act in the browser. | Task-specific checks on the answer or application state, such as the contents of a repository. | The benchmark services, Playwright runner and repeatable site state. | Covers the tested websites. Native apps and vision-specific gains need separate evaluation. |
| VisualWebArena | Self-hosted shopping, classifieds and forum sites. 910 visually grounded browser tasks. | Use page visuals and, for some tasks, a reference image, then act in the browser. The harness determines what else the agent sees. | Task-specific checks on answers or site state, with visual checks where the task calls for them. | The VWA site images or Docker services, Playwright, and an observation pipeline that can provide the required visual information. | Performance on native desktop apps. Comparing aggregate scores against WebArena confounds changes in observation with changes in tasks. |
| OSWorld | A full computer environment. The original paper reports 369 tasks spanning browser and desktop apps, OS file operations and cross-app workflows. | Use the configured observation, such as screenshots, and perform GUI actions such as clicks and typing in the guest OS. | Task-specific execution-based checks of the resulting files, app state or other outputs. | A supported VM or cloud setup, a resettable guest image and any task-specific accounts or dependencies. | Transfer to other OS or app versions and performance on live websites outside the evaluated task set. |

Task counts refer to the original papers. Record the exact release and task subset you run, including whether you used a Verified variant. [WebArena paper](https://arxiv.org/abs/2307.13854) · [VisualWebArena paper](https://aclanthology.org/2024.acl-long.50/) · [OSWorld paper](https://arxiv.org/abs/2404.07972)

Setup and variant details are maintained upstream. [WebArena setup](https://github.com/web-arena-x/webarena) · [VisualWebArena setup](https://github.com/web-arena-x/visualwebarena) · [OSWorld setup and OSWorld-Verified](https://github.com/xlang-ai/OSWorld) · [WebArena Verified paper](https://openreview.net/pdf/cf1fee593edb4cce39a6ec98239540f874635b6c.pdf)

Two other tests can help diagnose a failure. ClickWise tests whether a visible control is enabled and reachable. WebArena-Drift tests whether saved web-agent memory still helps after changes to the site and workflow. [ClickWise project](https://yoonsik-park.github.io/clickwise/) · [WebArena-Drift paper](https://arxiv.org/abs/2612.11614)

## Worked example

A browser assistant needs to find a marketplace listing matching a reference photo and save it. Start with **VisualWebArena**. The distinguishing capability is matching the image to what appears on the page, and the intended action stays in the browser. If the product also has to download a result, rename it locally and attach it in a desktop app, add an **OSWorld** evaluation for that capability. Check that the selected tasks actually exercise the workflow you care about.

To test whether screenshots help, compare accessibility tree only with accessibility tree plus screenshots **on the same VisualWebArena task IDs**. Keep the model, action space, prompt policy, step limit, evaluator and reset procedure fixed. Report successes out of the same set, task-level changes, and time or token cost if relevant. That comparison can isolate the added observation under your setup. A comparison across suites also changes the task mix.

Before a full run, pick a few tasks with known expected outcomes. Confirm that a completed task passes, an intentional failure fails, and a reset removes the previous run's state. Record the benchmark revision, task IDs, observation and action modes, and runtime budget with the results.

## Testing visual memory and user preferences

Check whether an agent can reopen the original image or answer from a text description saved at the time. Either route can explain success without retaining pixels. The [GUI memory audit](https://arxiv.org/abs/2612.16433) examines this distinction.

- **Visual memory.** Report tasks with no revisit and insufficient text separately. Compare text alone with text plus saved screenshots on matched tasks, initial states and action budgets. Track storage and input costs.
- **Information selection.** [PrefGUI-Bench](https://arxiv.org/abs/2612.20095) provides a fixed history up to the final message. Score required and unwanted facts separately. Full workflow completion requires a separate test.
- **Cross-session memory.** [Beyond Recall](https://github.com/Moritze-Chenyu/BeyondRecall) requires separate media. Match files to task IDs and report missing items. Measure complete evidence retrieval first, then answer accuracy conditional on complete retrieval.

## Reproduce a small browser evaluation

Use the [reusable evaluation template](gui-agent-eval-template.md) to record the task IDs, environment revision, budget, scorer, and failure traces for your own run.

We exercised six official [MiniWoB++](https://miniwob.farama.org/) tasks on a local server with a task-specific Playwright DOM/CSS control. All **6/6 positive cases** returned raw reward +1. The **2/2 negative controls** returned −1. In `click-button-sequence` at seed 42, the sequence `TWO → ONE` failed even though it visited the same controls as `ONE → TWO`. In `enter-text` at seed 29, appending one extra character caused the scorer to reject the submission. These episodes test the browser-to-scorer workflow. Model capability, screenshot understanding, and cross-application operation require separate experiments. [Run script](../scripts/run_miniwob_smoke.py) · [Full results and action traces](../reports/evals/miniwob-smoke-2026-12-11.json)

From this repository's root, with Python and Git installed, run one command per line. The upstream task pages are pinned. The script serves them on localhost and records the browser version. The published run used Chrome 158.0.8127.108 with Playwright 1.62.0 and a limit of eight actions per episode. To use installed Chrome, append `--channel chrome` to the final command.

```bash
git clone https://github.com/Farama-Foundation/MiniWoB-plusplus.git miniwob-source
git -C miniwob-source checkout 63ef788082fc5f51bd8f134ff8135831f6621457
python -m pip install playwright==1.62.0
python -m playwright install chromium
python scripts/run_miniwob_smoke.py --suite-root miniwob-source --output miniwob-results.json
```

Positive cases have task-specific drivers, and the two negative variants reuse the same task and seed as their positive counterparts. Compare raw rewards when replaying. Timed rewards and elapsed milliseconds can vary by machine.

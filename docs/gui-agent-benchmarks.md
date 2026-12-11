# Choosing a GUI agent benchmark

[中文](gui-agent-benchmarks-cn.md) · [All benchmarks](../data/benchmarks.json)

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

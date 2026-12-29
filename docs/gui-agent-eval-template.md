# GUI Agent evaluation template / GUI Agent 评测模板

Copy this file for a single evaluation. Choose the tasks and success rule before running. / 每次评测复制一份，先确定任务和成功标准，再运行。

## Evaluation question / 评测问题

- Workflow and capability / 目标流程与待测能力
- Expected behavior and observable success / 预期行为及可观察的成功条件
- Scope / 适用环境、任务类型及待验证范围

## Run configuration / 运行配置

| Field / 字段 | Value / 填写 |
| --- | --- |
| Benchmark, URL, pinned revision, split / 基准、来源、版本、划分 | |
| Candidate agent or control, model version, harness revision / 被测方案或对照、模型、执行器版本 | |
| Observation and action modes / 观察和动作方式 | |
| For memory tasks, can evidence be revisited or recovered from text? / 记忆任务中，能否重访证据或从文本恢复？ | |
| Required media, missing files and exclusions / 必需媒体、缺失文件与排除项 | |
| Initial state and reset procedure / 初始状态与重置方式 | |
| Per-task step, time, and retry limits / 每题步数、时间与重试上限 | |
| Scorer, version, and success threshold / 评分器、版本与成功阈值 | |
| Task IDs, seeds, sampling rule, and repeats / 任务 ID、种子、抽样规则与重复次数 | |
| Local environment, command, and artifact path / 运行环境、复现命令与产物路径 | |

For a comparison, hold task instances, reset procedure, budgets, and scoring fixed. Record any intentional differences in the setup. / 对照实验固定任务实例、重置方式、预算和评分规则，记录有意改变的因素。

## Controls and results / 对照与结果

Run one known positive and one known negative before the larger run. Record each outcome separately from the measured task set. / 正式评测前用一个已知成功和一个已知失败的例子检查评分器，对照结果单列。

| Task ID and seed / 任务与种子 | Variant / 方案或对照 | Expected result / 预期 | Raw score and final status / 原始分数与结果 | Steps and time / 步数与耗时 | Trace / 轨迹 |
| --- | --- | --- | --- | --- | --- |
| | | | | | |

- Report successes and the number of valid episodes. Count infrastructure errors and timeouts separately, and state how they enter the denominator. / 报告成功数、有效样本数，单列环境故障与超时，并说明是否计入分母。
- For a matched comparison, report per-task changes alongside aggregate scores. / 配对比较同时报告逐任务变化与汇总分数。

## Failure analysis and limits / 失败分析与适用范围

Record the first incorrect action, the observation available at that step, and how the scorer reacted. Explain what the selected tasks and controls support, and identify any broader claim that needs a separate experiment. / 记录首个错误动作、当时可用的观察和评分器反应。依据样本和对照限定结论范围，把更广的主张留待独立验证。

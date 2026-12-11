# 项目准确性核查

日期：2026-12-11（北京时间）。核查对象为主仓库公开目录、六个 JSON 库、维护脚本和配套文档。配套书稿作为独立子模块引用。

## 核查结果

| 检查 | 结果 |
| --- | --- |
| 数据结构与目录 | 六个 JSON 库共 2,197 条记录。核对了库内标识、计数、分组和当前 Markdown 目录。 |
| arXiv 题录 | 首轮查询 1,735 个不同编号，官方 API 返回 1,733 个。修正了 46 条题名差异。另有 2 个技术协议的编号指向无关论文，已改用官方规范。对已有摘要的 1,008 条 arXiv 记录，用官方摘要做过文本对照，明显不符的一条已按新版题录整理。 |
| 方法与项目 | 改正 54 条方法的论文编号，16 条改用官方项目文档。另有 74 条暂未找到能支持原条目身份或版本的来源，移除了原来的论文编号与会议信息，在方法库中标记 `source-review-needed`。 |
| 来源链接 | 首轮测试了六库中的 320 个不同非 arXiv URL。修正了可确认的迁移和断链。部分站点仍返回 403、429 或 TLS 错误，访问受限的链接需通过其他官方入口复核。 |
| GUI 评测 | 回查原论文。WebArena 812 项、VisualWebArena 910 项、OSWorld 369 项分别对应原论文的任务集。复现实验时请记录使用的版本与子集。 [WebArena](https://arxiv.org/abs/2307.13854) · [VisualWebArena](https://arxiv.org/html/2401.13649) · [OSWorld](https://arxiv.org/abs/2404.07972) |
| 行业案例 | 区分产品公告和部署证据。DeepMind 的 40% 是其报告的测试期制冷用能降幅上限。CheggMate 的来源支持公告与试用计划，案例已改为「已公布」。 [DeepMind 报告](https://deepmind.google/blog/deepmind-ai-reduces-google-data-centre-cooling-bill-by-40/) · [Chegg 公告](https://www.chegg.com/press/?pressId=aeab407b-279e-4673-a5c1-9c32ac55f19c) |
| 科研检索 | 恢复仓库已有的适配器与测试。六项离线入口测试通过，本机 MCP 握手返回 10 个工具。 |
| 周度扫描 | Hugging Face 改为按标签分别查询，以 Hub 趋势分数排序。用真实 API 响应验证查询和去重。模拟失败时，扫描返回错误并保留上一份报告。GitHub 部分受本机 API 限额，未完成联合实跑。 [Hugging Face API 参考](https://huggingface.co/docs/huggingface_hub/v1.26.1/en/package_reference/hf_api) |

arXiv 元数据核查覆盖编号和题名对应关系。正式发表去向、实验指标、商用部署、融资和许可证范围需要对应的一手证据。`seed-verified` 是早期收录标记，引用前请查看原始来源。周报和日报里的旧数值属于当时的快照。

## 本地复查

```text
python scripts/validate_kb.py
python scripts/sync_carriers.py --check
python tests/test_research_tools.py
python scripts/research_tools.py doctor
```

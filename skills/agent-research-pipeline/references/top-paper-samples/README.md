# 论文写作样本

本目录收录六篇论文的 PDF 与 LaTeX 源码，供[写作指南](../writing-style-guide.md)中的案例分析使用。

## 样本清单

| 目录 | 论文 | arXiv | Venue | 下载日期 |
|---|---|---|---|---|
| `01-attention-is-all-you-need/` | Attention Is All You Need | [1706.03762](https://arxiv.org/abs/1706.03762) | NeurIPS 2017 | 2026-10-30 |
| `02-chain-of-thought/` | Chain-of-Thought Prompting Elicits Reasoning in Large Language Models | [2201.11903](https://arxiv.org/abs/2201.11903) | NeurIPS 2022 | 2026-10-30 |
| `03-react/` | ReAct: Synergizing Reasoning and Acting in Language Models | [2210.03629](https://arxiv.org/abs/2210.03629) | ICLR 2023 | 2026-10-30 |
| `04-toolformer/` | Toolformer: Language Models Can Teach Themselves to Use Tools | [2302.04761](https://arxiv.org/abs/2302.04761) | NeurIPS 2023 | 2026-10-30 |
| `05-3d-gaussian-splatting/` | 3D Gaussian Splatting for Real-Time Radiance Field Rendering | [2308.04079](https://arxiv.org/abs/2308.04079) | ACM TOG / SIGGRAPH 2023 | 2026-10-30 |
| `06-generative-agents/` | Generative Agents: Interactive Simulacra of Human Behavior | [2304.03442](https://arxiv.org/abs/2304.03442) | UIST 2023 | 2026-10-30 |

## 目录结构

每个论文目录内：
- `<arxiv_id>.pdf` — 官方 PDF（看最终排版效果）
- `source/` — 解压后的 LaTeX 源码（研究写作结构与排版技巧用）

> 空间说明：本库约 100 MB，主要为 05（3DGS）与 06（Generative Agents）的高清 PDF 与源码图。若需精简，可删除大 PDF（arXiv 可随时重新下载：`https://arxiv.org/pdf/<id>`）；LaTeX 源码建议保留（含排版细节）。

主文件入口：
- 01: `source/ms.tex`（分节 \input）
- 02: `source/neurips_2022.tex`（单文件）
- 03: `source/iclr2023_conference.tex`（分节 \input；`iclr2023 2_arXiv/` 为重复副本可忽略）
- 04: `source/main.tex`（单文件）
- 05: `source/fast_radiance_fields.tex`（ACM TOG 模板主文件，分节 \input）
- 06: `source/main.tex`（分节 \input，章节在 `source/content/`）

## 版权与使用边界

论文与附件按各自的权利声明使用。引用时请核对并引用论文原文。

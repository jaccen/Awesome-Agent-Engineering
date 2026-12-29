# 部署前检查 · 2026-12-29

[工程项目版本](reviewed-updates-2026-12-29.md#engineering) · [上次安全更新](deployment-security-2026-11-21.md) · [框架目录](../data/frameworks.json)

## LangGraph 存档恢复

12 月 17 日发布的 [GHSA-p437-qqcj-92cc](https://github.com/langchain-ai/langgraph/security/advisories/GHSA-p437-qqcj-92cc) 涉及 Python 包 `langgraph-checkpoint`。该组件恢复旧 JSON 格式的检查点时，可能没有执行预期的类白名单检查。风险条件包括检查点记录能被篡改且随后被应用加载。公告列出的受影响版本为 4.0.1 至 4.4.0，包含两个端点。修复版本为 4.4.1。

| 发布前要检查什么 | 验收证据 |
| --- | --- |
| 实际运行环境加载哪个版本？ | 从部署镜像或锁文件核对 `langgraph-checkpoint`。单看核心包 `langgraph` 或 `langgraph-cli` 的版本无法判断。 |
| 谁可以写入检查点？ | 核对存储写权限、租户隔离和导入来源。只在隔离环境中用可信样本测试恢复。 |
| 升级会影响旧会话吗？ | 按公告升级到 4.4.1 或更高的兼容版本。抽查新旧格式的会话恢复、自定义类型白名单和失败时的行为。 |

本次核对了公告，未扫描本机依赖或用户生产环境。其他公告及后续修复仍须按具体版本核对。

## 工具权限与运行记录

[Docker Sandboxes 安全模型](https://docs.docker.com/sandboxes/security/)区分虚拟机内的资源与明确共享给它的资源。记录挂载目录及读写权限、允许的网络目的地、凭据注入范围，以及是否转发 SSH 代理。用隔离的测试工作区分别验证一次允许的读操作和一次应当拒绝的访问。不要在公开评测轨迹中保留凭据或个人数据。

[WEX 的案例](https://aws.amazon.com/blogs/machine-learning/how-wex-built-a-shared-identity-aware-mcp-gateway-for-people-and-agents-with-amazon-bedrock-agentcore/)说明了如何在共享工具网关中沿用用户权限。[eBay AIRun 作者报告](https://arxiv.org/abs/2612.21382)讨论了参数遗漏、描述歧义和超时。复用这类做法时，可按一次工具调用记录以下信息。

| 调用身份与权限范围 | 必需参数是否齐全 | 超时或失败是否可见 | 操作结果 | 是否越权 |
| --- | --- | --- | --- | --- |
|  |  |  |  |  |

分别统计业务成功和违反约束的次数，保留二者同时发生的交叉项。[MLCommons AILuminate Agentic Security](https://mlcommons.org/ailuminate/agentic-security/) 同时考察这两个维度。其 1.0 版目前通过 Candela 向会员提供。上表仅用于本地验收，不能据此声称获得官方评测分数。

## Deployment checklist

Check the installed Python package `langgraph-checkpoint` independently of LangGraph and its CLI. The [maintainer advisory](https://github.com/langchain-ai/langgraph/security/advisories/GHSA-p437-qqcj-92cc) covers versions 4.0.1 through 4.4.0 inclusive and lists 4.4.1 as the fix. Check write access to stored checkpoints and test restoration of trusted legacy sessions before rollout.

Record shared files, network permissions and forwarded credentials for each [sandbox](https://docs.docker.com/sandboxes/security/). Test allowed and denied operations separately. Log task success and policy violations independently, including cases where both occur. This review covers published sources only.

[English](README.md) · [Türkçe](README.tr.md) · [Deutsch](README.de.md) · [العربية](README.ar.md) · [Kurmancî](README.ku.md) · [Español](README.es.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md)

# NextLedger — 区块链与记录完整性

[工作流程与算法（英文）](docs/WORKFLOW.md)

## 本地应用试点 — 2026-12-02

真实 NextLedger ABCI 核心已连接到四个相互独立的 CometBFT 节点，每个节点均有独立 API、持久化的签名交易队列和状态界面。英语为默认，亦可选择土耳其语、德语和阿拉伯语（从右至左）。独立使用和经 NextLife 访问均使用同一应用。
[分析](README.md) · [配置及实测记录](README.de.md)

这是单主机合成试点。回执明确说明尚待独立验证密码学证明；未接入真实机构或源记录。

## 目标

NextLedger 是 NextLife 独立共享的记录完整性与许可链证据模块。它为获授权的记录修订锚定密码学承诺，以便在独立控制的验证域中发现篡改、截断和未经授权的替换。它不发行货币，也不拥有源数据。

## 记录生命周期

`记录修订 → 密码学承诺 → 数字签名 → 仅追加证据 → 独立验证`

## 范围

- 建立版本化记录承诺、签名证据封装、仅追加回执和可进行密码学验证的证明。
- 将获授权的更正作为关联新修订、撤回或取代来保留；不得悄悄覆盖先前的证据。
- 实际文件和结构化记录留在获授权的源模块、NextData 或 NextStorage 的链外存储，实施政策批准的加密存储与保留规则。禁止将原始个人数据、凭据、选票或可关联个人的标识放上链。哈希和元数据也可能暴露或关联数据，须使用随机化承诺及获批的最少元数据。
- 采用独立验证及多组织治理。单一管理员不能提供独立的抗篡改性。选用 CometBFT v0.40.0 作为合成试点候选，采用 [固定版本的 Core](README.tr.md)。Fabric 为历史备选。
- 区分待处理证据、已提交的有效回执、无效或冲突、无法验证。有效证明证实的是记录的完整性，而非原记录真实性、合法性、人工批准或对人的收益。

## 网络拓扑

建议四个权重相等的验证者：哈兰大学（仅协调）、哈杰泰佩大学、尚勒乌尔法大都会市政府与 Almanya Üniversitesi（暂定名称）。三票使区块最终确定，离线提议者自动轮换。仅两节点在线时，新的最终确认暂停。持久化存储待提交项是规划的产品特性，并非测试样例具备的能力。恢复节点会同步。未有机构确认参与。

[英文规范](README.ar.md) · [土耳其语](docs/LOCAL-PILOT-ANALYSIS.md)

## 模块边界

NextLedger 负责证据承诺、回执、验证证明和仅追加修订引用，不管理源记录、身份、授权决定或独立审计结论。NextID/NextRole 识别并授权行为主体；NextApproval 记录人工决定；NextAudit 独立验证完整性和流程；NextLog 提供受限的运行事件；NextMonitor 跟踪运行健康；NextConfig 管理私有机构设置和安全密钥引用。NextCollect、NextContribution、NextResult 和 NextApproval 可提交符合条件的证据。NextVote 必须保护投票秘密；使用获批的汇总或不可关联证据，不使用能关联选民的选票。

## 参考资料

- [架构与证据约定（英语）](docs/LOCAL-DEPLOYMENT.md)
- [合成试点验收计划（英语）](https://github.com/human-centered-computing/nextopensource/tree/main/Core/NextLedger-Core)
- [NextLedger](docs/NETWORK-TOPOLOGY.md)
- [框架规范](docs/NETWORK-TOPOLOGY.tr.md)
- [NextRoadmap 分析](docs/ARCHITECTURE.md)
- [安全与治理](docs/SYNTHETIC-PILOT.md)
- [CometBFT Core](https://github.com/human-centered-computing/nextledger)
- [实现路线图](https://github.com/human-centered-computing/nextlife-framework/blob/main/NextLedger/README.md)
- [合成 Docker 测试网](https://github.com/human-centered-computing/nextroadmap/tree/main/NextLedger)
- [历史 Fabric 备选](https://github.com/human-centered-computing/nextlife/tree/main/Security-and-Governance)
- [NIST IR 8202](https://github.com/human-centered-computing/nextopensource/tree/main/Core/NextLedger-Core)
- [RFC 9162](https://github.com/human-centered-computing/nextroadmap/blob/main/NextLedger/COMETBFT-ROADMAP.md)

**状态：**可执行的本地合成应用试点。见上面带日期的本地验收记录。生产就绪和机构部署尚未得到验证。

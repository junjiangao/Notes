---
title: "DSH 助手架构演进：原生 PTC、双协议 Telegram 与统一运维"
description: "以 DSH 0.4.1-alpha.1 为基座，厘清工作会话、模式、通知、平台传输和发布事务的职责。"
date: 2026-12-31 19:55:00 +0800
topic: "Rust 工程"
series: rust
categories: [Rust 工程]
tags: [Rust 工程]
repository: https://github.com/junjiangao/dsh-ai-assistant
permalink: /notes/dsh-native-ptc-architecture-2026-12-31/
project: /projects/dsh-ai-assistant/
---

这次更新不是再造一套 Chat 或 Agent 架构，而是让助手更贴近上游 DeepSeek Harness 的原生边界。此前 0.4.0 分支完成了 Thread-as-Chat 话题模型及联合升级；现在基座切到 [0.4.1-alpha.1](https://github.com/deepseek-ai/deepseek-harness/releases/tag/dsh-v0.4.1-alpha.1)，会话模式、交互回执、Telegram 传输和 Rust 运维也随之调整。

以下以 2026 年 12 月 31 日的 [main `08ed4df`](https://github.com/junjiangao/dsh-ai-assistant/commit/08ed4df6b7cbdac254da106fbb3fca0673627d71) 为源码快照，已发布版本另列。

## 一个 Profile，明确两层所有权

安装顺序为 `dsh-base → dsh-web-app → dsh-im-bundle → assistant-core-bundle`；full 追加 `assistant-bundle`。官方 IM Bundle 与私有运行时固定同版，不把 Web 和 IM 拆成两套 Agent。DSH Connector 负责机器人身份、准入和连接生命周期，DSH 负责会话、工作区、模型循环、工具、权限、审批、任务调度和存储。助手只保留平台协议、角色/工作区归属、业务委派与验收、记忆、可选终稿及附件投递和运维扩展。

这种划分使得权限变更、任务执行和会话持久化继续由同一宿主裁决，不因换用一个消息平台而增加新的执行引擎或私有审批体系。core 可使用 Web、飞书 / Lark 和 QQ；full 加 Telegram、企业微信、Discord、后台委派和可配置语音转写。详细的[当前原生架构](https://github.com/junjiangao/dsh-ai-assistant/blob/08ed4df6b7cbdac254da106fbb3fca0673627d71/docs/design/native-im-architecture.md)与[等价边界](https://github.com/junjiangao/dsh-ai-assistant/blob/08ed4df6b7cbdac254da106fbb3fca0673627d71/docs/design/native-im-parity.md)仍应结合实现及测试范围理解。

## 从角色预设转向会话实际模式

上游以 PTC（程序化工具调用）为主要模式，传统 standard 保留为 legacy。助手只生成一份 `preset-ptc` 覆盖，沿用上游 persona、工具注册器、CUA 与插件管理条件，仅将普通提问设为 `timed/60`。生成快照沿用原文件名以便旧 CLI 识别，不代表内容还是 standard。

[ADR 0001](https://github.com/junjiangao/dsh-ai-assistant/blob/08ed4df6b7cbdac254da106fbb3fca0673627d71/docs/adr/0001-session-mode-ownership.md) 将角色和会话模式分离。角色继续承担人格、模型、推理强度、工作区与入口固定身份；原 `preset` / `presetLocked` 字段兼容读取但不再参与选择。上游的会话自身锁定仍然有效。这样，角色配置调整不会仅因为模式不同而拒绝恢复原本有资格接回的历史工作。

- 普通输入继续复用有效会话；闲置自动换新默认关闭，显式正值才启用。
- `/new` 依当前机器人入口配置新建，不继承旧会话挂载的模式；`/resume` 仍按原作用域接回历史 ID。
- `/preset` 报告实际模式，切换遵守宿主传统模式开关及会话状态，不为旧角色重新建立一套权限。

既有机器人和任务不是新配置：升级不自动重写它们的模式及调度目标。旧数据的处理应按对应源码版本核对，不能把程序安装或一次 `/new` 等同于数据迁移完成。

## 工作会话与通知目标是两件事

[领域定义](https://github.com/junjiangao/dsh-ai-assistant/blob/08ed4df6b7cbdac254da106fbb3fca0673627d71/CONTEXT.md) 区分消息入口、工作会话、执行会话、通知目标、产物验收和确认送达。比如同一个 Telegram topic 内执行 `/new`，聊天仍然相同，但新的 DSH 会话和定时任务原绑定的执行会话不是同一个对象。任务保持其执行身份，通知需要独立验证原入口及发送资格；回投到原话题不意味着合并两段会话历史。

PTC 的工具调用可以嵌套。助手通过原生 `tools/result` 的结构化结果确认调用来源、任务创建和发布状态，在缺少结构化结果时才参考 dispatch 事件补足尝试信息。普通问题在 60 秒后若由宿主进入可继续回答的状态，原入口按钮与 `/answer` 走同一宿主提交路径；审批覆盖本次请求的调用，并不接受迟答。普通提问超时与审批不是同一个超时规则。

正文、附件和定时结果均需要各自的回执。只对明确未发送的分段补发；部分或未知结果先核实，不重跑模型、不重复提交业务。详见[结果路由源码](https://github.com/junjiangao/dsh-ai-assistant/blob/08ed4df6b7cbdac254da106fbb3fca0673627d71/packages/assistant-tasks/src/schedule-routes.js)和[此前的话题回投笔记]({{ '/notes/dsh-alpha-thread-schedule-routing/' | relative_url }})。

## Telegram：原生 MTProto 与 Bot API 共存

原有 Bot API 路径保留，并在同一个 Connector 平台内新增上游 MTProto 路由。凭据完整有效、未强制 Bot API 且未配置该机器人的 proxy 时，使用上游适配器；否则选择既有 Bot API。选择以机器人为单位，同一实例可混合运行。这是配置选择而非连接失败后的自动协议重试。

MTProto 复用 DSH 的 Telegram store，并对群触发策略与消息身份做适配：消息编号按 peer 范围限定，引用和回执保持同一身份规则。两种传输并非完全等价，例如 General 话题键、Bot API 实时草稿、查看回执及私聊话题名自动观测仍有差异。不能因支持两种协议就宣称可以无损切换或完全相同。

相关实现：[协议路由与消息身份](https://github.com/junjiangao/dsh-ai-assistant/blob/08ed4df6b7cbdac254da106fbb3fca0673627d71/packages/channel-telegram/src/mtproto.js)、[Connector 注册](https://github.com/junjiangao/dsh-ai-assistant/blob/08ed4df6b7cbdac254da106fbb3fca0673627d71/packages/channel-telegram/src/native.js)、[平台配置说明](https://github.com/junjiangao/dsh-ai-assistant/blob/08ed4df6b7cbdac254da106fbb3fca0673627d71/docs/notes/native-im.md)。

## 运维：固定制品，统一入口

Rust CLI 不运行模型，负责固定 DSH 版本、助手制品与 Profile，启动 systemd 用户服务及处理备份、诊断、升级事务、历史代回收。升级先固定候选来源并准备独立运行时，进入维护窗口后停服、切换、检查实际运行证据与必需插件；`active.json` 为提交点，提交前失败回滚，提交后失败由恢复命令收尾。这不是跨进程无损收件协议。

| 更新通道 | 当前定义 |
| --- | --- |
| stable | GitHub Release 制品 |
| dev | 远端 main 固定提交 |
| source | 受管 sources Git 目录，正式升级要求工作区干净并快进拉取 |

此前的 local 通道已退役，不能照搬包含未提交修改的旧本地快照流程；`source` 仅限本机升级，stable/dev 可经原入口授权确认触发短暂停机维护。旧全局 DSH 升级和接管脚本已经移除，受管实例以私有运行时为唯一启动形态。

发行现在改由与 Cargo CLI 版本号一致的 SemVer tag 触发，已移除原周一定时日期版流程。发布改为同时构建 x86_64 和 aarch64 的 musl CLI，检查版本、架构和 SHA-256。此处的静态编译只针对 Rust CLI，并不等于 Node.js 及 DSH 运行时不再需要其自身环境。

参考：[运维 CLI 设计](https://github.com/junjiangao/dsh-ai-assistant/blob/08ed4df6b7cbdac254da106fbb3fca0673627d71/docs/design/rust-operations-cli.md)、[安装指南](https://github.com/junjiangao/dsh-ai-assistant/blob/08ed4df6b7cbdac254da106fbb3fca0673627d71/docs/install.md)、[发行工作流](https://github.com/junjiangao/dsh-ai-assistant/blob/08ed4df6b7cbdac254da106fbb3fca0673627d71/.github/workflows/release.yml)。

## 版本与验证边界

| 对象 | 截至 12 月 31 日的状态 |
| --- | --- |
| DSH 官方 | npm latest/next 为 0.4.0-rc.2；alpha 为 0.4.1-alpha.1 |
| 助手公开包 | [v0.2.6](https://github.com/junjiangao/dsh-ai-assistant/releases/tag/v0.2.6)，提交 d3c843f，CLI 0.2.6，显式固定 DSH 0.4.1-alpha.1 |
| 助手源码 | main 08ed4df，CLI 0.2.7；补充原地替换 CLI 后的路径提示修正，尚未包含在 v0.2.6 |

v0.2.6 的 [Release CI](https://github.com/junjiangao/dsh-ai-assistant/actions/runs/52917979907) 中验证、双架构构建和发布均成功；安装包和两个 CLI 文件已独立计算 SHA-256，与发行清单和 GitHub 资产摘要匹配，两个 ELF 均无 PT_INTERP 段。GitHub 将该版本标记为普通 Release，但发行清单的 DSH 通道仍为 alpha。

这些证据覆盖发行产物、离线验证和源码边界，不能替代真实账号的消息收发、跨版本恢复、定时通知、模型执行以及真实服务器升级验收。对于最新主线，发布包与部署状态仍须分别检查。

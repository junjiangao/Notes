---
layout: page
title: DSH 助手
kicker: "PROJECT 01 / ASSISTANT OPERATIONS"
description: 以 DeepSeek Harness 为运行时基座，统一多入口工作会话、记忆、任务交付与 Linux 服务运维。
repository: https://github.com/junjiangao/dsh-ai-assistant
permalink: /projects/dsh-ai-assistant/
section: projects
---
DSH 助手面向需要长期开着的自托管 [DeepSeek Harness](https://github.com/deepseek-ai/deepseek-harness) 实例：从聊天安排工作，在 Web 接续同一个原生会话，处理提问和审批，查看任务与产物。它不是另一个模型运行时，而是在 DSH 原生能力上补齐平台协议、角色、长期记忆、业务任务和运维。

## 当前架构

```text
Web                         IM 平台
 │                   Connector / 原生适配器
 └────────────┬───────────────┘
              ↓
       DSH assistant Profile
  准入、会话、工作区、模型与工具
  PTC、沙箱、审批、调度、持久化
              │
  助手扩展：角色、记忆、任务验收、
          原入口通知与附件回执
              │
       Rust 运维 CLI
  私有运行时 + 助手制品 + Profile
     systemd 用户服务、升级与恢复
```

| 安装组合 | 能力 |
| --- | --- |
| core | DSH Web、官方飞书 / Lark 和 QQ、角色、记忆与模型回退 |
| full（默认） | core，加 Telegram、企业微信、Discord、后台委派及可配置语音转写 |

只维护一个 `assistant` Profile。不同入口由 DSH 托管会话，助手补充机器人、发送者、聊天、话题、角色及工作区的归属判断。Web 默认监听本机回环地址；无需机器人即可使用。

## 会话、模式和投递

基座已升级到 DSH `0.4.1-alpha.1`，以原生 PTC 模式为主要工作方式。角色负责身份、人格、工作区、模型和推理强度，不再强制会话模式；旧 standard 会话按上游兼容规则恢复。无参数 `/new` 按机器人当前配置创建会话，默认不再因闲置自动换新。PTC 的普通问题前台等待 60 秒，后续回答仍由宿主裁决，审批独立处理。

Telegram 支持按机器人选择上游 MTProto 或原有 Bot API。企业微信、Discord 继续使用同一原生 Connector 架构，适配器不拥有独立的模型或会话运行时。任务执行目标、通知目标和最终送达状态分别记录；同话题换新不意味着将定时任务自动转移到新会话。只在来源与权限可核实的入口回传，不为补发而重跑任务。详情见[当前架构与 0.4.1 适配笔记]({{ '/notes/dsh-native-ptc-architecture-2026-12-31/' | relative_url }})。

## 部署与版本

截至 2026 年 12 月 31 日：

| 范围 | 版本 |
| --- | --- |
| GitHub Latest | [v0.2.6](https://github.com/junjiangao/dsh-ai-assistant/releases/tag/v0.2.6)，DSH 0.4.1-alpha.1 |
| main | [08ed4df](https://github.com/junjiangao/dsh-ai-assistant/commit/08ed4df6b7cbdac254da106fbb3fca0673627d71)，CLI 0.2.7，修复自更新后的错误路径提示 |

发行方式已由周一自动日期版切换为与 Cargo 版本一致的 SemVer tag。v0.2.6 提供 x86_64 和 aarch64 的 musl 静态 CLI；DSH 仍需要其声明的 Node.js/pnpm 环境。该发行包虽然在 GitHub 中属于普通 Release，但内部 DSH 基座仍是 alpha。 [发布流水线](https://github.com/junjiangao/dsh-ai-assistant/actions/runs/52917979907) 四项任务通过；安装包与双架构 CLI 的 SHA-256 已核对，未据此宣称最新版本已完成实际部署或真实账号联调。

升级来源现在为 stable（发行包）、dev（远端 main）、source（受管 Git 源码）。助手、DSH 和 Profile 独立准备，停服后联合切换并通过运行心跳与插件状态核验；提交前失败回滚，提交后通过恢复流程收尾。升级是维护窗口中的短暂停机，不是无损在线交接。旧 local 通道需要明确选择新通道；不会因程序升级自动改写既有机器人的模式或调度目标，历史会话兼容由 DSH 负责。

## 从哪儿上手

先根据[安装与恢复指南](https://github.com/junjiangao/dsh-ai-assistant/blob/08ed4df6b7cbdac254da106fbb3fca0673627d71/docs/install.md)选择需要的安装组合；使用 Web 配置模型、工作区和 DSH 原生权限，再按[通道接入说明](https://github.com/junjiangao/dsh-ai-assistant/blob/08ed4df6b7cbdac254da106fbb3fca0673627d71/docs/notes/native-im.md)接入机器人。旧版本请对照实际安装的 tag 使用对应文档。长期记忆可选 Hindsight，并按当前工作区和聊天来源限定查询范围。

## 源码与延伸阅读

- [当前原生架构](https://github.com/junjiangao/dsh-ai-assistant/blob/08ed4df6b7cbdac254da106fbb3fca0673627d71/docs/design/native-im-architecture.md)
- [会话模式归属决策](https://github.com/junjiangao/dsh-ai-assistant/blob/08ed4df6b7cbdac254da106fbb3fca0673627d71/docs/adr/0001-session-mode-ownership.md)
- [当前架构与 0.4.1 适配笔记]({{ '/notes/dsh-native-ptc-architecture-2026-12-31/' | relative_url }})
- [运维 CLI 设计](https://github.com/junjiangao/dsh-ai-assistant/blob/08ed4df6b7cbdac254da106fbb3fca0673627d71/docs/design/rust-operations-cli.md)
- [话题会话迁移与定时结果回投]({{ '/notes/dsh-alpha-thread-schedule-routing/' | relative_url }})
- [私有运行时与升级事务]({{ '/notes/dsh-private-runtime-generations/' | relative_url }})
- [更新通道与历史代保留（12 月 26 日历史记录）]({{ '/notes/dsh-upgrade-channel-and-retention/' | relative_url }})
- [DSH 插件市场：固定提交与更新]({{ '/notes/dsh-plugin-market-pinned-updates/' | relative_url }})
- [开发笔记：升级什么时候才算成功]({{ '/notes/dsh-upgrade-verification/' | relative_url }})
- [DSH Tavily：客户端升级与测试]({{ '/notes/dsh-tavily-client-entrypoint/' | relative_url }})
- [DSH Tavily：搜索提供者]({{ '/notes/dsh-tavily-provider/' | relative_url }})
- [DSH MCP Manager：复用官方连接器]({{ '/notes/dsh-mcp-manager-shared-connectors/' | relative_url }})
- [DSH MCP Manager：配置来源与运行状态]({{ '/notes/dsh-mcp-manager-scopes/' | relative_url }})
- [DSH Remote SSH：远程工作区]({{ '/notes/dsh-remote-ssh-workspaces/' | relative_url }})

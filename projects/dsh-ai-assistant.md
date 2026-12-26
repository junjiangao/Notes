---
layout: page
title: DSH 助手
kicker: "PROJECT 01 / ASSISTANT OPERATIONS"
description: 保留 DeepSeek Harness 运行时，把多入口、长期记忆和服务运维组织在同一个部署方案里。
repository: https://github.com/junjiangao/dsh-ai-assistant
permalink: /projects/dsh-ai-assistant/
section: projects
---
DSH 助手适合想把 [DeepSeek Harness](https://github.com/deepseek-ai/deepseek-harness) 长期开着的人。它可以只提供本机 Web，也能接入 Telegram、企业微信及主线新增的 Discord 文字通道，保存跨会话记忆，并按计划发送消息。不需要为每个入口再部署一套助手。

## 从消息到助手

```text
本机 Web / 消息适配器
        ↓
DeepSeek Harness：模型、会话、工具和审批
        ↓
插件：消息投递、记忆、会话索引和定时任务

Rust 运维 CLI → 安装、诊断、升级 → systemd 用户服务
```

Web 和消息通道虽然使用同一个助手，仍分别处理会话与审批。Web 默认只监听回环地址。安装时可以只选核心组合，之后再按需要加通道；修改一个通道的配置不必重启整个助手，替换运行中的代码则需要受管重启。

Telegram 和企业微信的闲置会话可以在原聊天中换新，待发终稿单独保留。定时任务保留执行目标，完成后可在同一原始入口的唯一可写替代会话回投，不能将原话题通知发送到其他话题。详见[话题会话迁移与定时结果回投]({{ '/notes/dsh-alpha-thread-schedule-routing/' | relative_url }})。同一工作区或聊天角色还可选用 Hindsight 召回已确认的事实。Discord 默认关闭。

截至 12 月 26 日，GitHub 默认发行包 [v2026.12.25](https://github.com/junjiangao/dsh-ai-assistant/releases/tag/v2026.12.25)（`c485202`）已采用预发布基座 `0.4.0-alpha.1`，此前的 [v2026.12.21](https://github.com/junjiangao/dsh-ai-assistant/releases/tag/v2026.12.21) 仍基于 `0.3.0-rc.4`。助手、DSH 与 Profile 作为一套私有运行时组合准备，维护窗口内切换；新增 stable、dev、local 更新来源及历史代保留策略。跨基座迁移需另行核对存储兼容性，不能无损切换。项目记录有此前提交的同基座运行心跳检查，真实消息收发和模型请求仍需验收。详见[私有运行时与升级事务]({{ '/notes/dsh-private-runtime-generations/' | relative_url }})和[更新通道与历史代保留]({{ '/notes/dsh-upgrade-channel-and-retention/' | relative_url }})。

## 从哪儿上手

只打算在本机用，先装核心组合，检查 Web 和记忆；需要消息通知时，再加一个通道。升级可先看运维笔记：项目已记录本地和远程 Linux 的正常升级，以及一次本地离线回滚。启动失败、升级被打断和陈旧缓存重建仍是各自独立的验收场景。

## 源码与延伸阅读

- [DSH 插件市场：固定提交与更新]({{ '/notes/dsh-plugin-market-pinned-updates/' | relative_url }})

- [公开源码与 README](https://github.com/junjiangao/dsh-ai-assistant/tree/28a0fd00ed2d26f130184437a1ab83e13172d8ca)
- [运维 CLI 设计](https://github.com/junjiangao/dsh-ai-assistant/blob/59454937f4cb331905e3e5bf9415d112bd0c4c19/docs/design/rust-operations-cli.md)
- [开发笔记：升级什么时候才算成功]({{ '/notes/dsh-upgrade-verification/' | relative_url }})
- [DSH Tavily：客户端升级与测试]({{ '/notes/dsh-tavily-client-entrypoint/' | relative_url }})
- [DSH Tavily：搜索提供者]({{ '/notes/dsh-tavily-provider/' | relative_url }})
- [DSH MCP Manager：复用官方连接器]({{ '/notes/dsh-mcp-manager-shared-connectors/' | relative_url }})
- [DSH MCP Manager：配置来源与运行状态]({{ '/notes/dsh-mcp-manager-scopes/' | relative_url }})
- [DSH Remote SSH：远程工作区]({{ '/notes/dsh-remote-ssh-workspaces/' | relative_url }})

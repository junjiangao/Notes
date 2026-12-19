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

Telegram 和企业微信的闲置会话可以在原聊天中换新，待发终稿单独保留；定时结果现在[在原聊天和话题独立发送](https://github.com/junjiangao/dsh-ai-assistant/commit/87443ad7528558699d712f5d13c1275c24e5d5dc)，不再引用创建任务的消息。同一工作区或聊天角色还可选用 Hindsight 召回已确认的事实。Discord 默认关闭。详见[会话与投递笔记]({{ '/notes/dsh-im-session-rotation-and-delivery/' | relative_url }})。

主线已将 DSH 基线更新为 `0.3.0-rc.4`，并加入私有运行时：助手、DSH 与 Profile 作为一套组合准备，在维护窗口切换。项目记录已完成本机切换和运行心跳检查；真实消息收发与模型请求仍需单独验收。维护切换需要停机，与此前只讨论同基座交接的[在线升级笔记]({{ '/notes/dsh-shared-im-upgrade/' | relative_url }})不同。详见[私有运行时与升级事务]({{ '/notes/dsh-private-runtime-generations/' | relative_url }})。

## 从哪儿上手

只打算在本机用，先装核心组合，检查 Web 和记忆；需要消息通知时，再加一个通道。升级可先看运维笔记：项目已记录本地和远程 Linux 的正常升级，以及一次本地离线回滚。启动失败、升级被打断和陈旧缓存重建仍是各自独立的验收场景。

## 源码与延伸阅读

- [公开源码与 README](https://github.com/junjiangao/dsh-ai-assistant/tree/59454937f4cb331905e3e5bf9415d112bd0c4c19)
- [运维 CLI 设计](https://github.com/junjiangao/dsh-ai-assistant/blob/59454937f4cb331905e3e5bf9415d112bd0c4c19/docs/design/rust-operations-cli.md)
- [开发笔记：升级什么时候才算成功]({{ '/notes/dsh-upgrade-verification/' | relative_url }})
- [DSH Tavily：客户端升级与测试]({{ '/notes/dsh-tavily-client-entrypoint/' | relative_url }})
- [DSH Tavily：搜索提供者]({{ '/notes/dsh-tavily-provider/' | relative_url }})
- [DSH MCP Manager：复用官方连接器]({{ '/notes/dsh-mcp-manager-shared-connectors/' | relative_url }})
- [DSH MCP Manager：配置来源与运行状态]({{ '/notes/dsh-mcp-manager-scopes/' | relative_url }})
- [DSH Remote SSH：远程工作区]({{ '/notes/dsh-remote-ssh-workspaces/' | relative_url }})

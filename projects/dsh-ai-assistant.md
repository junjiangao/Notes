---
layout: page
title: DSH 助手
kicker: "PROJECT 01 / ASSISTANT OPERATIONS"
description: 保留 DeepSeek Harness 运行时，把多入口、长期记忆和服务运维组织在同一个部署方案里。
repository: https://github.com/junjiangao/dsh-ai-assistant
permalink: /projects/dsh-ai-assistant/
section: projects
---
## 项目解决什么

把一个本机使用的助手变成长期运行的 Linux 服务。Web 和消息渠道有不同的会话与审批边界，但不需要分别维护一套模型和工具运行时。系统既可以只开本机 Web，也可以按需启用消息通道和定时推送。

## 架构

```text
本机 Web / 消息适配器
       ↓
DeepSeek Harness + 独立插件
       ├── 会话、角色与权限
       ├── 长期记忆、会话索引和定时任务
       └── 路由与投递
Rust 运维 CLI → 安装、诊断、升级 → systemd 用户服务
```

- **运行时**由 DeepSeek Harness 提供会话与工具能力。消息适配、路由、任务和记忆挂在插件层，不另造一套推理引擎。
- **运维面**由独立 Rust CLI 管理，负责安装、诊断和服务生命周期。Web 默认只绑定回环接口；Web 与消息审批分别路由。
- **组合部署**支持核心版与完整组合。运行中的通道配置可以单独重载；代码升级仍使用受管重启，不把两者混为一谈。

## 当前进展

项目已记录本地和远程 Linux 正常升级，以及一次因通道自检超时触发的本地离线回滚。启动失败后的回滚、中途中断后的恢复和陈旧缓存导致的冷重建，仍需补真实 systemd 验收。

- [公开源码与 README](https://github.com/junjiangao/dsh-ai-assistant/tree/8c43ba86299c68caa41671ef139c5e23053a71e2)
- [运维 CLI 设计](https://github.com/junjiangao/dsh-ai-assistant/blob/8c43ba86299c68caa41671ef139c5e23053a71e2/docs/design/rust-operations-cli.md)
- [开发笔记：升级什么时候才算成功]({{ '/notes/dsh-upgrade-verification/' | relative_url }})
- [DSH Tavily：搜索提供者]({{ '/notes/dsh-tavily-provider/' | relative_url }})
- [DSH MCP Manager：配置来源与运行状态]({{ '/notes/dsh-mcp-manager-scopes/' | relative_url }})
- [DSH Remote SSH：远程工作区]({{ '/notes/dsh-remote-ssh-workspaces/' | relative_url }})

---
title: "DSH MCP Manager：把配置来源、运行状态和工具权限分开"
description: "同名 MCP 条目为什么不能只展示最后一份配置。"
date: 2026-12-05 12:00:12 +0800
topic: "DSH 插件"
series: dsh
categories: [DSH 插件]
tags: [DSH 插件]
repository: https://github.com/junjiangao/dsh-mcp-manager
permalink: /notes/dsh-mcp-manager-scopes/
project: /projects/dsh-ai-assistant/
---
## 架构：一个面板，不再造 MCP 运行时

面板把官方配置和项目、Profile、用户层的文件来源汇到一个视图。实际 MCP 客户端、探测和运行状态仍由官方 `ctx.mcpManager` 管理。文件定义先按优先级合成，再交给运行时；同名但未生效的定义不是错误，保留其来源才方便解释为什么改了文件却没改变实际连接。

## 配置编辑与工具限制不是一回事

官方条目通过宿主已有表单保存；文件条目使用独立写入流程，拒绝覆盖坏掉的 JSON，保留模板和被遮蔽的密钥字段。工具级开关则是此插件自己的策略，不等于修改原 MCP 服务定义。兼容来源可读取但不回写。

## 验收时做两次对照

用合成配置故意制造同名定义，核对生效项与被覆盖项；再切换某个工具，分别确认运行连接和模型能看到的工具列表。离线 UI 预览验证布局；连通性、OAuth 和实际重启仍应在测试 Host 中验证。

参考：[公开源码与 README（23cfa94）](https://github.com/junjiangao/dsh-mcp-manager/tree/23cfa94acae8bbe02586c725b1e56249464d26bb)

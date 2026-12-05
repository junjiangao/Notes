---
title: "同名 MCP 服务为什么改了配置却没生效"
description: "在一个面板看清最后生效的定义、正在运行的连接和模型能用的工具。"
date: 2026-12-05 12:00:12 +0800
topic: "DSH 插件"
series: dsh
categories: [DSH 插件]
tags: [DSH 插件]
repository: https://github.com/junjiangao/dsh-mcp-manager
permalink: /notes/dsh-mcp-manager-scopes/
project: /projects/dsh-ai-assistant/
---
项目、Profile 和用户目录都能放 MCP 配置。若同名服务出现在几个地方，改了其中一份却没生效，多半需要先看它有没有被更高优先级的定义盖住。

## 被覆盖的配置也值得看见

DSH MCP Manager 把官方配置和各层文件放在同一个面板。它不自己实现 MCP 连接：实际连接、探测、重启和状态仍由官方 `ctx.mcpManager` 提供。面板既显示最终生效的一份，也显示被覆盖的来源，免得读者只能盲猜配置来自哪里。

## 连接正常，不代表所有工具都开放

关闭某个模型工具并不等于断开整个 MCP 服务。面板的工具级开关由插件自己的策略实现，服务仍可以正常连接。写配置文件时，已有的密钥模板应原样保留；遇到解析失败就停止写入，不拿一份新文件覆盖旧内容。兼容配置可读取，但不会从这里写回。

排查时先看生效来源，再看服务状态，最后确认具体工具是否对当前代理开放。三个位置回答的是不同的问题。

参考：[公开源码与 README（23cfa94）](https://github.com/junjiangao/dsh-mcp-manager/tree/23cfa94acae8bbe02586c725b1e56249464d26bb)

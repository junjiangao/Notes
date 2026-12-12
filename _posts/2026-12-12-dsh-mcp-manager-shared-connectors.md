---
title: "让 MCP 管理面板和官方连接器读取同一份配置"
description: "新增服务如何在两个入口同步可见，旧配置和账号授权又在哪里维护。"
date: 2026-12-12 10:00:00 +0800
topic: "DSH 插件"
series: dsh
categories: [DSH 插件]
tags: [DSH 插件]
repository: https://github.com/junjiangao/dsh-mcp-manager
permalink: /notes/dsh-mcp-manager-shared-connectors/
project: /projects/dsh-ai-assistant/
---

以前在 DSH 的管理面板和官方连接器里分别加入一个自定义 MCP，可能会得到两条彼此看不见的记录。官方页读 Profile 的连接器条目，面板则曾把自己新增的服务写进另一套配置。只改显示不会消除这两份记录，所以新版先统一写入位置。

## 两个入口编辑的是同一条记录

当宿主提供官方 Connectors 服务时，面板通过官方接口读取和保存自定义连接器。由面板保存的条目会出现在官方页，官方页新加的服务也能从面板看到。保存带上读到的版本，避免一个入口无声覆盖另一个入口刚做的修改。未提供官方服务的宿主还可以用文件配置，不能把这个模式下的文件条目当成官方连接器。

## 旧条目不迁移，授权回官方入口

旧格式仍能在面板维护，界面会标明只在面板可见。看到两个同名服务时，先根据来源选对要改的那一条。账号 OAuth 由 DSH 官方流程处理，带授权的配置和继承条目回官方页编辑。判断最终生效的定义，仍可参考[原来的配置层级笔记]({{ '/notes/dsh-mcp-manager-scopes/' | relative_url }})。

这两处实现已进入主线：[官方连接器写入](https://github.com/junjiangao/dsh-mcp-manager/commit/685376452f1e9fcb6df529d52f5c8c30e91c9d1c)和 [OAuth 接入](https://github.com/junjiangao/dsh-mcp-manager/commit/08282371fb90b93923eacf4cebb2ea50f089b6b3)。对应的 [GitHub CI](https://github.com/junjiangao/dsh-mcp-manager/actions/runs/47640489701) 已通过，未做真实账号授权联调。

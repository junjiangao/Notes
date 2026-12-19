---
title: "MCP 编辑页：连接测试只针对已保存配置"
description: "把新增和编辑统一为详情页，并区分未保存的表单与实际运行的连接。"
date: 2026-12-19 10:00:00 +0800
topic: "DSH 插件"
series: dsh
categories: [DSH 插件]
tags: [DSH 插件]
repository: https://github.com/junjiangao/dsh-mcp-manager
permalink: /notes/dsh-mcp-editor-saved-config/
project: /projects/dsh-ai-assistant/
---

MCP 的“连接测试成功”应该回答一个明确的问题：**哪份配置能连通？** 如果正在修改命令、URL 或环境变量，后台仍然拿旧配置发起测试，界面就不能给新表单显示一个绿灯。

主线的 0.8.1 把新增和编辑都改成详情页：已有服务可以在同一页看错误、授权状态和测试结果；新增服务还没有已保存的配置，所以不展示连接测试。编辑现有服务时，只要表单有未保存的变更，测试按钮就禁用。保存后发起的测试针对当前已保存服务，结果显示工具数量或错误原因。OAuth 仍使用官方连接器的授权入口，不另做一套账号状态。

[源码与测试提交](https://github.com/junjiangao/dsh-mcp-manager/commit/6dace4e9473793a6c6a40d62c20b47ec3aa5c81b)覆盖了详情页以及修改表单后禁用测试的场景。对应 [CI 工作流](https://github.com/junjiangao/dsh-mcp-manager/actions/runs/49969259298)未通过，此处只确认主线实现，不表示发布或在真实服务上验证通过。配置来源与保存位置见[官方连接器笔记]({{ '/notes/dsh-mcp-manager-shared-connectors/' | relative_url }})。

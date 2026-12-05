---
title: "在 DSH 里接入 Tavily，装上插件之后还要做什么"
description: "搜索提供者、抓取提供者和模型看到的工具分别由谁管理。"
date: 2026-12-05 12:00:11 +0800
topic: "DSH 插件"
series: dsh
categories: [DSH 插件]
tags: [DSH 插件]
repository: https://github.com/junjiangao/dsh-web-search-tavily
permalink: /notes/dsh-tavily-provider/
project: /projects/dsh-ai-assistant/
---
把 Tavily 插进 DSH 之后，如果搜出来的结果还和以前一样，先别怀疑安装失败。**安装让 Tavily 出现在可用列表里，选择才决定下一次搜索走谁。**

## 搜索、抓取和模型工具不是一个开关

Tavily 插件给 Harness 的 `ctx.web` 提供搜索实现。模型调用的 Web 工具仍由 DSH 提供；打开搜索结果需要的网页抓取也另有提供者。插件配置卡在启用时选择 Tavily 搜索和 HTTP 抓取，禁用时恢复先前的组合，或清掉这一对设置让宿主自动选择。换供应商不需要给模型再加一个近乎相同的工具。

## 什么值得放进配置页

凭据来源、搜索深度、域名、时间和语言经常影响结果，适合放在表单里；低频选项继续采用 Tavily 的默认值或由 Profile 补丁设置。无密钥模式也依赖 Tavily 服务，不意味着本地搜索、离线可用或没有用量限制。

切换提供者后，先搜索一次，再打开一条结果。前者检查搜索路由，后者检查抓取；其中一个能用，并不代表另一个配置正确。

参考：[公开源码与 README（cac66dc）](https://github.com/junjiangao/dsh-web-search-tavily/tree/cac66dcea68df6cd8eb3bda694b3b7a69eec1c20)

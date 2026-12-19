---
title: "切换 Tavily 搜索时，不改网页抓取提供者"
description: "将搜索与网页抓取设为独立选项，关闭搜索插件时只恢复搜索配置。"
date: 2026-12-19 10:00:00 +0800
topic: "DSH 插件"
series: dsh
categories: [DSH 插件]
tags: [DSH 插件]
repository: https://github.com/junjiangao/dsh-web-search-tavily
permalink: /notes/dsh-tavily-search-fetch-selection/
project: /projects/dsh-ai-assistant/
---

搜索关键词和抓取网页是两件事。以前在 DSH 的 Tavily 设置卡里启用 Tavily，会同时改掉抓取提供者。已经为抓取选了其他实现的用户，切一个搜索开关就可能丢掉原来的选择。

主线 0.5.0 的开关只写 `web.searchProvider`。开启设为 Tavily；关闭时恢复此前明确选择的搜索提供者，或在原先没有覆盖值时恢复自动选择。整个过程不写 `web.fetchProvider`。读取旧配置时也不会拿旧版记录的抓取值覆写用户现在的设置。

[源码提交](https://github.com/junjiangao/dsh-web-search-tavily/commit/117b69c2616361574339a1f8eabfd5c853f5bf9e)将最低 DSH 要求提升至 0.3.0-rc.3；[CI](https://github.com/junjiangao/dsh-web-search-tavily/actions/runs/49960680878)通过。设置测试验证了保存、重新打开卡片和关闭时对搜索值的恢复，以及抓取值保持原样；不等于用真实 Tavily 账号完成了端到端搜索。

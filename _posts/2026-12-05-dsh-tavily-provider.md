---
title: "DSH Tavily：搜索提供者与模型工具为什么分开"
description: "注册提供者、选择提供者、暴露工具，是三件不同的事。"
date: 2026-12-05 12:00:11 +0800
topic: "DSH 插件"
series: dsh
categories: [DSH 插件]
tags: [DSH 插件]
repository: https://github.com/junjiangao/dsh-web-search-tavily
permalink: /notes/dsh-tavily-provider/
project: /projects/dsh-ai-assistant/
---
## 架构：插件只实现搜索提供者

Tavily 插件向 Harness 的 `ctx.web` 注册 WebSearchProvider。真正面向模型的工具仍由官方 Web 工具层提供。安装一个提供者并不自动切换现有 Web 能力；配置卡保存选择后，Harness 才把后续查询交给 Tavily。关掉选择时，配置卡会按记录恢复原来的搜索和抓取组合，不能把「卸载代码」当成「还原配置」。

## 配置为什么只露出少数字段

日常表单聚焦凭据来源、检索深度、域名、时间与语言等字段。其他高级参数保留提供方的默认值，也可用 Profile 补丁显式覆写。这里的好处是减少无意改动：很少调整的参数不必随每次表单保存重写。README 描述的无密钥流程不等于无限额或离线可用，仍依赖服务端行为。

## 验收时看什么

在测试 Profile 中先记录原搜索和抓取提供者，启用后确认下一次搜索走新路由，再禁用并确认两者恢复。配置表单的热更新、提供者切换和真实外部请求是三项验收，不用其中一项替代另外两项。

参考：[公开源码与 README（cac66dc）](https://github.com/junjiangao/dsh-web-search-tavily/tree/cac66dcea68df6cd8eb3bda694b3b7a69eec1c20)

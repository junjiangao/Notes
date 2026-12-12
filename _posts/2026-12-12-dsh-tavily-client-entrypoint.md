---
title: "DSH Tavily 迁移：测试要导入真正的客户端入口"
description: "升级 DSH 和 React 19 时，如何让设置页测试不被旧别名误导。"
date: 2026-12-12 10:00:00 +0800
topic: "DSH 插件"
series: dsh
categories: [DSH 插件]
tags: [DSH 插件]
repository: https://github.com/junjiangao/dsh-web-search-tavily
permalink: /notes/dsh-tavily-client-entrypoint/
project: /projects/dsh-ai-assistant/
---

DSH Tavily 升到 DSH `0.2.3-alpha.4` 和 React 19 时，Web 搜索提供者的接口没有变，先出问题的是设置页测试。旧测试依赖 UI 包产物里的分区标记，重新打包后标记没了；包根又是宿主入口，不能拿来加载界面组件。

## 构建与测试指向同一侧

设置页现在从明确的 `/client` 子路径导入组件，客户端构建也按同一名字将其留给宿主加载。测试别名用精确匹配：如果把包根当作前缀替换，连正确的 `/client` 导入也可能被改写到旧替身，测试就没有验证实际的导入路径。测试替身改为使用随包发布的表单源码，不再从打包结果切出一段代码。

React 19 又让 `ref` 成为常规属性。插件原本拒绝字符串 ref 的检查因此由测试替身自己表达，不再依赖旧 React 的错误编号。迁移时可以从设置页的“读取 → 修改 → 保存”验证宿主与界面的边界；不必为此改动搜索和抓取的实现。

[迁移提交](https://github.com/junjiangao/dsh-web-search-tavily/commit/93b887936ab99c13970ed4f5681e9c1e148160e4)已在主线；对应 [GitHub CI](https://github.com/junjiangao/dsh-web-search-tavily/actions/runs/47647261779) 通过。这里验证的是兼容与构建，不是 Tavily 服务联调。搜索、抓取与工具如何分工，见[Tavily 接入笔记]({{ '/notes/dsh-tavily-provider/' | relative_url }})。

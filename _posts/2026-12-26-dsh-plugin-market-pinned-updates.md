---
title: "DSH 插件市场：用版本和 Git 提交固定安装来源"
description: "从主分支 CI 到市场索引，按版本发布而不是跟随移动分支。"
date: 2026-12-26 10:00:00 +0800
topic: "DSH 插件"
series: dsh
categories: [DSH 插件]
tags: [DSH 插件]
repository: https://github.com/junjiangao/dsh-plugin-market
permalink: /notes/dsh-plugin-market-pinned-updates/
project: /projects/dsh-ai-assistant/
---

Tavily Web Search 和 MCP Manager 现在可以通过同一个自定义市场安装和更新。原来直接从 Git 分支安装时，分支变化不一定意味着插件发布了新版本；也难以准确复现某次安装。这次把分发入口与开发分支分离。

## 市场记录的是确定版本

在 DSH 的插件市场索引源设置中添加：

```text
git+https://github.com/junjiangao/dsh-plugin-market.git
```

市场的 [index.json](https://github.com/junjiangao/dsh-plugin-market/blob/4f31b92b56326a621e05af533ea479913ab556d6/index.json) 采用 DSH format 1。每个版本记录完整 Git 提交和 DSH 兼容范围，已有版本不会随 main 移动。当前收录：

| 插件 | 版本 | 固定提交 |
| --- | --- | --- |
| Tavily Web Search | 0.5.1 | [4a4977b](https://github.com/junjiangao/dsh-web-search-tavily/commit/4a4977b49fdf590f38cb3f1a4067c7e88db97182) |
| MCP Manager | 0.8.2 | [db9bba5](https://github.com/junjiangao/dsh-mcp-manager/commit/db9bba54bab21c6c4309f5caafbaf643e4258d10) |

两者声明兼容范围为 `>=0.3.0-rc.3 <0.4.0-0 || >=0.4.0-alpha.1 <0.5.0-0`。这是安装兼容约束，不代表所有未来版本均已实测。市场刷新后由用户确认更新；之前从未固定提交的分支安装，需要备份配置并迁移来源。

## 由 CI 驱动更新

[同步脚本](https://github.com/junjiangao/dsh-plugin-market/blob/4f31b92b56326a621e05af533ea479913ab556d6/scripts/update-market.mjs) 不接受通知任意指定的版本或来源。它读取已收录仓库的 main，核对对应提交的推送 CI 是否成功，再检查包名、版本、兼容声明和构建入口。只有 SemVer 严格升高才写入索引，同版本的后续提交不会覆盖已发布记录；校验过程中 main 变化则停止同步。

这让更新记录保持稳定，并保留历史安装来源。市场并不替代插件自身的兼容测试或安装验收。

Tavily 的 [Node CI](https://github.com/junjiangao/dsh-web-search-tavily/actions/runs/51718409666) 和 MCP Manager 的 [构建 CI](https://github.com/junjiangao/dsh-mcp-manager/actions/runs/51718556066) 均对应上述固定提交且成功。[更新检查脚本](https://github.com/junjiangao/dsh-plugin-market/blob/4f31b92b56326a621e05af533ea479913ab556d6/scripts/check-updates.mjs) 使用 DSH 市场服务和仿真的旧版安装记录来核对更新目标，不是一次真实界面安装，也没有证明 Tavily 请求或 MCP 连接已通过。

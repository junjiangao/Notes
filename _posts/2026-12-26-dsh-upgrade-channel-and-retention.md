---
title: "DSH 助手升级：更新通道、目标快照与历史代保留"
description: "区分已运行版本和下次来源，预检候选并安全回收历史制品。"
date: 2026-12-26 10:00:00 +0800
topic: "Rust 工程"
series: rust
categories: [Rust 工程]
tags: [Rust 工程]
repository: https://github.com/junjiangao/dsh-ai-assistant
permalink: /notes/dsh-upgrade-channel-and-retention/
project: /projects/dsh-ai-assistant/
---

> 后续更新（2026-12-31）：本文保留 12 月 26 日的源码快照；当前 PTC 会话、双协议 Telegram、SemVer 发行和 stable/dev/source 更新通道见[最新架构笔记]({{ '/notes/dsh-native-ptc-architecture-2026-12-31/' | relative_url }})。

私有运行时解决的是助手、DSH 与 Profile 作为一组制品切换的问题。后续运维还要回答三件事：下次更新从哪来、准备阶段看到的是哪个目标、哪些旧版本还需要保留。

## 已部署来源与下一次更新来源

`dsh-assistant channel status` 分别展示部署来源和更新通道。当前源码有三种通道：

| 通道 | 更新来源 |
| --- | --- |
| stable | GitHub Release 的发行制品 |
| dev | 远端 Git main |
| local | 显式绑定的本地工作区快照（含未提交修改） |

切换通道只改变下次默认来源，不替换当前运行版本。local 源码目录失效时停止更新，不从全局安装或其他目录猜测。开发分支可能在预检和准备之间更新，所以需要精确复现时，应固定预检输出的完整目标提交。

## 准备与切换分离

`dsh-assistant upgrade --dry-run --check-target` 只读核对目标。受管实例先在线准备候选，然后在维护窗口停服、切换和验收。更新的主线 `28a0fd0` 为同基座维护增加了 `upgrade --prepare --confirm --no-upgrade-dsh` 交互确认，输入明确的 `yes` 才继续；等待确认时不持有升级锁，确认后仍需重新校验计划。非交互环境不能借此直接触发切换。

DSH 0.3 到 0.4 的迁移属于跨基座变更，不能套用同基座聊天升级。数据可逆性不明确时禁止自动降版；能够启动旧程序不能证明旧程序能打开新存储。

## 历史代怎样保留

同一主线提交新增的 `gc --keep N` 额外保护最近 N 个有回滚快照的历史代及相关制品，不包含活动代。活动代、未决事务和其他已有保护条件在计算引用时依然生效。默认只读预览；`--apply` 将未引用对象移入可恢复隔离区，这一步并不等于释放磁盘空间。隔离区的永久清理是独立操作，不应在未确认恢复需求时执行。

相关实现见[升级目标与诊断改进](https://github.com/junjiangao/dsh-ai-assistant/commit/28a0fd00ed2d26f130184437a1ab83e13172d8ca)和 [GC 源码](https://github.com/junjiangao/dsh-ai-assistant/blob/28a0fd00ed2d26f130184437a1ab83e13172d8ca/src/private_runtime/gc.rs)，以及[私有运行时设计笔记]({{ '/notes/dsh-private-runtime-generations/' | relative_url }})。

截至 12 月 26 日，GitHub Latest 为 [v2026.12.25](https://github.com/junjiangao/dsh-ai-assistant/releases/tag/v2026.12.25)（`c485202`）；[发布工作流](https://github.com/junjiangao/dsh-ai-assistant/actions/runs/51760415818/job/160015215241) 的清单确认基座为 `0.4.0-alpha.1`、通道为 `alpha`，虽然 GitHub 将其列为普通发行版。此前 [v2026.12.21](https://github.com/junjiangao/dsh-ai-assistant/releases/tag/v2026.12.21) 仍是 RC4。上文的交互确认和 `gc --keep` 来自更新的主线 `28a0fd0`，不在 v2026.12.25 发行 CLI 中。RC4 到 0.4 需按跨基座流程备份，并在本机维护窗口切换。项目文档记录过一次此前提交上的同基座维护与运行心跳检查，但并未验收真实消息、模型推理、定时通知、服务器回滚或垃圾回收删除。不能把这次运行检查视为最新源码全链路验收。

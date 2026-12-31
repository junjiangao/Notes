---
title: "DSH 0.4：话题会话迁移与定时结果回投"
description: "区分任务执行会话、原消息入口和新版话题绑定。"
date: 2026-12-26 10:00:00 +0800
topic: "Rust 工程"
series: rust
categories: [Rust 工程]
tags: [Rust 工程]
repository: https://github.com/junjiangao/dsh-ai-assistant
permalink: /notes/dsh-alpha-thread-schedule-routing/
project: /projects/dsh-ai-assistant/
---

> 后续更新（2026-12-31）：本文保留 12 月 26 日的源码快照；当前 PTC 会话、双协议 Telegram、SemVer 发行和 stable/dev/source 更新通道见[最新架构笔记]({{ '/notes/dsh-native-ptc-architecture-2026-12-31/' | relative_url }})。

在 Telegram 的同一个 topic 内执行 `/new`，用户仍在同一个物理聊天界面，但助手已经切换到新的 DSH 会话。定时任务的执行目标没有因此改变。要让结果仍然显示在原话题，发送通知的路由与任务执行目标需要分别管理。

## 保持执行目标，重新检查发送入口

[本次修复](https://github.com/junjiangao/dsh-ai-assistant/commit/ea808a60265db353f5a100760d5d634006be0d1e) 基于 DSH 0.4 的原生 Thread-as-Chat 模型。任务创建时保留原始入口和执行会话。普通新建会话或闲置换新不重写调度目标；任务完成后优先使用原绑定。如果原绑定不能写入，仅在来源、机器人、发送者、聊天（含话题身份）、角色与工作目录均匹配且存在唯一可写替代绑定时回投。新的话题不是原话题的替代入口。

这里处理的是消息通知，不是把旧会话的完整历史复制给新会话。正式绑定完成后才检查等待中的通知，避免把准备中的记录当作有效入口。对于原生重置导致的目标变化，需要分别处理未来执行与历史结果；发送结果未知或部分成功时保留人工核对状态，而不是盲目重发。

## 旧存储的迁移边界

0.4 改变了会话和工作区数据。旧话题记录不能简单地改个版本号或改投父聊天。[安装与迁移说明](https://github.com/junjiangao/dsh-ai-assistant/blob/28a0fd00ed2d26f130184437a1ab83e13172d8ca/docs/install.md) 规定：JSON 存储中的旧 IM v1 数据，只有可核对的单一可写非话题记录才能生成候选。旧话题、多绑定和结果不明的回执须另行核对，保留原始快照。工作区与定时任务的兼容读取由 DSH 负责。

与 [此前定时通知设计]({{ '/notes/dsh-im-session-rotation-and-delivery/' | relative_url }}) 相比，这次补足的是绑定完成、遗留来源和错过重置等恢复场景。提交增加了针对同话题换新、异话题隔离和旧来源不唯一的模拟用例；当前确认主线源码和用例存在，没有对应提交的成功推送 CI 记录，也未验证真实 Telegram 投递或旧数据完整迁移。

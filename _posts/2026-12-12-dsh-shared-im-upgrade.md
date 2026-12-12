---
title: "DSH 在线升级：换业务进程，不换消息入口"
description: "常驻入口继续收件，候选进程完成恢复后才接手。"
date: 2026-12-12 10:00:00 +0800
topic: "DSH 助手"
series: practice
categories: [运维]
tags: [运维]
repository: https://github.com/junjiangao/dsh-ai-assistant
permalink: /notes/dsh-shared-im-upgrade/
project: /projects/dsh-ai-assistant/
---

重启助手时，聊天入口不一定要跟着重连。DSH 主线把收件和处理拆给两个进程：常驻入口维持平台连接并保存待处理消息，业务进程负责处理。切换期间还能发消息，但回复可能稍晚。

## 终端维护和聊天在线升级各走一条路

终端维护允许停服务。运维 CLI 先验证升级目标，再替换助手并检查能否启动。只有目标要求的 DSH 基座版本和本机不同，才更新基座。备份和恢复针对助手与服务配置，不保留第二套基座，也不回退聊天记录。若升级进程中断，独立的 systemd 用户服务可接手未完事务。[维护升级](https://github.com/junjiangao/dsh-ai-assistant/pull/16) · [恢复机制](https://github.com/junjiangao/dsh-ai-assistant/pull/17)

在线升级要求实例已经启用独立入口，并且不需要换基座版本。Telegram、企业微信应用回调与智能机器人、Discord 保留各自的协议，使用一套交接流程：旧进程停止领取新工作，入口继续收件；候选进程完成恢复才开始消费。只要任一个已启用的账号没有就绪，就不切换，也不自动改走停机更新。[共享入口](https://github.com/junjiangao/dsh-ai-assistant/pull/18)

## 指定一次目标，不会锁住后续升级

一次性选择标签或提交，与显式锁定版本分开。显式锁定仍然有效，因锁定跳过、失败或结果无法确认时，后台会把状态告知发起升级的原聊天或话题。[版本锁与升级回报](https://github.com/junjiangao/dsh-ai-assistant/pull/19)

## 适用范围

默认安装仍是直连。首次迁移到独立入口、入口自身重启，以及未纳入通道账本的 Web 工作，都不在在线交接范围内。相关代码已进主线；离线验证覆盖模拟通道交接和恢复，仍需隔离环境下的 systemd 与真实测试账号验收。[共享入口迁移与验收指南](https://github.com/junjiangao/dsh-ai-assistant/blob/d541d95c4bc67a80c2f7e3611ce22a6457d984c1/docs/notes/shared-im-gateway.md)

升级后应检查运行中的实际版本和服务，而不只看终端输出。参见[升级验收笔记]({{ '/notes/dsh-upgrade-verification/' | relative_url }})。

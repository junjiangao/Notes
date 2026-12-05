---
title: RemoteApp：一个会话，多个独立窗口
description: 把协议连接、登录会话和本地窗口拆开，才能验证独立关闭、持续连接和追加启动。
date: 2026-12-05 00:00:00 +0800
topic: RemoteAppClient
series: rust
categories: [桌面]
tags: [Rust, RDP, RemoteApp]
repository: https://github.com/junjiangao/RemoteAppClient
permalink: /notes/remoteapp-shared-session/
project: /projects/remoteapp-client/
---
## 连接不是窗口

单条 RDP 连接可以承载多个应用。服务端按 RAIL 窗口事件给出窗口标识、大小和可见区域；客户端在共享帧缓冲上为每个远端主窗口维护自己的本地窗口。窗口的焦点、输入、图标和关闭是独立的，登录会话与后续启动队列不是。

关闭一个远端窗口，应等待服务端的删除事件确认，不把关闭动作扩大为断开整个会话。应用启动已经发出却没有收到回执时，不能假定远端没执行，更不能自动重复提交。

## 验收顺序

先用同一个测试登录启动两个已发布应用。分别检查任务栏图标、切焦点和输入，关闭第一个窗口后确认第二个仍可操作，再向原会话追加一个应用。最后换桌面或服务端做对照。遇到黑边或裁剪异常，记录远端窗口、客户区和可见区域，区分服务端已提交的画面和本地绘制的问题。

当前自研显示路径依赖 X11/XWayland。真实 RDS 与不同桌面环境组合的结果应单独记录，不用一个组合替代全平台验证。

参考：[当前实现与限制](https://github.com/junjiangao/RemoteAppClient/blob/3be2ba9a1e34752e73a7dcd01b93bfd18ed82e06/README.md)

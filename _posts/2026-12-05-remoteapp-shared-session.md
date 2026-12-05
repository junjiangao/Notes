---
title: "开两个 Windows 应用，为什么不用登录两次"
description: "RemoteApp 如何共用 RDP 会话，同时让每个窗口独立显示和关闭。"
date: 2026-12-05 00:00:00 +0800
topic: RemoteAppClient
series: rust
categories: [桌面]
tags: [Rust, RDP, RemoteApp]
repository: https://github.com/junjiangao/RemoteAppClient
permalink: /notes/remoteapp-shared-session/
project: /projects/remoteapp-client/
---
打开记事本之后再打开另一个应用，不必另起一次 Windows 登录。RemoteAppClient 让它们共用一个 RDP 会话；在 Linux 上，两个窗口仍能分别聚焦、接收输入和关闭。

## 连接是共享的，窗口不是

服务端用 RAIL 事件告诉客户端远程窗口的身份、尺寸和可见区域。客户端用共享帧缓冲绘制各个窗口，但给每个远程主窗口保留独立的本地窗口身份。关掉一个窗口，应确认服务端删除了对应窗口，而不是断开整个会话。

启动请求已经发出但迟迟没有回执，也不能简单重发：远端可能已经执行，丢失的只是结果。此时把启动结果标成未知，比开出两个相同应用更可控。

验证这个行为，可以用同一个测试登录打开两个应用，关掉其中一个，再往原连接追加第三个。第二个窗口持续可用、第三个窗口能出现，才验证了这里说的复用。

参考：[当前实现与限制](https://github.com/junjiangao/RemoteAppClient/blob/3be2ba9a1e34752e73a7dcd01b93bfd18ed82e06/README.md)

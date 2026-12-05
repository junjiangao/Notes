---
title: "RemoteAppClient：从 RDP 位图到 Linux 独立窗口"
description: "拆开协议更新、共享帧缓冲和窗口重绘，定位黑边与重绘问题。"
date: 2026-12-05 12:00:17 +0800
topic: "Rust · RemoteAppClient"
series: rust
categories: [Rust]
tags: [Rust]
repository: https://github.com/junjiangao/RemoteAppClient
permalink: /notes/rust-remoteapp-rendering/
project: /projects/remoteapp-client/
---
## 架构：网络更新不是窗口重绘

自研路径把 RDP 基础位图更新解码后合成到共享帧缓冲，再按远端窗口的位置和可见区域绘制本地 X11/XWayland 窗口。只收到部分像素更新时，渲染器处理变化区域；本地窗口重新显露时，可以用已有帧缓冲重绘，不必等远端重新发送整屏。

## 开发笔记：黑边先比对三个坐标系

区分远端窗口外框、实际客户区和本地窗口可见区域。若 Windows 自己的 RemoteApp 客户端也出现黑边，优先比较服务端提供的画面；若仅 Linux 版重现，先查本地裁剪和边距。测试用公开或合成画面记录几何数据，不发布实际远程会话截图。基础位图链路已存在，但不代表图形扩展和不同合成器都完成验收。

参考：[公开源码与 README（3be2ba9）](https://github.com/junjiangao/RemoteAppClient/tree/3be2ba9a1e34752e73a7dcd01b93bfd18ed82e06)

---
title: "RemoteApp 窗口出现黑边，先查哪一层"
description: "从网络位图、共享帧缓冲到本地窗口，找出黑边在哪一步出现。"
date: 2026-12-05 12:00:17 +0800
topic: "Rust · RemoteAppClient"
series: rust
categories: [Rust]
tags: [Rust]
repository: https://github.com/junjiangao/RemoteAppClient
permalink: /notes/rust-remoteapp-rendering/
project: /projects/remoteapp-client/
---
一个应用出现黑边，第一步不是马上改绘制代码。先用 Windows RemoteApp 客户端打开同一个应用做对照：如果两边都出现，优先核对服务端画面；如果只有 Linux 端出现，再查本地窗口裁剪和边距。

## 一次网络更新不等于一次窗口重画

客户端把远端 RDP 位图更新合成到共享帧缓冲，再按照每个窗口的可见区域绘制到本地。网络只发来局部更新时，客户端只提交受影响的区域；本地窗口从遮挡中露出，也能直接用已有帧缓冲重绘，不必等 Windows 再发整屏。当前自研显示路线用 X11 或 XWayland。

## 对照窗口外框、客户区和可见区域

这三组坐标不一定相同。比如边距被多算了一次，本地切出来的区域就比客户区大；若远端帧缓冲里的对应区域本身就是黑色，则不同方向的排查要分开。用同一窗口状态对照两端，并记录几何数据，比仅凭一张黑边截图有用。

参考：[公开源码与 README（3be2ba9）](https://github.com/junjiangao/RemoteAppClient/tree/3be2ba9a1e34752e73a7dcd01b93bfd18ed82e06)

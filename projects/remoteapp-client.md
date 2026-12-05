---
layout: page
title: RemoteAppClient
kicker: "PROJECT 02 / LINUX REMOTE APPLICATIONS"
description: 面向 Linux 的 Rust RDP 客户端，让多个 Windows 远程应用共享一次登录，同时保留各自的本地窗口。
repository: https://github.com/junjiangao/RemoteAppClient
permalink: /projects/remoteapp-client/
section: projects
---
想在 Linux 上开一个 Windows 应用，不一定需要把整张 Windows 桌面搬过来。RemoteAppClient 的目标是让每个远程应用像一个普通窗口：可以单独切换、输入和关闭。开第二个应用时，两者还能共用第一次的 RDP 登录。

## 从 .rdp 文件到本地窗口

```text
命令行 / .rdp 文件 → 登录与连接复用
       ↓
Rust RDP：位图、输入和 RAIL 窗口事件
       ↓
共享帧缓冲 → 各自的 X11 / XWayland 窗口
```

一个会话可以有多个应用，也可以随时追加。服务端的关闭事件告诉客户端哪个窗口已经消失，不需要因此退出整个会话。这个仓库的主分支开发自研 Rust 路线，以旧 FreeRDP 版本作为兼容对照。

## 现在可以试什么

基础位图、键鼠输入、多应用复用和独立窗口已经有实现。在 Linux 这一侧，自研显示目前走 X11 或 XWayland，不是原生 Wayland。透明边缘、本地调整远端窗口大小和部分图形扩展还不能按完整 RDP 客户端来期待。若遇到黑边，可以先读位图与窗口重绘那篇。

## 源码与延伸阅读

- [公开源码与 README](https://github.com/junjiangao/RemoteAppClient/tree/3be2ba9a1e34752e73a7dcd01b93bfd18ed82e06)
- [开发笔记：一个会话，多个独立窗口]({{ '/notes/remoteapp-shared-session/' | relative_url }})
- [Rust 开发笔记：位图与窗口重绘]({{ '/notes/rust-remoteapp-rendering/' | relative_url }})

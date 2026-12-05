---
layout: page
title: RemoteAppClient
kicker: "PROJECT 02 / LINUX REMOTE APPLICATIONS"
description: 面向 Linux 的 Rust RDP 客户端，让多个 Windows 远程应用共享一次登录，同时保留各自的本地窗口。
repository: https://github.com/junjiangao/RemoteAppClient
permalink: /projects/remoteapp-client/
section: projects
---
## 项目解决什么

使用远程应用时，用户通常想像操作本地程序一样切换窗口，不希望每开一个应用就新建一次 RDP 登录。项目在主分支开发自研 Rust 协议链路，把旧的 FreeRDP 实现保留为兼容对照。

## 架构

```text
命令行 / .rdp 文件
      ↓
会话复用与启动队列
      ↓
Rust RDP 连接与认证 → RAIL 应用与窗口事件
                         ↓
                 共享帧缓冲 → 独立 X11 / XWayland 窗口
                         ↑
                      键盘和鼠标
```

- **协议层**负责连接、基础位图和 RemoteApp 的启动、关闭及窗口事件。
- **会话层**允许应用按需追加到已有登录。等待远端回执时，区分明确失败与结果未知，不盲目重发。
- **显示层**按可见区域从同一帧缓冲渲染。支持 EWMH 的桌面可以为远端主窗口单独展示任务栏身份。

## 当前进展

已包含基础位图显示、键鼠、独立窗口及多应用复用。X11/XWayland 是当前本地渲染路线，不等于原生 Wayland。透明边缘、本地调整远端窗口大小、部分 RDP 图形扩展以及不同 Windows RDS 和桌面环境组合仍有验收和实现工作。

- [公开源码与 README](https://github.com/junjiangao/RemoteAppClient/tree/3be2ba9a1e34752e73a7dcd01b93bfd18ed82e06)
- [开发笔记：一个会话，多个独立窗口]({{ '/notes/remoteapp-shared-session/' | relative_url }})
- [Rust 开发笔记：位图与窗口重绘]({{ '/notes/rust-remoteapp-rendering/' | relative_url }})

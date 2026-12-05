---
title: "为什么注销一个 RDP 用户不会停掉监控"
description: "Windows 服务与交互会话各有生命周期，双会话可以验证这一点。"
date: 2026-12-05 12:00:18 +0800
topic: "Rust · RDP Monitor"
series: rust
categories: [Rust]
tags: [Rust]
repository: https://github.com/junjiangao/rdp_monitor
permalink: /notes/rust-rdp-monitor-service/
project: /projects/rdp-monitor/
---
把监控程序从远程终端启动，它可能随登录会话结束。RDP Monitor 选择 Windows 服务，因为要查的往往正是断线或注销时发生了什么：用户已经退出，监控不能跟着消失。

## 服务独立运行，会话从几处观察

监控运行在 Windows 的会话 0，不挂在任意一个交互用户名下。服务控制管理器提供会话变化通知，Windows 事件日志补充认证和断开线索，WTS 查询核对当前有哪些会话。三种来源的时间和含义不尽相同，不适合把最后收到的一条记录当作最终答案。

## 两个会话比一个更容易测对

保留一个会话始终在线，另一个依次断开、重连、注销。确认对照会话仍能被查到、服务仍在运行、日志还在增加。主分支的 Windows 服务冒烟测试已通过；真实 RDS 上的双会话验证并不能由那次测试代替。

参考：[公开源码与 README（0396f54）](https://github.com/junjiangao/rdp_monitor/tree/0396f548c23601049c9c365b732f1c3e1a077218)

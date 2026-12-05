---
title: "RDP Monitor：会话注销了，监控服务为什么还在"
description: "用 Windows 服务与多种事件来源交叉检查状态，并用双会话场景验收。"
date: 2026-12-05 12:00:18 +0800
topic: "Rust · RDP Monitor"
series: rust
categories: [Rust]
tags: [Rust]
repository: https://github.com/junjiangao/rdp_monitor
permalink: /notes/rust-rdp-monitor-service/
project: /projects/rdp-monitor/
---
## 架构：服务生命周期与会话生命周期分离

监控服务由 Windows 服务控制管理器托管，运行在会话 0，不跟某次交互登录绑定。服务通知提供状态变化，Windows 事件日志补充认证或断开证据，WTS 查询再核对当前会话。三种来源不是一张表，也不能总按到达顺序直接覆盖彼此。

## 开发笔记：用两个会话核对存活

一个测试会话作为对照，另一个依次断开、重连并注销。每一步核对 Windows 服务状态、控制会话是否仍可见，以及事件是否继续写入。确认的是服务持续运行与会话状态一致，不是「能录制远程桌面」。公开主分支的 MSVC 服务冒烟测试通过；真实 RDS 的双会话联动仍应单独验收。

参考：[公开源码与 README（0396f54）](https://github.com/junjiangao/rdp_monitor/tree/0396f548c23601049c9c365b732f1c3e1a077218)

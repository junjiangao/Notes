---
layout: page
title: RDP Monitor
kicker: "PROJECT 03 / WINDOWS SESSION DIAGNOSTICS"
description: Windows 被控端的会话诊断服务，记录连接状态和断开证据，不录制远程桌面或采集会话内容。
repository: https://github.com/junjiangao/rdp_monitor
permalink: /projects/rdp-monitor/
section: projects
---
## 项目解决什么

RDP 突然断开后，客户端往往只显示一个笼统错误。服务部署在 Windows 被控端，将连接、登录、断开、注销及系统侧线索放在一条时间线上。它不依赖登录人的交互桌面，用户注销后仍可继续监控其它会话。

## 架构

```text
Windows 服务控制管理器通知 ─┐
Windows 事件日志增量读取   ├─→ 规范化会话事件 → 断开证据汇总 → 轮转日志
WTS 当前会话补查           ─┘
```

- **捕获**：服务通知提供生命周期变化，WTS 补查留存会话状态，事件日志提供可用的认证、断开与本机过滤线索。
- **关联**：以会话和时间为主线。地址相近、时间相邻只能提示相关，不能证明哪一条网络事件导致了断开。
- **隐私边界**：记录会话元数据，不录屏、不读取按键或远程应用内容。运行日志会包含可识别字段，应限制访问；本站不刊登实际日志。

## 当前进展

公开主分支已经通过 Windows CI，包括 MSVC 服务冒烟测试。这个结果不代替真实 Windows RDS 上的多账号、多会话联合验收，也不代表旧版正式发布包包含主分支的新能力。

- [公开源码与 README](https://github.com/junjiangao/rdp_monitor/tree/0396f548c23601049c9c365b732f1c3e1a077218)
- [Windows CI 记录](https://github.com/junjiangao/rdp_monitor/actions/runs/46211668755)
- [开发笔记：RDP 断开诊断的证据边界]({{ '/notes/rdp-disconnect-evidence/' | relative_url }})
- [Rust 开发笔记：Windows 服务与会话注销]({{ '/notes/rust-rdp-monitor-service/' | relative_url }})

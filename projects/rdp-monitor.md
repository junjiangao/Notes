---
layout: page
title: RDP Monitor
kicker: "PROJECT 03 / WINDOWS SESSION DIAGNOSTICS"
description: Windows 被控端的会话诊断服务，记录连接状态和断开证据，不录制远程桌面或采集会话内容。
repository: https://github.com/junjiangao/rdp_monitor
permalink: /projects/rdp-monitor/
section: projects
---
RDP 断开时，客户端常常只给一个宽泛的错误。RDP Monitor 跑在 Windows 被控端，帮你找这次会话何时登录、何时断开、是否注销，以及主机有没有记录可用的原因码。它是 Windows 服务，交互用户退出后还能继续观察其它会话。

## 时间线从哪里来

```text
Windows 服务通知 ─┐
Windows 事件日志 ─┼─→ 会话时间线 → 断开线索 → 轮转日志
WTS 当前会话查询 ─┘
```

服务通知负责及时发现会话变化，事件日志补充认证、断开与本机过滤线索，WTS 则用来核对当前会话。按会话和时间关联事件，有助于缩小范围；若只找到邻近的网络事件，仍不能说它就是这次断开的原因。

## 看什么、不看什么

它记录会话元数据，不录远程桌面画面、不读取按键或远程应用内容。会话日志仍可能含用户名或客户端地址，应按运维日志限制访问。公开主分支通过了 Windows 服务冒烟测试；要用于自己的 RDS 环境，建议先用两个测试会话核对重连、注销及服务是否持续运行。

## 源码与延伸阅读

- [公开源码与 README](https://github.com/junjiangao/rdp_monitor/tree/0396f548c23601049c9c365b732f1c3e1a077218)
- [Windows CI 记录](https://github.com/junjiangao/rdp_monitor/actions/runs/46211668755)
- [开发笔记：RDP 断开诊断的证据边界]({{ '/notes/rdp-disconnect-evidence/' | relative_url }})
- [Rust 开发笔记：Windows 服务与会话注销]({{ '/notes/rust-rdp-monitor-service/' | relative_url }})

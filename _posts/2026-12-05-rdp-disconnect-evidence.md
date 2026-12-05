---
title: RDP 断开诊断的证据边界
description: 将明确原因、相关线索和未知分开，并只保留定位所需的会话元数据。
date: 2026-12-05 00:00:00 +0800
topic: RDP Monitor
series: rust
categories: [运维]
tags: [RDP, Windows]
repository: https://github.com/junjiangao/rdp_monitor
permalink: /notes/rdp-disconnect-evidence/
project: /projects/rdp-monitor/
---
## 用时间线定位，不替证据下结论

会话通知能说明一次断开何时被主机观察到；系统原因码和注销事件对归因更直接。系统过滤平台阻止连接的记录可以解释本机拦截，却不必然对应同一个交互会话。共享网关或地址时尤其不能只靠时间和地址做一对一归因。

因此报告应区分三类：能够直接核对的事件、仍需比对的关联线索、以及服务器侧没有足够证据的未知。上游网络故障应由相应的客户端、网关或网络设备补证，不能要求服务端猜测。

## 测的是会话，不是屏幕内容

回归时用两份测试账号和合成数据，保留一个控制会话，依次断开、重连和注销另一个。核对会话标识与服务持续运行的状态；确认其中一人注销不会让诊断服务停下来。发布的测试记录只保留结论和必要的技术字段，不贴真实账号、地址或事件日志。

参考：[公开项目的日志字段与限制](https://github.com/junjiangao/rdp_monitor/blob/0396f548c23601049c9c365b732f1c3e1a077218/README.md#断连排查)

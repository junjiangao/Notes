---
title: DSH 助手：升级什么时候才算成功
description: 受管重启只是中间一步；升级还要验证新版本、服务健康与恢复路径。
date: 2026-12-05 00:00:00 +0800
topic: DSH 助手
series: practice
categories: [运维]
tags: [Rust, systemd]
repository: https://github.com/junjiangao/dsh-ai-assistant
permalink: /notes/dsh-upgrade-verification/
project: /projects/dsh-ai-assistant/
---
## 把升级拆成可检查的阶段

先确认当前运行版本、数据目录和用户服务；再校验目标构建和安装前提，切换受管服务。启动进程不是验收结束，还要确认新的有效版本和关键健康检查。如果启动或自检失败，恢复旧版本也必须重新读取版本与健康状态，不能仅凭回滚命令退出成功。

开发期间容易混淆两类操作：通道配置的局部重载通常不需要重启整个进程；替换已经加载的代码则应该走受管升级流程。测试应明确覆盖不同路径。

## 回滚演练要隔离服务名

只给安装器换一个数据目录，并不等于隔离。若同一 Linux 账号仍写入同名 systemd 用户单元，就有可能改到本来运行的实例。真实演练应使用隔离账号或可丢弃虚拟机，复用场景而不是复用生产状态；测试消息通道也要使用单独的测试身份。

## 已知和待验证

公开记录里已有正常升级及一次本地离线回滚。下一轮验收重点是让新版本无法启动、在升级中途停止，以及在缓存陈旧时重建。每次都核对生效版本与服务状态；有会话、队列或定时任务时，还要确认应保留的状态没有被误清理。

参考：[升级事务设计](https://github.com/junjiangao/dsh-ai-assistant/blob/8c43ba86299c68caa41671ef139c5e23053a71e2/docs/design/rust-operations-cli.md) · [验收待办](https://github.com/junjiangao/dsh-ai-assistant/blob/8c43ba86299c68caa41671ef139c5e23053a71e2/docs/design/backlog.md)

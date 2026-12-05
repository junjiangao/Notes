---
title: "DSH 升级成功，不能只看服务重启"
description: "什么时候算升级成功，什么时候回滚，以及为什么演练要用隔离账户。"
date: 2026-12-05 00:00:00 +0800
topic: DSH 助手
series: practice
categories: [运维]
tags: [Rust, systemd]
repository: https://github.com/junjiangao/dsh-ai-assistant
permalink: /notes/dsh-upgrade-verification/
project: /projects/dsh-ai-assistant/
---
服务显示 `running`，不等于升级完成。旧版本可能仍在运行，新进程也可能起来了却过不了某个健康检查。升级前先记住当前版本，升级后再核对**实际运行版本、服务状态和关键功能**。回滚时用同一组检查确认恢复的是旧版本，而不是只看回滚命令有没有报错。

## 配置重载和代码升级走不同路径

单个消息通道的配置可以局部重载。不必为了这个动作重启整个助手。替换运行中的插件代码则应走受管重启，不把改配置成功当成代码已经切到新版本。

## 回滚别在同一个用户服务上演练

换数据目录并不一定隔离 systemd：如果仍用同一个 Linux 用户和同名服务单元，演练可能改到正在工作的实例。用单独账户或一次性虚拟机更稳妥，测试通道也用单独身份。

项目已记录正常升级和一次本地离线回滚。新版本启动失败、升级中途被打断、缓存陈旧需要重建，是三种不同故障，不能拿一次回滚结果替代。

参考：[升级事务设计](https://github.com/junjiangao/dsh-ai-assistant/blob/8c43ba86299c68caa41671ef139c5e23053a71e2/docs/design/rust-operations-cli.md) · [验收待办](https://github.com/junjiangao/dsh-ai-assistant/blob/8c43ba86299c68caa41671ef139c5e23053a71e2/docs/design/backlog.md)

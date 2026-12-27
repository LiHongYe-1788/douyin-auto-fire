# 最近一次失败运行

- 时间（UTC）：2026-12-27 16:18
- 触发方式：workflow_dispatch
- 运行号：#287
- 链接：https://github.com/LiHongYe-1788/douyin-auto-fire/actions/runs/52136005276


## 各账号 run.log 末尾（好友名已脱敏）

### artifacts/account1/run.log
```
2026-12-27 16:15:50,339 INFO [account1] 开始执行任务
2026-12-27 16:15:50,369 INFO [account1] 今日（2026-12-28）已全部完成，本次触发跳过
2026-12-27 16:15:50,369 INFO [account1] 执行完成: success
```

### artifacts/account2/run.log
```
2026-12-27 16:15:50,369 INFO [account2] 开始执行任务
2026-12-27 16:15:50,370 INFO [account2] 今日（2026-12-28）已全部完成，本次触发跳过
2026-12-27 16:15:50,370 INFO [account2] 执行完成: success
```

### artifacts/account3/run.log
```
2026-12-27 16:15:50,370 INFO [account3] 开始执行任务
2026-12-27 16:15:50,371 INFO [account3] 今日（2026-12-28）已全部完成，本次触发跳过
2026-12-27 16:15:50,371 INFO [account3] 执行完成: success
```

### artifacts/account4/run.log
```
2026-12-27 16:15:50,371 INFO [account4] 开始执行任务
2026-12-27 16:16:00,937 INFO [account4] 检测到好友搜索框: selector=input[placeholder*="搜索"], 第 1 次尝试
2026-12-27 16:16:03,943 INFO [account4] 处理好友: 好友01
2026-12-27 16:16:51,866 ERROR [account4] 好友处理失败: 好友01
Traceback (most recent call last):
  File "/home/runner/work/douyin-auto-fire/douyin-auto-fire/app/main.py", line 75, in run
    await chat.open_target(target.name, retries=task.target_open_retries)
  File "/home/runner/work/douyin-auto-fire/douyin-auto-fire/app/douyin.py", line 45, in open_target
    raise last_error
  File "/home/runner/work/douyin-auto-fire/douyin-auto-fire/app/douyin.py", line 35, in open_target
    await self._open_target_once(name)
  File "/home/runner/work/douyin-auto-fire/douyin-auto-fire/app/douyin.py", line 78, in _open_target_once
    raise PageOperationError("搜索不到目标好友")
app.douyin.PageOperationError: 搜索不到目标好友
2026-12-27 16:16:58,716 INFO [account4] 处理好友: 好友02
2026-12-27 16:17:01,883 INFO [account4] 跳过当天已处理或结果不确定的消息: 好友02 #1
2026-12-27 16:17:05,450 INFO [account4] 处理好友: 好友03
2026-12-27 16:17:08,587 INFO [account4] 跳过当天已处理或结果不确定的消息: 好友03 #1
2026-12-27 16:17:13,667 INFO [account4] 处理好友: 好友04
2026-12-27 16:17:16,797 INFO [account4] 跳过当天已处理或结果不确定的消息: 好友04 #1
2026-12-27 16:17:21,722 INFO [account4] 处理好友: 好友05
2026-12-27 16:17:24,856 INFO [account4] 跳过当天已处理或结果不确定的消息: 好友05 #1
2026-12-27 16:17:29,819 INFO [account4] 处理好友: 好友06
2026-12-27 16:17:32,960 INFO [account4] 跳过当天已处理或结果不确定的消息: 好友06 #1
2026-12-27 16:17:38,325 INFO [account4] 处理好友: 好友07
2026-12-27 16:17:41,450 INFO [account4] 跳过当天已处理或结果不确定的消息: 好友07 #1
2026-12-27 16:17:49,361 INFO [account4] 处理好友: 好友08
2026-12-27 16:17:52,473 INFO [account4] 跳过当天已处理或结果不确定的消息: 好友08 #1
2026-12-27 16:17:57,738 INFO [account4] 处理好友: 好友09
2026-12-27 16:18:00,865 INFO [account4] 跳过当天已处理或结果不确定的消息: 好友09 #1
2026-12-27 16:18:04,788 INFO [account4] 处理好友: 好友10
2026-12-27 16:18:07,911 INFO [account4] 跳过当天已处理或结果不确定的消息: 好友10 #1
2026-12-27 16:18:07,997 INFO [account4] 执行结束: 成功 9，失败 1
2026-12-27 16:18:07,998 INFO [account4] 执行完成: failed
```

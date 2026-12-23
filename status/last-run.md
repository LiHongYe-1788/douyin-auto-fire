# 最近一次失败运行

- 时间（UTC）：2026-12-23 19:03
- 触发方式：schedule
- 运行号：#254
- 链接：https://github.com/LiHongYe-1788/douyin-auto-fire/actions/runs/51413336453


## 各账号 run.log 末尾（好友名已脱敏）

### artifacts/account1/run.log
```
2026-12-23 19:00:54,826 INFO [account1] 开始执行任务
2026-12-23 19:00:54,832 INFO [account1] 今日（2026-12-24）已全部完成，本次触发跳过
2026-12-23 19:00:54,833 INFO [account1] 执行完成: success
```

### artifacts/account2/run.log
```
2026-12-23 19:00:54,833 INFO [account2] 开始执行任务
2026-12-23 19:00:54,834 INFO [account2] 今日（2026-12-24）已全部完成，本次触发跳过
2026-12-23 19:00:54,835 INFO [account2] 执行完成: success
```

### artifacts/account3/run.log
```
2026-12-23 19:00:54,835 INFO [account3] 开始执行任务
2026-12-23 19:00:54,836 INFO [account3] 今日（2026-12-24）已全部完成，本次触发跳过
2026-12-23 19:00:54,836 INFO [account3] 执行完成: success
```

### artifacts/account4/run.log
```
2026-12-23 19:00:54,836 INFO [account4] 开始执行任务
2026-12-23 19:01:04,001 INFO [account4] 检测到好友搜索框: selector=input[placeholder*="搜索"], 第 1 次尝试
2026-12-23 19:01:07,010 INFO [account4] 处理好友: 好友01
2026-12-23 19:01:37,603 INFO [account4] 跳过当天已处理或结果不确定的消息: 好友01 #1
2026-12-23 19:01:41,058 INFO [account4] 处理好友: 好友02
2026-12-23 19:01:44,362 INFO [account4] 跳过当天已处理或结果不确定的消息: 好友02 #1
2026-12-23 19:01:50,384 INFO [account4] 处理好友: 好友03
2026-12-23 19:01:53,639 INFO [account4] 跳过当天已处理或结果不确定的消息: 好友03 #1
2026-12-23 19:01:58,897 INFO [account4] 处理好友: 好友04
2026-12-23 19:02:47,385 ERROR [account4] 好友处理失败: 好友04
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
2026-12-23 19:02:52,321 INFO [account4] 处理好友: 好友05
2026-12-23 19:02:55,500 INFO [account4] 跳过当天已处理或结果不确定的消息: 好友05 #1
2026-12-23 19:03:02,142 INFO [account4] 处理好友: 好友06
2026-12-23 19:03:05,285 INFO [account4] 跳过当天已处理或结果不确定的消息: 好友06 #1
2026-12-23 19:03:09,756 INFO [account4] 处理好友: 好友07
2026-12-23 19:03:12,904 INFO [account4] 跳过当天已处理或结果不确定的消息: 好友07 #1
2026-12-23 19:03:16,726 INFO [account4] 处理好友: 好友08
2026-12-23 19:03:19,888 INFO [account4] 跳过当天已处理或结果不确定的消息: 好友08 #1
2026-12-23 19:03:23,639 INFO [account4] 处理好友: 好友09
2026-12-23 19:03:26,794 INFO [account4] 跳过当天已处理或结果不确定的消息: 好友09 #1
2026-12-23 19:03:32,068 INFO [account4] 处理好友: 好友10
2026-12-23 19:03:35,231 INFO [account4] 跳过当天已处理或结果不确定的消息: 好友10 #1
2026-12-23 19:03:35,413 INFO [account4] 执行结束: 成功 9，失败 1
2026-12-23 19:03:35,414 INFO [account4] 执行完成: failed
```

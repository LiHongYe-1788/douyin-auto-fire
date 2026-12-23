# 最近一次失败运行

- 时间（UTC）：2026-12-23 16:18
- 触发方式：workflow_dispatch
- 运行号：#253
- 链接：https://github.com/LiHongYe-1788/douyin-auto-fire/actions/runs/51378587145


## 各账号 run.log 末尾（好友名已脱敏）

### artifacts/account1/run.log
```
2026-12-23 16:15:08,427 INFO [account1] 开始执行任务
2026-12-23 16:15:08,433 INFO [account1] 今日（2026-12-24）已全部完成，本次触发跳过
2026-12-23 16:15:08,433 INFO [account1] 执行完成: success
```

### artifacts/account2/run.log
```
2026-12-23 16:15:08,434 INFO [account2] 开始执行任务
2026-12-23 16:15:08,434 INFO [account2] 今日（2026-12-24）已全部完成，本次触发跳过
2026-12-23 16:15:08,435 INFO [account2] 执行完成: success
```

### artifacts/account3/run.log
```
2026-12-23 16:15:08,435 INFO [account3] 开始执行任务
2026-12-23 16:15:08,435 INFO [account3] 今日（2026-12-24）已全部完成，本次触发跳过
2026-12-23 16:15:08,436 INFO [account3] 执行完成: success
```

### artifacts/account4/run.log
```
2026-12-23 16:15:08,436 INFO [account4] 开始执行任务
2026-12-23 16:15:16,613 INFO [account4] 检测到好友搜索框: selector=input[placeholder*="搜索"], 第 1 次尝试
2026-12-23 16:15:19,620 INFO [account4] 处理好友: 好友01
2026-12-23 16:15:36,744 INFO [account4] 跳过当天已处理或结果不确定的消息: 好友01 #1
2026-12-23 16:15:40,660 INFO [account4] 处理好友: 好友02
2026-12-23 16:15:44,008 INFO [account4] 跳过当天已处理或结果不确定的消息: 好友02 #1
2026-12-23 16:15:49,095 INFO [account4] 处理好友: 好友03
2026-12-23 16:15:52,355 INFO [account4] 跳过当天已处理或结果不确定的消息: 好友03 #1
2026-12-23 16:15:55,402 INFO [account4] 处理好友: 好友04
2026-12-23 16:17:15,235 ERROR [account4] 好友处理失败: 好友04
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
2026-12-23 16:17:19,576 INFO [account4] 处理好友: 好友05
2026-12-23 16:17:22,729 INFO [account4] 跳过当天已处理或结果不确定的消息: 好友05 #1
2026-12-23 16:17:27,117 INFO [account4] 处理好友: 好友06
2026-12-23 16:17:30,263 INFO [account4] 跳过当天已处理或结果不确定的消息: 好友06 #1
2026-12-23 16:17:33,491 INFO [account4] 处理好友: 好友07
2026-12-23 16:17:36,602 INFO [account4] 跳过当天已处理或结果不确定的消息: 好友07 #1
2026-12-23 16:17:41,469 INFO [account4] 处理好友: 好友08
2026-12-23 16:17:44,597 INFO [account4] 跳过当天已处理或结果不确定的消息: 好友08 #1
2026-12-23 16:17:52,330 INFO [account4] 处理好友: 好友09
2026-12-23 16:17:55,453 INFO [account4] 跳过当天已处理或结果不确定的消息: 好友09 #1
2026-12-23 16:18:00,708 INFO [account4] 处理好友: 好友10
2026-12-23 16:18:03,828 INFO [account4] 跳过当天已处理或结果不确定的消息: 好友10 #1
2026-12-23 16:18:04,012 INFO [account4] 执行结束: 成功 9，失败 1
2026-12-23 16:18:04,013 INFO [account4] 执行完成: failed
```

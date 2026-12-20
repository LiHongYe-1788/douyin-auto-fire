# 最近一次失败运行

- 时间（UTC）：2026-12-20 16:16
- 触发方式：workflow_dispatch
- 运行号：#229
- 链接：https://github.com/LiHongYe-1788/douyin-auto-fire/actions/runs/50648411938


## 各账号 run.log 末尾（好友名已脱敏）

### artifacts/account1/run.log
```
2026-12-20 16:13:47,616 INFO [account1] 开始执行任务
2026-12-20 16:13:47,624 INFO [account1] 今日（2026-12-21）已全部完成，本次触发跳过
2026-12-20 16:13:47,624 INFO [account1] 执行完成: success
```

### artifacts/account2/run.log
```
2026-12-20 16:13:47,624 INFO [account2] 开始执行任务
2026-12-20 16:13:47,626 INFO [account2] 今日（2026-12-21）已全部完成，本次触发跳过
2026-12-20 16:13:47,626 INFO [account2] 执行完成: success
```

### artifacts/account3/run.log
```
2026-12-20 16:13:47,626 INFO [account3] 开始执行任务
2026-12-20 16:13:47,627 INFO [account3] 今日（2026-12-21）已全部完成，本次触发跳过
2026-12-20 16:13:47,628 INFO [account3] 执行完成: success
```

### artifacts/account4/run.log
```
2026-12-20 16:13:47,628 INFO [account4] 开始执行任务
2026-12-20 16:13:57,669 INFO [account4] 检测到好友搜索框: selector=input[placeholder*="搜索"], 第 1 次尝试
2026-12-20 16:14:00,680 INFO [account4] 处理好友: 好友01
2026-12-20 16:15:21,137 ERROR [account4] 好友处理失败: 好友01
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
2026-12-20 16:15:26,569 INFO [account4] 处理好友: 好友02
2026-12-20 16:15:29,877 INFO [account4] 跳过当天已处理或结果不确定的消息: 好友02 #1
2026-12-20 16:15:34,568 INFO [account4] 处理好友: 好友03
2026-12-20 16:15:37,776 INFO [account4] 跳过当天已处理或结果不确定的消息: 好友03 #1
2026-12-20 16:15:43,960 INFO [account4] 处理好友: 好友04
2026-12-20 16:15:47,216 INFO [account4] 跳过当天已处理或结果不确定的消息: 好友04 #1
2026-12-20 16:15:54,167 INFO [account4] 处理好友: 好友05
2026-12-20 16:15:57,391 INFO [account4] 跳过当天已处理或结果不确定的消息: 好友05 #1
2026-12-20 16:16:03,210 INFO [account4] 处理好友: 好友06
2026-12-20 16:16:06,414 INFO [account4] 跳过当天已处理或结果不确定的消息: 好友06 #1
2026-12-20 16:16:13,337 INFO [account4] 处理好友: 好友07
2026-12-20 16:16:16,549 INFO [account4] 跳过当天已处理或结果不确定的消息: 好友07 #1
2026-12-20 16:16:22,546 INFO [account4] 处理好友: 好友08
2026-12-20 16:16:25,757 INFO [account4] 跳过当天已处理或结果不确定的消息: 好友08 #1
2026-12-20 16:16:31,253 INFO [account4] 处理好友: 好友09
2026-12-20 16:16:34,518 INFO [account4] 跳过当天已处理或结果不确定的消息: 好友09 #1
2026-12-20 16:16:38,158 INFO [account4] 处理好友: 好友10
2026-12-20 16:16:41,404 INFO [account4] 跳过当天已处理或结果不确定的消息: 好友10 #1
2026-12-20 16:16:41,606 INFO [account4] 执行结束: 成功 9，失败 1
2026-12-20 16:16:41,607 INFO [account4] 执行完成: failed
```

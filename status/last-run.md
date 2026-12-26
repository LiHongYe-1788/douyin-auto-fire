# 最近一次失败运行

- 时间（UTC）：2026-12-26 16:18
- 触发方式：workflow_dispatch
- 运行号：#277
- 链接：https://github.com/LiHongYe-1788/douyin-auto-fire/actions/runs/51973648472


## 各账号 run.log 末尾（好友名已脱敏）

### artifacts/account1/run.log
```
2026-12-26 16:14:35,609 INFO [account1] 开始执行任务
2026-12-26 16:14:35,614 INFO [account1] 今日（2026-12-27）已全部完成，本次触发跳过
2026-12-26 16:14:35,615 INFO [account1] 执行完成: success
```

### artifacts/account2/run.log
```
2026-12-26 16:14:35,615 INFO [account2] 开始执行任务
2026-12-26 16:14:35,616 INFO [account2] 今日（2026-12-27）已全部完成，本次触发跳过
2026-12-26 16:14:35,616 INFO [account2] 执行完成: success
```

### artifacts/account3/run.log
```
2026-12-26 16:14:35,616 INFO [account3] 开始执行任务
2026-12-26 16:14:35,617 INFO [account3] 今日（2026-12-27）已全部完成，本次触发跳过
2026-12-26 16:14:35,618 INFO [account3] 执行完成: success
```

### artifacts/account4/run.log
```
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
2026-12-26 16:16:09,264 INFO [account4] 处理好友: 好友02
2026-12-26 16:16:56,553 ERROR [account4] 好友处理失败: 好友02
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
2026-12-26 16:17:02,345 INFO [account4] 处理好友: 好友03
2026-12-26 16:17:05,522 INFO [account4] 跳过当天已处理或结果不确定的消息: 好友03 #1
2026-12-26 16:17:12,311 INFO [account4] 处理好友: 好友04
2026-12-26 16:17:15,464 INFO [account4] 跳过当天已处理或结果不确定的消息: 好友04 #1
2026-12-26 16:17:23,071 INFO [account4] 处理好友: 好友05
2026-12-26 16:17:26,222 INFO [account4] 跳过当天已处理或结果不确定的消息: 好友05 #1
2026-12-26 16:17:33,080 INFO [account4] 处理好友: 好友06
2026-12-26 16:17:36,207 INFO [account4] 跳过当天已处理或结果不确定的消息: 好友06 #1
2026-12-26 16:17:42,689 INFO [account4] 处理好友: 好友07
2026-12-26 16:17:45,840 INFO [account4] 跳过当天已处理或结果不确定的消息: 好友07 #1
2026-12-26 16:17:50,545 INFO [account4] 处理好友: 好友08
2026-12-26 16:17:53,688 INFO [account4] 跳过当天已处理或结果不确定的消息: 好友08 #1
2026-12-26 16:17:59,396 INFO [account4] 处理好友: 好友09
2026-12-26 16:18:02,522 INFO [account4] 跳过当天已处理或结果不确定的消息: 好友09 #1
2026-12-26 16:18:08,689 INFO [account4] 处理好友: 好友10
2026-12-26 16:18:11,838 INFO [account4] 跳过当天已处理或结果不确定的消息: 好友10 #1
2026-12-26 16:18:11,976 INFO [account4] 执行结束: 成功 8，失败 2
2026-12-26 16:18:11,977 INFO [account4] 执行完成: failed
```

# 最近一次失败运行

- 时间（UTC）：2026-12-27 19:52
- 触发方式：schedule
- 运行号：#288
- 链接：https://github.com/LiHongYe-1788/douyin-auto-fire/actions/runs/52162306245


## 各账号 run.log 末尾（好友名已脱敏）

### artifacts/account1/run.log
```
2026-12-27 19:50:05,618 INFO [account1] 开始执行任务
2026-12-27 19:50:05,620 INFO [account1] 今日（2026-12-28）已全部完成，本次触发跳过
2026-12-27 19:50:05,620 INFO [account1] 执行完成: success
```

### artifacts/account2/run.log
```
2026-12-27 19:50:05,621 INFO [account2] 开始执行任务
2026-12-27 19:50:05,622 INFO [account2] 今日（2026-12-28）已全部完成，本次触发跳过
2026-12-27 19:50:05,622 INFO [account2] 执行完成: success
```

### artifacts/account3/run.log
```
2026-12-27 19:50:05,622 INFO [account3] 开始执行任务
2026-12-27 19:50:05,624 INFO [account3] 今日（2026-12-28）已全部完成，本次触发跳过
2026-12-27 19:50:05,624 INFO [account3] 执行完成: success
```

### artifacts/account4/run.log
```
2026-12-27 19:50:05,624 INFO [account4] 开始执行任务
2026-12-27 19:50:14,157 INFO [account4] 检测到好友搜索框: selector=input[placeholder*="搜索"], 第 1 次尝试
2026-12-27 19:50:17,167 INFO [account4] 处理好友: 好友01
2026-12-27 19:51:05,496 ERROR [account4] 好友处理失败: 好友01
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
2026-12-27 19:51:11,651 INFO [account4] 处理好友: 好友02
2026-12-27 19:51:14,851 INFO [account4] 跳过当天已处理或结果不确定的消息: 好友02 #1
2026-12-27 19:51:21,641 INFO [account4] 处理好友: 好友03
2026-12-27 19:51:24,804 INFO [account4] 跳过当天已处理或结果不确定的消息: 好友03 #1
2026-12-27 19:51:32,769 INFO [account4] 处理好友: 好友04
2026-12-27 19:51:35,935 INFO [account4] 跳过当天已处理或结果不确定的消息: 好友04 #1
2026-12-27 19:51:40,305 INFO [account4] 处理好友: 好友05
2026-12-27 19:51:43,447 INFO [account4] 跳过当天已处理或结果不确定的消息: 好友05 #1
2026-12-27 19:51:49,157 INFO [account4] 处理好友: 好友06
2026-12-27 19:51:52,307 INFO [account4] 跳过当天已处理或结果不确定的消息: 好友06 #1
2026-12-27 19:51:57,966 INFO [account4] 处理好友: 好友07
2026-12-27 19:52:01,126 INFO [account4] 跳过当天已处理或结果不确定的消息: 好友07 #1
2026-12-27 19:52:04,783 INFO [account4] 处理好友: 好友08
2026-12-27 19:52:07,918 INFO [account4] 跳过当天已处理或结果不确定的消息: 好友08 #1
2026-12-27 19:52:14,061 INFO [account4] 处理好友: 好友09
2026-12-27 19:52:17,197 INFO [account4] 跳过当天已处理或结果不确定的消息: 好友09 #1
2026-12-27 19:52:24,920 INFO [account4] 处理好友: 好友10
2026-12-27 19:52:28,097 INFO [account4] 跳过当天已处理或结果不确定的消息: 好友10 #1
2026-12-27 19:52:28,293 INFO [account4] 执行结束: 成功 9，失败 1
2026-12-27 19:52:28,294 INFO [account4] 执行完成: failed
```

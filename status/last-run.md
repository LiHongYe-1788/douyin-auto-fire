# 最近一次失败运行

- 时间（UTC）：2026-12-28 01:37
- 触发方式：workflow_dispatch
- 运行号：#291
- 链接：https://github.com/LiHongYe-1788/douyin-auto-fire/actions/runs/52203199206


## 各账号 run.log 末尾（好友名已脱敏）

### artifacts/account1/run.log
```
2026-12-28 01:35:17,350 INFO [account1] 开始执行任务
2026-12-28 01:35:17,356 INFO [account1] 今日（2026-12-28）已全部完成，本次触发跳过
2026-12-28 01:35:17,356 INFO [account1] 执行完成: success
```

### artifacts/account2/run.log
```
2026-12-28 01:35:17,356 INFO [account2] 开始执行任务
2026-12-28 01:35:17,357 INFO [account2] 今日（2026-12-28）已全部完成，本次触发跳过
2026-12-28 01:35:17,357 INFO [account2] 执行完成: success
```

### artifacts/account3/run.log
```
2026-12-28 01:35:17,357 INFO [account3] 开始执行任务
2026-12-28 01:35:17,358 INFO [account3] 今日（2026-12-28）已全部完成，本次触发跳过
2026-12-28 01:35:17,358 INFO [account3] 执行完成: success
```

### artifacts/account4/run.log
```
2026-12-28 01:35:17,359 INFO [account4] 开始执行任务
2026-12-28 01:35:25,905 INFO [account4] 检测到好友搜索框: selector=input[placeholder*="搜索"], 第 1 次尝试
2026-12-28 01:35:28,916 INFO [account4] 处理好友: 好友01
2026-12-28 01:36:17,703 ERROR [account4] 好友处理失败: 好友01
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
2026-12-28 01:36:25,014 INFO [account4] 处理好友: 好友02
2026-12-28 01:36:28,228 INFO [account4] 跳过当天已处理或结果不确定的消息: 好友02 #1
2026-12-28 01:36:35,540 INFO [account4] 处理好友: 好友03
2026-12-28 01:36:38,809 INFO [account4] 跳过当天已处理或结果不确定的消息: 好友03 #1
2026-12-28 01:36:43,511 INFO [account4] 处理好友: 好友04
2026-12-28 01:36:46,658 INFO [account4] 跳过当天已处理或结果不确定的消息: 好友04 #1
2026-12-28 01:36:53,379 INFO [account4] 处理好友: 好友05
2026-12-28 01:36:56,514 INFO [account4] 跳过当天已处理或结果不确定的消息: 好友05 #1
2026-12-28 01:37:04,273 INFO [account4] 处理好友: 好友06
2026-12-28 01:37:07,420 INFO [account4] 跳过当天已处理或结果不确定的消息: 好友06 #1
2026-12-28 01:37:13,368 INFO [account4] 处理好友: 好友07
2026-12-28 01:37:16,486 INFO [account4] 跳过当天已处理或结果不确定的消息: 好友07 #1
2026-12-28 01:37:20,829 INFO [account4] 处理好友: 好友08
2026-12-28 01:37:23,971 INFO [account4] 跳过当天已处理或结果不确定的消息: 好友08 #1
2026-12-28 01:37:29,948 INFO [account4] 处理好友: 好友09
2026-12-28 01:37:33,087 INFO [account4] 跳过当天已处理或结果不确定的消息: 好友09 #1
2026-12-28 01:37:39,194 INFO [account4] 处理好友: 好友10
2026-12-28 01:37:42,332 INFO [account4] 跳过当天已处理或结果不确定的消息: 好友10 #1
2026-12-28 01:37:42,566 INFO [account4] 执行结束: 成功 9，失败 1
2026-12-28 01:37:42,567 INFO [account4] 执行完成: failed
```

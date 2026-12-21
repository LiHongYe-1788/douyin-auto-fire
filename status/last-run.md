# 最近一次失败运行

- 时间（UTC）：2026-12-21 00:43
- 触发方式：workflow_dispatch
- 运行号：#233
- 链接：https://github.com/LiHongYe-1788/douyin-auto-fire/actions/runs/50702369960


## 各账号 run.log 末尾（好友名已脱敏）

### artifacts/account1/run.log
```
2026-12-21 00:40:40,614 INFO [account1] 开始执行任务
2026-12-21 00:40:40,622 INFO [account1] 今日（2026-12-21）已全部完成，本次触发跳过
2026-12-21 00:40:40,623 INFO [account1] 执行完成: success
```

### artifacts/account2/run.log
```
2026-12-21 00:40:40,623 INFO [account2] 开始执行任务
2026-12-21 00:40:40,624 INFO [account2] 今日（2026-12-21）已全部完成，本次触发跳过
2026-12-21 00:40:40,624 INFO [account2] 执行完成: success
```

### artifacts/account3/run.log
```
2026-12-21 00:40:40,624 INFO [account3] 开始执行任务
2026-12-21 00:40:40,625 INFO [account3] 今日（2026-12-21）已全部完成，本次触发跳过
2026-12-21 00:40:40,625 INFO [account3] 执行完成: success
```

### artifacts/account4/run.log
```
2026-12-21 00:40:40,625 INFO [account4] 开始执行任务
2026-12-21 00:40:48,218 INFO [account4] 检测到好友搜索框: selector=input[placeholder*="搜索"], 第 1 次尝试
2026-12-21 00:40:51,235 INFO [account4] 处理好友: 好友01
2026-12-21 00:41:41,134 ERROR [account4] 好友处理失败: 好友01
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
2026-12-21 00:41:49,571 INFO [account4] 处理好友: 好友02
2026-12-21 00:41:52,818 INFO [account4] 跳过当天已处理或结果不确定的消息: 好友02 #1
2026-12-21 00:41:58,548 INFO [account4] 处理好友: 好友03
2026-12-21 00:42:01,732 INFO [account4] 跳过当天已处理或结果不确定的消息: 好友03 #1
2026-12-21 00:42:06,046 INFO [account4] 处理好友: 好友04
2026-12-21 00:42:09,195 INFO [account4] 跳过当天已处理或结果不确定的消息: 好友04 #1
2026-12-21 00:42:12,703 INFO [account4] 处理好友: 好友05
2026-12-21 00:42:15,881 INFO [account4] 跳过当天已处理或结果不确定的消息: 好友05 #1
2026-12-21 00:42:20,394 INFO [account4] 处理好友: 好友06
2026-12-21 00:42:23,570 INFO [account4] 跳过当天已处理或结果不确定的消息: 好友06 #1
2026-12-21 00:42:30,893 INFO [account4] 处理好友: 好友07
2026-12-21 00:42:34,067 INFO [account4] 跳过当天已处理或结果不确定的消息: 好友07 #1
2026-12-21 00:42:41,917 INFO [account4] 处理好友: 好友08
2026-12-21 00:42:45,098 INFO [account4] 跳过当天已处理或结果不确定的消息: 好友08 #1
2026-12-21 00:42:52,733 INFO [account4] 处理好友: 好友09
2026-12-21 00:42:55,911 INFO [account4] 跳过当天已处理或结果不确定的消息: 好友09 #1
2026-12-21 00:43:03,245 INFO [account4] 处理好友: 好友10
2026-12-21 00:43:06,496 INFO [account4] 跳过当天已处理或结果不确定的消息: 好友10 #1
2026-12-21 00:43:06,633 INFO [account4] 执行结束: 成功 9，失败 1
2026-12-21 00:43:06,634 INFO [account4] 执行完成: failed
```

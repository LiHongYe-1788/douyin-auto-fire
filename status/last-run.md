# 最近一次失败运行

- 时间（UTC）：2026-12-28 01:10
- 触发方式：schedule
- 运行号：#290
- 链接：https://github.com/LiHongYe-1788/douyin-auto-fire/actions/runs/52199910475


## 各账号 run.log 末尾（好友名已脱敏）

### artifacts/account1/run.log
```
2026-12-28 01:08:26,436 INFO [account1] 开始执行任务
2026-12-28 01:08:26,502 INFO [account1] 今日（2026-12-28）已全部完成，本次触发跳过
2026-12-28 01:08:26,502 INFO [account1] 执行完成: success
```

### artifacts/account2/run.log
```
2026-12-28 01:08:26,502 INFO [account2] 开始执行任务
2026-12-28 01:08:26,503 INFO [account2] 今日（2026-12-28）已全部完成，本次触发跳过
2026-12-28 01:08:26,504 INFO [account2] 执行完成: success
```

### artifacts/account3/run.log
```
2026-12-28 01:08:26,504 INFO [account3] 开始执行任务
2026-12-28 01:08:26,505 INFO [account3] 今日（2026-12-28）已全部完成，本次触发跳过
2026-12-28 01:08:26,505 INFO [account3] 执行完成: success
```

### artifacts/account4/run.log
```
2026-12-28 01:08:26,505 INFO [account4] 开始执行任务
2026-12-28 01:08:34,376 INFO [account4] 检测到好友搜索框: selector=input[placeholder*="搜索"], 第 1 次尝试
2026-12-28 01:08:37,388 INFO [account4] 处理好友: 好友01
2026-12-28 01:09:25,824 ERROR [account4] 好友处理失败: 好友01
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
2026-12-28 01:09:30,316 INFO [account4] 处理好友: 好友02
2026-12-28 01:09:33,500 INFO [account4] 跳过当天已处理或结果不确定的消息: 好友02 #1
2026-12-28 01:09:39,808 INFO [account4] 处理好友: 好友03
2026-12-28 01:09:42,982 INFO [account4] 跳过当天已处理或结果不确定的消息: 好友03 #1
2026-12-28 01:09:50,866 INFO [account4] 处理好友: 好友04
2026-12-28 01:09:54,005 INFO [account4] 跳过当天已处理或结果不确定的消息: 好友04 #1
2026-12-28 01:10:01,848 INFO [account4] 处理好友: 好友05
2026-12-28 01:10:04,997 INFO [account4] 跳过当天已处理或结果不确定的消息: 好友05 #1
2026-12-28 01:10:10,742 INFO [account4] 处理好友: 好友06
2026-12-28 01:10:13,881 INFO [account4] 跳过当天已处理或结果不确定的消息: 好友06 #1
2026-12-28 01:10:17,955 INFO [account4] 处理好友: 好友07
2026-12-28 01:10:21,103 INFO [account4] 跳过当天已处理或结果不确定的消息: 好友07 #1
2026-12-28 01:10:25,791 INFO [account4] 处理好友: 好友08
2026-12-28 01:10:28,933 INFO [account4] 跳过当天已处理或结果不确定的消息: 好友08 #1
2026-12-28 01:10:33,989 INFO [account4] 处理好友: 好友09
2026-12-28 01:10:37,132 INFO [account4] 跳过当天已处理或结果不确定的消息: 好友09 #1
2026-12-28 01:10:40,437 INFO [account4] 处理好友: 好友10
2026-12-28 01:10:43,586 INFO [account4] 跳过当天已处理或结果不确定的消息: 好友10 #1
2026-12-28 01:10:43,819 INFO [account4] 执行结束: 成功 9，失败 1
2026-12-28 01:10:43,820 INFO [account4] 执行完成: failed
```

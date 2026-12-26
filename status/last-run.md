# 最近一次失败运行

- 时间（UTC）：2026-12-26 16:13
- 触发方式：workflow_dispatch
- 运行号：#276
- 链接：https://github.com/LiHongYe-1788/douyin-auto-fire/actions/runs/51972537025


## 各账号 run.log 末尾（好友名已脱敏）

### artifacts/account1/run.log
```
2026-12-26 16:05:28,778 INFO [account1] 开始执行任务
2026-12-26 16:05:38,211 INFO [account1] 检测到好友搜索框: selector=input[placeholder*="搜索"], 第 1 次尝试
2026-12-26 16:05:41,221 INFO [account1] 处理好友: 好友01
2026-12-26 16:06:05,856 INFO [account1] 处理好友: 好友02
2026-12-26 16:06:32,399 INFO [account1] 处理好友: 好友03
2026-12-26 16:06:50,989 INFO [account1] 执行结束: 成功 3，失败 0
2026-12-26 16:06:50,991 INFO [account1] 执行完成: success
```

### artifacts/account2/run.log
```
2026-12-26 16:06:50,991 INFO [account2] 开始执行任务
2026-12-26 16:06:57,989 INFO [account2] 检测到好友搜索框: selector=input[placeholder*="搜索"], 第 1 次尝试
2026-12-26 16:07:01,000 INFO [account2] 处理好友: 好友01
2026-12-26 16:07:19,600 INFO [account2] 执行结束: 成功 1，失败 0
2026-12-26 16:07:19,601 INFO [account2] 执行完成: success
```

### artifacts/account3/run.log
```
2026-12-26 16:07:19,601 INFO [account3] 开始执行任务
2026-12-26 16:07:45,047 WARNING [account3] 未检测到好友搜索框，第 1/4 次尝试，准备重新加载
2026-12-26 16:07:51,125 INFO [account3] 检测到好友搜索框: selector=input[placeholder*="搜索"], 第 2 次尝试
2026-12-26 16:07:54,134 INFO [account3] 处理好友: 好友01
2026-12-26 16:08:16,771 INFO [account3] 处理好友: 好友02
2026-12-26 16:08:38,895 INFO [account3] 处理好友: 好友03
2026-12-26 16:08:57,602 INFO [account3] 执行结束: 成功 3，失败 0
2026-12-26 16:08:57,603 INFO [account3] 执行完成: success
```

### artifacts/account4/run.log
```
2026-12-26 16:08:57,604 INFO [account4] 开始执行任务
2026-12-26 16:09:05,403 INFO [account4] 检测到好友搜索框: selector=input[placeholder*="搜索"], 第 1 次尝试
2026-12-26 16:09:08,413 INFO [account4] 处理好友: 好友01
2026-12-26 16:09:56,611 ERROR [account4] 好友处理失败: 好友01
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
2026-12-26 16:10:03,593 INFO [account4] 处理好友: 好友02
2026-12-26 16:10:25,089 INFO [account4] 处理好友: 好友03
2026-12-26 16:10:47,105 INFO [account4] 处理好友: 好友04
2026-12-26 16:11:08,402 INFO [account4] 处理好友: 好友05
2026-12-26 16:11:34,363 INFO [account4] 处理好友: 好友06
2026-12-26 16:11:55,836 INFO [account4] 处理好友: 好友07
2026-12-26 16:12:19,432 INFO [account4] 处理好友: 好友08
2026-12-26 16:12:41,492 INFO [account4] 处理好友: 好友09
2026-12-26 16:13:05,600 INFO [account4] 处理好友: 好友10
2026-12-26 16:13:23,884 INFO [account4] 执行结束: 成功 9，失败 1
2026-12-26 16:13:23,885 INFO [account4] 执行完成: failed
```

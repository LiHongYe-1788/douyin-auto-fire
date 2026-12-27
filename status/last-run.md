# 最近一次失败运行

- 时间（UTC）：2026-12-27 16:14
- 触发方式：workflow_dispatch
- 运行号：#286
- 链接：https://github.com/LiHongYe-1788/douyin-auto-fire/actions/runs/52134775555


## 各账号 run.log 末尾（好友名已脱敏）

### artifacts/account1/run.log
```
2026-12-27 16:05:40,754 INFO [account1] 开始执行任务
2026-12-27 16:06:08,671 WARNING [account1] 未检测到好友搜索框，第 1/4 次尝试，准备重新加载
2026-12-27 16:06:15,452 INFO [account1] 检测到好友搜索框: selector=input[placeholder*="搜索"], 第 2 次尝试
2026-12-27 16:06:18,469 INFO [account1] 处理好友: 好友01
2026-12-27 16:06:40,812 INFO [account1] 处理好友: 好友02
2026-12-27 16:07:05,587 INFO [account1] 处理好友: 好友03
2026-12-27 16:07:24,675 INFO [account1] 执行结束: 成功 3，失败 0
2026-12-27 16:07:24,677 INFO [account1] 执行完成: success
```

### artifacts/account2/run.log
```
2026-12-27 16:07:24,677 INFO [account2] 开始执行任务
2026-12-27 16:07:32,667 INFO [account2] 检测到好友搜索框: selector=input[placeholder*="搜索"], 第 1 次尝试
2026-12-27 16:07:35,685 INFO [account2] 处理好友: 好友01
2026-12-27 16:07:54,589 INFO [account2] 执行结束: 成功 1，失败 0
2026-12-27 16:07:54,591 INFO [account2] 执行完成: success
```

### artifacts/account3/run.log
```
2026-12-27 16:07:54,591 INFO [account3] 开始执行任务
2026-12-27 16:08:21,153 WARNING [account3] 未检测到好友搜索框，第 1/4 次尝试，准备重新加载
2026-12-27 16:08:27,839 INFO [account3] 检测到好友搜索框: selector=input[placeholder="搜索"], 第 2 次尝试
2026-12-27 16:08:30,855 INFO [account3] 处理好友: 好友01
2026-12-27 16:08:53,254 INFO [account3] 处理好友: 好友02
2026-12-27 16:09:15,546 INFO [account3] 处理好友: 好友03
2026-12-27 16:09:34,536 INFO [account3] 执行结束: 成功 3，失败 0
2026-12-27 16:09:34,538 INFO [account3] 执行完成: success
```

### artifacts/account4/run.log
```
2026-12-27 16:09:34,538 INFO [account4] 开始执行任务
2026-12-27 16:09:42,725 INFO [account4] 检测到好友搜索框: selector=input[placeholder*="搜索"], 第 1 次尝试
2026-12-27 16:09:45,739 INFO [account4] 处理好友: 好友01
2026-12-27 16:10:37,110 ERROR [account4] 好友处理失败: 好友01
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
2026-12-27 16:10:43,243 INFO [account4] 处理好友: 好友02
2026-12-27 16:11:06,427 INFO [account4] 处理好友: 好友03
2026-12-27 16:11:31,597 INFO [account4] 处理好友: 好友04
2026-12-27 16:11:53,692 INFO [account4] 处理好友: 好友05
2026-12-27 16:12:16,482 INFO [account4] 处理好友: 好友06
2026-12-27 16:12:40,090 INFO [account4] 处理好友: 好友07
2026-12-27 16:13:02,009 INFO [account4] 处理好友: 好友08
2026-12-27 16:13:24,747 INFO [account4] 处理好友: 好友09
2026-12-27 16:13:46,834 INFO [account4] 处理好友: 好友10
2026-12-27 16:14:05,216 INFO [account4] 执行结束: 成功 9，失败 1
2026-12-27 16:14:05,217 INFO [account4] 执行完成: failed
```

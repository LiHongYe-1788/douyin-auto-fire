# 最近一次失败运行

- 时间（UTC）：2026-12-20 19:23
- 触发方式：schedule
- 运行号：#230
- 链接：https://github.com/LiHongYe-1788/douyin-auto-fire/actions/runs/50668884027


## 各账号 run.log 末尾（好友名已脱敏）

### artifacts/account1/run.log
```
2026-12-20 19:21:25,723 INFO [account1] 开始执行任务
2026-12-20 19:21:25,725 INFO [account1] 今日（2026-12-21）已全部完成，本次触发跳过
2026-12-20 19:21:25,725 INFO [account1] 执行完成: success
```

### artifacts/account2/run.log
```
2026-12-20 19:21:25,725 INFO [account2] 开始执行任务
2026-12-20 19:21:25,726 INFO [account2] 今日（2026-12-21）已全部完成，本次触发跳过
2026-12-20 19:21:25,726 INFO [account2] 执行完成: success
```

### artifacts/account3/run.log
```
2026-12-20 19:21:25,726 INFO [account3] 开始执行任务
2026-12-20 19:21:25,727 INFO [account3] 今日（2026-12-21）已全部完成，本次触发跳过
2026-12-20 19:21:25,728 INFO [account3] 执行完成: success
```

### artifacts/account4/run.log
```
2026-12-20 19:21:25,728 INFO [account4] 开始执行任务
2026-12-20 19:21:34,298 INFO [account4] 检测到好友搜索框: selector=input[placeholder*="搜索"], 第 1 次尝试
2026-12-20 19:21:37,311 INFO [account4] 处理好友: 好友01
2026-12-20 19:22:27,555 ERROR [account4] 好友处理失败: 好友01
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
2026-12-20 19:22:33,341 INFO [account4] 处理好友: 好友02
2026-12-20 19:22:36,559 INFO [account4] 跳过当天已处理或结果不确定的消息: 好友02 #1
2026-12-20 19:22:42,148 INFO [account4] 处理好友: 好友03
2026-12-20 19:22:45,311 INFO [account4] 跳过当天已处理或结果不确定的消息: 好友03 #1
2026-12-20 19:22:49,862 INFO [account4] 处理好友: 好友04
2026-12-20 19:22:53,030 INFO [account4] 跳过当天已处理或结果不确定的消息: 好友04 #1
2026-12-20 19:22:56,458 INFO [account4] 处理好友: 好友05
2026-12-20 19:22:59,615 INFO [account4] 跳过当天已处理或结果不确定的消息: 好友05 #1
2026-12-20 19:23:03,597 INFO [account4] 处理好友: 好友06
2026-12-20 19:23:06,767 INFO [account4] 跳过当天已处理或结果不确定的消息: 好友06 #1
2026-12-20 19:23:10,911 INFO [account4] 处理好友: 好友07
2026-12-20 19:23:14,064 INFO [account4] 跳过当天已处理或结果不确定的消息: 好友07 #1
2026-12-20 19:23:20,618 INFO [account4] 处理好友: 好友08
2026-12-20 19:23:23,778 INFO [account4] 跳过当天已处理或结果不确定的消息: 好友08 #1
2026-12-20 19:23:27,442 INFO [account4] 处理好友: 好友09
2026-12-20 19:23:30,596 INFO [account4] 跳过当天已处理或结果不确定的消息: 好友09 #1
2026-12-20 19:23:35,885 INFO [account4] 处理好友: 好友10
2026-12-20 19:23:39,080 INFO [account4] 跳过当天已处理或结果不确定的消息: 好友10 #1
2026-12-20 19:23:39,260 INFO [account4] 执行结束: 成功 9，失败 1
2026-12-20 19:23:39,261 INFO [account4] 执行完成: failed
```

# 最近一次失败运行

- 时间（UTC）：2026-12-27 20:00
- 触发方式：workflow_dispatch
- 运行号：#289
- 链接：https://github.com/LiHongYe-1788/douyin-auto-fire/actions/runs/52163248233


## 各账号 run.log 末尾（好友名已脱敏）

### artifacts/account1/run.log
```
2026-12-27 19:58:09,241 INFO [account1] 开始执行任务
2026-12-27 19:58:09,246 INFO [account1] 今日（2026-12-28）已全部完成，本次触发跳过
2026-12-27 19:58:09,246 INFO [account1] 执行完成: success
```

### artifacts/account2/run.log
```
2026-12-27 19:58:09,246 INFO [account2] 开始执行任务
2026-12-27 19:58:09,247 INFO [account2] 今日（2026-12-28）已全部完成，本次触发跳过
2026-12-27 19:58:09,247 INFO [account2] 执行完成: success
```

### artifacts/account3/run.log
```
2026-12-27 19:58:09,247 INFO [account3] 开始执行任务
2026-12-27 19:58:09,248 INFO [account3] 今日（2026-12-28）已全部完成，本次触发跳过
2026-12-27 19:58:09,249 INFO [account3] 执行完成: success
```

### artifacts/account4/run.log
```
2026-12-27 19:58:09,249 INFO [account4] 开始执行任务
2026-12-27 19:58:18,237 INFO [account4] 检测到好友搜索框: selector=input[placeholder*="搜索"], 第 1 次尝试
2026-12-27 19:58:21,247 INFO [account4] 处理好友: 好友01
2026-12-27 19:59:09,614 ERROR [account4] 好友处理失败: 好友01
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
2026-12-27 19:59:17,749 INFO [account4] 处理好友: 好友02
2026-12-27 19:59:20,985 INFO [account4] 跳过当天已处理或结果不确定的消息: 好友02 #1
2026-12-27 19:59:25,582 INFO [account4] 处理好友: 好友03
2026-12-27 19:59:28,760 INFO [account4] 跳过当天已处理或结果不确定的消息: 好友03 #1
2026-12-27 19:59:34,198 INFO [account4] 处理好友: 好友04
2026-12-27 19:59:37,369 INFO [account4] 跳过当天已处理或结果不确定的消息: 好友04 #1
2026-12-27 19:59:43,656 INFO [account4] 处理好友: 好友05
2026-12-27 19:59:46,814 INFO [account4] 跳过当天已处理或结果不确定的消息: 好友05 #1
2026-12-27 19:59:50,950 INFO [account4] 处理好友: 好友06
2026-12-27 19:59:54,107 INFO [account4] 跳过当天已处理或结果不确定的消息: 好友06 #1
2026-12-27 19:59:57,973 INFO [account4] 处理好友: 好友07
2026-12-27 20:00:01,124 INFO [account4] 跳过当天已处理或结果不确定的消息: 好友07 #1
2026-12-27 20:00:07,058 INFO [account4] 处理好友: 好友08
2026-12-27 20:00:10,267 INFO [account4] 跳过当天已处理或结果不确定的消息: 好友08 #1
2026-12-27 20:00:14,739 INFO [account4] 处理好友: 好友09
2026-12-27 20:00:17,879 INFO [account4] 跳过当天已处理或结果不确定的消息: 好友09 #1
2026-12-27 20:00:22,288 INFO [account4] 处理好友: 好友10
2026-12-27 20:00:25,437 INFO [account4] 跳过当天已处理或结果不确定的消息: 好友10 #1
2026-12-27 20:00:25,567 INFO [account4] 执行结束: 成功 9，失败 1
2026-12-27 20:00:25,568 INFO [account4] 执行完成: failed
```

# 最近一次失败运行

- 时间（UTC）：2026-12-21 00:27
- 触发方式：schedule
- 运行号：#232
- 链接：https://github.com/LiHongYe-1788/douyin-auto-fire/actions/runs/50700636772


## 各账号 run.log 末尾（好友名已脱敏）

### artifacts/account1/run.log
```
2026-12-21 00:25:07,629 INFO [account1] 开始执行任务
2026-12-21 00:25:07,635 INFO [account1] 今日（2026-12-21）已全部完成，本次触发跳过
2026-12-21 00:25:07,635 INFO [account1] 执行完成: success
```

### artifacts/account2/run.log
```
2026-12-21 00:25:07,635 INFO [account2] 开始执行任务
2026-12-21 00:25:07,636 INFO [account2] 今日（2026-12-21）已全部完成，本次触发跳过
2026-12-21 00:25:07,637 INFO [account2] 执行完成: success
```

### artifacts/account3/run.log
```
2026-12-21 00:25:07,637 INFO [account3] 开始执行任务
2026-12-21 00:25:07,637 INFO [account3] 今日（2026-12-21）已全部完成，本次触发跳过
2026-12-21 00:25:07,638 INFO [account3] 执行完成: success
```

### artifacts/account4/run.log
```
2026-12-21 00:25:07,638 INFO [account4] 开始执行任务
2026-12-21 00:25:16,761 INFO [account4] 检测到好友搜索框: selector=input[placeholder*="搜索"], 第 1 次尝试
2026-12-21 00:25:19,774 INFO [account4] 处理好友: 好友01
2026-12-21 00:26:24,751 ERROR [account4] 好友处理失败: 好友01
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
2026-12-21 00:26:32,367 INFO [account4] 处理好友: 好友02
2026-12-21 00:26:35,622 INFO [account4] 跳过当天已处理或结果不确定的消息: 好友02 #1
2026-12-21 00:26:42,028 INFO [account4] 处理好友: 好友03
2026-12-21 00:26:45,304 INFO [account4] 跳过当天已处理或结果不确定的消息: 好友03 #1
2026-12-21 00:26:48,859 INFO [account4] 处理好友: 好友04
2026-12-21 00:26:51,991 INFO [account4] 跳过当天已处理或结果不确定的消息: 好友04 #1
2026-12-21 00:26:58,562 INFO [account4] 处理好友: 好友05
2026-12-21 00:27:01,749 INFO [account4] 跳过当天已处理或结果不确定的消息: 好友05 #1
2026-12-21 00:27:07,699 INFO [account4] 处理好友: 好友06
2026-12-21 00:27:10,874 INFO [account4] 跳过当天已处理或结果不确定的消息: 好友06 #1
2026-12-21 00:27:16,124 INFO [account4] 处理好友: 好友07
2026-12-21 00:27:19,261 INFO [account4] 跳过当天已处理或结果不确定的消息: 好友07 #1
2026-12-21 00:27:23,376 INFO [account4] 处理好友: 好友08
2026-12-21 00:27:26,500 INFO [account4] 跳过当天已处理或结果不确定的消息: 好友08 #1
2026-12-21 00:27:29,726 INFO [account4] 处理好友: 好友09
2026-12-21 00:27:32,852 INFO [account4] 跳过当天已处理或结果不确定的消息: 好友09 #1
2026-12-21 00:27:36,407 INFO [account4] 处理好友: 好友10
2026-12-21 00:27:39,563 INFO [account4] 跳过当天已处理或结果不确定的消息: 好友10 #1
2026-12-21 00:27:39,730 INFO [account4] 执行结束: 成功 9，失败 1
2026-12-21 00:27:39,731 INFO [account4] 执行完成: failed
```

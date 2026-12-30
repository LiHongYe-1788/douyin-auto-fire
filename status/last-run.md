# 最近一次失败运行

- 时间（UTC）：2026-12-30 16:14
- 触发方式：workflow_dispatch
- 运行号：#308
- 链接：https://github.com/LiHongYe-1788/douyin-auto-fire/actions/runs/52787508448


## 各账号 run.log 末尾（好友名已脱敏）

### artifacts/account1/run.log
```
2026-12-30 16:05:40,233 INFO [account1] 开始执行任务
2026-12-30 16:05:49,356 INFO [account1] 检测到好友搜索框: selector=input[placeholder*="搜索"], 第 1 次尝试
2026-12-30 16:05:52,445 INFO [account1] 处理好友: 好友01
2026-12-30 16:06:18,729 INFO [account1] 处理好友: 好友02
2026-12-30 16:06:44,439 INFO [account1] 处理好友: 好友03
2026-12-30 16:07:03,406 INFO [account1] 执行结束: 成功 3，失败 0
2026-12-30 16:07:03,407 INFO [account1] 执行完成: success
```

### artifacts/account2/run.log
```
2026-12-30 16:07:03,407 INFO [account2] 开始执行任务
2026-12-30 16:07:11,300 INFO [account2] 检测到好友搜索框: selector=input[placeholder*="搜索"], 第 1 次尝试
2026-12-30 16:07:14,313 INFO [account2] 处理好友: 好友01
2026-12-30 16:07:33,282 INFO [account2] 执行结束: 成功 1，失败 0
2026-12-30 16:07:33,283 INFO [account2] 执行完成: success
```

### artifacts/account3/run.log
```
2026-12-30 16:07:33,283 INFO [account3] 开始执行任务
2026-12-30 16:07:43,347 INFO [account3] 检测到好友搜索框: selector=input[placeholder*="搜索"], 第 1 次尝试
2026-12-30 16:07:46,358 INFO [account3] 处理好友: 好友01
2026-12-30 16:08:12,556 INFO [account3] 处理好友: 好友02
2026-12-30 16:08:39,263 INFO [account3] 处理好友: 好友03
2026-12-30 16:08:58,418 INFO [account3] 执行结束: 成功 3，失败 0
2026-12-30 16:08:58,422 INFO [account3] 执行完成: success
```

### artifacts/account4/run.log
```
  File "/opt/hostedtoolcache/Python/3.11.18/x64/lib/python3.11/site-packages/playwright/_impl/frame.py", line 575, in click
    return await self._channel.click(
           ^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/opt/hostedtoolcache/Python/3.11.18/x64/lib/python3.11/site-packages/playwright/_impl/channel_owner.py", line 394, in finish
    raise e from None
  File "/opt/hostedtoolcache/Python/3.11.18/x64/lib/python3.11/site-packages/playwright/_impl/channel_owner.py", line 353, in finish
    result = await zone.run_async(lambda: awaitable)
             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/opt/hostedtoolcache/Python/3.11.18/x64/lib/python3.11/site-packages/playwright/_impl/utils/zones.py", line 58, in run_async
    return await func()
           ^^^^^^^^^^^^
playwright._impl._errors.Error: Locator.click: Element is not visible
Call log:
  - waiting for locator("[data-e2e=\"conversation-item\"]").filter(has_text="好友01").first
    - locator resolved to <div data-e2e="conversation-item" class="conversationConversationItemwrapper">…</div>
  - attempting click action
    - scrolling into view if needed

2026-12-30 16:10:03,911 INFO [account4] 处理好友: 好友02
2026-12-30 16:10:52,486 ERROR [account4] 好友处理失败: 好友02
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
2026-12-30 16:10:58,223 INFO [account4] 处理好友: 好友03
2026-12-30 16:11:35,722 INFO [account4] 处理好友: 好友04
2026-12-30 16:12:00,310 INFO [account4] 处理好友: 好友05
2026-12-30 16:12:25,777 INFO [account4] 处理好友: 好友06
2026-12-30 16:12:47,180 INFO [account4] 处理好友: 好友07
2026-12-30 16:13:13,318 INFO [account4] 处理好友: 好友08
2026-12-30 16:13:35,730 INFO [account4] 处理好友: 好友09
2026-12-30 16:13:59,809 INFO [account4] 处理好友: 好友10
2026-12-30 16:14:18,178 INFO [account4] 执行结束: 成功 8，失败 2
2026-12-30 16:14:18,179 INFO [account4] 执行完成: failed
```

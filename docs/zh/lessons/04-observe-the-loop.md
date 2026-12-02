# 观察完整的循环

在未修改的页面上再次运行监视器。这次有了上一次截图：运行器把它和新截图并排放进一张图片，智能体（agent）比较这两次截图，并判定为 `unchanged`。

## 工作原理 { #how-it-works }

`watch.py` 中的 `execute()` 很短，它的核心操作只是一次调用：

```python title="watch.py（节选）"
await session.send_and_wait(prompt, timeout=args.timeout)
```

`send_and_wait` 发送你的提示词，并在智能体的回合结束时返回。在这期间，由 SDK 运行这个循环：模型请求一次工具调用，你的钩子和权限处理程序检查这次调用，工具运行，结果返回给模型，如此反复，直到 `finish_run` 成功。这次调用前后的代码负责检查登录、报告成本、清理并发布结果。它从不用脚本控制浏览过程。

智能体保存 `after.png` 后，运行器把它和上一次截图拼接成 `comparison.png`：左边是上一次截图，右边是新截图，上方分别标有 **Before (previous capture)** 和 **After (current capture)**。智能体只查看这一张图片。下面是我们录制的未变化运行中它收到的图片：

![我们录制的未变化运行中智能体查看的 comparison.png：深色横条上，左边标有 Before (previous capture)，右边标有 After (current capture)，下方是两张相同的 Orbit 演示页面截图，价格为 $19 / month，发射标记为蓝色。](../assets/workshop/04-comparison.webp){ width="982" loading="lazy" }

!!! question "为什么用一张图片，而不是两张？"

    有些视觉模型每个提示词只接受一张图片。一张同时包含两次截图的图片适用于你的账号列出的所有视觉模型，图上的标签也会告诉模型哪边是哪次截图。

## 构建 { #build }

**你将看到的内容。**

![第二次运行的终端跟踪输出，带有四个编号框：1 view comparison.png，2 Outcome: unchanged，3 AI credits 行，4 会话日志路径。](../assets/workshop/04-build-map.webp){ width="940" loading="lazy" }

- ❶ **一次 `view` 调用**：`comparison.png`，上一次截图和新截图并排显示。
- ❷ **`Outcome: unchanged`**：`finish_run` 暂存结果之后，由运行器发布。
- ❸ **AI credits（AI 积分）**：每次运行都会发起模型请求，结果为未变化的运行也一样。
- ❹ **会话日志**：运行时自己对这一回合的记录。

本课不需要编写代码。编号标出了生成每个部分的代码行：

```text title="watch.py（节选）" hl_lines="1 2 3"
# ❶
On a first run, view the saved current PNG. Otherwise view comparison_screenshot once: after
your capture, the runner places the previous capture (left) beside the current one (right).
```

```python title="watch.py（节选）" hl_lines="1 2 4 5 7 8 9"
# ❸
print(credits_line(start, await credits_used(session), run.max_ai_credits))
...
# ❹
print(f"Session journal: {journal}")
...
# ❷
result, report = run.publish()
print(f"Outcome: {result.status}")
```

守卫会强制执行这条规则：这里 `view` 只能打开 `comparison.png`，每次截图只能查看一次；在模型查看它之前，`finish_run` 都会失败。图中的 `[blocked] view` 一行就是这条规则在起作用：模型先请求了另一个文件，守卫指明要查看 `comparison.png`。

### 1. 再运行一次 { #1-run-it-again }

!!! question "为什么什么都不改就运行？"

    在相信一次判定为变化的运行之前，先用一次未变化的运行来检验比较是否可靠。智能体必须在同一页面的两次截图之间找不到有意义的差异，并忽略渲染噪声。

运行与第 03 课相同的命令：

```sh
python starter.py http://127.0.0.1:8000/
```

预期会看到 `Outcome: unchanged`，并且没有 `Report:` 行。每次成功的运行都会成为下一次的基线。

### 2. 阅读日志 { #2-read-the-journal }

!!! question "为什么要阅读日志？"

    跟踪输出显示守卫批准了什么。日志则显示整个回合：模型请求了什么、你的处理程序做了什么决定，以及每次模型调用花费了多少。

打开本次运行输出的 `Session journal:` 文件。每一行是一个事件，按发生顺序排列：

| 事件 | 记录内容 |
| --- | --- |
| `user.message` | 你的提示词：目标和运行上下文。 |
| `assistant.message` | 每一次模型响应，包括它请求的工具调用。 |
| `hook.start`、`hook.end` | 你的钩子对每次调用的检查。 |
| `permission.requested`、`permission.completed` | 你的权限处理程序做出的决定。 |
| `tool.execution_start`、`tool.execution_complete` | 每次工具调用及其结果。 |
| `external_tool.requested`、`external_tool.completed` | `finish_run`，它在监视器自己的进程中运行。 |
| `session.usage_record` | 每次模型调用的用量。 |

AI credits 行来自会话的用量指标 `session.rpc.usage.get_metrics()`，2.0.4 源码把这个 API 组标记为实验性。在我们录制的运行中，使用 `claude-haiku-4.5` 时一次运行大约花费 2 个 AI credits，使用 `gpt-5.6-luna` 时大约花费 0.25 个。

**赶上进度：**运行 `python checkpoints/restore.py 03`，然后运行两次 `python starter.py http://127.0.0.1:8000/`。

## 试一试 { #try-one }

- **开始第二份历史。**加上 `--output .webwatch/fresh-demo`：这次运行又会成为基线，而第一份历史保持不变。
- **运行参考实现。**`python watch.py http://127.0.0.1:8000/` 使用同一份历史，行为也相同。

[下一课：修改文字和图片](05-change-the-page.md)。

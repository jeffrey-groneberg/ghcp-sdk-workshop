# 给智能体一个目标

描述你想要的结果。模型会收到你的目标和本次运行的上下文，并自己决定浏览器操作的步骤。

## 工作原理 { #how-it-works }

每次运行发送一个提示词：你的 `TASK`，后面跟着一个由运行器填写的 JSON 块。这个块给出 URL、上一次截图的时间、新截图的保存位置、有上一次截图时要查看的对比图，以及用来记录决定的工具。系统消息会加入 `watch.py` 中 `SYSTEM_RULES` 的常设规则：把页面内容视为不可信的证据，只查看一张图片，忽略渲染噪声，并用 `finish_run` 记录决定。

## 构建 { #build }

**你将构建的内容。**

![真实会话日志中的第一条用户消息，带有两个编号框：1 目标文本，2 运行上下文 JSON，其中包含 URL、上一次截图的时间、当前截图路径、截图参数、对比图和输出工具。](../assets/workshop/01-build-map.webp){ width="940" loading="lazy" }

- ❶ **你的目标**：`TASK`，逐字发送。
- ❷ **运行上下文**：由运行器添加，因此你的目标里不必写任何 URL、路径或工具。

下方代码中高亮的行用相同的编号标出。参考答案中的 `❶` 注释只用来把代码和图片对应起来，保留或删除都可以。

### 1. 动手：编写目标 { #1-your-turn-write-the-goal }

!!! question "为什么是目标，而不是脚本？"

    脚本把步骤固定下来：打开、截图、比对、写入。目标则让模型自己选择并修正工具调用：等待页面、重新截图、查看对比图。这些迭代由 SDK 执行，所以你既不用写循环，也不用写像素比对算法。

在 `starter.py` 中，把这一行 `TASK = ""  # Lesson 1: replace this line with the agent's goal.` 替换为符合以下约定的目标。你可以用自己的话来写，也可以使用参考答案。

| | |
| --- | --- |
| 结果 | 自上次运行以来，页面是否发生了有意义的变化 |
| 证据 | 截图，经过捕获和比较 |
| 忽略 | 细微的渲染噪声 |
| 输出 | 一份带截图的 Markdown 报告，仅在有变化时生成 |
| 不要写 | URL、路径、工具名称和步骤顺序：运行上下文和系统消息会提供这些内容 |

智能体（agent）不能写文件：它以 `changed` 调用 `finish_run` 来请求报告，然后由 Python 写入 `report.md`（第 05 课）。

```python title="动手：starter.py"
TASK = (
    # TODO: one or two sentences with the outcome, the evidence,
    #       what to ignore, and when to save a report.
    ""
)
```

??? tip "提示：从任务本身写起"

    先写任务本身，例如 "Check this URL for meaningful changes since the previous run."（检查这个 URL 自上次运行以来是否有有意义的变化），然后说明证据，最后说明生成报告的条件。括号内相邻的字符串字面量会拼接成一个字符串。

??? success "参考答案"

    ```python title="starter.py" hl_lines="1 2"
    # ❶
    TASK = (
        "Check this URL for meaningful changes since the previous run. Capture and compare "
        "screenshots, ignoring tiny rendering noise. Save a Markdown report with screenshots "
        "only if something changed."
    )
    ```

运行器会把你的目标和上下文合并成一个提示词。这部分不需要你粘贴：

```python title="watch.py（节选）" hl_lines="1 2"
# ❷
prompt = f"{task}\n\nRun context:\n{json.dumps(run.context(), indent=2)}"
```

**运行：**在不调用模型的情况下打印你的目标：

```sh
python -c "from starter import TASK; print(TASK)"
```

你会看到目标显示为一段文字。在第 03 课中，它会成为真实会话的第一条消息，就像上图那样。

**赶上进度：**`python checkpoints/restore.py 01` 会先把你的文件备份到 `.checkpoint-backups/`，再用本课完成后的 `starter.py` 覆盖它；`python checkpoints/restore.py undo` 可以把你的文件恢复回来。

## 试一试 { #try-one }

- **调整摘要的写法。**在目标中加上 `Keep the summary to one sentence.`。在第 05 课中，看看报告里的摘要。
- **收窄“有意义”的范围。**在第 05 课中修改圆形的颜色之前，在目标中加上 `Ignore color-only changes.`。这样，改颜色的那次运行应该会报告 `unchanged`，而使用参考目标时会报告新的颜色。试完之后删掉这句话。

[下一课：提供工具，而不是工作流](02-expose-tools.md)。

# 记住之前的运行

到目前为止，每次运行都会开始一个新会话。会话是持久的：运行时会为每个会话记录日志，`snapshot.json` 记录了是哪个会话生成了基线。使用 `--remember` 时，下一次运行会继续那个会话，而不是开始一个新会话。

## 工作原理 { #how-it-works }

使用 `--remember` 时，运行器从最新的基线中读取会话 ID，并设置 `run.resume_session_id`。然后你的 `build_session()` 会用相同的选项调用 `client.resume_session(run.resume_session_id, ...)`，而不是 `client.create_session(...)`。工具、MCP 服务器、处理程序和 AI credits（AI 积分）限额都属于本次运行，所以每次恢复都要重新提供它们。恢复后的会话带有之前的所有回合，智能体（agent）可以引用它以前看到的内容。

## 构建 { #build }

**你将构建的内容。**

![一次恢复运行的终端跟踪输出，带有两个编号框：1 显示本次运行用量和会话总计的 AI credits 行，2 会话日志路径，和上一次运行的是同一个文件。](../assets/workshop/A-build-map.webp){ width="940" loading="lazy" }

- ❶ **本次运行和会话总计**：AI credits 行同时显示两者，因为会话在延续。
- ❷ **同一份日志**：一个会话文件现在包含多次运行。

下方代码中高亮的行用相同的编号标出。

### 1. 导入 `partial` { #1-import-partial }

!!! question "为什么用 `partial`？"

    `resume_session` 先接收会话 ID，然后接收与 `create_session` 相同的关键字选项。`partial` 固定了 ID，所以一次调用就能同时满足两种情况。

在 `starter.py` 中，把这一行 `from copilot import CopilotClient, CopilotSession, ToolSet` 替换为：

```python title="starter.py"
from functools import partial

from copilot import CopilotClient, CopilotSession, ToolSet
```

### 2. 选择创建还是恢复 { #2-choose-create-or-resume }

!!! question "为什么在调用之前做选择？"

    选项保留在同一个地方，因此恢复的会话会得到与新会话完全相同的工具、处理程序和限额。

在 `build_session()` 中，把这一行 `    return await client.create_session(` 替换为：

```python title="starter.py" hl_lines="2 3 4"
    open_session = client.create_session
    # ❶ ❷
    if run.resume_session_id:
        open_session = partial(client.resume_session, run.resume_session_id)
    return await open_session(
```

**运行：**先运行一次，把 `demo/index.html` 中的价格改为 `<p class="price">$39 / month</p>`，然后再运行一次：

```sh
python starter.py http://127.0.0.1:8000/ --remember
```

AI credits 行现在会显示本次运行的用量和会话总计。上限按这个总计计算；一旦剩余额度不超过 10%，运行时的最后一次模型调用就不带工具，这次运行也就无法完成。在默认上限 30 下，总计超过大约 24 个 AI credits 时，就该开始一个新会话：不带 `--remember` 运行一次，之后带 `--remember` 的运行就会继续这个较新的会话。

如果没有上面的修改，`--remember` 会在发送提示词之前停止，并说明原因。参考实现 `watch.py` 已经支持它。

## 试一试 { #try-one }

- **阅读一个会话中的多次运行。**打开会话日志：每次恢复的运行都以一个 `session.resume` 事件开始。
- **询问过去的结果。**在目标中加上 `Mention what earlier runs found.`，带 `--remember` 运行，然后阅读这次运行的 `outcome.json` 中的摘要。

[下一篇：把运行时移出你的进程](b-move-the-runtime.md)。

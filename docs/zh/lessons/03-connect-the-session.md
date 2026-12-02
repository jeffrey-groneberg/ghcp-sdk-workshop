# 连接 SDK 会话

把你的目标、工具、浏览器服务器和守卫连接到一个会话中，然后第一次运行你的监视器。这次运行会记录一个基线。

## 工作原理 { #how-it-works }

SDK 2.0 把相关的会话选项归为一组，例如 `tools`、`mcp` 和 `permissions`。你的会话设置九个选项：

| 选项 | 值 | 作用 |
| --- | --- | --- |
| `model` | `model` | 通过 `--model` 选择的模型（默认为 `claude-haiku-4.5`）。 |
| `inference` | `{"allow_multiple_tool_calls": False}` | 要求模型每次响应只请求一个工具调用。 |
| `working_directory` | `str(run.directory)` | 本次运行的文件夹，截图会保存在这里。 |
| `system_message` | `{"mode": "append", "content": SYSTEM_RULES}` | 把常设规则追加到 SDK 的系统提示词中。 |
| `tools` | `available_tools`、`definitions` | 第 02 课中的允许列表，以及你的应用中 `finish_run` 的定义。 |
| `mcp` | `{"servers": {"web": ...}}` | 为这个会话启动已安装的 Playwright MCP 服务器。 |
| `permissions` | `{"on_request": guard.permission}` | 在本次运行的范围内决定每一个权限请求。 |
| `hooks` | `{"handlers": guard.hooks()}` | 在每次工具调用运行之前检查它，并记录它产生的结果。 |
| `execution` | `{"limits": {"max_ai_credits": ...}}` | 限制这个会话可以使用的 AI credits（AI 积分）。 |

SDK 的默认系统提示词要求模型把相互独立的工具调用放在同一次响应中批量发出。而这个监视器的步骤彼此依赖：先打开页面，再截图，然后查看图片。所以 `inference` 要求模型一次只发一个调用。这只是给模型提供方的提示，不是保证，守卫仍然会检查每一次调用。

`watch.py` 每次运行都会创建一次客户端：

```python title="watch.py（节选）"
return CopilotClient(
    mode="empty",
    runtime=RuntimeConnection.for_default(base_directory=str(copilot_home(output))),
)
```

SDK 2.0 没有默认模式。`mode="empty"` 只启用每个会话明确选用的功能，不继承技能、文件钩子或跨会话记忆。它需要自己的存储，因此会话日志写入 `.webwatch/copilot-home`，而不是你个人的 `~/.copilot`。`.webwatch` 是监视器的输出文件夹，这个名字是本工作坊自己选的（取自 webpage watcher，即网页监视器），不是 SDK 的约定：它是 `watch.py` 中 `--output` 的默认值。监视器会在你运行它的文件夹中创建它，在本工作坊中就是仓库根目录，Git 会忽略它。第 05 课的运行文件夹也放在这里。

`RuntimeConnection.for_default` 把运行时加载到监视器自己的 Python 进程中，这是 2.0 的默认方式。没有 `github` 选项时，运行时按照它的[凭据顺序](../getting-ready.md#check-your-sign-in)登录；代表许多用户工作的服务则应改为传入 `github={"token": ...}`。

## 构建 { #build }

**你将构建的内容。**

![第一次运行的终端跟踪输出，带有四个编号框：1 Playwright 的导航和截图行，2 view after.png，3 finish_run，4 AI credits 行。](../assets/workshop/03-build-map.webp){ width="940" loading="lazy" }

- ❶ **浏览器步骤**：由 `mcp` 启动的服务器提供的 Playwright MCP 工具：打开页面，然后保存 `after.png`。
- ❷ **`view after.png`**：通过 `tools` 允许的内置工具，把新截图展示给模型。
- ❸ **`finish_run`**：你的应用的工具，通过 `tools` 定义。一次成功的调用会结束这一回合。
- ❹ **AI credits**：本次运行的用量，以及 `execution` 设定的上限。

守卫的工具调用前钩子（`hooks`）在批准调用之后打印每一行 `[tool]`。下方参考答案中高亮的行用相同的编号标出；骨架代码中的 `TODO` 编号是另一套序号。

### 1. 动手：编写 `build_session()` { #1-your-turn-write-build_session }

!!! question "为什么由应用而不是模型来决定权限？"

    模型只能请求操作。你的钩子会在每次工具调用运行之前和之后看到它；运行时在读取文件、运行 MCP 工具或自定义工具之前，都会询问你的 `permissions` 处理程序。守卫一次只批准一个请求，并且只批准指定的 URL 和截图路径，而不是一律批准。

在 `starter.py` 中，把整个 `build_session()` 函数（从 `async def build_session(` 到它的 `raise NotImplementedError` 那一行）替换为符合以下约定的函数：

| | |
| --- | --- |
| 返回值 | 带有上述九个选项的 `await client.create_session(...)` |
| `tools` | `{"available_tools": allowed_tools(), "definitions": [run.finish_tool()]}` |
| `mcp` | 一个名为 `web` 的服务器：`run.mcp_server()` |
| `permissions` | 把 `guard.permission` 作为 `on_request` 处理程序 |
| `hooks` | 把 `guard.hooks()` 作为 `handlers` |
| `execution` | 一个 `limits` 条目，其中 `max_ai_credits` 设为 `run.max_ai_credits` |

```python title="动手：starter.py"
async def build_session(
    client: CopilotClient, run: RunContext, guard: ToolGuard, model: str
) -> CopilotSession:
    return await client.create_session(
        model=model,
        inference={"allow_multiple_tool_calls": False},
        working_directory=str(run.directory),
        system_message={"mode": "append", "content": SYSTEM_RULES},
        # TODO 1: tools: your allow-list, and run.finish_tool() as a definition
        # TODO 2: mcp: one server named "web" from run.mcp_server()
        # TODO 3: permissions and hooks from the guard
        # TODO 4: execution: limit the session to run.max_ai_credits
    )
```

??? tip "提示：分组选项的结构"

    每个选项都是一个按角色设键的字典：`permissions={"on_request": ...}`、`hooks={"handlers": ...}`、`execution={"limits": {"max_ai_credits": ...}}`。SDK 1.x 的扁平选项（例如 `available_tools=`）会直接以 `TypeError` 报错。

??? success "参考答案"

    ```python title="starter.py" hl_lines="9 10 11 12 15 16"
    async def build_session(
        client: CopilotClient, run: RunContext, guard: ToolGuard, model: str
    ) -> CopilotSession:
        return await client.create_session(
            model=model,
            inference={"allow_multiple_tool_calls": False},
            working_directory=str(run.directory),
            system_message={"mode": "append", "content": SYSTEM_RULES},
            # ❷ ❸
            tools={"available_tools": allowed_tools(), "definitions": [run.finish_tool()]},
            # ❶
            mcp={"servers": {"web": run.mcp_server()}},
            permissions={"on_request": guard.permission},
            hooks={"handlers": guard.hooks()},
            # ❹
            execution={"limits": {"max_ai_credits": run.max_ai_credits}},
        )
    ```

每个新选项连接的内容：

- **`tools`**：`run.finish_tool()` 是一个带 Pydantic 模式的小型 `@define_tool` 函数，字段为 `status`、`summary` 和 `changes`。它是一个**终止工具**（`is_terminal=True`）：成功的调用会结束智能体（agent）的这一回合，失败的调用会返回错误，让模型自行纠正。它从不浏览，也从不比较；这些决定属于智能体。
- **`mcp`**：`run.mcp_server()` 通过 stdio 配置已安装的官方 `@playwright/mcp` 服务器。它在运行文件夹中用仓库里签入的浏览器配置启动 Node，并且不向它传递任何 GitHub 凭据。
- **`permissions`** 和 **`hooks`**：守卫只允许指定的 URL 和截图路径，拒绝无关的文件和操作，并在模型查看新截图之前拒绝 `finish_run`。
- **`execution`**：AI credits 上限，在 SDK 2.0.4 中标记为 **Experimental**，源码说明为 "Limits applied to this session's current accounting window"（作用于该会话当前计费窗口的限制）。它是一个软上限：每次模型调用之后检查用量，一旦剩余 10% 或更少，运行时就会在不带工具的情况下发起最后一次模型调用。这时监视器无法调用 `finish_run`，也不会发布任何内容。这个上限有一个最低值："The value must be at least 30 and greater than the AI Credits the session has already used; a lower value is rejected."（该值必须至少为 30，并且大于会话已经使用的 AI Credits；更低的值会被拒绝。）默认的 `--max-credits 30` 就是这个最低值。

**运行：**让 `npm run demo` 在它的终端中保持运行（如果那个终端已经关掉了，就在仓库根目录中重新运行 `npm run demo`），然后在第二个终端中执行：

```sh
python starter.py http://127.0.0.1:8000/
```

用的是 GitHub CLI 备用方案登录？请在每条 `python` 命令前加上 `env -u GITHUB_TOKEN -u GH_TOKEN`；在 Windows 上，则改为在运行监视器的窗口中[移除这两个变量](../local-setup.md)。

第一次运行会捕获并检查页面，然后记录一个**基线**：输出的最后是 `Outcome: baseline` 和本次运行的 `Artifacts:` 文件夹。这次不会生成报告，因为还没有可比较的内容。如果之前已经有运行记录过基线，例如你运行过 `watch.py`，或者这是你第二次做这节课，你会看到 `Outcome: unchanged`，这也没有问题。你的跟踪输出和上图类似；调用顺序、是否重试以及成本都由模型决定。一次运行需要 15 到 30 秒。

`[blocked]` 行是守卫在解释一个无效请求，例如在截图被查看之前就调用 `finish_run`。模型会读取原因并自行纠正。

**赶上进度：**`python checkpoints/restore.py 03` 会先把你的文件备份到 `.checkpoint-backups/`，再用本课完成后的 `starter.py` 覆盖它；`python checkpoints/restore.py undo` 可以把你的文件恢复回来。

## 试一试 { #try-one }

- **低于最低值。**使用 `--max-credits 29` 运行。运行时会在发送任何提示词之前拒绝这个会话：先输出两段 SDK 的 traceback，最后以 `Error: ...` 和 `Minimum session limit is 30 AI credits.` 结束。
- **找到你的提示词。**打开本次运行打印出的 `Session journal:` 文件。其中的 `user.message` 事件包含你的目标，以及第 01 课中介绍的运行上下文。

[下一课：观察完整的循环](04-observe-the-loop.md)。

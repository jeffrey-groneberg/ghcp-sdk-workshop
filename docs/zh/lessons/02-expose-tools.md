# 提供工具，而不是工作流

只给智能体（agent）完成任务所需的能力：来自 Playwright MCP 的四个浏览器工具、运行时内置的 `view`，以及你的应用提供的 `finish_run`。除此之外，对它来说什么都不存在：没有 shell，没有文件编辑，也没有网页抓取。

![六个工具通过允许列表：四个 Playwright MCP 浏览器工具、内置的 view 和应用的 finish_run。shell 命令、文件编辑和其他 URL 都被挡在外面。守卫会检查每一次通过的调用。](../assets/diagrams/tool-boundary.webp){ width="960" height="540" loading="lazy" }

*由 MAI 生成的示意图。[查看原图](../assets/diagrams/tool-boundary.webp)。*

## 工作原理 { #how-it-works }

SDK 区分三类工具：运行时内置工具（例如 `view`）、来自 MCP 服务器的工具，以及你的应用定义的工具。`ToolSet` 为每个工具标明来源：`add_builtin("view")`、`add_custom("finish_run")` 和 `add_mcp("web-browser_navigate")`，其中 `web` 是你的会话给 Playwright MCP 服务器起的名称。`workshop_support.py` 中的 `MCP_TOOLS` 列出了这四个浏览器工具，服务器本身也只启用这四个工具。

在 SDK 2.0 中，处于 `mode="empty"` 的客户端会拒绝创建没有允许列表的会话，因此环境中现成的 shell、文件编辑或网络工具都不会混进来。

`browser_snapshot` 返回的是无障碍快照，**不是图片**。MCP 配置还关闭了内联截图图片，因此模型只能通过 `view` 看到像素：第一次运行时是新截图，之后是一张把上一次截图和本次截图拼在一起的图片（第 04 课）。它还关闭了被访问的页面可能通过实验性的 WebMCP 浏览器 API 注册的工具。

!!! question "为什么服务器叫 `web`，而不是 `playwright`？"

    在 SDK 2.0.4 中，运行时会特殊处理名称恰好为 `playwright-browser_take_screenshot` 的工具：即使关闭了内联图片，它也会把保存的 PNG 附加到模型的输入中。这会绕过 `view`，给模型多发一张图片。把服务器命名为 `web`，`view` 就仍然是像素到达模型的唯一途径。

## 构建 { #build }

**你将构建的内容。**

![允许列表检查的终端输出，带有三个编号框：1 builtin:view，2 custom:finish_run，3 四个 mcp:web 浏览器工具。](../assets/workshop/02-build-map.webp){ width="940" loading="lazy" }

- ❶ **`builtin:view`**：让模型看到已保存的截图。
- ❷ **`custom:finish_run`**：你的应用中用来记录决定的工具。
- ❸ **四个 Playwright 工具**：打开页面、读取页面结构、等待，以及保存整页 PNG。

下方参考答案中高亮的行用相同的编号标出；骨架代码中的 `TODO` 编号是另一套序号。

### 1. 动手：编写允许列表 { #1-your-turn-write-the-allow-list }

!!! question "为什么用允许列表，而不是开放所有工具？"

    你没有加入的每个工具，都是模型无法执行的操作，无论网页让它做什么。范围窄的工具还能让跟踪输出保持易读：每一行都是一个你可以检查的决定。

在 `starter.py` 中，把整个 `allowed_tools()` 函数（从 `def allowed_tools() -> ToolSet:` 到它的 `raise NotImplementedError` 那一行）替换为符合以下约定的函数：

| 能力 | 提供方 | 用途 |
| --- | --- | --- |
| `view` | 运行时内置工具 | 把像素交给模型：第一次运行时是 `after.png`，之后是并排显示两次截图的 `comparison.png`。 |
| `finish_run` | 你的应用（`workshop_support.py`） | 暂存决定和观察结果，以便安全地写入本地。 |
| `browser_navigate`、`browser_snapshot`、`browser_wait_for` | Playwright MCP | 打开页面、读取页面结构，并在需要时等待。 |
| `browser_take_screenshot` | Playwright MCP | 保存整页 PNG。 |

```python title="动手：starter.py"
def allowed_tools() -> ToolSet:
    allowed = ToolSet()
    # TODO 1: add the built-in "view" tool and the custom "finish_run" tool.
    # TODO 2: for each name in MCP_TOOLS, add the MCP tool f"web-{name}".
    return allowed
```

??? tip "提示：链式调用"

    `add_builtin`、`add_custom` 和 `add_mcp` 都返回 `ToolSet`，所以可以链式调用：`ToolSet().add_builtin("view").add_custom("finish_run")`。

??? success "参考答案"

    ```python title="starter.py" hl_lines="2 3 4 5 6"
    def allowed_tools() -> ToolSet:
        # ❶ ❷
        allowed = ToolSet().add_builtin("view").add_custom("finish_run")
        # ❸
        for name in MCP_TOOLS:
            allowed.add_mcp(f"web-{name}")
        return allowed
    ```

**运行：**在不调用模型的情况下列出你的允许列表：

```sh
python -c "from starter import allowed_tools; print(*allowed_tools().to_list(), sep='\n')"
```

你会看到图中那六个带来源前缀的名称，没有通配符，也没有 shell 访问。

**赶上进度：**`python checkpoints/restore.py 02` 会先把你的文件备份到 `.checkpoint-backups/`，再用本课完成后的 `starter.py` 覆盖它；`python checkpoints/restore.py undo` 可以把你的文件恢复回来。

## 试一试 { #try-one }

- **拿走它的眼睛。**删除 `.add_builtin("view")` 并运行检查：只剩五行。这个智能体能截取页面，却永远看不到它；而在新截图被查看之前，守卫会拒绝 `finish_run`。试完之后把它加回去。
- **看看你没有选的工具。**把 `MCP_TOOLS` 和 [Playwright MCP README 中的工具](https://github.com/microsoft/playwright-mcp/blob/v0.0.86/README.md)比较一下：你只选用了其中四个。

[下一课：连接 SDK 会话](03-connect-the-session.md)。

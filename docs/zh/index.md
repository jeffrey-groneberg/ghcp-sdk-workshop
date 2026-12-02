# 构建一个自主网页监视器

给智能体（agent）一个目标，然后放手让它工作。它用官方的 Playwright MCP 服务器打开页面，用内置的 `view` 工具检查截图。当它发现有意义的变化时，你的代码会写一份附带证据的 Markdown 报告。你将用 Python 和 Microsoft Copilot SDK 2.0（原 GitHub Copilot SDK）在 60 分钟内构建它。

先**[设置你的 Codespace](getting-ready.md)**，然后跟着下面的课程学习。你只在一个文件 `starter.py` 中写代码：目标、工具和会话。每个练习都有一份简短的约定和一份折叠起来的参考答案。`checkpoints/` 让你随时赶上进度；`watch.py` 是完成后的监视器。

<details open>
<summary>观看一次实际运行</summary>
<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/workshop/walkthrough-poster.webp">
  <img src="assets/workshop/walkthrough.gif" width="880" height="620" alt="终端回放：一次基线运行，在 demo/index.html 中修改价格，第二次运行报告 changed，以及附有修改前后截图的报告。" loading="lazy">
</picture>
<p>在 Codespace 中录制的真实运行，无声加速回放。</p>
</details>

| # | 课程 | 你会看到 | 你要编写 | 时长 |
| --- | --- | --- | --- | --- |
| 00 | [认识监视器](lessons/00-meet-the-watcher.md) | 演示页面和你的文件。 | 无需写代码 | 开始之前 |
| 01 | [给智能体一个目标](lessons/01-give-a-goal.md) | 模型收到的提示词。 | `TASK` | 10 分钟 |
| 02 | [提供工具，而不是工作流](lessons/02-expose-tools.md) | 六项能力，别无其他。 | `allowed_tools()` | 10 分钟 |
| 03 | [连接 SDK 会话](lessons/03-connect-the-session.md) | 你的第一次运行会记录一个基线。 | `build_session()` | 15 分钟 |
| 04 | [观察完整的循环](lessons/04-observe-the-loop.md) | 智能体在一张图片中比较两次截图。 | 无需写代码 | 10 分钟 |
| 05 | [修改文字和图片](lessons/05-change-the-page.md) | 一份附带证据的报告。 | 在 `demo/index.html` 中做两处修改 | 10 分钟 |
| 06 | [回顾边界](lessons/06-review-the-boundaries.md) | 谁负责什么，以及有哪些限制。 | 无需写代码 | 5 分钟 |

提前完成了？试试[进阶](extensions/a-remember-earlier-runs.md)内容：按 ID 恢复会话、把运行时移出你的进程、比较模型，或者[用沙箱限制智能体的 shell 命令](extensions/d-sandbox-commands.md)。

## 一次运行的过程 { #how-a-run-works }

![你的代码通过 send_and_wait 发送一个目标。在你的 Python 进程内，SDK 运行时在模型和工具之间循环：Playwright MCP 捕获页面，view 展示截图，finish_run 暂存决定。随后你的代码发布报告。](assets/diagrams/agent-loop.webp){ width="960" height="540" loading="lazy" }

*由 MAI 生成的示意图。[查看原图](assets/diagrams/agent-loop.webp) · [提示词与修订记录](assets/diagrams/provenance.json)。*

这是一个**智能体循环**：由智能体选择工具调用，并做出比较判断。你的应用负责提供能力、访问边界、成本上限和持久化的输出。

## SDK 2.0 在本实验中带来的变化 { #what-sdk-20-changes-in-this-lab }

| SDK 2.0 | 在哪里遇到 |
| --- | --- |
| 运行时默认运行在**你的 Python 进程内**。无需安装 GitHub Copilot CLI。 | [准备工作](getting-ready.md)、第 03 课、[进阶 B](extensions/b-move-the-runtime.md) |
| `mode="empty"` 必须显式选择，需要单独的存储目录，并且会拒绝没有工具允许列表的会话。 | 第 02 课和第 03 课 |
| 会话选项按**分组**组织：`tools`、`mcp`、`permissions`、`hooks`、`execution`。 | 第 03 课 |
| **终止工具**（`is_terminal=True`）在 `finish_run` 成功后立即结束智能体的这一回合。 | 第 03 课 |
| 每个会话的 **AI credits（AI 积分）上限**（`execution.limits`，实验性），以及 AI credits 用量报告（`session.rpc.usage`，实验性）。 | 第 03 课和第 04 课 |
| **持久会话**，可在彼此独立的多次运行之间按 ID 恢复。 | [进阶 A](extensions/a-remember-earlier-runs.md) |

[本地设置](local-setup.md) · [参考与故障排除](reference.md)

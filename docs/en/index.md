# Build an autonomous webpage watcher

Give an agent one goal and let it work. It opens a page with the official
Playwright MCP server and inspects screenshots with the built-in `view` tool.
When it finds a meaningful change, your code writes a Markdown report with the
evidence. You build it in Python with the Microsoft Copilot SDK 2.0 (formerly
GitHub Copilot SDK), in 60 minutes.

**[Set up your Codespace](getting-ready.md)**, then follow the lessons below.
You write code in one file, `starter.py`: the goal, the tools, and the
session. Each exercise has a short contract and a folded reference
solution. `checkpoints/` lets you catch up; `watch.py` is the finished watcher.

<details open>
<summary>See a run in action</summary>
<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/workshop/walkthrough-poster.webp">
  <img src="assets/workshop/walkthrough.gif" width="880" height="620" alt="Terminal replay: a baseline run, a price change in demo/index.html, a second run that reports changed, and the report with before and after screenshots." loading="lazy">
</picture>
<p>Silent replay of real runs recorded in a Codespace, sped up.</p>
</details>

| # | Lesson | What you see | You write | Time |
| --- | --- | --- | --- | --- |
| 00 | [Meet the watcher](lessons/00-meet-the-watcher.md) | The demo page and your files. | No code | Before you start |
| 01 | [Give the agent a goal](lessons/01-give-a-goal.md) | The prompt the model receives. | `TASK` | 10 min |
| 02 | [Expose tools, not a workflow](lessons/02-expose-tools.md) | Six capabilities and nothing else. | `allowed_tools()` | 10 min |
| 03 | [Connect the SDK session](lessons/03-connect-the-session.md) | Your first run records a baseline. | `build_session()` | 15 min |
| 04 | [Observe the complete loop](lessons/04-observe-the-loop.md) | The agent compares both captures in one image. | No code | 10 min |
| 05 | [Change text and image](lessons/05-change-the-page.md) | A report with the evidence. | Two edits in `demo/index.html` | 10 min |
| 06 | [Review the boundaries](lessons/06-review-the-boundaries.md) | Who does what, and the limits. | No code | 5 min |

Finished early? [Go further](extensions/a-remember-earlier-runs.md): resume a
session by ID, move the runtime out of your process, compare models, or
[sandbox an agent's shell commands](extensions/d-sandbox-commands.md).

## How a run works

![Your code sends one goal with send_and_wait. Inside your Python process, the SDK runtime loops between the model and the tools: Playwright MCP captures the page, view shows the screenshots, and finish_run stages the decision. Your code then publishes the report.](assets/diagrams/agent-loop.webp){ width="960" height="540" loading="lazy" }

*MAI-generated diagram. [Full size](assets/diagrams/agent-loop.webp) · [Prompts and revisions](assets/diagrams/provenance.json).*

This is an **agent loop**: the agent chooses the tool calls and makes the
comparison decision. Your application supplies capabilities, access boundaries, a cost
cap, and durable output.

## What SDK 2.0 changes in this lab

| SDK 2.0 | Where you meet it |
| --- | --- |
| The runtime runs **inside your Python process** by default. No GitHub Copilot CLI installation is needed. | [Getting ready](getting-ready.md), lesson 03, [Go further B](extensions/b-move-the-runtime.md) |
| `mode="empty"` must be chosen explicitly, needs its own storage directory, and refuses a session without a tool allow-list. | Lessons 02 and 03 |
| Session options are **grouped**: `tools`, `mcp`, `permissions`, `hooks`, `execution`. | Lesson 03 |
| A **terminal tool** (`is_terminal=True`) ends the agent's turn as soon as `finish_run` succeeds. | Lesson 03 |
| An **AI-credit cap** per session (`execution.limits`, experimental) and a credits report (`session.rpc.usage`, experimental). | Lessons 03 and 04 |
| **Durable sessions** resumed by ID across separate runs. | [Go further A](extensions/a-remember-earlier-runs.md) |

[Local setup](local-setup.md) · [Reference and troubleshooting](reference.md)

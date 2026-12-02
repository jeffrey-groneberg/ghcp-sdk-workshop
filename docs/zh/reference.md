# 参考

## 命令行 { #command-line }

`python starter.py` 和 `python watch.py` 接受相同的选项：

| 选项 | 默认值 | 含义 |
| --- | --- | --- |
| `url` | 必填 | 一个公开的 `http://` 或 `https://` URL，或者本地演示页面 `http://127.0.0.1:8000/`。 |
| `--model NAME` | `claude-haiku-4.5` | 接受 PNG 截图的视觉模型；参见 `--list-models`。 |
| `--list-models` | 关闭 | 登录，打印账号，并列出兼容的模型。不发送提示词。 |
| `--output DIR` | `.webwatch` | 基线、运行记录和会话日志的存放位置。 |
| `--timeout SECONDS` | `180` | 单次运行的总时限。 |
| `--max-credits N` | `30` | 会话的 AI credits（AI 积分）软上限；30 是运行时允许的最小值。 |
| `--remember` | 关闭 | 恢复生成最新基线的那个会话（[进阶 A](extensions/a-remember-earlier-runs.md)）。 |

## 文件 { #files }

| 文件 | 内容 |
| --- | --- |
| `starter.py` | 你的文件：`TASK`、`allowed_tools()` 和 `build_session()`。它复用 `watch.py` 中的运行器。 |
| `watch.py` | 参考实现和命令行：登录检查、模型选择、运行、AI credits 报告和发布。 |
| `workshop_support.py` | 运行文件夹和加锁、`RunContext`（运行上下文、MCP 服务器、`finish_run`）、`ToolGuard`（权限和钩子）、拼接而成的 `comparison.png`，以及报告写入。 |
| `playwright-mcp.config.json` | Playwright MCP 的 Chromium 设置：无头模式、1280 × 800、浅色配色、减少动效、不内联图片、关闭 WebMCP。 |
| `demo/index.html` | 由 `npm run demo`（`demo/serve.mjs`）在 `127.0.0.1:8000` 上提供的固定测试页面。 |
| `sandbox_demo.py` | [进阶 D](extensions/d-sandbox-commands.md)：一个带 shell 的智能体（agent），分别在启用和不启用 SDK 沙箱的情况下运行。 |
| `checkpoints/` | 每节课完成后的 `starter.py`，以及用来把其中一个覆盖到你的文件上的 `restore.py`（`restore.py undo` 可以恢复你原来的文件）。 |

## 运行文件夹 { #run-folders }

```text
.webwatch/
├── copilot-home/                 the runtime's storage in mode="empty"
│   └── session-state/<session-id>/events.jsonl
└── <page-key>/                   one history per URL and capture setup
    ├── latest.json               the current baseline
    └── runs/<run-id>/
        ├── before.png            the previous screenshot (not on a first run)
        ├── after.png             this run's screenshot
        ├── comparison.png        both side by side, the image the agent views (not on a first run)
        ├── outcome.json          the staged decision
        ├── snapshot.json         URL, capture time, image hash, status, session ID
        ├── report.md             only when the outcome is changed
        ├── page-<time>.yml       Playwright MCP's page snapshot
        └── console-<time>.log    Playwright MCP's console log
```

## 本实验中的 SDK 调用 { #sdk-calls-in-this-lab }

| 调用 | 位置 | 2.0.4 源码中的标注 |
| --- | --- | --- |
| `CopilotClient(mode="empty", runtime=RuntimeConnection.for_default(...))` | `watch.py` | 无标记 |
| `client.get_auth_status()`、`client.list_models()` | `watch.py` | 无标记 |
| `client.create_session(...)`、`client.resume_session(id, ...)` | `starter.py`、`watch.py` | 无标记 |
| `ToolSet().add_builtin()`、`.add_custom()`、`.add_mcp()` | `starter.py` | 无标记 |
| `@define_tool(..., is_terminal=True)` | `workshop_support.py` | 无标记 |
| `session.send_and_wait(prompt, timeout=...)` | `watch.py` | 无标记 |
| `execution={"limits": {"max_ai_credits": ...}}` | `starter.py` | **Experimental.** "Limits applied to this session's current accounting window."（作用于该会话当前计费窗口的限制。） |
| `session.rpc.usage.get_metrics()` | `watch.py` | "Experimental: this API group is experimental and may change or be removed."（实验性：此 API 组为实验性质，可能会更改或被移除。） |
| `permissions={"sandbox": SandboxConfig(...)}` | `sandbox_demo.py` | "Experimental: this type is part of an experimental API and may change or be removed."（实验性：此类型属于实验性 API，可能会更改或被移除。） |

## 故障排除 { #troubleshooting }

| 症状 | 处理方法 |
| --- | --- |
| 设置没有完成 | 在命令面板中用 **Codespaces: View Creation Log** 打开日志，然后重新运行 `bash .devcontainer/post-create.sh`。不要为了绕过网络错误而禁用 TLS 验证。 |
| 出现 `Not signed in to GitHub Copilot`，或者 `Signed in as` 显示的账号不对 | 使用 [GitHub CLI 备用方案](getting-ready.md#if-the-codespace-token-is-refused)（Windows：[移除这两个变量](local-setup.md)），或者设置 `COPILOT_GITHUB_TOKEN`。然后带上同样的前缀重新运行检查：`env -u GITHUB_TOKEN -u GH_TOKEN python watch.py --list-models`。 |
| `gh auth login` 提示正在使用 `GITHUB_TOKEN` 的值 | 在命令前加上 `env -u GITHUB_TOKEN -u GH_TOKEN`；在 Windows 上，先运行 `Remove-Item Env:GITHUB_TOKEN, Env:GH_TOKEN -ErrorAction Ignore`。 |
| 无法访问模型 | 从 `python watch.py --list-models` 中选择一个已启用的模型，并用 `--model NAME` 指定；组织层面的限制请联系你的 Copilot 管理员解决。 |
| `Your account has no available vision models that accept PNG screenshots.` | 为你的 GitHub Copilot 账号启用一个支持视觉的模型，或者请你的 Copilot 管理员允许使用一个。然后再次运行 `python watch.py --list-models`。 |
| `The joined screenshots exceed the image limit` | 页面太长，即使缩小也放不进一张图片。请监视一个更短的页面。 |
| `starter.py: error: write your TASK in starter.py first` | 完成[第 01 课](lessons/01-give-a-goal.md)，或者运行 `python checkpoints/restore.py 01`。 |
| `NotImplementedError: Lesson 2: ...` 或 `Lesson 3: ...` | 完成对应的课程，或者恢复它的检查点。 |
| 跟踪输出中出现 `net::ERR_CONNECTION_REFUSED` | 演示页面的服务没有运行。在仓库根目录下单独开一个终端运行 `npm run demo`，然后再运行一次。 |
| 截图显示的是 GitHub 登录页面 | 在 Codespace 内使用 `http://127.0.0.1:8000/`，不要使用转发后的 URL。 |
| 缺少 Chromium 或 Linux 库 | 重新运行设置；在本地运行 `npm run browser:install`（Linux 或 WSL：追加 `-- --with-deps`）。 |
| 没有 `finish_run`、工具被拦截，或者图片过大 | 阅读跟踪输出；检查你的允许列表和目标，必要时换一个更小的页面。不要用一律批准来取代守卫。 |
| `Minimum session limit is 30 AI credits` | 使用 `--max-credits 30` 或更大的值。 |
| 被记住的会话没有调用 `finish_run` 就停止了，或者恢复会话被拒绝 | 上限统计的是该会话的所有运行，而运行时会拒绝不大于会话已用 AI credits 的上限。不带 `--remember` 运行一次，或者有意识地调高 `--max-credits`。 |
| 运行期间 Python 进程突然结束 | 使用 `COPILOT_SDK_DEFAULT_CONNECTION=stdio` 重新运行，把运行时放到子进程中（[进阶 B](extensions/b-move-the-runtime.md)）。 |
| `bwrap: No permissions to create new namespace` 或 `bwrap: Failed to make / slave` | 沙箱无法启动，所以没有任何命令运行。在 Codespace 中，从命令面板运行 **Codespaces: Rebuild Container**，让 dev container 的 `securityOpt` 生效；在 Linux 上，请安装 Bubblewrap，并允许非特权用户命名空间。 |
| 运行超时 | 默认时限为 180 秒。先检查浏览器和模型的错误；只在确有需要时使用 `--timeout SECONDS`。之前的基线会被保留。 |

## 版本与来源 { #versions-and-sources }

本工作坊固定使用 `microsoft-copilot-sdk` **2.0.4**（运行时 1.0.117）和 Playwright MCP **0.0.86**。API 用法已对照 Microsoft Copilot SDK 2.0.4 的源码和文档检查过；只有在重新检查整个练习之后，才能一起更新这些固定版本。

- [Python SDK](https://github.com/microsoft/copilot-sdk/blob/v2.0.4/python/README.md)，包括[图片支持](https://github.com/microsoft/copilot-sdk/blob/v2.0.4/python/README.md#image-support)、[权限处理](https://github.com/microsoft/copilot-sdk/blob/v2.0.4/python/README.md#permission-handling)和[会话钩子](https://github.com/microsoft/copilot-sdk/blob/v2.0.4/python/README.md#session-hooks)
- [SDK v2 的破坏性变更与迁移](https://github.com/microsoft/copilot-sdk/blob/v2.0.4/docs/v2-breaking-changes.md)
- [MCP 服务器](https://github.com/microsoft/copilot-sdk/blob/v2.0.4/docs/features/mcp.md)、[会话限制](https://github.com/microsoft/copilot-sdk/blob/v2.0.4/docs/features/session-limits.md)、[会话恢复与持久化](https://github.com/microsoft/copilot-sdk/blob/v2.0.4/docs/features/session-persistence.md)、[进程内运行时](https://github.com/microsoft/copilot-sdk/blob/v2.0.4/docs/setup/in-process-runtime.md)和[身份验证](https://github.com/microsoft/copilot-sdk/blob/v2.0.4/docs/auth/authenticate.md)
- [GitHub Copilot CLI 身份验证](https://docs.github.com/en/copilot/how-tos/copilot-cli/set-up-copilot-cli/authenticate-copilot-cli)：支持的令牌类型和 **Copilot Requests** 权限
- [官方 Playwright MCP 的配置与工具](https://github.com/microsoft/playwright-mcp/blob/v0.0.86/README.md)

## 维护者须知 { #for-maintainers }

```sh
python -m unittest discover -s tests -v
npm run test:mcp
python tests/lesson_replay.py --check
python -m pip install -r requirements-docs.txt && python tests/build_guide.py
node tests/workshop_media.mjs
```

Python 测试覆盖登录、工具配置、权限、会话恢复、持久化、课程重放以及两种语言的指南，全程不调用模型。MCP 检查会启动真实安装的服务器，并验证一张 Chromium 整页截图。两者都不能代替亲眼观察实时运行的智能体做视觉推理。`tests/workshop_media.mjs` 根据在 Codespace 中录制的真实运行，渲染指南中的录制画面，需要 FFmpeg 和 `cwebp`。

英文课程页面是 `starter.py` 的唯一依据：`python tests/lesson_replay.py` 根据这些页面重新生成 `checkpoints/`。中文页面逐字照搬英文页面中的代码块。`tests/build_guide.py` 把两种语言都构建到 `site/` 中。dev container 包含一个 SSH 服务器，因此你可以在自己的终端里通过 `gh codespace ssh` 在 Codespace 中运行这些检查。

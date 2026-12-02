# Reference

## Command line

`python starter.py` and `python watch.py` take the same options:

| Option | Default | Meaning |
| --- | --- | --- |
| `url` | Required | A public `http://` or `https://` URL, or the local demo `http://127.0.0.1:8000/`. |
| `--model NAME` | `claude-haiku-4.5` | A vision model that accepts PNG screenshots; see `--list-models`. |
| `--list-models` | Off | Sign in, print the account, and list compatible models. Sends no prompt. |
| `--output DIR` | `.webwatch` | Where baselines, runs, and session journals go. |
| `--timeout SECONDS` | `180` | The overall limit for one run. |
| `--max-credits N` | `30` | The session's soft AI-credit cap; 30 is the runtime minimum. |
| `--remember` | Off | Resume the session that produced the latest baseline ([Go further A](extensions/a-remember-earlier-runs.md)). |

## Files

| File | What it holds |
| --- | --- |
| `starter.py` | Your file: `TASK`, `allowed_tools()`, and `build_session()`. It reuses the runner in `watch.py`. |
| `watch.py` | The reference solution and the command line: sign-in check, model choice, the run, the credits report, and publishing. |
| `workshop_support.py` | Run folders and locking, `RunContext` (run context, MCP server, `finish_run`), `ToolGuard` (permissions and hooks), the joined `comparison.png`, and report writing. |
| `playwright-mcp.config.json` | Chromium settings for Playwright MCP: headless, 1280 × 800, light color scheme, reduced motion, no inline images, WebMCP off. |
| `demo/index.html` | The fixture page served by `npm run demo` (`demo/serve.mjs`) on `127.0.0.1:8000`. |
| `sandbox_demo.py` | [Go further D](extensions/d-sandbox-commands.md): an agent with a shell, with and without the SDK's sandbox. |
| `checkpoints/` | `starter.py` after each lesson, and `restore.py` to copy one over yours (`restore.py undo` brings yours back). |

## Run folders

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

## SDK calls in this lab

| Call | Where | Label in the 2.0.4 source |
| --- | --- | --- |
| `CopilotClient(mode="empty", runtime=RuntimeConnection.for_default(...))` | `watch.py` | No label |
| `client.get_auth_status()`, `client.list_models()` | `watch.py` | No label |
| `client.create_session(...)`, `client.resume_session(id, ...)` | `starter.py`, `watch.py` | No label |
| `ToolSet().add_builtin()`, `.add_custom()`, `.add_mcp()` | `starter.py` | No label |
| `@define_tool(..., is_terminal=True)` | `workshop_support.py` | No label |
| `session.send_and_wait(prompt, timeout=...)` | `watch.py` | No label |
| `execution={"limits": {"max_ai_credits": ...}}` | `starter.py` | **Experimental.** "Limits applied to this session's current accounting window." |
| `session.rpc.usage.get_metrics()` | `watch.py` | "Experimental: this API group is experimental and may change or be removed." |
| `permissions={"sandbox": SandboxConfig(...)}` | `sandbox_demo.py` | "Experimental: this type is part of an experimental API and may change or be removed." |

## Troubleshooting

| Symptom | Action |
| --- | --- |
| Setup did not finish | Open the log with **Codespaces: View Creation Log** in the Command Palette, then rerun `bash .devcontainer/post-create.sh`. Do not disable TLS verification to work around network errors. |
| `Not signed in to GitHub Copilot`, or `Signed in as` shows the wrong account | Use the [GitHub CLI fallback](getting-ready.md#if-the-codespace-token-is-refused) (Windows: [remove the variables](local-setup.md)), or set `COPILOT_GITHUB_TOKEN`. Then rerun the check with the same prefix: `env -u GITHUB_TOKEN -u GH_TOKEN python watch.py --list-models`. |
| `gh auth login` says the `GITHUB_TOKEN` value is being used | Prefix the command with `env -u GITHUB_TOKEN -u GH_TOKEN`; on Windows, first run `Remove-Item Env:GITHUB_TOKEN, Env:GH_TOKEN -ErrorAction Ignore`. |
| Model access fails | Choose an enabled model from `python watch.py --list-models` with `--model NAME`; resolve organization restrictions with your Copilot administrator. |
| `Your account has no available vision models that accept PNG screenshots.` | Enable a vision-capable model for your GitHub Copilot account, or ask your Copilot administrator to allow one. Then run `python watch.py --list-models` again. |
| `The joined screenshots exceed the image limit` | The page is too long for one image, even scaled down. Watch a shorter page. |
| `starter.py: error: write your TASK in starter.py first` | Complete [lesson 01](lessons/01-give-a-goal.md), or run `python checkpoints/restore.py 01`. |
| `NotImplementedError: Lesson 2: ...` or `Lesson 3: ...` | Complete that lesson, or restore its checkpoint. |
| `net::ERR_CONNECTION_REFUSED` in the trace | The demo page is not being served. Run `npm run demo` in its own terminal from the repository root, then run again. |
| The screenshot shows GitHub sign-in | Use `http://127.0.0.1:8000/` inside the Codespace, not the forwarded URL. |
| Chromium or Linux libraries are missing | Rerun setup; locally run `npm run browser:install` (Linux or WSL: append `-- --with-deps`). |
| No `finish_run`, a blocked tool, or an oversized image | Read the trace; check your allow-list and goal, and use a smaller page if needed. Do not replace the guards with blanket approval. |
| `Minimum session limit is 30 AI credits` | Use `--max-credits 30` or more. |
| A remembered session stops without `finish_run`, or resuming it is rejected | The cap counts every run of the session, and the runtime rejects a cap that is not greater than the credits the session already used. Run once without `--remember`, or raise `--max-credits` deliberately. |
| The Python process ends abruptly during a run | Rerun with `COPILOT_SDK_DEFAULT_CONNECTION=stdio` to host the runtime in a child process ([Go further B](extensions/b-move-the-runtime.md)). |
| `bwrap: No permissions to create new namespace` or `bwrap: Failed to make / slave` | The sandbox cannot start, so no command ran. In a Codespace, run **Codespaces: Rebuild Container** from the Command Palette so the dev container's `securityOpt` applies; on Linux, install Bubblewrap and allow unprivileged user namespaces. |
| The run times out | The default is 180 seconds. Check browser and model errors first; use `--timeout SECONDS` deliberately. The previous baseline is preserved. |

## Versions and sources

The workshop pins `microsoft-copilot-sdk` **2.0.4** (runtime 1.0.117) and
Playwright MCP **0.0.86**. The API usage was checked against the Microsoft
Copilot SDK 2.0.4 source and documentation; update the pins together only
after rechecking the full exercise.

- [Python SDK](https://github.com/microsoft/copilot-sdk/blob/v2.0.4/python/README.md),
  including [image support](https://github.com/microsoft/copilot-sdk/blob/v2.0.4/python/README.md#image-support),
  [permission handling](https://github.com/microsoft/copilot-sdk/blob/v2.0.4/python/README.md#permission-handling),
  and [session hooks](https://github.com/microsoft/copilot-sdk/blob/v2.0.4/python/README.md#session-hooks)
- [SDK v2 breaking changes and migration](https://github.com/microsoft/copilot-sdk/blob/v2.0.4/docs/v2-breaking-changes.md)
- [MCP servers](https://github.com/microsoft/copilot-sdk/blob/v2.0.4/docs/features/mcp.md),
  [session limits](https://github.com/microsoft/copilot-sdk/blob/v2.0.4/docs/features/session-limits.md),
  [session resume and persistence](https://github.com/microsoft/copilot-sdk/blob/v2.0.4/docs/features/session-persistence.md),
  [in-process runtime](https://github.com/microsoft/copilot-sdk/blob/v2.0.4/docs/setup/in-process-runtime.md),
  and [authentication](https://github.com/microsoft/copilot-sdk/blob/v2.0.4/docs/auth/authenticate.md)
- [Authenticating GitHub Copilot CLI](https://docs.github.com/en/copilot/how-tos/copilot-cli/set-up-copilot-cli/authenticate-copilot-cli):
  supported token types and the **Copilot Requests** permission
- [Official Playwright MCP configuration and tools](https://github.com/microsoft/playwright-mcp/blob/v0.0.86/README.md)

## For maintainers

```sh
python -m unittest discover -s tests -v
npm run test:mcp
python tests/lesson_replay.py --check
python -m pip install -r requirements-docs.txt && python tests/build_guide.py
node tests/workshop_media.mjs
```

The Python tests cover sign-in, tool configuration, permissions, session
resume, persistence, the lesson replay, and the guide in both languages,
without model calls. The MCP check starts the real installed server and
verifies a full-page Chromium screenshot. Neither replaces watching the live
agent's visual reasoning. `tests/workshop_media.mjs` renders the guide's
captures from real runs recorded in a Codespace and needs FFmpeg and `cwebp`.

The English lesson pages are the source of truth for `starter.py`:
`python tests/lesson_replay.py` regenerates `checkpoints/` from them. The
Chinese pages repeat the English code blocks exactly. `tests/build_guide.py`
builds both languages into `site/`. The dev container includes an SSH server,
so you can run these checks in a Codespace from your own terminal with
`gh codespace ssh`.

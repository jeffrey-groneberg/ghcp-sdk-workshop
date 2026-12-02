# Connect the SDK session

Connect your goal, your tools, the browser server, and the guards in one
session, then run your watcher for the first time. It records a baseline.

## How it works

SDK 2.0 groups related session options, such as `tools`, `mcp`, and
`permissions`. Your session sets nine options:

| Option | Value | Effect |
| --- | --- | --- |
| `model` | `model` | The model chosen with `--model` (default `claude-haiku-4.5`). |
| `inference` | `{"allow_multiple_tool_calls": False}` | Asks the model for one tool call per response. |
| `working_directory` | `str(run.directory)` | This run's folder, where the screenshots land. |
| `system_message` | `{"mode": "append", "content": SYSTEM_RULES}` | Adds the standing rules to the SDK's system prompt. |
| `tools` | `available_tools`, `definitions` | The allow-list from lesson 02, and the definition of your app's `finish_run`. |
| `mcp` | `{"servers": {"web": ...}}` | Starts the installed Playwright MCP server for this session. |
| `permissions` | `{"on_request": guard.permission}` | Decides each permission request inside this run's scope. |
| `hooks` | `{"handlers": guard.hooks()}` | Checks every tool call before it runs and records what it produced. |
| `execution` | `{"limits": {"max_ai_credits": ...}}` | Caps the AI credits this session may use. |

The SDK's default system prompt asks models to batch independent tool calls
in one response. This watcher's steps depend on each other: open the page,
then capture it, then view the image. So `inference` asks for one call at a
time. It is a hint to the model provider, not a guarantee, and the guard still
checks every call.

`watch.py` creates the client once per run:

```python title="watch.py (excerpt)"
return CopilotClient(
    mode="empty",
    runtime=RuntimeConnection.for_default(base_directory=str(copilot_home(output))),
)
```

SDK 2.0 has no default mode. `mode="empty"` enables only what each session
opts into, with no inherited skills, file hooks, or cross-session memory. It
needs its own storage, so session journals go to `.webwatch/copilot-home`, not
your personal `~/.copilot`. `.webwatch` is the watcher's output folder, a name
this workshop chose (for webpage watcher), not an SDK convention: it is the
default of `--output` in `watch.py`. The watcher creates it in the folder you
run it from, here the repository root, and Git ignores it. Lesson 05's run
folders go there too.

`RuntimeConnection.for_default` loads the runtime
into the watcher's own Python process, the 2.0 default. With no `github`
option, the runtime signs in through its
[credential order](../getting-ready.md#check-your-sign-in); a service acting
for many users would pass `github={"token": ...}` instead.

## Build

**What you'll build.**

![A first run's terminal trace with four numbered outlines: 1 the Playwright navigate and screenshot lines, 2 view after.png, 3 finish_run, 4 the AI credits line.](../assets/workshop/03-build-map.webp){ width="940" loading="lazy" }

- ❶ **Browser steps**: Playwright MCP tools from the server that `mcp` starts: open the page, then save `after.png`.
- ❷ **`view after.png`**: the built-in tool, allowed through `tools`, shows the model the new screenshot.
- ❸ **`finish_run`**: your app's tool, defined through `tools`. A successful call ends the turn.
- ❹ **AI credits**: what this run used, against the cap from `execution`.

The guard's pre-tool hook (`hooks`) prints each `[tool]` line after it
approves the call. The same numbers mark the highlighted lines in the
reference solution below. The skeleton's `TODO` numbers are a separate list.

### 1. Your turn: write `build_session()`

!!! question "Why does the app decide permissions, not the model?"

    The model only requests actions. Your hooks see every tool call before and
    after it runs, and the runtime asks your `permissions` handler before it
    reads a file or runs an MCP or custom tool. The guard approves only the
    assigned URL and screenshot paths, one request at a time, instead of
    approving everything.

In `starter.py`, replace the whole `build_session()` function, from
`async def build_session(` through its `raise NotImplementedError` line, with
one that follows this contract:

| | |
| --- | --- |
| Returns | `await client.create_session(...)` with the nine options above |
| `tools` | `{"available_tools": allowed_tools(), "definitions": [run.finish_tool()]}` |
| `mcp` | One server named `web`: `run.mcp_server()` |
| `permissions` | `guard.permission` as the `on_request` handler |
| `hooks` | `guard.hooks()` as the `handlers` |
| `execution` | A `limits` entry with `max_ai_credits` set to `run.max_ai_credits` |

```python title="Your turn: starter.py"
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

??? tip "Hint: the shape of grouped options"

    Each option is a dictionary keyed by role: `permissions={"on_request": ...}`,
    `hooks={"handlers": ...}`, `execution={"limits": {"max_ai_credits": ...}}`.
    SDK 1.x flat options such as `available_tools=` fail loudly with a
    `TypeError`.

??? success "Reference solution"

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

What each new option connects:

- **`tools`**: `run.finish_tool()` is a small `@define_tool` function with a
  Pydantic schema: `status`, `summary`, and `changes`. It is a **terminal
  tool** (`is_terminal=True`): a successful call ends the agent's turn, and a
  failed call returns the error so the model can correct itself. It never
  browses or compares; those decisions belong to the agent.
- **`mcp`**: `run.mcp_server()` configures the official installed
  `@playwright/mcp` server over stdio. It launches Node in the run folder with
  the checked-in browser configuration and passes it no GitHub credentials.
- **`permissions`** and **`hooks`**: the guard allows only the assigned URL
  and screenshot paths, rejects unrelated files and actions, and refuses
  `finish_run` until the model has viewed the new capture.
- **`execution`**: an AI-credit cap, marked **Experimental** in SDK 2.0.4
  ("Limits applied to this session's current accounting window"). It is a
  soft cap: usage is checked after each model call, and once 10% or less
  remains, the runtime makes its final model call without tools. The watcher
  then cannot call `finish_run` and publishes nothing. The cap has a floor:
  "The value must be at least 30 and greater than the AI Credits the session
  has already used; a lower value is rejected." The default
  `--max-credits 30` is that minimum.

**Run:** keep `npm run demo` running in its terminal (if that terminal is
gone, run `npm run demo` again from the repository root), then in your second
terminal:

```sh
python starter.py http://127.0.0.1:8000/
```

Signed in through the GitHub CLI fallback? Prefix every `python` command with
`env -u GITHUB_TOKEN -u GH_TOKEN`; on Windows,
[remove the two variables](../local-setup.md) in the watcher's window instead.

The first run captures and inspects the page, then records a **baseline**: it
ends with `Outcome: baseline` and the run's `Artifacts:` folder. There is no
report, because there is nothing to compare yet. If an earlier run already
recorded a baseline, for example `watch.py` or a second try at this lesson,
you see `Outcome: unchanged` instead; that is fine. Your trace looks
like the picture above; the order, any retries, and the cost are the model's
choices. A run takes about half a minute.

A `[blocked]` line is the guard explaining an invalid request, for example
`finish_run` before the screenshot was viewed. The model reads the reason and
corrects itself.

**Catch up:** `python checkpoints/restore.py 03` copies this lesson's finished
`starter.py` over yours, after backing yours up to `.checkpoint-backups/`;
`python checkpoints/restore.py undo` brings yours back.

## Try one

- **Go below the floor.** Run with `--max-credits 29`. The runtime rejects
  the session before any prompt is sent: after two SDK tracebacks, the run
  ends with `Error: ...` and `Minimum session limit is 30 AI credits.`
- **Find your prompt.** Open the `Session journal:` file the run printed. Its
  `user.message` event holds your goal and the run context from lesson 01.

[Next: observe the complete loop](04-observe-the-loop.md).

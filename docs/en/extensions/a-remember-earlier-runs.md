# Remember earlier runs

So far, every run started a new session. Sessions are durable: the runtime
journals each one, and `snapshot.json` records which session produced the
baseline. With `--remember`, the next run continues that session instead of
starting a new one.

## How it works

With `--remember`, the runner reads the session ID from the latest baseline
and sets `run.resume_session_id`. Your `build_session()` then calls
`client.resume_session(run.resume_session_id, ...)` instead of
`client.create_session(...)`, with the same options. Tools, the MCP server,
the handlers, and the credit limit belong to this run, so every resume
supplies them again. The resumed session carries every earlier turn, and the
agent can refer to what it saw before.

## Build

**What you'll build.**

![A resumed run's terminal trace with two numbered outlines: 1 the AI credits line showing this run and the session total, 2 the session journal path, the same file as the previous run's.](../assets/workshop/A-build-map.webp){ width="940" loading="lazy" }

- ❶ **This run and the session total**: the credits line shows both, because the session continues.
- ❷ **The same journal**: one session file now holds several runs.

The same numbers mark the highlighted lines in the code below.

### 1. Import `partial`

!!! question "Why `partial`?"

    `resume_session` takes the session ID first, then the same keyword options
    as `create_session`. `partial` fixes the ID, so one call serves both.

In `starter.py`, replace the line
`from copilot import CopilotClient, CopilotSession, ToolSet` with:

```python title="starter.py"
from functools import partial

from copilot import CopilotClient, CopilotSession, ToolSet
```

### 2. Choose create or resume

!!! question "Why choose before the call?"

    The options stay in one place, so a resumed session gets exactly the
    tools, handlers, and limits of a new one.

In `build_session()`, replace the line `    return await client.create_session(`
with:

```python title="starter.py" hl_lines="2 3 4"
    open_session = client.create_session
    # ❶ ❷
    if run.resume_session_id:
        open_session = partial(client.resume_session, run.resume_session_id)
    return await open_session(
```

**Run:** run once, change the price in `demo/index.html` to
`<p class="price">$39 / month</p>`, then run again:

```sh
python starter.py http://127.0.0.1:8000/ --remember
```

The credits line now shows this run and the session total. The cap counts that
total, and once 10% or less of it remains, the runtime's last model call has
no tools, so the run cannot finish. With the default cap of 30, start a fresh
session once the total passes about 24 credits: run once without
`--remember`, and later `--remember` runs continue that newer session.

Without the change above, `--remember` stops before sending the prompt and
explains why. The reference `watch.py` already supports it.

## Try one

- **Read one session, several runs.** Open the session journal: each resumed
  run begins with a `session.resume` event.
- **Ask about the past.** Add `Mention what earlier runs found.` to your goal,
  run with `--remember`, and read the summary in the run's `outcome.json`.

[Next: move the runtime out of your process](b-move-the-runtime.md).

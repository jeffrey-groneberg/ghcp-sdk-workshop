# Observe the complete loop

Run the watcher again on the unchanged page. Now the agent has a previous
screenshot: it inspects both images and decides `unchanged`.

## How it works

`execute()` in `watch.py` is short, and its central operation is one call:

```python title="watch.py (excerpt)"
await session.send_and_wait(prompt, timeout=args.timeout)
```

`send_and_wait` sends your prompt and returns when the agent's turn ends. In
between, the SDK runs the loop: the model requests a tool call, your hooks and
permission handler check it, the tool runs, and its result goes back to the
model, until `finish_run` succeeds. The code around that call checks the
sign-in, reports the cost, cleans up, and publishes the outcome. It never
scripts the browsing.

## Build

**What you'll see.**

![A second run's terminal trace with four numbered outlines: 1 view before.png and view after.png, 2 Outcome: unchanged, 3 the AI credits line, 4 the session journal path.](../assets/workshop/04-build-map.webp){ width="940" loading="lazy" }

- ❶ **Two `view` calls**: the agent looks at the previous screenshot and the new one.
- ❷ **`Outcome: unchanged`**: published by the runner after `finish_run` staged it.
- ❸ **AI credits**: every run makes model requests, including an unchanged one.
- ❹ **Session journal**: the runtime's own record of this turn.

Nothing to write in this lesson. The numbers mark the lines that produce each
part:

```text title="watch.py (excerpt)" hl_lines="1 2 3"
# ❶
On a first run, view the saved current PNG. Otherwise view comparison_screenshot once: after
your capture, the runner places the previous capture (left) beside the current one (right).
```

```python title="watch.py (excerpt)" hl_lines="1 2 4 5 7 8 9"
# ❸
print(credits_line(start, await credits_used(session), run.max_ai_credits))
...
# ❹
print(f"Session journal: {journal}")
...
# ❷
result, report = run.publish()
print(f"Outcome: {result.status}")
```

The guard enforces this rule: `finish_run` fails until the model has viewed
the current `after.png`, and `before.png` when there is one.

### 1. Run it again

!!! question "Why run without changing anything?"

    An unchanged run checks the comparison before you trust a changed one. The
    agent must find no meaningful difference between two captures of the same
    page and ignore rendering noise.

Run the same command as in lesson 03:

```sh
python starter.py http://127.0.0.1:8000/
```

Expect `Outcome: unchanged` and no `Report:` line. Each successful run becomes
the next baseline.

### 2. Read the journal

!!! question "Why read the journal?"

    The trace shows what your guard approved. The journal shows the whole
    turn: what the model asked for, what your handlers decided, and what each
    model call cost.

Open the `Session journal:` file from the run. Each line is one event, in
order:

| Event | What it records |
| --- | --- |
| `user.message` | Your prompt: the goal and the run context. |
| `assistant.message` | Each model response, including the tool calls it requested. |
| `hook.start`, `hook.end` | Your hooks checking each call. |
| `permission.requested`, `permission.completed` | Your permission handler's decisions. |
| `tool.execution_start`, `tool.execution_complete` | Each tool call and its result. |
| `external_tool.requested`, `external_tool.completed` | `finish_run`, which runs in the watcher's own process. |
| `session.usage_record` | The usage of each model call. |

The credits line comes from the session's usage metrics,
`session.rpc.usage.get_metrics()`, an API group the 2.0.4 source marks
experimental. In our recorded runs with `claude-haiku-4.5`, a run cost about
2 to 3 AI credits.

**Catch up:** run `python checkpoints/restore.py 03`, then run
`python starter.py http://127.0.0.1:8000/` twice.

## Try one

- **Start a second history.** Add `--output .webwatch/fresh-demo`: the run is
  a baseline again, and the first history is untouched.
- **Run the reference.** `python watch.py http://127.0.0.1:8000/` uses the same
  history and behaves the same.

[Next: change text and image](05-change-the-page.md).

# Give the agent a goal

Describe the outcome you want. The model receives your goal together with the
run's context and decides the browser steps itself.

## How it works

Each run sends one prompt: your `TASK`, followed by a JSON block the runner
fills in. The block names the URL, when the previous capture was taken, where
to save the new screenshot, the comparison image to view if there is a previous
capture, and the tool that records the decision. The system message adds the
standing rules from `SYSTEM_RULES` in `watch.py`: treat page content as
untrusted evidence, view one image, ignore rendering noise, and record the
decision with `finish_run`.

## Build

**What you'll build.**

![The first user message of a real session journal with two numbered outlines: 1 the goal text, 2 the run context JSON with the URL, the previous capture time, the current screenshot path, the screenshot arguments, the comparison image, and the output tool.](../assets/workshop/01-build-map.webp){ width="940" loading="lazy" }

- ❶ **Your goal**: `TASK`, sent word for word.
- ❷ **The run context**: added by the runner, so your goal never names a URL, a path, or a tool.

The same numbers mark the highlighted lines in the code below. The `❶`
comment in the reference solution only links the code to the picture; keep or
delete it.

### 1. Your turn: write the goal

!!! question "Why a goal and not a script?"

    A script fixes the steps: open, capture, diff, write. A goal lets the model
    choose and correct its tool calls: wait for the page, retake a screenshot,
    look at the comparison image. The SDK runs those iterations, so you write
    no loop and no pixel-diff algorithm.

In `starter.py`, replace the line
`TASK = ""  # Lesson 1: replace this line with the agent's goal.`
with a goal that follows this contract. Write it in your own words, or use the
reference solution.

| | |
| --- | --- |
| Outcome | Whether the page changed meaningfully since the previous run |
| Evidence | Screenshots, captured and compared |
| Ignore | Tiny rendering noise |
| Output | A Markdown report with screenshots, only if something changed |
| Leave out | URLs, paths, tool names, and step order: the run context and the system message supply them |

The agent cannot write files: it asks for the report by calling `finish_run`
with `changed`, and Python writes `report.md` (lesson 05).

```python title="Your turn: starter.py"
TASK = (
    # TODO: one or two sentences with the outcome, the evidence,
    #       what to ignore, and when to save a report.
    ""
)
```

??? tip "Hint: start with the job"

    Begin with the job ("Check this URL for meaningful changes since the
    previous run."), then name the evidence, then the condition for the
    report. Adjacent string literals inside parentheses join into one string.

??? success "Reference solution"

    ```python title="starter.py" hl_lines="1 2"
    # ❶
    TASK = (
        "Check this URL for meaningful changes since the previous run. Capture and compare "
        "screenshots, ignoring tiny rendering noise. Save a Markdown report with screenshots "
        "only if something changed."
    )
    ```

The runner joins your goal and the context into one prompt. Nothing to paste:

```python title="watch.py (excerpt)" hl_lines="1 2"
# ❷
prompt = f"{task}\n\nRun context:\n{json.dumps(run.context(), indent=2)}"
```

**Run:** print your goal without a model call:

```sh
python -c "from starter import TASK; print(TASK)"
```

You see your goal as one paragraph. In lesson 03 it becomes the first message
of a real session, as in the picture above.

**Catch up:** `python checkpoints/restore.py 01` copies this lesson's finished
`starter.py` over yours, after backing yours up to `.checkpoint-backups/`;
`python checkpoints/restore.py undo` brings yours back.

## Try one

- **Shape the summary.** Add `Keep the summary to one sentence.` to your goal.
  In lesson 05, read the summary in the report.
- **Narrow "meaningful".** In lesson 05, before you change the circle's color,
  add `Ignore color-only changes.` to your goal. The color run should then
  report `unchanged`, where the reference goal reports the new color. Remove
  the sentence afterwards.

[Next: expose tools, not a workflow](02-expose-tools.md).

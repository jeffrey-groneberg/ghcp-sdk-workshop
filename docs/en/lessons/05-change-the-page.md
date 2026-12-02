# Change text and image

Change the demo page twice: first a price, then only a color. Each time the
agent compares the two captures in `comparison.png` and decides `changed`, and
your code writes a report with the evidence.

![A run folder holds before.png, after.png, comparison.png, report.md, outcome.json, and snapshot.json. The agent's finish_run call stages the decision; Python writes the report and the JSON files, and only then moves latest.json to the new baseline.](../assets/diagrams/run-artifacts.webp){ width="960" height="540" loading="lazy" }

*MAI-generated diagram. [Full size](../assets/diagrams/run-artifacts.webp).*

## How it works

The agent writes no report and no JSON; its only file is the screenshot, at
the path the runner assigns. It calls `finish_run` with a status, a summary,
and its observations, and the guard checks that the decision fits the run.
Python then writes the report: it escapes the agent's text, adds the URL, the
capture times, and relative links to `before.png` and `after.png`, and only
then advances the baseline in `latest.json`. An interrupted or incomplete run
never advances the baseline.

## Build

**What you'll see.**

![A change report in a Markdown preview with three numbered outlines: 1 the summary and observed changes, 2 the URL and capture times, 3 the before and after screenshots.](../assets/workshop/05-build-map.webp){ width="900" loading="lazy" }

- ❶ **Summary and observed changes**: the agent's words, from its `finish_run` call.
- ❷ **URL and capture times**: added by Python.
- ❸ **Before and after screenshots**: linked by Python; the agent cannot choose output paths.

You edit the page, not `starter.py`, in this lesson. The numbers mark the code
that produces each part:

```python title="workshop_support.py (excerpt)" hl_lines="1 2 3 4 6 7 8 9 11 12 13"
# ❶
status: Literal["baseline", "unchanged", "changed"]
summary: str = Field(min_length=1, max_length=2000, description="A short plain-text conclusion.")
changes: list[Observation] = Field(
...
# ❷
f"**URL:** {markdown_text(self.url)}",
f"**Before:** {self.previous.captured_at.isoformat()}",
f"**After:** {self.captured_at.isoformat()}", "",
...
# ❸
"### Before", "", "![Before](before.png)", "",
"### After", "", "![After](after.png)", "",
```

### 1. Change the price

!!! question "Why start with text?"

    A text change is the easy case: even a comparison of page text would catch
    it. It shows you a complete report before the harder case.

In `demo/index.html`, replace `<p class="price">$19 / month</p>` with:

```html title="demo/index.html"
<p class="price">$29 / month</p>
```

Save the file, then run the same command:

```sh
python starter.py http://127.0.0.1:8000/
```

Expect `Outcome: changed` and a `Report:` path. Open the report and run
**Markdown: Open Preview** from the Command Palette to see it as in the
picture; locally, any Markdown viewer works.

### 2. Change only the color

!!! question "Why change a color?"

    No text changes, so a comparison of page text would miss it. `view` gives
    the model the pixels, and the agent judges whether the difference matters.

In `demo/index.html`, replace `<circle cx="100" cy="90" r="70" fill="#2563eb"/>`
with:

```html title="demo/index.html"
<circle cx="100" cy="90" r="70" fill="#16a34a"/>
```

Run again. The agent should report the marker's new color. In our recorded run
its summary read: "The Launch marker badge icon color changed from blue to green."

![The launch marker card before and after the edit: the circle turns from blue to green; the text is unchanged.](../assets/workshop/05-image-change.webp){ width="1060" loading="lazy" }

### The run folder

A changed run leaves a portable folder:

```text
before.png            the previous run's screenshot
after.png             this run's screenshot
comparison.png        both side by side: the image the agent viewed
report.md             the change report
outcome.json          the decision the agent staged
snapshot.json         URL, capture time, image hash, status, and session ID
page-<time>.yml       Playwright MCP's page snapshot
console-<time>.log    Playwright MCP's console log
```

Every run folder is in `.webwatch/`, the watcher's output folder from lesson
03, here in the repository root, at
`.webwatch/<page-key>/runs/<run-id>/`, where `<page-key>` is a hash of the URL
and the capture setup (browser settings, browser version, and platform). Each
run prints its folder on the `Artifacts:` line. To list every report so far:

```sh
ls .webwatch/*/runs/*/report.md
```

In PowerShell, use `Get-ChildItem .webwatch -Recurse -Filter report.md`. Git
ignores `.webwatch/`, and `--output DIR` puts it elsewhere.

**Catch up:** this lesson changes no code. If the page edits went wrong,
`git checkout demo/index.html` restores the original page.

## Try one

- **Change the layout.** In the `<style>` block of `demo/index.html`, change
  `grid-template-columns: 1fr 1fr;` to `grid-template-columns: 1fr;` and run:
  the cards stack.
- **Undo everything.** Run `git checkout demo/index.html`, then
  `python starter.py http://127.0.0.1:8000/`: the page changed again, back to
  the original.

[Next: review the boundaries](06-review-the-boundaries.md).

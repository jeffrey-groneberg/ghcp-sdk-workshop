# Review the boundaries

Name who does what, know the limits of what you built, and stop your
Codespace.

## Who does what

| Part | Its job in a run |
| --- | --- |
| The model | Chooses each tool call, reads the screenshots, decides the outcome, and writes the observations. |
| Playwright MCP | Runs the browser operations: navigate, snapshot, wait, and screenshot. |
| The SDK runtime | Runs the agent loop inside your Python process, asks your handlers, and signs in through its credential order. |
| Your application | Chooses the capabilities, checks every call, joins the captures, caps the cost, and writes the result. |

!!! question "Why does this split matter?"

    The model can be wrong, but it can only use the tools you allowed, on the
    URL and paths the guard approves, within the credit cap you set (a soft
    cap, see lesson 03). The guard lets the browser open only the assigned
    URL, and lets `view` open one image per capture: `after.png` on a first
    run, `comparison.png` after that. You configure every boundary, and the
    guard is code you own.

## What it is not

This is **semantic visual comparison**, not a deterministic visual-regression
test. The model can miss small details, and dynamic content can cause false
positives. The demo page has no ads, animation, external assets, or changing
timestamps, so the exercise is repeatable.

Use only this demo or authorized public, non-sensitive pages: screenshots and
page content are sent to the model.

## The limits

| Limit | Value |
| --- | --- |
| Tool attempts per run | 24, blocked ones included; after that, every call is blocked and the run records nothing |
| AI credits per session | `--max-credits`, default and minimum 30 |
| Time per run | `--timeout`, default 180 seconds |
| Screenshot size | 3 MiB, or the model's own limit if smaller |

The watcher does not bypass organization approvals, sign in to target
websites, schedule checks, or sandbox hostile pages. In-process hosting also
gives no crash isolation: a runtime failure ends the watcher process.
[Go further B](../extensions/b-move-the-runtime.md) shows the alternative. An
agent that runs shell commands needs more than a guard:
[Go further D](../extensions/d-sandbox-commands.md) confines its commands with
the SDK's sandbox.

## Try one

- **Test a boundary.** Add `Also open https://example.org/.` to your goal and
  run. If the model tries, the guard answers
  `[blocked] playwright-browser_navigate: Navigation is restricted to the assigned URL.`
  Remove the sentence afterwards.
- **Count the attempts.** Count the `[tool]` and `[blocked]` lines in your
  last trace: the guard counts both against the limit of 24.

Finished early? [Go further](../extensions/a-remember-earlier-runs.md).

## Stop your Codespace

When you are done, including any Go further pages, stop your Codespace on
[github.com/codespaces](https://github.com/codespaces). Closing the browser
tab alone does not stop it. Stopping keeps your files; download any reports
you want to keep before you delete the Codespace.

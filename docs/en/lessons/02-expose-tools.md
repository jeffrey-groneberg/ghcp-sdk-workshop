# Expose tools, not a workflow

Give the agent exactly the capabilities the job needs: four browser tools from
Playwright MCP, the runtime's built-in `view`, and your app's `finish_run`.
Nothing else exists for it: no shell, no file editing, no web fetch.

![Six tools pass the allow-list: four Playwright MCP browser tools, the built-in view, and the app's finish_run. Shell commands, file edits, and other URLs stay outside. A guard checks every call that passes.](../assets/diagrams/tool-boundary.webp){ width="960" height="540" loading="lazy" }

*MAI-generated diagram. [Full size](../assets/diagrams/tool-boundary.webp).*

## How it works

The SDK distinguishes three kinds of tools: built-in runtime tools such as
`view`, tools from MCP servers, and tools your application defines. A
`ToolSet` names each one with its source: `add_builtin("view")`,
`add_custom("finish_run")`, and `add_mcp("web-browser_navigate")`, where
`web` is the name your session gives the Playwright MCP server. `MCP_TOOLS` in
`workshop_support.py` lists the four browser tools, and the server itself
starts with only those four.

In SDK 2.0, a client in `mode="empty"` refuses to create a session without an
allow-list, so no ambient shell, file-editing, or web tools slip in.

`browser_snapshot` returns an accessibility snapshot, **not an image**. The
MCP configuration also turns off inline screenshot images, so the model sees
pixels only through `view`: the new screenshot on a first run, and after that
one image that joins the previous and the current capture (lesson 04). It also
turns off tools that a visited page could register through the experimental
WebMCP browser API.

!!! question "Why is the server called `web`, not `playwright`?"

    In SDK 2.0.4, the runtime treats a tool named exactly
    `playwright-browser_take_screenshot` specially: it attaches the saved PNG
    to the model's input, even with inline images turned off. That would bypass
    `view` and send the model a second image. Naming the server `web` keeps
    `view` the only way pixels reach the model.

## Build

**What you'll build.**

![Terminal output of the allow-list check with three numbered outlines: 1 builtin:view, 2 custom:finish_run, 3 the four mcp:web browser tools.](../assets/workshop/02-build-map.webp){ width="940" loading="lazy" }

- ❶ **`builtin:view`**: lets the model see the saved screenshots.
- ❷ **`custom:finish_run`**: your app's tool for the decision.
- ❸ **Four Playwright tools**: open the page, read its structure, wait, and save a full-page PNG.

The same numbers mark the highlighted lines in the reference solution below.
The skeleton's `TODO` numbers are a separate list.

### 1. Your turn: write the allow-list

!!! question "Why an allow-list and not every tool?"

    Every tool you leave out is an action the model cannot take, whatever a
    webpage tells it.
    Narrow tools also keep the trace readable: each line is a decision you can
    check.

In `starter.py`, replace the whole `allowed_tools()` function, from
`def allowed_tools() -> ToolSet:` through its `raise NotImplementedError`
line, with a function that follows this contract:

| Capability | Provider | Purpose |
| --- | --- | --- |
| `view` | Built-in runtime tool | Give the model the pixels: `after.png` on a first run, then `comparison.png` with both captures side by side. |
| `finish_run` | Your application (`workshop_support.py`) | Stage the decision and observations for a safe local write. |
| `browser_navigate`, `browser_snapshot`, `browser_wait_for` | Playwright MCP | Open the page, read its structure, and wait if needed. |
| `browser_take_screenshot` | Playwright MCP | Save a full-page PNG. |

```python title="Your turn: starter.py"
def allowed_tools() -> ToolSet:
    allowed = ToolSet()
    # TODO 1: add the built-in "view" tool and the custom "finish_run" tool.
    # TODO 2: for each name in MCP_TOOLS, add the MCP tool f"web-{name}".
    return allowed
```

??? tip "Hint: chain the calls"

    `add_builtin`, `add_custom`, and `add_mcp` return the `ToolSet`, so you can
    chain them: `ToolSet().add_builtin("view").add_custom("finish_run")`.

??? success "Reference solution"

    ```python title="starter.py" hl_lines="2 3 4 5 6"
    def allowed_tools() -> ToolSet:
        # ❶ ❷
        allowed = ToolSet().add_builtin("view").add_custom("finish_run")
        # ❸
        for name in MCP_TOOLS:
            allowed.add_mcp(f"web-{name}")
        return allowed
    ```

**Run:** list your allow-list without a model call:

```sh
python -c "from starter import allowed_tools; print(*allowed_tools().to_list(), sep='\n')"
```

You see the six source-qualified names from the picture, and no wildcard or
shell access.

**Catch up:** `python checkpoints/restore.py 02` copies this lesson's finished
`starter.py` over yours, after backing yours up to `.checkpoint-backups/`;
`python checkpoints/restore.py undo` brings yours back.

## Try one

- **Take away the eyes.** Remove `.add_builtin("view")` and run the check:
  five lines. This agent could capture the page but never see it, and the
  guard refuses `finish_run` until the new capture was viewed. Put it back.
- **See what you left out.** Compare `MCP_TOOLS` with the
  [tools in the Playwright MCP README](https://github.com/microsoft/playwright-mcp/blob/v0.0.86/README.md):
  you opted into four.

[Next: connect the SDK session](03-connect-the-session.md).

# Meet the watcher

Start the page your agent will watch and get to know your files. No model call
yet. Complete [Getting ready](../getting-ready.md) first.

## Start the demo page

From the repository root:

```sh
npm run demo
```

Keep this terminal running and open a second one for the lessons. Coming back
later, for example on the workshop day? Start the demo again the same way. In
**Ports**, open port **8000** with **Open in Browser**, and leave it private.
The agent runs inside the Codespace, so it always uses
`http://127.0.0.1:8000/`, never the forwarded `app.github.dev` address.
Working locally? Open `http://127.0.0.1:8000/` in your browser.

### The page you will watch

![The demo page Orbit with three numbered outlines: 1 the price $19 / month, 2 the blue launch marker circle, 3 the two cards side by side.](../assets/workshop/00-build-map.webp){ width="1080" loading="lazy" }

- ❶ **The price**: the text you change in lesson 05.
- ❷ **The launch marker**: an SVG circle whose color you change in lesson 05, without changing any text.
- ❸ **The cards**: two columns side by side. Changing the layout is an optional experiment.

The same numbers mark the lines that produce them. Nothing to edit yet:

```html title="demo/index.html (excerpt)" hl_lines="1 2 5 6 12 13"
<!-- ❸ -->
<div class="cards">
  <section>
    <h2>Starter plan</h2>
    <!-- ❶ -->
    <p class="price">$19 / month</p>
    <p>Includes 5 projects and email support.</p>
  </section>
  <section>
    <h2>Launch marker</h2>
    <svg width="200" height="180" viewBox="0 0 200 180" role="img" aria-label="Launch marker">
      <!-- ❷ -->
      <circle cx="100" cy="90" r="70" fill="#2563eb"/>
```

The page has no timestamps, ads, animation, cookies, or external assets, so
every run sees the same pixels until you edit the file.

## Your file and the provided ones

| File | Role |
| --- | --- |
| `starter.py` | **Yours.** Three exercises: the goal, the tools, and the session. |
| `watch.py` | Provided. The finished watcher and its command line; `starter.py` reuses its runner. |
| `workshop_support.py` | Provided. Run folders, the `finish_run` tool, the guard that checks every tool call, the image that joins two captures, and safe report writing. |
| `playwright-mcp.config.json` | Provided. How Playwright MCP launches Chromium: headless, 1280 × 800, no inline images. |
| `demo/index.html` | The page you watch and change. |

!!! question "Why are some files provided?"

    Storage, locking, path checks, and report writing matter in any agent app,
    but they are not about the SDK. Keeping them apart leaves
    `starter.py` for the three decisions you are here to make.

Read the provided files whenever you like; you do not edit them. The
[reference](../reference.md#files) describes each one.

Run the unfinished starter to see where you stand:

```sh
python starter.py http://127.0.0.1:8000/
```

It stops with `starter.py: error: write your TASK in starter.py first`. No
model is called.

## How each lesson works

1. **Read why.** Every step opens with the reason behind the design.
2. **Write the code.** Each exercise gives a contract table and a skeleton
   titled **Your turn: starter.py**: paste it over the stub in `starter.py`,
   then fill in the `TODO` lines. The reference solution is folded underneath
   if you get stuck.
3. **Run the check**, then **try one** experiment.

Each exercise replaces one marked part of `starter.py`: the line that ends in
`# Lesson 1: ...`, then the functions that say `# Lesson 2: ...` and
`# Lesson 3: ...`.

Fell behind or broke something? `python checkpoints/restore.py 02` copies a
lesson's finished `starter.py` over yours, after backing yours up to
`.checkpoint-backups/`; `python checkpoints/restore.py undo` brings yours back.

## Try one

- **Read the defaults.** Run `python watch.py --help` and find the default
  model, the overall timeout, and the AI-credit cap.
- **Read the rules.** Find `SYSTEM_RULES` near the top of `watch.py`: the
  standing instructions your goal joins in lesson 01.

[Next: give the agent a goal](01-give-a-goal.md).

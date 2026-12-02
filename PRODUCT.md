# Product

<!-- impeccable:product-schema 1 -->

## Platform

web

## Stack

A Zensical documentation site, published to GitHub Pages, guides a small
Python command-line app. English (`zensical.toml`, `docs/en/`) and Simplified
Chinese (`zensical.zh.toml`, `docs/zh/`) are built as sibling sites under
`/en/` and `/zh/`, sharing one media folder. The app uses the Microsoft Copilot
SDK (formerly GitHub Copilot SDK) for Python with the official Playwright MCP
server on Node 22. Every lesson and Go-further exercise must run in GitHub
Codespaces (the primary environment), locally on macOS, and locally on native
Windows with PowerShell; Linux and WSL work like macOS.

## Users

Experienced developers in a 60-minute, hands-on conference workshop. They
arrive from a slide deck's QR code, which opens this repository's README, and
build in their own Codespace with their own GitHub Copilot access. Some read
Simplified Chinese more comfortably than English.

## Product Purpose

Learners build an autonomous webpage watcher: an agent gets one goal, browses a
page with Playwright MCP, inspects screenshots with the built-in `view` tool,
and saves a Markdown report only when it finds a meaningful change.

Success: within the hour, each learner completes the three `starter.py`
exercises, sees a baseline, an unchanged, and a changed run, and can say who
does what. The model chooses actions and judges images, MCP browses, the SDK
runtime runs the loop, and the application bounds capabilities, cost, and
output.

## Positioning

An agent loop, not a script that captures a page and asks AI to summarize it.
One `send_and_wait` call lets the SDK run every model and tool iteration; the
application supplies an explicit tool allow-list (`mode="empty"`), a permission
policy and hooks, an AI-credit cap, and durable output.

## Operating Context

- Learners edit one file, `starter.py`, in three exercises: the goal, the tool
  allow-list, and the session. `watch.py` is the working reference;
  `workshop_support.py` provides storage and guards.
- The fixture in `demo/` is served by `npm run demo` on 127.0.0.1:8000.
  Learners change its price text and its SVG colour to trigger changes.
- Sign-in: in Codespaces, the SDK's credential order picks up the Codespace's
  `GITHUB_TOKEN`, which carries the owner's own Copilot access. The fallback is
  `gh auth login` (prefixed with `env -u GITHUB_TOKEN -u GH_TOKEN`) or
  `COPILOT_GITHUB_TOKEN`.
- Every run makes model requests. A run costs about 1.4 AI credits with
  claude-haiku-4.5 and about 0.2 with gpt-5.6-luna (recorded runs); the
  per-session cap defaults to the runtime minimum of 30.
- Any vision model that accepts PNG works, including models that accept one
  image per prompt: the runner joins the previous and current captures in
  comparison.png, and the agent views that one image.
- The hour: 1 goal (10 min), 2 tools (10), 3 session (15), 4 the complete
  loop (10), 5 text and image changes (10), 6 boundaries and stopping (5).
  Codespace setup and sign-in are pre-work.
- The English lesson pages are the source of truth for every `starter.py`
  edit. `tests/lesson_replay.py` regenerates `checkpoints/`, and the tests fail
  on drift. `python checkpoints/restore.py NN` lets learners catch up.
- The README is the QR target. The deck's QR card quotes its title and first
  paragraph, so both must stay unchanged.
- Validation: Codespaces and macOS are verified with live runs. Windows is
  covered by CI tests without model calls; live Windows runs are untested
  until a Windows machine is available (user decision, December 2026).

## Capabilities and Constraints

- Pinned: `microsoft-copilot-sdk` 2.0.4 (runtime 1.0.117) and
  `@playwright/mcp` 0.0.86. Experimental APIs carry the label the SDK source
  gives them, quoted.
- Naming: "Microsoft Copilot SDK (formerly GitHub Copilot SDK)". GitHub
  Copilot, GitHub Copilot CLI, and the other GitHub Copilot products keep their
  names. Never "Microsoft 365 Copilot".
- Repository files use public registries only; `package-lock.json` resolves to
  registry.npmjs.org.
- No tokens, credentials, or personal paths in the repository, captures, or
  published pages.
- The watcher does semantic visual comparison, not deterministic visual
  regression testing. Use only the demo or authorized public pages.
- Go further D (`sandbox_demo.py`) gives an agent a shell and confines its
  commands with the SDK's experimental sandbox: Seatbelt on macOS, Bubblewrap
  on Linux, ProcessContainer on Windows. In Codespaces, Bubblewrap needs the
  dev container's `securityOpt` (seccomp, AppArmor, and system paths
  unconfined); the user approved this for every participant's Codespace.

## Brand Commitments

- The guide follows https://jeffrey-groneberg.github.io/the-mai-workshop/, the
  user's explicit reference: native Zensical styling with no custom CSS,
  fonts, palette, or template overrides. Lessons put the result first, open
  each step with a "why" callout, use build maps whose numbered outlines match
  highlighted code, give exercises a contract table and a folded reference
  solution, and end with a run check, a catch-up checkpoint, and "Try one"
  experiments.
- The guide is bilingual, English and Simplified Chinese, with a language
  switcher (user request). Code blocks and heading anchors are identical in
  both languages.
- The repository name stays `ghcp-sdk-workshop`.

## Evidence on Hand

- Terminal traces, generated reports, and screenshots recorded from live runs
  in a Codespace, under `docs/en/assets/workshop/`.
- MAI-Image-2.7 explanatory diagrams, labelled as AI-generated, with prompts,
  revisions, and an OCR text audit.
- SDK 2.0.4 runs verified in Codespaces and on macOS (November 2026).
- No testimonials, attendance figures, or benchmarks exist; do not invent any.

## Product Principles

1. Show the agent at work: every claim about the loop is backed by a trace or
   a file the learner will see.
2. Boundaries are the lesson: capabilities, permissions, cost, and output stay
   explicit and narrow.
3. One file to edit, one marker per edit, a checkpoint for every exercise.
4. Quote names, versions, and experimental labels; never paraphrase them.
5. Both languages teach the same code.

## Accessibility & Inclusion

- Every capture and diagram has alt text that names what it shows; the
  walkthrough animation has a static alternative for reduced motion.
- Simplified Chinese is a complete second language with identical code and
  anchors.
- Navigation stays native and keyboard-operable; numbered outlines and legends
  never rely on colour alone.

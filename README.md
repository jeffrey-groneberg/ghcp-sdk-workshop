# Build an autonomous webpage watcher with the Microsoft Copilot SDK

A **60-minute Python workshop** on **Microsoft Copilot SDK 2.0** (formerly GitHub Copilot SDK): give an agent one goal, let it browse with **official Playwright MCP**, inspect screenshots with the built-in **`view`** tool, and save a Markdown report when it finds meaningful changes.

<a href="https://jeffrey-groneberg.github.io/ghcp-sdk-workshop/en/">
  <picture>
    <source media="(prefers-reduced-motion: reduce)" srcset="docs/en/assets/workshop/walkthrough-poster.webp">
    <img src="docs/en/assets/workshop/walkthrough.gif" width="880" alt="A real run recorded in a Codespace: the watcher records a baseline, the price on the demo page changes, the next run reports changed, and the report shows the before and after screenshots.">
  </picture>
</a>

## [Start the workshop](https://jeffrey-groneberg.github.io/ghcp-sdk-workshop/en/)

The guide at **[jeffrey-groneberg.github.io/ghcp-sdk-workshop](https://jeffrey-groneberg.github.io/ghcp-sdk-workshop/en/)** takes you from the skeleton in `starter.py` to the run above in seven short lessons, with folded solutions and checkpoints to catch up. Work in a Codespace or on your own machine. Also in [中文](https://jeffrey-groneberg.github.io/ghcp-sdk-workshop/zh/).

[![Open in GitHub Codespaces](https://github.com/codespaces/badge.svg)](https://codespaces.new/jeffrey-groneberg/ghcp-sdk-workshop)

## Join the workshop

Scan the QR code to open [jeffrey-groneberg/ghcp-sdk-workshop](https://github.com/jeffrey-groneberg/ghcp-sdk-workshop) on your own device.

<a href="assets/repository-qr.png">
  <img src="assets/repository-qr.png" alt="QR code for the jeffrey-groneberg/ghcp-sdk-workshop repository" width="450">
</a>

[Open the full-size QR code for projection](assets/repository-qr.png).

## Maintainers

The guide's source is in [`docs/en`](docs/en) and [`docs/zh`](docs/zh). The English lesson pages are the source of truth for `starter.py`, and the Chinese pages repeat their code blocks exactly. The [reference](docs/en/reference.md#for-maintainers) explains each check.

```bash
python -m unittest discover -s tests -v
npm run test:mcp
python tests/lesson_replay.py --check
python -m pip install -r requirements-docs.txt && python tests/build_guide.py
node tests/workshop_media.mjs
```

Every push to `main` that passes the Check workflow (offline tests on Linux, macOS, and Windows) publishes the guide to GitHub Pages. The workshop pins `microsoft-copilot-sdk` 2.0.4 (runtime 1.0.117) and Playwright MCP 0.0.86; see the guide's [versions and sources](docs/en/reference.md#versions-and-sources).

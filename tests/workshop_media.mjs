// Regenerate the guide's workshop media from real recorded runs.
//
//   node tests/workshop_media.mjs        (from the repository root; needs FFmpeg and cwebp)
//
// tests/fixtures/recordings/ holds the output of real learner runs, recorded line by line with
// timestamps in a Codespace, plus the run folders they produced. Nothing here calls a model.
// Build maps (NN-build-map.webp) add numbered outlines around what each lesson produces; the
// outlines exist only in the capture, not in the terminal or the page.

import { execFileSync } from "node:child_process";
import { mkdtempSync, readFileSync, rmSync, statSync, writeFileSync } from "node:fs";
import { tmpdir } from "node:os";
import path from "node:path";
import { fileURLToPath, pathToFileURL } from "node:url";

import { chromium } from "playwright";

const ROOT = fileURLToPath(new URL("../", import.meta.url));
const RECORDINGS = path.join(ROOT, "tests/fixtures/recordings");
const OUT = path.join(ROOT, "docs/en/assets/workshop");
const COLOR = "#4051b5"; // Zensical's default primary color.
const SCALE = 2;
const TEMP = mkdtempSync(path.join(tmpdir(), "workshop-media-"));
const BUILD_MAPS = [];
const IMAGES = [];

const recording = (name) => JSON.parse(readFileSync(path.join(RECORDINGS, `${name}.json`), "utf8"));
const escape = (text) => text.replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;");
const dataUrl = (file) => `data:image/png;base64,${readFileSync(file).toString("base64")}`;

const STYLE = `
  * { box-sizing: border-box; }
  body { margin: 0; padding: 24px; background: #ffffff; }
  .terminal { width: var(--width); border: 1px solid #d0d7de; border-radius: 10px; overflow: hidden;
              background: #ffffff; color: #1f2328;
              font: 14px/1.6 "SF Mono", Menlo, Consolas, "DejaVu Sans Mono", monospace; }
  .bar { display: flex; justify-content: space-between; padding: 7px 16px; background: #f6f8fa;
         border-bottom: 1px solid #d0d7de; color: #57606a; font-size: 12px; }
  .screen { padding: 14px 18px 16px var(--gutter); height: var(--height); overflow: hidden; }
  .row { white-space: pre-wrap; overflow-wrap: anywhere; min-height: 1.6em; }
  .cmd .text { font-weight: 700; }
  .prompt { color: #57606a; margin-left: -1.6ch; }
  .text { display: inline; }
  .row.mark-start { margin-top: 12px; } .row.mark-end { margin-bottom: 12px; }
`;

function terminalPage(rows, { width = 900, height = "auto", title = "bash", gutter = 64 } = {}) {
  const body = rows.map(({ text, command, start, end }) => {
    const classes = ["row", command && "cmd", start && "mark-start", end && "mark-end"].filter(Boolean).join(" ");
    const prompt = command ? '<span class="prompt">$ </span>' : "";
    return `<div class="${classes}">${prompt}<span class="text">${escape(text)}</span></div>`;
  }).join("");
  return `<!doctype html><html lang="en"><head><meta charset="utf-8"><style>${STYLE}
    :root { --width: ${width}px; --gutter: ${gutter}px; --height: ${height === "auto" ? "auto" : `${height}px`}; }</style></head>
    <body><div class="terminal" id="region"><div class="bar"><span>${escape(title)}</span>
    <span>/workspaces/ghcp-sdk-workshop</span></div><div class="screen" id="screen">${body}</div></div></body></html>`;
}

function runRows(name) {
  const run = recording(name);
  return [{ text: run.command, command: true }, ...run.lines.map(([, text]) => ({ text }))];
}

function rowsMatching(rows, prefixes) {
  return prefixes.map((prefix) => {
    const index = rows.findIndex((row) => row.text.startsWith(prefix));
    if (index < 0) throw new Error(`No recorded line starts with ${JSON.stringify(prefix)}`);
    return index;
  });
}

// A mark is {groups: [[firstRow, lastRow], ...], badge: "left" | "right"}: each group gets an
// outline with the mark's number, around the text of rows firstRow..lastRow.
async function overlay(page, marks, region) {
  return page.evaluate(([marks, region, color]) => {
    const pageBox = (elements) => {
      const boxes = elements.flatMap((element) => [...element.getClientRects()])
        .filter((box) => box.width && box.height);
      if (!boxes.length) throw new Error("Build map target is not visible");
      const left = Math.min(...boxes.map((box) => box.left)) + scrollX;
      const top = Math.min(...boxes.map((box) => box.top)) + scrollY;
      return { left, top, width: Math.max(...boxes.map((box) => box.right)) + scrollX - left,
               height: Math.max(...boxes.map((box) => box.bottom)) + scrollY - top };
    };
    const layer = document.createElement("div");
    Object.assign(layer.style, { position: "absolute", left: "0", top: "0", zIndex: "2147483647",
                                 pointerEvents: "none" });
    document.body.append(layer);
    marks.forEach((mark, index) => {
      mark.groups.forEach((group) => {
        const elements = typeof group === "string"
          ? [...document.querySelectorAll(group)]
          : [...document.querySelectorAll(".row")].slice(group[0], group[1] + 1)
              .map((row) => row.querySelector(".text"));
        if (!elements.length) throw new Error(`No element for build map mark ${index + 1}`);
        const box = pageBox(elements);
        const frame = document.createElement("div");
        Object.assign(frame.style, { position: "absolute", left: `${box.left - 7}px`, top: `${box.top - 7}px`,
                                     width: `${box.width + 14}px`, height: `${box.height + 14}px`,
                                     border: `3px solid ${color}`, borderRadius: "14px", boxSizing: "border-box",
                                     boxShadow: "0 0 0 2px rgba(255, 255, 255, 0.85)" });
        const badge = document.createElement("div");
        badge.textContent = String(index + 1);
        Object.assign(badge.style, { position: "absolute", [mark.badge === "right" ? "right" : "left"]: "-44px",
                                     top: "-3px", width: "30px", height: "30px", borderRadius: "50%",
                                     background: color, color: "#fff",
                                     font: "700 16px/30px system-ui, -apple-system, sans-serif",
                                     textAlign: "center", boxShadow: "0 0 0 3px #fff" });
        frame.append(badge);
        layer.append(frame);
      });
    });
    const area = pageBox([document.querySelector(region), ...layer.querySelectorAll("div > div")]);
    const padding = 20;
    const left = Math.max(0, area.left - padding);
    const top = Math.max(0, area.top - padding);
    return { x: left, y: top, width: Math.round(area.left - left + area.width + padding),
             height: Math.round(area.top - top + area.height + padding) };
  }, [marks, region, COLOR]);
}

function saveWebp(png, name) {
  execFileSync("cwebp", ["-quiet", "-lossless", "-z", "6", png, "-o", path.join(OUT, name)]);
}

async function capture(browser, { name, html, url, viewport = { width: 1000, height: 800 }, marks, region = "#region", map = true }) {
  const page = await browser.newPage({ viewport, deviceScaleFactor: SCALE });
  if (url) await page.goto(url, { waitUntil: "load" });
  else await page.setContent(html, { waitUntil: "load" });
  await page.evaluate(() => document.fonts.ready);
  const clip = await overlay(page, marks, region);
  const png = path.join(TEMP, `${name}.png`);
  await page.screenshot({ path: png, clip, fullPage: true, animations: "disabled" });
  await page.close();
  saveWebp(png, `${name}.webp`);
  if (map) BUILD_MAPS.push({ file: `${name}.webp`, marks: marks.length, width: clip.width });
  else IMAGES.push({ file: `${name}.webp`, width: clip.width });
}

// Marked groups get extra space above and below, so outlines on neighboring lines never touch.
function terminalMap(name, rows, marks, width = 900) {
  const resolved = marks.map((mark) => ({
    badge: mark.badge ?? "left",
    groups: mark.groups.map((group) => rowsMatching(rows, group.length === 1 ? [group[0], group[0]] : group)),
  }));
  const spaced = rows.map((row) => ({ ...row }));
  for (const [first, last] of resolved.flatMap((mark) => mark.groups)) {
    spaced[first].start = true;
    spaced[last].end = true;
  }
  return { name, html: terminalPage(spaced, { width }), marks: resolved };
}

function reportHtml(run, { imageWidth, width = 760, gutter = 72 }) {
  const folder = path.join(RECORDINGS, "runs", run);
  const inline = (text) => escape(text.replace(/\\(.)/g, "$1"))
    .replace(/\*\*(.+?)\*\*/g, "<strong>$1</strong>");
  const blocks = [];
  let list = null;
  for (const line of readFileSync(path.join(folder, "report.md"), "utf8").split("\n")) {
    if (!line.startsWith("- ") && list) { blocks.push(`<ul>${list.join("")}</ul>`); list = null; }
    const image = line.match(/^!\[(.+)\]\((.+)\)$/);
    if (image) {
      blocks.push(`<p class="shot"><img alt="${image[1]}" src="${dataUrl(path.join(folder, image[2]))}"></p>`);
    } else if (/^### /.test(line)) blocks.push(`<h3 class="shot-title">${inline(line.slice(4))}</h3>`);
    else if (/^## /.test(line)) blocks.push(`<h2${line === "## Screenshots" ? ' class="shots"' : ""}>${inline(line.slice(3))}</h2>`);
    else if (/^# /.test(line)) blocks.push(`<h1>${inline(line.slice(2))}</h1>`);
    else if (line.startsWith("- ")) (list ??= []).push(`<li class="observed">${inline(line.slice(2))}</li>`);
    else if (/^\*.+\*$/.test(line)) blocks.push(`<p><em>${inline(line.slice(1, -1))}</em></p>`);
    else if (/^\*\*(URL|Before|After):\*\*/.test(line)) blocks.push(`<p class="meta">${inline(line)}</p>`);
    else if (line.trim()) blocks.push(`<p class="summary">${inline(line)}</p>`);
  }
  return `<!doctype html><html lang="en"><head><meta charset="utf-8"><style>
    body { margin: 0; padding: 24px; background: #fff; }
    #region { width: ${width}px; padding: 8px 28px 20px ${gutter}px; color: #1f2328;
              font: 16px/1.6 -apple-system, "Segoe UI", system-ui, sans-serif; }
    h1 { font-size: 30px; margin: 12px 0 14px; padding-bottom: 8px; border-bottom: 1px solid #d8dee4; }
    h2 { font-size: 22px; margin: 22px 0 10px; padding-bottom: 6px; border-bottom: 1px solid #d8dee4; }
    h3 { font-size: 17px; margin: 14px 0 6px; }
    p { margin: 0 0 10px; } p.meta { margin: 0; } ul { margin: 0 0 10px; padding-left: 24px; }
    img { display: block; width: ${imageWidth}px; border: 1px solid #d0d7de; }
    em { color: #57606a; }
  </style></head><body><div id="region">${blocks.join("\n")}</div></body></html>`;
}

async function demoBuildMap(browser) {
  const demo = path.join(ROOT, "demo/index.html");
  const source = readFileSync(demo, "utf8");
  if (!source.includes("$19 / month") || !source.includes('fill="#2563eb"')) {
    throw new Error("Restore demo/index.html (git checkout demo/index.html) before capturing.");
  }
  await capture(browser, {
    name: "00-build-map", url: pathToFileURL(demo).href, viewport: { width: 1280, height: 800 }, region: "main",
    marks: [
      { groups: [".price"], badge: "right" },
      { groups: ["svg"], badge: "right" },
      { groups: [".cards"], badge: "left" },
    ],
  });
}

async function promptBuildMap(browser) {
  const message = readFileSync(path.join(RECORDINGS, "r03-baseline-first-user-message.txt"), "utf8");
  const rows = message.split("\n").map((text) => ({ text }));
  const contextStart = rows.findIndex((row) => row.text === "Run context:");
  Object.assign(rows[0], { start: true, end: true });
  rows[contextStart].start = true;
  rows.at(-1).end = true;
  const html = terminalPage(rows, { width: 900, title: "events.jsonl: the first user.message" });
  await capture(browser, {
    name: "01-build-map", html, marks: [
      { badge: "left", groups: [[0, 0]] },
      { badge: "left", groups: [[contextStart, rows.length - 1]] },
    ],
  });
}

async function reportBuildMap(browser) {
  await capture(browser, {
    name: "05-build-map", html: reportHtml("r05-price", { imageWidth: 400 }), marks: [
      { groups: [".summary, h2:not(.shots), .observed"], badge: "left" },
      { groups: [".meta"], badge: "left" },
      { groups: ["h2.shots, .shot-title, .shot"], badge: "left" },
    ],
  });
}

// The one image the agent viewed in the recorded unchanged run, exactly as the runner built it.
async function comparisonFigure(browser) {
  const file = path.join(RECORDINGS, "runs/r04-unchanged/comparison.png");
  const html = `<!doctype html><html lang="en"><head><meta charset="utf-8"><style>
    body { margin: 0; padding: 20px; background: #fff; }
    #region { display: inline-block; }
    img { display: block; width: 940px; border: 1px solid #d0d7de; border-radius: 8px; }
  </style></head><body><div id="region"><img alt="" src="${dataUrl(file)}"></div></body></html>`;
  await capture(browser, { name: "04-comparison", html, marks: [], map: false });
}

async function imageChange(browser) {
  const page = await browser.newPage({ viewport: { width: 1280, height: 800 } });
  await page.goto(pathToFileURL(path.join(ROOT, "demo/index.html")).href);
  const box = await page.locator("section").nth(1).boundingBox();
  await page.close();
  const crop = { x: Math.round(box.x) - 16, y: Math.round(box.y) - 16,
                 width: Math.round(box.width) + 32, height: Math.round(box.height) + 32 };
  const folder = path.join(RECORDINGS, "runs/r06-color");
  const figure = (file) => `<figure><div class="crop" style="background-image:url(${dataUrl(path.join(folder, file))})"></div>
    <figcaption>${file}</figcaption></figure>`;
  const html = `<!doctype html><html lang="en"><head><meta charset="utf-8"><style>
    body { margin: 0; padding: 20px; background: #fff; }
    #region { display: flex; gap: 28px; }
    figure { margin: 0; }
    .crop { width: ${crop.width}px; height: ${crop.height}px; border: 1px solid #d0d7de; border-radius: 8px;
            background-position: -${crop.x}px -${crop.y}px; background-repeat: no-repeat; }
    figcaption { margin-top: 8px; color: #57606a; text-align: center;
                 font: 14px/1.4 "SF Mono", Menlo, Consolas, monospace; }
  </style></head><body><div id="region">${figure("before.png")}${figure("after.png")}</div></body></html>`;
  // The recorded screenshots are 1x, so the crops are captured at 1x as well.
  const shot = await browser.newPage({ viewport: { width: 1100, height: 700 } });
  await shot.setContent(html, { waitUntil: "load" });
  const png = path.join(TEMP, "05-image-change.png");
  await shot.locator("#region").screenshot({ path: png });
  await shot.close();
  saveWebp(png, "05-image-change.webp");
  IMAGES.push({ file: "05-image-change.webp", width: readFileSync(png).readUInt32BE(16) });
}

// The walkthrough opens on a finished baseline run, so its first frame is never empty, then replays
// the price edit and the changed run line by line at a compressed pace, and ends on the report.
async function walkthrough(browser) {
  const width = 880, height = 620, pace = 0.3, minimumGap = 0.35;
  const page = await browser.newPage({ viewport: { width, height } });
  const frames = [];
  const shown = [];
  let clock = 0;
  const snap = async (seconds) => {
    await page.setContent(terminalPage(shown, { width: width - 48, height: height - 48 - 36, gutter: 18 }));
    await page.evaluate(() => { const screen = document.querySelector("#screen"); screen.scrollTop = screen.scrollHeight; });
    const file = path.join(TEMP, `frame-${String(frames.length).padStart(3, "0")}.png`);
    await page.screenshot({ path: file });
    frames.push({ file, seconds });
  };
  const replay = async (name, pause, { instant = false } = {}) => {
    const run = recording(name);
    shown.push({ text: run.command, command: true });
    if (instant) {
      run.lines.forEach(([, text]) => shown.push({ text }));
      await snap(pause);
      return;
    }
    let previous = 0;
    const times = run.lines.map(([time]) => time);
    for (let index = 0; index <= run.lines.length; index += 1) {
      const next = index < run.lines.length ? Math.max(minimumGap, (times[index] - previous) * pace) : pause;
      await snap(index === 0 ? Math.max(1.2, next) : next);
      if (index < run.lines.length) {
        shown.push({ text: run.lines[index][1] });
        previous = times[index];
      }
    }
  };
  await replay("r03-baseline", 3.2, { instant: true });
  await replay("r05-price-edit", 1.6);
  await replay("r05-price", 2.8);
  await page.setContent(reportHtml("r05-price", { imageWidth: 640, width: width - 48, gutter: 28 }));
  for (const [scroll, seconds] of [[0, 4.4], [430, 5.6]]) {
    await page.evaluate((y) => scrollTo(0, y), scroll);
    const file = path.join(TEMP, `frame-${String(frames.length).padStart(3, "0")}.png`);
    await page.screenshot({ path: file });
    frames.push({ file, seconds });
  }
  await page.close();
  clock = frames.reduce((total, frame) => total + frame.seconds, 0);

  const list = path.join(TEMP, "frames.txt");
  writeFileSync(list, frames.map((frame) => `file '${frame.file}'\nduration ${frame.seconds.toFixed(2)}`).join("\n")
    + `\nfile '${frames.at(-1).file}'\n`);
  const gif = path.join(OUT, "walkthrough.gif");
  execFileSync("ffmpeg", ["-hide_banner", "-loglevel", "error", "-y", "-f", "concat", "-safe", "0", "-i", list,
    "-vf", "split[a][b];[a]palettegen=max_colors=128:stats_mode=full[p];[b][p]paletteuse=dither=none",
    "-loop", "0", gif]);
  const poster = frames.findLast((frame, index) => index < frames.length - 2);
  saveWebp(poster.file, "walkthrough-poster.webp");
  return { file: "walkthrough.gif", width, height, frames: frames.length,
           duration_seconds: Number(clock.toFixed(2)), bytes: statSync(gif).size, poster: "walkthrough-poster.webp" };
}

const browser = await chromium.launch();
try {
  await demoBuildMap(browser);
  await promptBuildMap(browser);
  await capture(browser, terminalMap("02-build-map", runRows("r02-tools"), [
    { groups: [["builtin:view"]] },
    { groups: [["custom:finish_run"]] },
    { groups: [["mcp:playwright-browser_navigate", "mcp:playwright-browser_take_screenshot"]] },
  ]));
  await capture(browser, terminalMap("03-build-map", runRows("r03-baseline"), [
    { groups: [["[tool] playwright-browser_navigate", "[tool] playwright-browser_take_screenshot"]] },
    { groups: [["[tool] view after.png"]] },
    { groups: [["[tool] finish_run"]] },
    { groups: [["AI credits:"]] },
  ]));
  await capture(browser, terminalMap("04-build-map", runRows("r04-unchanged"), [
    { groups: [["[tool] view comparison.png"]] },
    { groups: [["Outcome: unchanged"]] },
    { groups: [["AI credits:"]] },
    { groups: [["Session journal:"]] },
  ]));
  await comparisonFigure(browser);
  await reportBuildMap(browser);
  await imageChange(browser);
  await capture(browser, terminalMap("A-build-map", runRows("r07-remember"), [
    { groups: [["AI credits:"]] },
    { groups: [["Session journal:"]] },
  ]));
  await capture(browser, terminalMap("D-build-map", runRows("d1-sandbox"), [
    { groups: [["[in the sandbox] cat", "    cat: ../other-project"]] },
    { groups: [["[in the sandbox] curl", "    curl: (6)"]] },
    { groups: [["[in the sandbox] echo saved", "    saved"]] },
  ]));
  await capture(browser, { name: "D-no-sandbox", html: terminalPage(runRows("d2-no-sandbox")), marks: [], map: false });
  const animation = await walkthrough(browser);
  const manifest = {
    capture: "Chromium renders of real runs recorded in a Codespace; outlines added in the capture",
    recordings: "tests/fixtures/recordings",
    model_calls: "none while rendering; the recorded runs used claude-haiku-4.5",
    build_maps: BUILD_MAPS,
    images: IMAGES,
    animation,
  };
  writeFileSync(path.join(OUT, "manifest.json"), `${JSON.stringify(manifest, null, 2)}\n`);
  writeFileSync(path.join(OUT, "README.txt"), [
    "Regenerate (from the repository root; FFmpeg and cwebp required):",
    "node tests/workshop_media.mjs",
    "",
    "Every terminal line, the first prompt, the reports, and the screenshots come from real",
    "learner runs recorded in a Codespace (tests/fixtures/recordings/). Build maps",
    "(NN-build-map.webp) add numbered outlines around what each lesson produces; the",
    "outlines exist only in the capture. The walkthrough replays the recorded lines at a",
    "compressed pace. No model is called while rendering, and no token is recorded.",
    "",
  ].join("\n"));
  console.log(JSON.stringify(manifest, null, 2));
} finally {
  await browser.close();
  rmSync(TEMP, { recursive: true, force: true });
}

---
name: Webpage Watcher Workshop
description: "A bilingual Zensical workshop guide that teaches an agent loop through real, annotated runs."
colors:
  theme-indigo: "#4051b5"
  signal-indigo: "#526cfe"
  why-green: "#64dd17"
  solution-green: "#00c853"
  hint-teal: "#00bfa5"
  note-blue: "#448aff"
  line-highlight-blue: "#4287ff"
  ink: "#000000de"
  ink-muted: "#0000008c"
  hairline: "#0000000d"
  table-rule: "#0000001f"
  paper: "#ffffff"
  paper-veil: "#ffffffb3"
  code-ground: "#f5f5f5"
  code-ink: "#36464e"
  terminal-ink: "#1f2328"
  terminal-muted: "#57606a"
  terminal-rule: "#d0d7de"
  terminal-bar: "#f6f8fa"
typography:
  display:
    fontFamily: "Inter, -apple-system, BlinkMacSystemFont, Helvetica, Arial, sans-serif"
    fontSize: "1.40625rem"
    fontWeight: 700
    lineHeight: 1.3
    letterSpacing: "-0.025em"
  headline:
    fontFamily: "Inter, -apple-system, BlinkMacSystemFont, Helvetica, Arial, sans-serif"
    fontSize: "1.125rem"
    fontWeight: 700
    lineHeight: 1.4
    letterSpacing: "-0.025em"
  title:
    fontFamily: "Inter, -apple-system, BlinkMacSystemFont, Helvetica, Arial, sans-serif"
    fontSize: "0.9375rem"
    fontWeight: 700
    lineHeight: 1.5
    letterSpacing: "-0.01em"
  body:
    fontFamily: "Inter, -apple-system, BlinkMacSystemFont, Helvetica, Arial, sans-serif"
    fontSize: "0.75rem"
    fontWeight: 400
    lineHeight: 1.8
    letterSpacing: "-0.01em"
  body-compact:
    fontFamily: "Inter, -apple-system, BlinkMacSystemFont, Helvetica, Arial, sans-serif"
    fontSize: "0.64rem"
    fontWeight: 400
    lineHeight: 1.8
    letterSpacing: "-0.01em"
  label:
    fontFamily: "Inter, -apple-system, BlinkMacSystemFont, Helvetica, Arial, sans-serif"
    fontSize: "0.7rem"
    fontWeight: 400
    lineHeight: 1.3
  site-title:
    fontFamily: "Inter, -apple-system, BlinkMacSystemFont, Helvetica, Arial, sans-serif"
    fontSize: "0.9rem"
    fontWeight: 700
    lineHeight: "2.4rem"
    letterSpacing: "-0.025em"
  code:
    fontFamily: "\"JetBrains Mono\", SFMono-Regular, Consolas, Menlo, monospace"
    fontSize: "0.64rem"
    fontWeight: 400
    lineHeight: 1.5
  code-title:
    fontFamily: "Inter, -apple-system, BlinkMacSystemFont, Helvetica, Arial, sans-serif"
    fontSize: "0.6375rem"
    fontWeight: 700
  capture-mono:
    fontFamily: "\"SF Mono\", Menlo, Consolas, \"DejaVu Sans Mono\", monospace"
    fontSize: "14px"
    fontWeight: 400
    lineHeight: 1.6
rounded:
  hairline: "0.1rem"
  sm: "0.2rem"
  md: "0.4rem"
  pill: "1.6rem"
  capture-frame: "10px"
  capture-outline: "14px"
  capture-badge: "50%"
spacing:
  xs: "0.2rem"
  sm: "0.4rem"
  md: "0.8rem"
  lg: "1.2rem"
  capture-clearance: "7px"
  capture-group-gap: "12px"
  capture-gutter: "64px"
components:
  link:
    textColor: "{colors.theme-indigo}"
  code-block:
    backgroundColor: "{colors.code-ground}"
    textColor: "{colors.code-ink}"
    typography: "{typography.code}"
    rounded: "{rounded.md}"
    padding: "0.8203125em 1.25em"
  code-title:
    backgroundColor: "{colors.code-ground}"
    textColor: "{colors.ink}"
    typography: "{typography.code-title}"
    rounded: "{rounded.md}"
    padding: "0.6617647059em 1.1764705882em"
  inline-code:
    backgroundColor: "{colors.code-ground}"
    textColor: "{colors.code-ink}"
    rounded: "{rounded.sm}"
    padding: "0.2em 0.4em"
  callout-why:
    backgroundColor: "#64dd171a"
    textColor: "{colors.ink}"
    typography: "{typography.body-compact}"
    rounded: "{rounded.md}"
    padding: "0 0.8rem"
  fold-hint:
    backgroundColor: "#00bfa51a"
    textColor: "{colors.ink}"
    typography: "{typography.body-compact}"
    rounded: "{rounded.md}"
    padding: "0 0.8rem"
  fold-reference-solution:
    backgroundColor: "#00c8531a"
    textColor: "{colors.ink}"
    typography: "{typography.body-compact}"
    rounded: "{rounded.md}"
    padding: "0 0.8rem"
  table:
    backgroundColor: "{colors.paper}"
    textColor: "{colors.ink}"
    typography: "{typography.body-compact}"
    rounded: "{rounded.hairline}"
    padding: "0.9375em 1.25em"
  header:
    backgroundColor: "{colors.paper-veil}"
    textColor: "{colors.ink}"
    typography: "{typography.site-title}"
    height: "2.4rem"
  tab:
    textColor: "{colors.ink}"
    typography: "{typography.label}"
    height: "2.4rem"
  nav-link:
    textColor: "{colors.ink}"
    typography: "{typography.label}"
    rounded: "{rounded.md}"
    padding: "0.35rem 0.8rem"
  nav-link-hover:
    backgroundColor: "{colors.hairline}"
    textColor: "{colors.ink}"
  search-button:
    backgroundColor: "{colors.hairline}"
    textColor: "{colors.ink}"
    typography: "{typography.label}"
    rounded: "{rounded.md}"
    width: "8.9rem"
    height: "1.6rem"
  back-to-top:
    backgroundColor: "{colors.paper-veil}"
    textColor: "{colors.ink-muted}"
    typography: "{typography.label}"
    rounded: "{rounded.pill}"
    padding: "0.5rem 0.9rem 0.5rem 0.7rem"
  build-map-frame:
    backgroundColor: "{colors.paper}"
    textColor: "{colors.terminal-ink}"
    typography: "{typography.capture-mono}"
    rounded: "{rounded.capture-frame}"
    padding: "14px 18px 16px 64px"
    width: "900px"
  build-map-title-bar:
    backgroundColor: "{colors.terminal-bar}"
    textColor: "{colors.terminal-muted}"
    padding: "7px 16px"
  build-map-outline:
    rounded: "{rounded.capture-outline}"
    padding: "{spacing.capture-clearance}"
  build-map-badge:
    backgroundColor: "{colors.theme-indigo}"
    textColor: "{colors.paper}"
    rounded: "{rounded.capture-badge}"
    size: "30px"
---

# Design System: Webpage Watcher Workshop

## Overview

**Creative North Star: "The Annotated Run"**

The page is Zensical's modern theme exactly as it ships. Neither config sets a palette, a font, a template directory, extra CSS or extra JavaScript, and a test fails if one appears. Everything around the content belongs to the theme: white paper, 87% black Inter, underlined indigo links, tinted callouts, gray titled code blocks, tabs across the top, and a blurred sticky header with search and a language switcher. This project authors none of it.

The identity lives in what the guide puts on that page. Each lesson shows a real run, recorded in a Codespace and rendered as a light terminal capture, with indigo outlines numbered ❶ to ❹ around the lines the learner's code produces. The same numbers label the highlighted lines in the reference solution, so every trace line points back to the option that caused it. Diagrams made with MAI-Image-2.7 explain the loop and say they are generated; captures prove that it ran.

Density is a technical manual's: one reading column, 15 px text on a 27 px line, short paragraphs, tables for contracts and options, folds for hints and answers. The guide rejects the README wall of steps and code dumps with no evidence of what the agent did. English and Simplified Chinese are the same site twice, with the same code, media and anchors.

**Key Characteristics:**
- Native Zensical modern theme, untouched, enforced by a test in both languages.
- One indigo: captures and diagrams borrow the theme's primary (#4051b5).
- Real evidence only: terminal lines, reports and screenshots from recorded runs.
- A fixed lesson anatomy: why-callout, build map and legend, contract table, skeleton, folded solution, run check, catch up, try one.
- Two languages as sibling sites with identical code blocks, images, links and heading anchors.
- Plain, direct sentences with no em dash, en dash or arrow.

## Colors

The theme's light default: white paper, translucent black ink, two indigos for links and state, and the admonition hues as 10% washes. Captures add a cool gray terminal set that lives only inside rasters.

### Primary
- **Theme Indigo** (#4051b5): Zensical's default primary. Link text, the current section in "On this page", and the one color this project authors: every build-map outline and badge, and the accent named in every diagram prompt. 6.9:1 on white.

### Secondary
- **Signal Indigo** (#526cfe): Zensical's default accent, used for state. Hover on links, breadcrumbs and menu items, focus outlines, the copy icon under the pointer, the current page in the sidebar, the back-to-top pill on hover and the "Copied to clipboard" toast. It measures 4.3:1 on white, and white text on it measures the same.

### Tertiary
Theme-owned admonition and highlight hues. Each shows as a small Lucide icon and as a 10% wash behind its box; the text on the wash stays Ink.
- **Why Green** (#64dd17): the `question` callout that opens each step with a "Why ...?" title.
- **Solution Green** (#00c853): the folded "Reference solution".
- **Hint Teal** (#00bfa5): folded "Hint: ..." boxes.
- **Note Blue** (#448aff): the open "See a run in action" walkthrough on the home page; a bare `<details>` takes this style.
- **Line Highlight Blue** (#4287ff): highlighted code lines, as a 10% band with a 2 px rule on its left edge. This is the theme's rendering of `hl_lines`, and the guide uses it only for build-map labels.

### Neutral
- **Ink** (#000000de): text and headings, 87% black; 16.1:1 on white.
- **Muted Ink** (#0000008c): breadcrumbs, inactive content-tab labels, table-of-contents entries already scrolled past, the back-to-top label and code comments; 4.7:1 on white.
- **Hairline** (#0000000d): the rule under the header and the tabs, the footer's top rule, the divider under a code title, the search pill and the hover wash on sidebar links.
- **Table Rule** (#0000001f): table frames and row rules.
- **Paper** (#ffffff): the page, tables and menus.
- **Paper Veil** (#ffffffb3): the sticky header, the mobile drawer and floating buttons, always over an 8 px backdrop blur.
- **Code Ground** (#f5f5f5): code blocks, code titles and inline code.
- **Code Ink** (#36464e): code text; 9.0:1 on Code Ground. Syntax colors are the theme's Pygments set.
- **Terminal Ink** (#1f2328): terminal and report text inside captures.
- **Terminal Muted** (#57606a): the capture title bar and the `$` prompt.
- **Terminal Rule** (#d0d7de): the 1 px capture frame and its title-bar divider.
- **Terminal Bar** (#f6f8fa): the capture title-bar ground.

### Named Rules
**The Untouched Theme Rule.** Neither config sets `palette`, `font` or `custom_dir`, and neither adds `extra_css` or `extra_javascript`; `test_guide_uses_native_zensical_styling_in_both_languages` fails if one appears. A color here changes only when Zensical changes it.

**The One Indigo Rule.** The project authors one color, and it is the theme's own primary. Theme Indigo (#4051b5) draws every build-map outline and badge, and every diagram prompt names it as the single accent, so the page, the captures and the diagrams share one indigo.

**The State Accent Rule.** Signal Indigo marks hover, focus and the current page, and nothing else. Resting text in content, captures and diagrams never uses it.

## Typography

**Display Font:** Inter (with -apple-system, BlinkMacSystemFont, Helvetica, Arial, sans-serif)
**Body Font:** Inter (same stack)
**Label/Mono Font:** JetBrains Mono (with SFMono-Regular, Consolas, Menlo, monospace)

**Character:** One even, neutral sans for everything a reader reads and one open mono for everything they copy. Both are the theme's defaults, loaded from Google Fonts with `display=fallback`.

### Hierarchy
Sizes are rem against the theme's root of 20 px (125%), which rises to 22 px from a 1600 px viewport and 24 px from 2000 px. Pixel values below are at the 20 px root.
- **Display** (700, 1.40625rem = 28.1 px, line-height 1.3, tracking -0.025em): the page title, one per page.
- **Headline** (700, 1.125rem = 22.5 px, 1.4, -0.025em): sections such as "How it works", "Build" and "Try one".
- **Title** (700, 0.9375rem = 18.75 px, 1.5, -0.01em): numbered steps such as "1. Your turn: write `build_session()`".
- **Body** (400, 0.75rem = 15 px, 1.8 = 27 px, -0.01em): all prose, with bold for lead-ins (**Run:**, **Catch up:**) and key terms. At 1440 px the column is 688 px wide, so a full English line runs to about 97 to 100 characters, wider than the 65 to 75 a manual would choose; a line of Chinese holds about 45. Narrowing it takes CSS, which the theme rule forbids, so the measure is an inherited limitation and not a target.
- **Body Compact** (400, 0.64rem = 12.8 px, 1.8): text in callouts, folds and tables.
- **Label** (400, 0.7rem = 14 px, 1.3): sidebar, tabs, breadcrumbs, search and back-to-top. The current sidebar entry is 500; sidebar section names are 700.
- **Site Title** (700, 0.9rem = 18 px, -0.025em): the site name in the header, which gives way to the page title on scroll.
- **Code** (400, 0.64rem = 12.8 px, 1.5): JetBrains Mono with ligatures off, in blocks and inline.
- **Code Title** (700, 0.6375rem = 12.75 px): the file name above a code block, in Inter.
- **Capture Mono** (400, 14 px, 1.6, rendered at 2x): terminal text inside captures; commands bold.

### Named Rules
**The Default Pairing Rule.** Inter for reading and JetBrains Mono for code, both supplied by the theme. No config or page names a font.

**The No Dash Rule.** The README, both configs and every page in both languages are free of the em dash, the en dash and the arrow (U+2014, U+2013, U+2192); `test_published_text_has_no_dashes_or_arrows` enforces it. A spaced hyphen separates a number from a name ("03 - Connect the SDK session"), a middle dot separates inline links, and a colon ends a lead-in.

## Layout

The theme's centered grid, 61rem wide (1220 px at the 20 px root), holds one reading column.

- **1220 px and wider:** a 48 px sticky header with the tab row under it, then three columns: the sidebar (242 px, sections expanded), the content, and "On this page" (242 px). Breadcrumbs sit above the title on inner pages.
- **Below 1220 px:** the tabs hide and the sidebar becomes a drawer behind the header's menu button.
- **Below 960 px:** "On this page" becomes a floating button at the bottom right, and the repository link leaves the header.
- **Below 720 px:** search shrinks to an icon, and code blocks at the column edge drop their corners and run full width.
- **Content padding:** 0.7rem above, 0.8rem at the sides, 1.2rem next to a sidebar.
- **Rhythm:** more space above a heading than below it (H2 1.6em above and 0.64em below, H3 1.6em and 0.8em); callouts and folds keep 1.5625em from their neighbors; list items sit 0.5em apart.
- **Media:** every image declares its display width (build maps 900 to 1080 px, diagrams 960 by 540, the walkthrough 880 by 620) and loads lazily. The theme caps images at the column, so a 940 px build map shows at 688 px on a 1440 px screen and stays sharp because its pixels are twice the declared width.
- **Tables:** a table wider than the column scrolls sideways inside its own frame; on a 390 px phone the home page's five-column lesson table does this.
- **Page ends:** each lesson closes with an inline "Next: ..." link; the theme footer adds previous and next with arrows, and a back-to-top pill appears when the reader scrolls up.

### Named Rules
**The Same Page Rule.** English and Chinese build as sibling sites (`/en/` and `/zh/`) with the same navigation order, the same routes and the same heading anchors, so the header's language switcher lands on the same page and section. Every Chinese heading ends with its English anchor, as in `## 构建 { #build }`.

**The Declared Width Rule.** Each raster declares the width it is shown at, and its pixels follow from it: build maps at exactly twice the declared width (tested), diagrams at 2048 by 1152 for a 960 by 540 slot.

## Elevation & Depth

Flat. Nothing in the reading column casts a shadow: code blocks, callouts, folds and tables separate by wash, hairline and space. Depth belongs only to the theme's floating parts: the sticky header (Paper Veil over an 8 px blur, with a hairline once content scrolls under it), the language menu, the mobile drawer and table-of-contents popover, the back-to-top pill and the copy toast.

### Shadow Vocabulary
- **Floating** (`box-shadow: 0 0.2rem 0.5rem #0000001a, 0 0 0.05rem #00000040`): the theme's second level; the language menu, the back-to-top pill, and the mobile table-of-contents button and popover.
- **Overlay** (`box-shadow: 0 0.2rem 0.5rem #0003, 0 0 0.05rem #00000059`): the theme's third level; the open mobile drawer and the "Copied to clipboard" toast.
- **Header rule** (`box-shadow: 0 0.05rem 0 #0000000d`): the line under the header once content passes beneath it.

Inside captures, outlines carry a 2 px white keyline at 85% and badges a 3 px white ring. They separate the marks from neighboring text and are not depth.

### Named Rules
**The Flat Content Rule.** Content never casts a shadow; only the theme's floating controls do.

## Shapes

Gentle, uniform corners from the theme. Content containers (code blocks, callouts, folds, sidebar links, the search pill and menus) round at 8 px (0.4rem); inline code at 4 px (0.2rem); tables stay almost square at 2 px (0.1rem); the back-to-top pill is fully round (1.6rem). A titled code block reads as one shape: the title takes the top corners and the code the bottom ones. Captures echo the theme: the terminal frame rounds at 10 px, outlines at 14 px, and badges are circles. The diagrams use the same rounded boxes. Icons are the theme's Lucide outline set, drawn in SVG at one stroke weight.

## Components

### Code blocks
Quiet gray slabs a learner copies from.
- **Shape:** 8 px corners; with a `title`, a bold file-name bar on top, divided from the code by a hairline.
- **Color:** Code Ink on Code Ground, with the theme's syntax colors.
- **Titles:** `starter.py` for a replayable edit, `Your turn: starter.py` for an exercise skeleton, and `<file> (excerpt)` for lines quoted from a real file; a test checks that every excerpt line exists in that file. Shell commands in `sh` and `powershell` blocks stay untitled.
- **Highlights:** `hl_lines` bands mark build-map labels and the code under them, and nothing else.
- **Copy:** the theme's clipboard icon waits at the top right at 5% ink, turns Muted Ink while the block is hovered and Signal Indigo under the pointer or focus; a copy shows the toast.
- **Inline code:** Code Ground, 4 px corners, padding 0.2em 0.4em.

### Callouts and folds
Tinted boxes with no border and no side bar: 8 px corners, 0.8rem side padding, Body Compact text, and a bold title led by a Lucide icon in the box's hue.
- **Why-callout** (`!!! question "Why ...?"`): always open, Why Green. It opens each exercise and step, before the instructions, with the reason in a few sentences.
- **Hint** (`??? tip "Hint: ..."`): closed, Hint Teal.
- **Reference solution** (`??? success "Reference solution"`, "参考答案" in Chinese): closed, Solution Green, holding one titled `starter.py` block with the build-map highlights.
- **Walkthrough** (`<details open>` on the home page only): Note Blue, holding the animation and its caption.
- **Behavior:** a fold opens on click, its chevron turns a quarter turn, and its summary shows an accent focus ring.

### Tables
- **Contract table:** two columns under an empty header row (`| | |`); the left names the part (Returns, `tools`, `mcp`) and the right states the requirement, mostly in code.
- **Reference tables:** Option, Value and Effect for session options; #, Lesson, What you see, You write and Time on the home page.
- **Style:** Paper ground, Table Rule frame and row rules, 2 px corners, Body Compact text, bold header cells, cell padding 0.9375em 1.25em, and a faint row wash on hover.

### Content tabs
Platform choices (`=== "macOS, Linux, or WSL"` and `=== "Windows"`) in the theme's alternate style: labels in Muted Ink at 14 px, the selected one in Ink at weight 500 over a 1.5 px Ink indicator that slides between labels. Linked tabs keep the reader's platform across tab sets.

### Navigation
- **Header:** the sticky 48 px veil with the Lucide book-open logo, the site name, the language switcher, the search pill (8.9rem by 1.6rem on a Hairline ground, with a Ctrl+K or ⌘K hint) and the repository link with stars and forks.
- **Tabs:** Welcome, Getting ready, Local setup, Build your watcher, Go further and Reference, in 14 px Ink at 70% opacity and full opacity on hover; the current tab is weight 500 over a 1 px Ink rule.
- **Sidebar:** sections expanded, with the lesson or exercise key in each label ("00 - Meet the watcher", "A - Remember earlier runs"). Links have 8 px corners and a Hairline wash on hover. The current page shows Signal Indigo text on a 10% Signal Indigo wash (#526cfe1a) at weight 500. That pair measures 3.8:1, under 4.5:1. It is inherited and kept on purpose, because the palette may not be overridden and no native palette option reaches 4.5:1; it is recorded as a limitation, not a pattern.
- **On this page:** the right column follows the scroll and marks the current section in Theme Indigo; each heading shows its permalink on hover.
- **Language switcher:** the Lucide languages icon. On hover or focus a white menu (8 px corners, Floating shadow) lists "English" and "中文" at 16 px, and the hovered item turns Signal Indigo. It keeps the reader on the same page. The site root is a bare redirect that follows the browser's language and links both sites.
- **Search:** results highlight the matched terms on the opened page.
- **Footer:** previous and next pages with Lucide arrows; the generator credit is off.

### Build map (signature)
A capture of what a lesson produces (a terminal trace, the first prompt, a report or the demo page) with numbered outlines around the lines that matter. Eight ship: lessons 00 to 05 and Go further A and D.
- **Source:** `tests/workshop_media.mjs` renders recorded runs from `tests/fixtures/recordings/` in Chromium at device scale 2. No model is called while rendering, and the outlines exist only in the capture.
- **Frame:** Paper ground, 1 px Terminal Rule border, 10 px corners. A Terminal Bar title bar carries the shell or file name at the left and the working directory at the right, in 12 px Terminal Muted. Text is Capture Mono in Terminal Ink, with commands bold after a Terminal Muted `$`. A 64 px left gutter holds the badges.
- **Outline:** 3 px Theme Indigo, 14 px corners, 7 px clear of the text, with the white keyline. Marked groups get 12 px of extra space above and below, so outlines never touch.
- **Badge:** a 30 px Theme Indigo circle with a bold white numeral (16 px at 1x), ringed in 3 px white, 44 px outside its outline on the left, or on the right when the left is taken.
- **File:** `NN-build-map.webp`, lossless WebP at exactly twice the declared width and under 512 KiB, with two to four marks.
- **Legend:** directly under the image, introduced by "**What you'll build.**" on exercise pages and "**What you'll see.**" on observation pages; one bullet per outline, in order: `- ❶ **Name**: what it shows and which option caused it.`
- **Code labels:** a comment line `# ❶` (or `<!-- ❶ -->`, `// ❶`) directly above the code it labels. Both lines are highlighted, and every band starts at a label. The skeleton's `TODO 1` to `TODO 4` are plain digits and a separate list.
- **Alt text:** names each numbered outline in words, so the marks never rely on color.
- **Plain captures:** `05-image-change.webp` and `D-no-sandbox.webp` keep the frame without marks; `04-comparison.webp` shows a recorded `comparison.png` exactly as the agent received it, in a 1 px Terminal Rule border with 8 px corners; report captures render `report.md` as a ruled Markdown page with framed screenshots.

### Walkthrough animation
- **File:** `walkthrough.gif`, 880 by 620, 18 frames, about 27 seconds, looping, 128 colors without dithering and under 3 MiB (a test holds it between 15 and 35 seconds). It replays recorded lines at a compressed pace and ends on the report.
- **Reduced motion:** served through `<picture>`, where a `<source media="(prefers-reduced-motion: reduce)">` points at `walkthrough-poster.webp`, a still from near the end; `width="880" height="620"` reserves the space.
- **Caption:** "Silent replay of real runs recorded in a Codespace, sped up.", inside an open fold the reader can close.

### MAI diagrams
- **Set:** five explanatory diagrams made with MAI-Image-2.7 (the agent loop, the tool boundary, the run artifacts, the sign-in order and runtime hosting), each embedded on exactly one page (tested).
- **Style:** every prompt ends with the same block: a clean, flat technical diagram on a pure white background at 16:9; rounded rectangles with thin dark-navy outlines and very light gray-blue fills; one indigo accent (#4051b5) for the main arrows and highlights; neutral grays for secondary parts; large sans-serif labels in dark navy, spelled exactly; no title, logos, people, code, extra words, watermark or decorative icons. Refused items appear as gray boxes struck through.
- **File:** 2048 by 1152 WebP at quality 92, under 300 KiB, shown at `width="960" height="540"` with lazy loading. Labels stay in English in both languages, because both share the file.
- **Caption:** an italic line right below, `*MAI-generated diagram. [Full size](...).*`; the home page adds a link to the prompts and revisions. In Chinese the caption reads "由 MAI 生成的示意图。".
- **Provenance:** `provenance.json` binds each file's SHA-256 to every prompt and revision and an "Accepted:" verdict; `text-audit.json` keeps the OCR lines, which must contain every required label.

### Lesson anatomy (signature)
Exercise lessons 01 to 03 run in this order:
1. The title and a one-paragraph promise of what the reader builds and sees.
2. **How it works:** the idea, often with an option table or a titled excerpt.
3. **Build:** "**What you'll build.**", the build map, its legend, and a line saying the same numbers mark the reference solution.
4. **1. Your turn: write ...:** the why-callout, the instruction, the contract table, the `Your turn: starter.py` skeleton, an optional hint, the folded reference solution, then what each new part connects.
5. **Run:** the command in an untitled `sh` block and the expected outcome in words.
6. **Catch up:** `python checkpoints/restore.py NN`, and `undo` to bring the learner's own file back.
7. **Try one:** two short experiments, each led by a bold sentence.
8. A closing "Next: ..." link.

Observation lessons 04 and 05 keep How it works, Build with "What you'll see.", numbered steps that open with why-callouts, Catch up and Try one. Lesson 00 orients with a build map of the demo page. Go further A and D follow the lesson shape with a build map; B and C are short "Try it" pages. Every one of them uses why-callouts.

### Named Rules
**The Matching Numbers Rule.** One number, three places: the outline in the capture, the legend line, and the labelled code band. `test_build_maps_connect_each_outline_to_marked_code` fails when any of the three is missing.

**The Folded Answer Rule.** Every skeleton has exactly one folded Reference solution, in both languages; the answer is never open on the page.

**The Recorded Evidence Rule.** Terminal lines, reports, screenshots and credits come from recorded runs; diagrams explain and say they are generated.

## Do's and Don'ts

### Do:
- **Do** keep both configs on the theme's defaults, with `theme` and `markdown_extensions` identical apart from `language`.
- **Do** open every exercise and step with a `question` callout titled as a "Why ...?" question.
- **Do** give each build-map number all three places: the outline, the legend line and a `# ❶` label above a highlighted band.
- **Do** render captures from recorded runs with `tests/workshop_media.mjs`: lossless WebP at twice the declared width, under 512 KiB, marks in Theme Indigo.
- **Do** caption every generated diagram "MAI-generated diagram." with a full-size link, end its prompt with the shared style block, and record its prompts, revisions and OCR audit in `provenance.json` and `text-audit.json`.
- **Do** write alt text that names what each image shows, numbered outlines included, and give every animation a still poster for reduced motion.
- **Do** repeat every English code block in Chinese exactly, translating only "Your turn: " (动手：) and " (excerpt)" (（节选）), and keep the same images, links and admonition kinds.
- **Do** end every Chinese heading with its English anchor, as in `{ #build }`.
- **Do** write plain, direct sentences without AI-writing tells.

### Don't:
- **Don't** add CSS, JavaScript, fonts or a palette to fix an inherited value such as the 3.8:1 active sidebar link or the 97 to 100 character line; record it instead.
- **Don't** use an em dash, an en dash or an arrow (U+2014, U+2013, U+2192) in the README, the configs or any page.
- **Don't** show invented output, credits or claims; every terminal line, report and screenshot comes from a recorded run.
- **Don't** draw an outline without its legend line and labelled code, or highlight code that no build-map number explains.
- **Don't** use Signal Indigo for resting text in content, captures or diagrams.
- **Don't** present a generated diagram as a screenshot or as evidence of a run.
- **Don't** give the Chinese site its own media: `docs/zh/assets` links to `../en/assets`, and the build copies it into `site/zh/assets`.

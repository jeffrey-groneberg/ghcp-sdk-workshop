"""Checks for the workshop guide: lesson replay, build maps, both languages, and media."""

import asyncio
import ast
import hashlib
import json
import re
import shutil
import subprocess
import sys
import tempfile
import tomllib
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import AsyncMock

sys.path.insert(0, str(Path(__file__).resolve().parent))

import lesson_replay  # noqa: E402
import watch  # noqa: E402
from lesson_replay import BUILD_MARKS, FENCE, TITLE, fenced_blocks, strip_build_marks  # noqa: E402
from workshop_support import ToolGuard, open_run  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
EN = ROOT / "docs" / "en"
ZH = ROOT / "docs" / "zh"
URL = "http://127.0.0.1:8000/"
README_OPENING = (
    "# Build an autonomous webpage watcher with the Microsoft Copilot SDK\n\n"
    "A **60-minute Python workshop** on **Microsoft Copilot SDK 2.0** (formerly GitHub Copilot SDK): "
    "give an agent one goal, let it browse with **official Playwright MCP**, inspect screenshots with "
    "the built-in **`view`** tool, and save a Markdown report when it finds meaningful changes.\n"
)
# Chinese pages repeat every English code block; only these title words are translated.
ZH_TITLES = (("Your turn: ", "动手："), (" (excerpt)", "（节选）"))
BUILD_MAP_PAGES = {
    "lessons/00-meet-the-watcher.md": "00", "lessons/01-give-a-goal.md": "01",
    "lessons/02-expose-tools.md": "02", "lessons/03-connect-the-session.md": "03",
    "lessons/04-observe-the-loop.md": "04", "lessons/05-change-the-page.md": "05",
    "extensions/a-remember-earlier-runs.md": "A", "extensions/d-sandbox-commands.md": "D",
}
LABEL = re.compile(rf"^[ \t]*(?:<!--|#|//)((?:[ \t]*[{BUILD_MARKS}])+)[ \t]*(?:-->)?[ \t]*$")


def pages(root=EN):
    return sorted(path.relative_to(root).as_posix() for path in root.rglob("*.md"))


def load_starter(text):
    namespace = {"__name__": "replayed_starter"}
    exec(compile(text, "starter.py", "exec"), namespace)
    return namespace


def session_options(build_session, run, guard, remember=False):
    client = SimpleNamespace(create_session=AsyncMock(), resume_session=AsyncMock())
    asyncio.run(build_session(client, run, guard, "model"))
    call = client.resume_session if remember else client.create_session
    (client.create_session if remember else client.resume_session).assert_not_called()
    options = dict(call.call_args.kwargs)
    options["tools"] = {
        "available_tools": options["tools"]["available_tools"].to_list(),
        "definitions": [tool.name for tool in options["tools"]["definitions"]],
    }
    return call.call_args.args, options


def webp_size(data):
    """Return (width, height) of a lossless or lossy WebP."""
    assert data[:4] == b"RIFF" and data[8:12] == b"WEBP"
    chunk = data[12:16]
    if chunk == b"VP8L":
        bits = int.from_bytes(data[21:25], "little")
        return (bits & 0x3FFF) + 1, ((bits >> 14) & 0x3FFF) + 1
    if chunk == b"VP8 ":
        return int.from_bytes(data[26:28], "little") & 0x3FFF, int.from_bytes(data[28:30], "little") & 0x3FFF
    if chunk == b"VP8X":
        return int.from_bytes(data[24:27], "little") + 1, int.from_bytes(data[27:30], "little") + 1
    raise AssertionError(f"Unknown WebP chunk {chunk!r}")


class LessonReplayTests(unittest.TestCase):
    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory()
        self.output = Path(self.temporary.name)

    def tearDown(self):
        self.temporary.cleanup()

    def test_checkpoints_match_the_lessons(self):
        self.assertEqual(lesson_replay.differences(), [])

    def test_each_checkpoint_passes_its_lesson_check(self):
        states = lesson_replay.replay()
        goal = load_starter(states["01-goal"])
        self.assertEqual(goal["TASK"], watch.TASK)
        with self.assertRaisesRegex(NotImplementedError, "Lesson 2"):
            goal["allowed_tools"]()
        tools = load_starter(states["02-tools"])
        self.assertEqual(len(tools["allowed_tools"]().to_list()), 6)
        with open_run(URL, self.output) as run, self.assertRaisesRegex(NotImplementedError, "Lesson 3"):
            asyncio.run(tools["build_session"](SimpleNamespace(), run, ToolGuard(run), "model"))
        session = load_starter(states["03-session"])
        with open_run(URL, self.output) as run:
            _, options = session_options(session["build_session"], run, ToolGuard(run))
        self.assertEqual(options["tools"]["definitions"], ["finish_run"])
        self.assertEqual(options["execution"], {"limits": {"max_ai_credits": run.max_ai_credits}})

    def test_replayed_starter_matches_the_reference_solution(self):
        replayed = load_starter(lesson_replay.replay()["A-remember"])
        self.assertEqual(replayed["TASK"], watch.TASK)
        for remember in (False, True):
            with self.subTest(remember=remember), open_run(URL, self.output) as run:
                run.resume_session_id = "session-1" if remember else None
                guard = ToolGuard(run)
                self.assertEqual(
                    session_options(replayed["build_session"], run, guard, remember),
                    session_options(watch.build_session, run, guard, remember),
                )

    def test_skeletons_parse_and_each_has_one_folded_solution(self):
        for page, _ in lesson_replay.LESSONS.values():
            text = (EN / page).read_text(encoding="utf-8")
            skeletons = lesson_replay.skeleton_blocks(page)
            for code in skeletons:
                ast.parse(code)
            self.assertEqual(text.count('??? success "Reference solution"'), len(skeletons), page)


class GuidePageTests(unittest.TestCase):
    def test_build_maps_connect_each_outline_to_marked_code(self):
        directory = EN / "assets" / "workshop"
        manifest = json.loads((directory / "manifest.json").read_text(encoding="utf-8"))
        maps = {entry["file"]: entry for entry in manifest["build_maps"]}
        self.assertEqual(list(maps), [f"{number}-build-map.webp" for number in BUILD_MAP_PAGES.values()])
        for page, number in BUILD_MAP_PAGES.items():
            text = (EN / page).read_text(encoding="utf-8")
            name = f"{number}-build-map.webp"
            data = (directory / name).read_bytes()
            self.assertLess(len(data), 512 * 1024, name)
            self.assertEqual(webp_size(data)[0], 2 * maps[name]["width"], name)
            self.assertIn(f'assets/workshop/{name}){{ width="{maps[name]["width"]}"', text, page)
            legend = re.findall(rf"^- ([{BUILD_MARKS}]) \*\*", text, re.M)
            self.assertEqual(legend, list(BUILD_MARKS[:maps[name]["marks"]]), f"{page}: legend order")
            used = set()
            for block in FENCE.finditer(text):
                lines = block.group("body").split("\n")
                labels = {n for n, line in enumerate(lines, 1) if LABEL.match(line)}
                for n in labels:
                    used.update(mark for mark in LABEL.match(lines[n - 1]).group(1) if mark in BUILD_MARKS)
                found = re.search(r'hl_lines="([^"]*)"', block.group("attrs"))
                highlighted = sorted(int(n) for n in found.group(1).split()) if found else []
                where = f"{page}: block {block.group('attrs').strip()}"
                self.assertLessEqual(labels, set(highlighted), f"{where}: highlight every label line")
                for n in labels:
                    self.assertTrue(n + 1 in highlighted and n + 1 not in labels, f"{where}: label needs code")
                for n in highlighted:
                    self.assertTrue(n in labels or n - 1 in highlighted, f"{where}: band must start at a label")
            self.assertEqual(used, set(legend), f"{page}: every outline needs labelled code")

    def test_excerpts_are_real_source_lines(self):
        for page in pages():
            for _, title, code in fenced_blocks(page):
                if not title.endswith(" (excerpt)"):
                    continue
                source = (ROOT / title.removesuffix(" (excerpt)")).read_text(encoding="utf-8")
                for line in strip_build_marks(code).splitlines():
                    if line.strip() and line.strip() != "...":
                        self.assertIn(line.strip(), source, f"{page}: {line!r} is not in {title}")

    def test_guide_uses_native_zensical_styling_in_both_languages(self):
        configs = {}
        for name, language in (("zensical.toml", "en"), ("zensical.zh.toml", "zh")):
            project = tomllib.loads((ROOT / name).read_text(encoding="utf-8"))["project"]
            configs[language] = project
            self.assertNotIn("extra_css", project)
            self.assertNotIn("extra_javascript", project)
            for key in ("custom_dir", "font", "palette"):
                self.assertNotIn(key, project["theme"], name)
            self.assertEqual(project["theme"]["language"], language)
            self.assertEqual(project["docs_dir"], f"docs/{language}")
            self.assertEqual(project["site_dir"], f"site/{language}")
            self.assertEqual(project["site_url"], f"https://jeffrey-groneberg.github.io/ghcp-sdk-workshop/{language}/")
        english, chinese = configs["en"], configs["zh"]
        for key in ("theme", "markdown_extensions"):
            self.assertEqual({k: v for k, v in english[key].items() if k != "language"},
                             {k: v for k, v in chinese[key].items() if k != "language"})
        self.assertEqual(english["extra"], chinese["extra"])
        self.assertEqual([item["link"] for item in english["extra"]["alternate"]],
                         ["/ghcp-sdk-workshop/en/", "/ghcp-sdk-workshop/zh/"])

        def nav_pages(nav):
            for item in nav:
                for value in item.values():
                    yield from nav_pages(value) if isinstance(value, list) else [value]

        self.assertEqual(list(nav_pages(english["nav"])), list(nav_pages(chinese["nav"])))
        self.assertEqual(sorted(nav_pages(english["nav"])), pages())
        self.assertTrue((ZH / "assets").is_symlink() and (ZH / "assets").resolve() == (EN / "assets").resolve())


class ChineseParityTests(unittest.TestCase):
    """The Chinese pages translate the prose and keep code, images, anchors, and links."""

    @staticmethod
    def structure(path):
        text = path.read_text(encoding="utf-8")
        blocks = []
        for match in FENCE.finditer(text):
            title = TITLE.search(match.group("attrs"))
            title = title.group(1) if title else ""
            for english, chinese in ZH_TITLES:
                title = title.replace(chinese, english)
            attrs = TITLE.sub(f'title="{title}"', match.group("attrs")).strip()
            body = "\n".join(line[len(match.group("indent")):] for line in match.group("body").split("\n"))
            blocks.append((match.group("lang"), attrs, body))
        prose = FENCE.sub("", text)
        images = re.findall(r"!\[[^\]]*\]\(([^)]+)\)(\{[^}]*\})?", prose)
        images += re.findall(r'(?:src|srcset)="([^"]+)"', prose)
        links = sorted(re.findall(r"(?<!!)\[[^\]]+\]\(([^)]+)\)", prose))
        headings = []
        for level, title in re.findall(r"^(#{2,6}) (.+)$", prose, re.M):
            explicit = re.search(r"\{ *#([\w-]+) *\}$", title)
            headings.append((level, explicit.group(1) if explicit else slugify(title)))
        admonitions = re.findall(r"^ *(!!!|\?\?\?) (\w+)", prose, re.M)
        return blocks, images, links, headings, admonitions

    def test_every_page_has_a_chinese_counterpart(self):
        self.assertEqual(pages(ZH), pages(EN))

    def test_chinese_pages_keep_code_images_links_and_anchors(self):
        for page in pages():
            english = self.structure(EN / page)
            chinese = self.structure(ZH / page)
            for part, label in zip(range(5), ("code blocks", "images", "links", "headings", "admonitions")):
                with self.subTest(page=page, part=label):
                    self.assertEqual(chinese[part], english[part])

    def test_chinese_headings_carry_the_english_anchors(self):
        for page in pages(ZH):
            for title in re.findall(r"^#{2,6} (.+)$", FENCE.sub("", (ZH / page).read_text(encoding="utf-8")), re.M):
                if re.search(r"[\u4e00-\u9fff]", title):
                    self.assertRegex(title, r"\{ *#[\w-]+ *\}$", f"{page}: {title}")


def slugify(title):
    text = re.sub(r"`([^`]*)`", r"\1", title)
    text = re.sub(r"[^\w\s-]", "", text).strip().lower()
    return re.sub(r"[-\s]+", "-", text)


class PublicationTests(unittest.TestCase):
    def test_readme_keeps_the_qr_card_opening_and_links_both_guides(self):
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        self.assertTrue(readme.startswith(README_OPENING))
        self.assertIn("https://jeffrey-groneberg.github.io/ghcp-sdk-workshop/en/", readme)
        self.assertIn("https://jeffrey-groneberg.github.io/ghcp-sdk-workshop/zh/", readme)
        self.assertIn("assets/repository-qr.png", readme)

    def test_published_text_has_no_dashes_or_arrows(self):
        """Editorial rule for both languages: no em or en dashes (or arrows) in the guide or README."""
        banned = re.compile("[\u2013\u2014\u2192]")
        files = [ROOT / "README.md", ROOT / "zensical.toml", ROOT / "zensical.zh.toml",
                 *(EN / page for page in pages()), *(ZH / page for page in pages(ZH))]
        for path in files:
            for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
                self.assertIsNone(banned.search(line), f"{path.relative_to(ROOT)}:{number}: {line.strip()[:80]}")

    def test_repository_files_use_public_registries_only(self):
        files = subprocess.check_output(["git", "ls-files", "--cached", "--others", "--exclude-standard"],
                                        cwd=ROOT, text=True).splitlines()
        # Built from parts, so this file does not match its own pattern.
        internal = re.compile("package" + r"feedproxy|pkgs\.visualstudio\.com|pkgs\.dev\.azure\.com")
        for relative in files:
            path = ROOT / relative
            if path.is_file() and path.suffix in {".md", ".py", ".mjs", ".json", ".toml", ".txt", ".yml", ".sh", ".html"}:
                self.assertIsNone(internal.search(path.read_text(encoding="utf-8")), relative)
        lock = json.loads((ROOT / "package-lock.json").read_text(encoding="utf-8"))
        for name, package in lock["packages"].items():
            if "resolved" in package:
                self.assertTrue(package["resolved"].startswith("https://registry.npmjs.org/"), name)

    def test_walkthrough_loops_and_has_a_reduced_motion_poster(self):
        directory = EN / "assets" / "workshop"
        details = json.loads((directory / "manifest.json").read_text(encoding="utf-8"))["animation"]
        data = (directory / "walkthrough.gif").read_bytes()
        self.assertEqual(data[:6], b"GIF89a")
        self.assertEqual(len(data), details["bytes"])
        self.assertLess(len(data), 3 * 1024 * 1024)
        self.assertEqual((int.from_bytes(data[6:8], "little"), int.from_bytes(data[8:10], "little")),
                         (details["width"], details["height"]))
        self.assertEqual(data.count(b"\x21\xff\x0bNETSCAPE2.0\x03\x01\x00\x00\x00"), 1)
        self.assertTrue(15 <= details["duration_seconds"] <= 35)
        self.assertTrue((directory / details["poster"]).is_file())
        for root in (EN, ZH):
            home = (root / "index.md").read_text(encoding="utf-8")
            self.assertIn('media="(prefers-reduced-motion: reduce)"', home)
            self.assertIn('srcset="assets/workshop/walkthrough-poster.webp"', home)
            self.assertIn(f'width="{details["width"]}" height="{details["height"]}"', home)

    def test_recordings_contain_no_tokens_or_local_paths(self):
        token = re.compile(r"(gh[opsu]_|ghr_|github_pat_)[A-Za-z0-9_]{10,}")
        for path in (ROOT / "tests" / "fixtures" / "recordings").rglob("*"):
            if path.is_file() and path.suffix in {".json", ".txt", ".md"}:
                text = path.read_text(encoding="utf-8")
                self.assertIsNone(token.search(text), path.name)
                self.assertNotIn("/Users/", text, path.name)

    def test_diagrams_have_reviewed_provenance_bound_to_their_bytes(self):
        directory = EN / "assets" / "diagrams"
        provenance = json.loads((directory / "provenance.json").read_text(encoding="utf-8"))
        audit = json.loads((directory / provenance["text_audit"]).read_text(encoding="utf-8"))
        self.assertEqual(provenance["model"], "MAI-Image-2.7")
        observed = {row["file"]: row for row in audit["images"]}
        self.assertEqual(set(observed), {image["file"] for image in provenance["images"]})
        for image in provenance["images"]:
            data = (directory / image["file"]).read_bytes()
            self.assertEqual(webp_size(data), (image["width"], image["height"]))
            self.assertEqual(hashlib.sha256(data).hexdigest(), image["sha256"])
            self.assertLess(len(data), 300 * 1024)
            self.assertEqual(observed[image["file"]]["sha256"], image["sha256"])
            self.assertTrue(image["revisions"][-1]["verdict"].startswith("Accepted:"), image["file"])
            for index, revision in enumerate(image["revisions"]):
                self.assertTrue((directory / revision["prompt"]).is_file())
                if revision["operation"] == "edit":
                    self.assertEqual(revision["input_sha256"], image["revisions"][index - 1]["png_sha256"])
            lines = observed[image["file"]]["observed_lines"]
            for label in image["required_labels"]:
                self.assertIn(label, lines, f"{image['file']}: {label}")
            for root in (EN, ZH):
                embedding = [page for page in pages(root)
                             if f"assets/diagrams/{image['file']}" in (root / page).read_text(encoding="utf-8")]
                self.assertEqual(embedding, [image["page"]], image["file"])


class RenderedGuideTests(unittest.TestCase):
    """Build both languages and check what readers get: folds, titles, and the switcher."""

    @classmethod
    def setUpClass(cls):
        from build_guide import zensical_command

        if zensical_command() is None:
            raise unittest.SkipTest("zensical is not installed")
        cls.temporary = tempfile.TemporaryDirectory()
        source = Path(cls.temporary.name)
        shutil.copytree(ROOT / "docs", source / "docs", symlinks=True)
        for name in ("zensical.toml", "zensical.zh.toml"):
            shutil.copy(ROOT / name, source / name)
        subprocess.run([sys.executable, str(ROOT / "tests" / "build_guide.py"), "--root", str(source)],
                       check=True, capture_output=True, text=True)
        cls.site = source / "site"

    @classmethod
    def tearDownClass(cls):
        cls.temporary.cleanup()

    def test_reference_solutions_render_folded_with_titled_code(self):
        for language, summary in (("en", "Reference solution"), ("zh", "参考答案")):
            for page, _ in lesson_replay.LESSONS.values():
                with self.subTest(language=language, page=page):
                    html = (self.site / language / page.removesuffix(".md") / "index.html").read_text(encoding="utf-8")
                    folded = re.findall(rf'<details class="success">\s*<summary>{summary}</summary>(.*?)</details>',
                                        html, re.S)
                    self.assertEqual(len(folded), len(lesson_replay.skeleton_blocks(page)))
                    for body in folded:
                        self.assertEqual(body.count('<span class="filename">starter.py</span>'), 1)

    def test_every_page_offers_both_languages(self):
        for language in ("en", "zh"):
            for page in pages():
                route = "" if page == "index.md" else page.removesuffix(".md") + "/"
                html = (self.site / language / route / "index.html").read_text(encoding="utf-8")
                self.assertIn(f'<html lang="{language}"', html)
                self.assertIn('hreflang="en"', html)
                self.assertIn('hreflang="zh"', html)
                self.assertIn('class="md-select__link"', html)
        root = (self.site / "index.html").read_text(encoding="utf-8")
        self.assertIn('href="en/"', root)
        self.assertIn('href="zh/"', root)

    def test_local_images_and_links_resolve_in_both_languages(self):
        reference = re.compile(r'(?:src|href)="([^"#?]*)[^"]*"')
        for language in ("en", "zh"):
            for page in sorted((self.site / language).rglob("*.html")):
                for target in set(reference.findall(page.read_text(encoding="utf-8"))):
                    if not target or re.match(r"[a-z][a-z0-9+.-]*:|/", target, re.I):
                        continue
                    resolved = page.parent / target
                    if resolved.is_dir():
                        resolved /= "index.html"
                    with self.subTest(page=page.relative_to(self.site).as_posix(), target=target):
                        self.assertTrue(resolved.is_file())

    def test_both_languages_share_heading_anchors(self):
        for page in pages():
            route = "" if page == "index.md" else page.removesuffix(".md") + "/"
            ids = [re.findall(r'<h[2-6] id="([^"]+)"', (self.site / language / route / "index.html").read_text(encoding="utf-8"))
                   for language in ("en", "zh")]
            self.assertEqual(ids[1], ids[0], page)


if __name__ == "__main__":
    unittest.main()

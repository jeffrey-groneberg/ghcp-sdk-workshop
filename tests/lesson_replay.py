"""Replay the published lesson edits onto a copy of starter.py.

The English lesson pages are the single source of truth for how starter.py changes.
Each lesson's replayable code blocks (titled exactly ``starter.py``) are applied, in
page order, by the edits listed in LESSONS. A block replaces its marker line, or its
region from the anchor line through the end line, exactly as the page shows it,
indentation included. Blocks titled ``Your turn: starter.py`` are skeletons for
learners and are not replayed.

    python tests/lesson_replay.py           # regenerate checkpoints/
    python tests/lesson_replay.py --check   # fail if checkpoints/ is out of date
"""

import re
import sys
from dataclasses import dataclass
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs" / "en"
STARTER = ROOT / "starter.py"
REPLAYED = "starter.py"
SKELETON = "Your turn: starter.py"
FENCE = re.compile(
    r"^(?P<indent>[ ]*)```(?P<lang>[\w-]+)(?P<attrs>[^\n]*)\n(?P<body>.*?)\n(?P=indent)```[ ]*$",
    re.M | re.S,
)
TITLE = re.compile(r'title="([^"]*)"')
# A comment line such as `# ❶` or `<!-- ❷ -->` labels the line below it with the matching
# numbered outline in the lesson's build map. It is for reading; replay drops the line.
BUILD_MARKS = "❶❷❸❹❺❻❼❽❾"
BUILD_MARK = re.compile(rf"^[ \t]*(?:<!--|#|//)(?:[ \t]*[{BUILD_MARKS}])+[ \t]*(?:-->)?[ \t]*\n", re.M)


def strip_build_marks(code):
    return BUILD_MARK.sub("", code)


@dataclass(frozen=True)
class Edit:
    kind: str  # "marker" or "region"
    anchor: str
    end: str = ""


LESSONS = {
    "01-goal": ("lessons/01-give-a-goal.md", [
        Edit("marker", "TASK = \"\"  # Lesson 1: replace this line with the agent's goal."),
    ]),
    "02-tools": ("lessons/02-expose-tools.md", [
        Edit("region", "def allowed_tools() -> ToolSet:",
             'raise NotImplementedError("Lesson 2: complete allowed_tools().")'),
    ]),
    "03-session": ("lessons/03-connect-the-session.md", [
        Edit("region", "async def build_session(",
             'raise NotImplementedError("Lesson 3: complete build_session().")'),
    ]),
    "A-remember": ("extensions/a-remember-earlier-runs.md", [
        Edit("marker", "from copilot import CopilotClient, CopilotSession, ToolSet"),
        Edit("marker", "return await client.create_session("),
    ]),
}
CHECKPOINTS = ("01-goal", "02-tools", "03-session")


def fenced_blocks(page, docs=DOCS):
    """Yield (language, title, code) for every fenced block, dedented from admonitions."""
    text = (docs / page).read_text(encoding="utf-8")
    for match in FENCE.finditer(text):
        indent = match.group("indent")
        lines = match.group("body").split("\n")
        code = "\n".join(line[len(indent):] if line.startswith(indent) else line.lstrip(" ") for line in lines)
        title = TITLE.search(match.group("attrs"))
        yield match.group("lang"), title.group(1) if title else "", code + "\n"


def replayable_blocks(page):
    """Return the code of every block titled exactly starter.py, in page order."""
    return [strip_build_marks(code) for _, title, code in fenced_blocks(page) if title == REPLAYED]


def skeleton_blocks(page):
    """Return the participant skeletons titled 'Your turn: starter.py'."""
    return [code for _, title, code in fenced_blocks(page) if title == SKELETON]


def _line_bounds(text, anchor):
    count = text.count(anchor)
    if count != 1:
        raise ValueError(f"starter.py: expected one {anchor!r}, found {count}")
    position = text.index(anchor)
    start = text.rfind("\n", 0, position) + 1
    if text[start:position].strip():
        raise ValueError(f"starter.py: {anchor!r} must start its line")
    end = text.find("\n", position)
    return start, len(text) if end == -1 else end + 1


def apply_edit(text, edit, code):
    start, end = _line_bounds(text, edit.anchor)
    if edit.kind == "region":
        region_end = text.find(edit.end, start)
        if region_end == -1 or text.count(edit.end) != 1:
            raise ValueError(f"starter.py: expected one {edit.end!r} after {edit.anchor!r}")
        _, end = _line_bounds(text, edit.end)
    return text[:start] + code + text[end:]


def apply_lesson(text, key):
    """Apply one lesson's replayable blocks to the text of starter.py."""
    page, edits = LESSONS[key]
    blocks = replayable_blocks(page)
    if len(blocks) != len(edits):
        raise ValueError(f"{page}: {len(blocks)} starter.py blocks, but the recipe has {len(edits)} edits")
    for edit, code in zip(edits, blocks):
        text = apply_edit(text, edit, code)
    return text


def replay():
    """Return {lesson key: starter.py text after that lesson}, in lesson order."""
    text = STARTER.read_text(encoding="utf-8")
    states = {}
    for key in LESSONS:
        text = apply_lesson(text, key)
        states[key] = text
    return states


def expected_outputs():
    states = replay()
    return {f"checkpoints/{key}/starter.py": states[key].encode("utf-8") for key in CHECKPOINTS}


def generated_files_on_disk():
    folders = (path for path in (ROOT / "checkpoints").iterdir() if path.is_dir())
    return {
        path.relative_to(ROOT).as_posix(): path.read_bytes()
        for folder in folders for path in sorted(folder.rglob("*"))
        if path.is_file() and "__pycache__" not in path.parts and path.name != ".DS_Store"
    }


def differences():
    """Describe how the committed checkpoints differ from a fresh replay."""
    expected = expected_outputs()
    actual = generated_files_on_disk()
    problems = [f"missing {path}" for path in sorted(expected.keys() - actual.keys())]
    problems += [f"unexpected {path}" for path in sorted(actual.keys() - expected.keys())]
    problems += [f"outdated {path}" for path in sorted(expected.keys() & actual.keys())
                 if expected[path] != actual[path]]
    return problems


def write():
    expected = expected_outputs()
    for path in generated_files_on_disk():
        (ROOT / path).unlink()
    for folder in (ROOT / "checkpoints").iterdir():
        if folder.is_dir() and not any(folder.iterdir()):
            folder.rmdir()
    for path, data in expected.items():
        target = ROOT / path
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(data)
    print(f"Wrote {len(expected)} checkpoints.")


if __name__ == "__main__":
    if sys.argv[1:] == ["--check"]:
        issues = differences()
        print("\n".join(issues) or "checkpoints/ matches the lessons.")
        sys.exit(1 if issues else 0)
    write()

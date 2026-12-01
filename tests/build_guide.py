"""Build the workshop guide in English and Simplified Chinese into site/.

    python tests/build_guide.py                 # from the repository root
    python tests/build_guide.py --root <dir>    # build a copy of docs/ and the two configs

zensical.toml (English) and zensical.zh.toml (Chinese) build sibling sites, site/en and
site/zh, so the header's language switcher keeps the reader on the same page. The root
page sends visitors to their browser's language; site/404.html is the English one.
docs/zh/assets links to the English images, and Zensical does not copy a linked folder,
so they are copied into site/zh/assets after the build.
"""

import argparse
import shutil
import subprocess
import sys
from pathlib import Path

CONFIGS = ("zensical.toml", "zensical.zh.toml")
ROOT_PAGE = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Webpage Watcher Workshop</title>
<link rel="alternate" hreflang="en" href="en/">
<link rel="alternate" hreflang="zh" href="zh/">
<script>location.replace(/^zh\\b/i.test(navigator.language || "") ? "zh/" : "en/");</script>
<noscript><meta http-equiv="refresh" content="0; url=en/"></noscript>
</head>
<body>
<p><a href="en/">Webpage Watcher Workshop</a> · <a href="zh/" lang="zh">网页监视器工作坊</a></p>
</body>
</html>
"""


def zensical_command():
    """Zensical next to this Python (a venv or Windows Scripts folder), else from PATH."""
    folder = Path(sys.executable).parent
    for name in ("zensical", "zensical.exe"):
        if (folder / name).is_file():
            return str(folder / name)
    return shutil.which("zensical")


def main(arguments):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1])
    root = parser.parse_args(arguments).root.resolve()
    zensical = zensical_command()
    if zensical is None:
        sys.exit("zensical is not installed: python -m pip install -r requirements-docs.txt")
    site = root / "site"
    shutil.rmtree(site, ignore_errors=True)
    for config in CONFIGS:
        subprocess.run([zensical, "build", "--clean", "--strict", "-f", config], cwd=root, check=True)
    shutil.copytree(root / "docs" / "en" / "assets", site / "zh" / "assets", dirs_exist_ok=True)
    (site / "index.html").write_text(ROOT_PAGE, encoding="utf-8")
    shutil.copyfile(site / "en" / "404.html", site / "404.html")
    print(f"Built {site / 'en'} and {site / 'zh'}.")


if __name__ == "__main__":
    main(sys.argv[1:])

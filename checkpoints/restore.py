"""Copy a lesson checkpoint over your starter.py, or undo the last copy.

    python checkpoints/restore.py 03     # catch up to the end of lesson 3
    python checkpoints/restore.py undo   # bring back the file it replaced

Each checkpoint holds starter.py as it is after that lesson. Your current file is
first copied to .checkpoint-backups/<time>/, so nothing is lost.
"""

import shutil
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BACKUPS = ROOT / ".checkpoint-backups"
FILE = "starter.py"


def main(arguments):
    if arguments == ["undo"]:
        backups = sorted(BACKUPS.iterdir()) if BACKUPS.is_dir() else []
        if not backups:
            print("Nothing to undo: no backups in .checkpoint-backups/ yet.")
            return 2
        shutil.copyfile(backups[-1] / FILE, ROOT / FILE)
        print(f"{FILE} is your version from {backups[-1].name} again.")
        return 0
    names = sorted(path.name for path in (ROOT / "checkpoints").iterdir() if (path / FILE).is_file())
    matches = [name for name in names if arguments and name.startswith(arguments[0])]
    if len(arguments) != 1 or len(matches) != 1:
        print("Usage: python checkpoints/restore.py <checkpoint> | undo")
        print("Checkpoints: " + ", ".join(names))
        return 2
    backup = BACKUPS / time.strftime("%Y%m%d-%H%M%S")
    if (ROOT / FILE).exists():
        backup.mkdir(parents=True, exist_ok=True)
        shutil.copy2(ROOT / FILE, backup / FILE)
    shutil.copyfile(ROOT / "checkpoints" / matches[0] / FILE, ROOT / FILE)
    print(f"{FILE} now matches checkpoint {matches[0]}.")
    print(f"Your previous file is in {backup.relative_to(ROOT)}/; "
          "`python checkpoints/restore.py undo` brings it back.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

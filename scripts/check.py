# Created by: Kiet Tran
"""Every check of this repo with one command, the same on a machine and on GitHub."""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CHECKS = (
    ("-m", "ruff", "check", "."),
    ("-m", "pytest", "-q"),
)


def main() -> int:
    failed = []
    for arguments in CHECKS:
        print("\n> python " + " ".join(arguments), flush=True)
        if subprocess.run([sys.executable, *arguments], cwd=ROOT).returncode:
            failed.append(" ".join(arguments))
    print("\n" + ("Failed: " + "; ".join(failed) if failed else "All checks passed."))
    return int(bool(failed))


if __name__ == "__main__":
    sys.exit(main())

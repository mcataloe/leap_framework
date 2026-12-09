#!/usr/bin/env python3
"""Run the Framework and bundled Agent Pack validation from one checkout."""

import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CHECKS = (
    ("tests/check_framework.py", "--agent-pack", "agent-pack"),
    ("tests/validate_semantic_router.py", "--agent-pack", "agent-pack"),
    ("tests/validate_execution_roles.py", "--agent-pack", "agent-pack"),
    ("agent-pack/scripts/check_pack.py", "--framework", "."),
    ("scripts/release.py", "check"),
    ("scripts/release.py", "selftest"),
    ("agent-pack/scripts/release.py", "check"),
    ("agent-pack/scripts/release.py", "selftest"),
)


def main() -> int:
    for check in CHECKS:
        print(f"+ {' '.join(check)}", flush=True)
        # Ignore PYTHONOPTIMIZE so the existing validator assertions run.
        result = subprocess.run([sys.executable, "-E", "-B", *check], cwd=ROOT)
        if result.returncode:
            print(f"FAIL {' '.join(check)} (exit {result.returncode})", file=sys.stderr)
            return result.returncode
    return 0


if __name__ == "__main__":
    sys.exit(main())

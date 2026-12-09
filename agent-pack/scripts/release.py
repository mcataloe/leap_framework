#!/usr/bin/env python3
"""Compatibility command for releases from the bundled Agent Pack."""

import subprocess
import sys
from pathlib import Path


def main() -> int:
    release = Path(__file__).resolve().parents[2] / "scripts/release.py"
    args = sys.argv[1:]
    if args[:1] == ["notes"]:
        args.append("--agent-pack")
    return subprocess.call([sys.executable, "-B", str(release), *args])


if __name__ == "__main__":
    raise SystemExit(main())

#!/usr/bin/env python3
"""One-off setup for the native mongolocust load-test.

Clones https://github.com/sabyadi/mongolocust into the directory given as the
first argument, pins it to a known upstream commit, creates its venv and
installs its requirements. Safe to re-run: an existing clone is reused, and
venv creation / pip install are idempotent.

Argument reference: scripts/docs/setup/setup_script_arguments.md
Overall flow: docs/how-to/how-to-setup.md
"""

import argparse
import os
import shutil
import subprocess
import sys
from pathlib import Path

MONGOLOCUST_URL = "https://github.com/sabyadi/mongolocust"
# Pinned upstream commit - bump to pick up upstream changes
MONGOLOCUST_COMMIT = "ff26f3688df710cae26e84c1b46e8c6777f96701"


def run(cmd):
    print("[setup] " + " ".join(cmd))
    proc = subprocess.run(cmd)
    if proc.returncode != 0:
        sys.exit(f"[setup] ERROR: '{cmd[0]}' failed with exit code {proc.returncode}")


def main():
    # keep our status prints in order with child-process output when piped
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(line_buffering=True)

    parser = argparse.ArgumentParser(
        description="Clone mongolocust, create its venv and install its requirements.",
        epilog="Argument reference: scripts/docs/setup/setup_script_arguments.md | "
               "Overall flow: docs/how-to/how-to-setup.md",
    )
    parser.add_argument(
        "clone_dir",
        type=Path,
        help="directory to clone mongolocust into (reused if it is already a clone)",
    )
    parser.add_argument(
        "--commit",
        default=MONGOLOCUST_COMMIT,
        help="upstream commit to pin the clone to (default: %(default)s)",
    )
    args = parser.parse_args()

    if shutil.which("git") is None:
        sys.exit("[setup] ERROR: git not found on PATH")

    clone_dir = args.clone_dir.expanduser().resolve()

    if (clone_dir / "load_test.py").is_file():
        # already cloned by a previous run (or by hand) - reuse it
        print(f"[setup] {clone_dir} is already a mongolocust clone, skipping clone")
    elif clone_dir.exists() and any(clone_dir.iterdir()):
        sys.exit(
            f"[setup] ERROR: {clone_dir} exists but is not a mongolocust clone "
            "(no load_test.py - maybe a previous run failed halfway?)"
        )
    else:
        print(f"[setup] cloning mongolocust into {clone_dir} (pinned to {args.commit})")
        run(["git", "clone", MONGOLOCUST_URL, str(clone_dir)])
        run(["git", "-C", str(clone_dir), "checkout", args.commit])

    print("[setup] creating venv")
    run([sys.executable, "-m", "venv", str(clone_dir / "venv")])

    # venv layout differs per OS; this load-test targets Windows but be tolerant
    bin_dir = "Scripts" if os.name == "nt" else "bin"
    bin_ext = ".exe" if os.name == "nt" else ""
    venv_python = clone_dir / "venv" / bin_dir / ("python" + bin_ext)

    print("[setup] installing requirements")
    run([str(venv_python), "-m", "pip", "install", "-r", str(clone_dir / "requirements.txt")])

    print()
    print("[setup] done. Next steps (see docs/how-to/how-to-setup.md):")
    print(f"  cd {clone_dir}")
    if os.name == "nt":
        print(r"  .\venv\Scripts\Activate.ps1")
    else:
        print("  source venv/bin/activate")
    print("  then run the load-test - arguments: scripts/docs/run/run_script_arguments.md,")
    print("  full-topology runbook: native-run.md")


if __name__ == "__main__":
    main()

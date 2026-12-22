#!/usr/bin/env python3
"""Runs the mongolocust load-test using the venv created by setup_locust.py.
Argument reference: scripts/docs/run/run_script_arguments.md
Overall flow: docs/how-to/how-to-setup.md
"""

import argparse
import os
import subprocess
import sys
from pathlib import Path

DEFAULT_CLUSTER_URL = "mongodb://admin:password123@localhost:27017/?authSource=admin";


def main():
    # keep our status prints in order with child-process output when piped
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(line_buffering=True)

    parser = argparse.ArgumentParser(
        description="Run the mongolocust load-test (locust from the venv made by setup_locust.py).",
        epilog="Argument reference: scripts/docs/run/run_script_arguments.md | "
               "Overall flow: docs/how-to/how-to-setup.md | Runbook: native-run.md",
    )
    parser.add_argument(
        "clone_dir",
        type=Path,
        help="the mongolocust clone dir (with its venv)",
    )
    parser.add_argument("-u", "--users", type=int, default=20,
                        help="concurrent locust users in headless mode (default: %(default)s)")
    parser.add_argument("-r", "--spawn-rate", type=float, default=2.0,
                        help="users spawned per second (default: %(default)s)")
    parser.add_argument("-t", "--run-time", default="1m",
                        help="how long to run, e.g. 30s, 5m, 1h (default: %(default)s)")
    parser.add_argument("--web", action="store_true",
                        help="launch the locust web UI (http://localhost:8089) instead of a headless run")
    parser.add_argument("--url", default=DEFAULT_CLUSTER_URL,
                        help="CLUSTER_URL for mongolocust (default: the full-topology replica set URI)")
    parser.add_argument("--db", default="loadtest",
                        help="DB_NAME for mongolocust (default: %(default)s)")
    args = parser.parse_args()

    clone_dir = args.clone_dir.expanduser().resolve()

    if not (clone_dir / "load_test.py").is_file():
        sys.exit(f"[run] ERROR: {clone_dir} is not a mongolocust clone (no load_test.py) - "
                 "run scripts/setup_locust.py first")

    # venv layout differs per OS; this load-test targets Windows but be tolerant
    bin_dir = "Scripts" if os.name == "nt" else "bin"
    bin_ext = ".exe" if os.name == "nt" else ""
    locust_bin = clone_dir / "venv" / bin_dir / ("locust" + bin_ext)
    if not locust_bin.is_file():
        sys.exit(f"[run] ERROR: {locust_bin} not found - "
                 f"run scripts/setup_locust.py {clone_dir} first")

    env = {**os.environ, "CLUSTER_URL": args.url, "DB_NAME": args.db}

    cmd = [str(locust_bin), "-f", "load_test.py"]
    if args.web:
        print("[run] starting locust web UI on http://localhost:8089 (Ctrl+C to quit)")
    else:
        cmd += ["--headless", "-u", str(args.users), "-r", str(args.spawn_rate), "-t", args.run_time]
        print(f"[run] headless: {args.users} users, spawn rate {args.spawn_rate}/s, run time {args.run_time}")

    print(f"[run] CLUSTER_URL={args.url}")
    print(f"[run] DB_NAME={args.db}")
    print("[run] reminder: the three port-forwards from native-run.md must be running")
    print(f"[run] $ {' '.join(cmd)}")
    proc = subprocess.run(cmd, cwd=str(clone_dir), env=env)
    sys.exit(proc.returncode)


if __name__ == "__main__":
    main()

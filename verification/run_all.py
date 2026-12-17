#!/usr/bin/env python3
"""Run the maintained finite checks from any working directory."""
import os
from pathlib import Path
import subprocess
import sys


HERE = Path(__file__).resolve().parent


def main():
    env = os.environ.copy()
    # The original finite scientific checks intentionally use assertions.
    # Prevent a caller's optimization setting from silently removing them.
    env["PYTHONOPTIMIZE"] = "0"
    env["PYTHONDONTWRITEBYTECODE"] = "1"
    jobs = [
        ("verify_phase_cleaning.py",),
        ("verify_exact_bounds.py",),
        ("verify_signed_search.py",),
        ("verify_phase_cleaning_fibers.py", "-n", "4", "-d", "2",
         "-T", "5", "--expect", "none", "--maxcoverage", "9"),
        ("verify_phase_cleaning_fibers.py", "-n", "4", "-d", "2",
         "-T", "6", "--expect", "none", "--maxcoverage", "12"),
        ("verify_phase_cleaning_fibers.py", "-n", "4", "-d", "2",
         "-T", "7", "--expect", "none", "--maxcoverage", "15"),
        ("verify_phase_cleaning_fibers.py", "-n", "4", "-d", "2",
         "-T", "8", "--expect", "found", "--maxcoverage", "16"),
    ]
    for name, *args in jobs:
        print(f"\n>>> {name} {' '.join(args)}", flush=True)
        try:
            subprocess.run([sys.executable, "-B", str(HERE / name), *args],
                           check=True, cwd=HERE, env=env)
        except subprocess.CalledProcessError as exc:
            return exc.returncode or 1
    print("\nAll maintained finite checks passed. Analytic theorems are separate.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

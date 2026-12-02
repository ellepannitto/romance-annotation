#!/usr/bin/env python3
"""
One-command runner for the full UD corpus audit, Grew query suite, and Docsify refresh.
Requires only Python 3 standard library (no Node.js, no external packages).

Usage:
  python3 scripts/run_all.py
"""

import os
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

STEPS = [
    ["scripts/audit_treebanks.py"],
    ["scripts/build_treebank_catalog.py", "--refresh-stats"],
    ["scripts/build_ud_structure.py"],
    ["scripts/build_specific_recap.py"],
    ["scripts/run_grew_queries.py"],
    ["scripts/build_docs.py", "--refresh-stats"],
]


def main():
    for step in STEPS:
        script, *extra = step
        print(f"\n==> Running {' '.join(step)}")
        res = subprocess.run([sys.executable, os.path.join(ROOT, script), *extra], cwd=ROOT)
        if res.returncode != 0:
            sys.exit(res.returncode)
    print("\nAll audits, Grew results, and Docsify Markdown pages refreshed. Preview locally with:")
    print("  python3 -m http.server -d docs 8000")


if __name__ == "__main__":
    main()

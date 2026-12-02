#!/usr/bin/env python3
"""
Reproducibly clones all Universal Dependencies Romance treebanks listed in
treebank-list.tsv into treebanks/<UD_Repo>/ using shallow clones (--depth 1).
Skips any treebank already present locally.
"""

import concurrent.futures
import os
import re
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TSV_PATH = os.path.join(ROOT, "treebank-list.tsv")
TB_DIR = os.path.join(ROOT, "treebanks")
os.makedirs(TB_DIR, exist_ok=True)


def load_treebanks_from_tsv():
    repos = []
    seen = set()
    with open(TSV_PATH, encoding="utf8") as f:
        for line in f:
            m = re.search(r"(https://github\.com/UniversalDependencies/(UD_[A-Za-z0-9_]+-[A-Za-z0-9_]+))", line)
            if m:
                url, repo = m.group(1), m.group(2)
                if repo not in seen:
                    seen.add(repo)
                    repos.append((repo, url))
    return repos


def clone_one(item):
    repo, url = item
    dest = os.path.join(TB_DIR, repo)
    if os.path.isdir(dest) and any(f.endswith(".conllu") for f in os.listdir(dest)):
        return (repo, "cached", "")

    proc = subprocess.run(
        ["git", "clone", "--depth", "1", "--single-branch", f"{url}.git", dest],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
    )
    if proc.returncode == 0:
        conllus = [f for f in os.listdir(dest) if f.endswith(".conllu")]
        if conllus:
            return (repo, "ok", f"{len(conllus)} .conllu files")
        # If default branch has no .conllu yet, try dev branch
        subprocess.run(["git", "-C", dest, "fetch", "--depth", "1", "origin", "dev"], stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        subprocess.run(["git", "-C", dest, "checkout", "FETCH_HEAD"], stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        conllus = [f for f in os.listdir(dest) if f.endswith(".conllu")]
        return (repo, "ok:dev", f"{len(conllus)} .conllu files")

    return (repo, "error", proc.stderr.strip().splitlines()[-1] if proc.stderr.strip() else "unknown error")


def main():
    treebanks = load_treebanks_from_tsv()
    workers = 8
    print(f"Fetching {len(treebanks)} UD Romance treebanks from treebank-list.tsv into {TB_DIR} ({workers} workers)...")
    ok = cached = err = 0
    errors = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=workers) as ex:
        for repo, status, msg in ex.map(clone_one, treebanks):
            if status.startswith("ok"):
                ok += 1
                print(f"  [{status.upper():6s}] {repo} ({msg})", flush=True)
            elif status == "cached":
                cached += 1
            else:
                err += 1
                errors.append((repo, msg))
                print(f"  [ERROR]  {repo}: {msg}", flush=True)

    print(f"\nDone: {ok} downloaded, {cached} cached, {err} errors (total {len(treebanks)}).")
    if errors:
        sys.exit(1)


if __name__ == "__main__":
    main()

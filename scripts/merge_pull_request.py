"""Merge a green pull request together with its manifest evidence, so main never holds files its manifest does not describe.

Usage: python scripts/merge_pull_request.py <number>

A merge on GitHub puts the files on main first, and the publish workflow refreshes the manifest about 40 seconds later. HOI4
Agentic Setup refuses an install in between. This makes two commits beside main (the squashed pull request, then the
manifest evidence for it) and moves main to them in one push. The pull request's branch moves there just before, which is how
GitHub sees that it is merged. Nothing moves when a check is not green, when main or the branch moved, or on a conflict.
"""
from __future__ import annotations

import argparse
import json
import subprocess
import sys
import tempfile
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REPOSITORY = "hoopsmc/Agentic-HOI4-Modding"
MANIFEST = "hoi4-mod-setup.manifest.json"
FIELDS = "number,title,state,isDraft,baseRefName,headRefName,headRefOid,isCrossRepository,statusCheckRollup"


def run(root: Path, *command: str) -> str:
    done = subprocess.run(command, cwd=root, capture_output=True, text=True, encoding="utf-8")
    if done.returncode:
        raise SystemExit(f"Nothing was merged. {' '.join(command[:3])} failed:\n{done.stdout[-1500:]}{done.stderr[-1500:]}")
    return done.stdout.strip()


def obstacle(pull: dict) -> str | None:
    """The reason this pull request cannot be merged now, or None."""
    if pull["state"] != "OPEN" or pull["isDraft"]:
        return "it is not open and ready"
    if pull["baseRefName"] != "main" or pull["isCrossRepository"]:
        return "it is not a branch of this repository against main"
    checks = pull["statusCheckRollup"]
    waiting = [c.get("name") or c.get("context") for c in checks if (c.get("conclusion") or c.get("state")) not in ("SUCCESS", "SKIPPED", "NEUTRAL")]
    if waiting or not checks:
        return f"these checks are not green: {', '.join(map(str, waiting)) or 'none ran'}"
    return None


def write_evidence(tree: Path, revision: str) -> None:
    run(tree, sys.executable, "-B", "scripts/generate_manifest_evidence.py", "--manifest", MANIFEST, "--source-root", ".", "--revision", revision)
    run(tree, sys.executable, "-B", "scripts/validate_published_manifests.py", "--release")


def merge(root: Path, pull: dict, evidence=write_evidence, pause: float = 15) -> str:
    branch, head = pull["headRefName"], pull["headRefOid"]
    run(root, "git", "fetch", "--quiet", "origin", "refs/heads/main", f"refs/heads/{branch}")
    main = run(root, "git", "ls-remote", "origin", "refs/heads/main").split()[0]
    tree = run(root, "git", "merge-tree", "--write-tree", main, head).splitlines()[0]
    squashed = run(root, "git", "commit-tree", tree, "-p", main, "-m", f"{pull['title']} (#{pull['number']})")
    with tempfile.TemporaryDirectory(prefix="merge_", ignore_cleanup_errors=True) as folder:
        work = Path(folder) / "tree"
        run(root, "git", "worktree", "add", "--quiet", "--detach", str(work), squashed)
        try:
            evidence(work, squashed)
            run(work, "git", "commit", "--quiet", "--message", "chore: refresh setup package manifest", "--", MANIFEST)
            final = run(work, "git", "rev-parse", "HEAD")
        finally:
            run(root, "git", "worktree", "remove", "--force", str(work))
    # The branch goes first and waits until GitHub has read it: a pull request counts as merged when main reaches its newest
    # commit. Moved together or after main, it has nothing left to merge and GitHub shows it as closed.
    run(root, "git", "push", "--quiet", f"--force-with-lease=refs/heads/{branch}:{head}", "origin", f"{final}:refs/heads/{branch}")
    time.sleep(pause)
    try:
        run(root, "git", "push", "--quiet", f"--force-with-lease=refs/heads/main:{main}", "origin", f"{final}:refs/heads/main")
    except SystemExit:
        run(root, "git", "push", "--quiet", "--force", "origin", f"{head}:refs/heads/{branch}")
        raise
    return final


def main() -> int:
    parser = argparse.ArgumentParser(description=(__doc__ or "").split("\n\n")[0])
    parser.add_argument("number", type=int)
    number = str(parser.parse_args().number)
    pull = json.loads(run(ROOT, "gh", "pr", "view", number, "--repo", REPOSITORY, "--json", FIELDS))
    reason = obstacle(pull)
    if reason:
        raise SystemExit(f"Nothing was merged: {reason}.")
    print(f"main is at {merge(ROOT, pull)}. Delete the branch {pull['headRefName']} once GitHub shows the pull request as merged.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

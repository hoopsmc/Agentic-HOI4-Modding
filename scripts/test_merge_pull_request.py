from __future__ import annotations

import importlib.util
import os
import subprocess
import tempfile
import unittest
from pathlib import Path
from unittest import mock

SPEC = importlib.util.spec_from_file_location("merge_pull_request", Path(__file__).with_name("merge_pull_request.py"))
assert SPEC and SPEC.loader
merger = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(merger)


def evidence(tree: Path, revision: str) -> None:
    (tree / merger.MANIFEST).write_text(f"{revision} {(tree / 'tool.txt').read_text(encoding='utf-8')}", encoding="utf-8")


class MergePullRequest(unittest.TestCase):
    def setUp(self) -> None:
        folder = tempfile.TemporaryDirectory(ignore_cleanup_errors=True)
        self.addCleanup(folder.cleanup)
        who = {f"GIT_{role}_{part}": "t@example.com" for role in ("AUTHOR", "COMMITTER") for part in ("NAME", "EMAIL")}
        environment = mock.patch.dict(os.environ, who)
        environment.start()
        self.addCleanup(environment.stop)
        self.remote, self.root = Path(folder.name) / "remote.git", Path(folder.name) / "work"
        subprocess.run(["git", "init", "-q", "--bare", str(self.remote)], check=True)
        subprocess.run(["git", "init", "-q", str(self.root)], check=True)
        self.git("config", "core.autocrlf", "false")
        self.git("remote", "add", "origin", str(self.remote))
        self.base = self.commit("main", tool="1", manifest="old 1")
        self.head = self.commit("change", tool="2")
        self.pull = {"number": 7, "title": "A change", "headRefName": "change", "headRefOid": self.head}

    def git(self, *arguments: str) -> str:
        return merger.run(self.root, "git", *arguments)

    def commit(self, branch: str, **files: str) -> str:
        names = {"tool": "tool.txt", "manifest": merger.MANIFEST, "other": "other.txt"}
        for key, text in files.items():
            (self.root / names[key]).write_text(text, encoding="utf-8")
        self.git("add", "--all")
        self.git("commit", "-q", "-m", branch)
        self.git("push", "-q", "origin", f"HEAD:refs/heads/{branch}")
        return self.git("rev-parse", "HEAD")

    def on(self, branch: str) -> str:
        return self.git("ls-remote", "origin", f"refs/heads/{branch}").split()[0]

    def test_main_moves_once_and_its_manifest_fits_the_files(self) -> None:
        self.git("checkout", "-q", self.base)
        other = self.commit("main", other="from someone else")
        final = merger.merge(self.root, self.pull, evidence, pause=0)
        self.assertEqual((self.on("main"), self.on("change")), (final, final), "the branch too, so the pull request counts as merged")
        squashed = self.git("rev-parse", f"{final}^")
        self.assertEqual(self.git("show", f"{final}:{merger.MANIFEST}"), f"{squashed} 2")
        self.assertEqual(self.git("rev-parse", f"{squashed}^"), other, "squashed on today's main, the other change stays")
        self.assertEqual(self.git("show", f"{final}:other.txt"), "from someone else")

    def test_a_conflict_or_a_moved_branch_changes_nothing(self) -> None:
        self.git("checkout", "-q", self.base)
        other = self.commit("main", tool="3")
        with self.assertRaises(SystemExit):
            merger.merge(self.root, self.pull, evidence, pause=0)
        self.assertEqual(self.on("main"), other)
        self.git("push", "-q", "--force", "origin", f"{self.base}:refs/heads/main", f"{self.base}:refs/heads/change")
        with self.assertRaises(SystemExit):
            merger.merge(self.root, self.pull, evidence, pause=0)
        self.assertEqual(self.on("main"), self.base)

    def test_when_main_moves_at_the_last_moment_the_branch_goes_back(self) -> None:
        def slow(tree: Path, revision: str) -> None:
            evidence(tree, revision)
            self.git("checkout", "-q", self.base)
            self.other = self.commit("main", other="just now")
        with self.assertRaises(SystemExit):
            merger.merge(self.root, self.pull, slow, pause=0)
        self.assertEqual((self.on("main"), self.on("change")), (self.other, self.pull["headRefOid"]))

    def test_only_an_open_pull_request_with_green_checks_is_merged(self) -> None:
        green = {"name": "validate", "conclusion": "SUCCESS"}
        pull = {"state": "OPEN", "isDraft": False, "baseRefName": "main", "isCrossRepository": False, "statusCheckRollup": [green]}
        self.assertIsNone(merger.obstacle(pull))
        for change in ({"statusCheckRollup": []}, {"statusCheckRollup": [green, {"name": "slow", "conclusion": ""}]}, {"state": "MERGED"}, {"isDraft": True}):
            self.assertIsNotNone(merger.obstacle({**pull, **change}))


if __name__ == "__main__":
    unittest.main()

"""A clone of a mod has the committed `.claude/settings.json` but not `.tools/`, which Git ignores: every hook must stay quiet.

Run from the repository root: `python -B -m unittest discover -s .tools/tests -p "test_hooks_without_tools.py"`.
"""

import json
import os
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

SETTINGS = Path(__file__).resolve().parents[2] / ".claude" / "settings.json"
SH = shutil.which("sh")
POWERSHELL = shutil.which("pwsh") or shutil.which("powershell")
HINT = "HOI4 Agentic Setup"
# Stands in for py.sh: reports its arguments and input, and ends with the code a blocking gate uses.
STAND_IN = "#!/bin/sh\necho \"RAN $* INPUT $(cat)\"\nexit 2\n"


def hooks():
	for event, groups in json.loads(SETTINGS.read_text(encoding="utf-8"))["hooks"].items():
		for group in groups:
			for hook in group["hooks"]:
				yield event, hook["command"]


@unittest.skipIf(SH is None, "needs a POSIX sh (Git Bash on Windows)")
class HooksInAClone(unittest.TestCase):
	def setUp(self):
		# A space in the path, as in many Documents folders.
		self.root = Path(tempfile.mkdtemp()) / "my mod"
		(self.root / ".claude").mkdir(parents=True)
		shutil.copy(SETTINGS, self.root / ".claude" / "settings.json")

	def tearDown(self):
		shutil.rmtree(self.root.parent, ignore_errors=True)

	def run_hook(self, shell: str, command: str):
		if shell == "sh":
			argv = [SH, "-c", command]
		else:
			argv = [POWERSHELL, "-NoProfile", "-NonInteractive", "-Command", command + "; exit $LASTEXITCODE"]
		# Git's sh is not on PowerShell's PATH on every Windows machine.
		environment = dict(os.environ, CLAUDE_PROJECT_DIR=str(self.root), PATH=str(Path(SH).parent) + os.pathsep + os.environ["PATH"])
		return subprocess.run(argv, cwd=self.root, env=environment, input="{}", capture_output=True, text=True, timeout=120)

	def check_quiet(self, shell: str):
		hints = []
		for event, command in hooks():
			result = self.run_hook(shell, command)
			self.assertEqual((result.returncode, result.stderr), (0, ""), (event, command))
			if result.stdout.strip():
				self.assertEqual(event, "SessionStart", (command, result.stdout))
				hints.append(result.stdout)
		self.assertEqual(len(hints), 1, hints)
		self.assertIn(HINT, hints[0])
		self.assertIn(".tools/", hints[0])

	def check_installed(self, shell: str):
		(self.root / ".tools" / "learn").mkdir(parents=True)
		for name in ("py.sh", "learn/hook.sh", "learn/news.sh"):
			(self.root / ".tools" / name).write_text(STAND_IN, encoding="utf-8", newline="\n")
		for event, command in hooks():
			result = self.run_hook(shell, command)
			self.assertEqual(result.returncode, 2, (event, command, result.stderr))
			self.assertIn("my mod", result.stdout, command)
			self.assertIn("INPUT {}", result.stdout, command)

	def test_sh_without_tools(self):
		self.check_quiet("sh")

	def test_sh_with_tools_passes_arguments_input_and_exit_code(self):
		self.check_installed("sh")

	@unittest.skipIf(POWERSHELL is None, "needs PowerShell")
	def test_powershell_without_tools(self):
		self.check_quiet("powershell")

	@unittest.skipIf(POWERSHELL is None, "needs PowerShell")
	def test_powershell_with_tools_passes_arguments_input_and_exit_code(self):
		self.check_installed("powershell")


if __name__ == "__main__":
	unittest.main()

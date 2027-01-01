"""The checks promise Python 3.9. `Path.write_text` takes `newline` only from 3.10, and no other check notices it (issue 345)."""

from __future__ import annotations

import ast
import unittest
from pathlib import Path

TOOLS = Path(__file__).resolve().parents[1]
NEWER_ONLY = ("3d_pipeline", "tests", ".venv")  # the 3D workflow brings its own newer Python


def too_new(source: str) -> list[int]:
	tree = ast.parse(source, feature_version=(3, 9))
	return [node.lineno for node in ast.walk(tree) if isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute)
		and node.func.attr == "write_text" and any(keyword.arg == "newline" for keyword in node.keywords)]


class OldestPython(unittest.TestCase):
	def test_no_tool_needs_a_newer_python(self):
		self.assertEqual(too_new('p.write_text("a", newline="\\n")'), [1])
		found = {path.relative_to(TOOLS).as_posix(): too_new(path.read_text(encoding="utf-8")) for path in TOOLS.rglob("*.py")
			if path.relative_to(TOOLS).parts[0] not in NEWER_ONLY}
		self.assertEqual({name: lines for name, lines in found.items() if lines}, {})


if __name__ == "__main__":
	unittest.main()

"""The add-on returns issues, including warnings that never reach Python logging."""
import ast
import sys
import unittest
import warnings
from pathlib import Path

ADAPTER_ROOT = Path(__file__).resolve().parents[1] / "adapter"
sys.path.insert(0, str(ADAPTER_ROOT))
from exporter_log_capture import exporter_warnings, run_captured


class ExportCaptureTests(unittest.TestCase):
    def test_structured_issues_and_python_warnings(self):
        def export(path, *, exp_selected):
            self.assertTrue(exp_selected)
            self.assertEqual(path, "unit.mesh")
            warnings.warn("changed API", DeprecationWarning, stacklevel=2)
            return {"ok": True, "issues": [
                {"severity": "warning", "code": "TEXTURE", "where": "hull", "message": "missing normal"}
            ]}

        report = run_captured({"save": export}, "save", "unit.mesh", exp_selected=True)
        self.assertEqual(report["warning_count"], 2)
        self.assertEqual(exporter_warnings(report), [
            "WARNING: DeprecationWarning: changed API", "WARNING: TEXTURE at hull: missing normal",
        ])

    def test_no_report_does_not_count_as_a_clean_export(self):
        for result in (None, {}, {"ok": True, "issues": [{}]}):
            self.assertIsNone(exporter_warnings(run_captured({"save": lambda result=result: result}, "save")))
        self.assertEqual(exporter_warnings(run_captured({"save": lambda: {"ok": True, "issues": []}}, "save")), [])

    def test_failures_propagate(self):
        with self.assertRaises(RuntimeError):
            run_captured({"save": lambda: {"ok": False, "issues": []}}, "save")
        with self.assertRaisesRegex(ValueError, "bad rig"):
            def fail():
                raise ValueError("bad rig")
            run_captured({"save": fail}, "save")

    def test_worker_export_reports_no_longer_hardcode_an_empty_warnings_list(self) -> None:
        tree = ast.parse((ADAPTER_ROOT / "blender_worker.py").read_text(encoding="utf-8"))
        for name, exporter in (("export_mesh", "export_meshfile"), ("export_animation", "export_animfile")):
            function = next(node for node in tree.body if isinstance(node, ast.FunctionDef) and node.name == name)
            source = ast.unparse(function)
            with self.subTest(function=name):
                self.assertNotIn("'warnings': []", source)
                self.assertIn("'warnings': exporter_warnings(exporter_report)", source)
                self.assertIn("'exporter_report': exporter_report", source)
                self.assertIn("exporter_report = run_captured(pdx, '" + exporter + "'", source)


if __name__ == "__main__":
    unittest.main()

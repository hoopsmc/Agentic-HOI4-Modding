"""Check the headless adapter's readback without starting Blender."""

from __future__ import annotations

import sys
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import Mock

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "adapter"))

from hoi4_export import streams, transform_report


class HeadlessReport(unittest.TestCase):
    def test_each_material_has_its_own_index_range(self):
        mesh = SimpleNamespace(name="mesh", properties={"p": [0.] * 9, "tri": [0, 1, 2]})
        other = SimpleNamespace(name="mesh", properties={"p": [0.] * 12, "tri": [3, 0, 1, 1, 2, 3]})
        worker = Mock()
        shape = SimpleNamespace(name="load", children=[mesh, other])
        worker.read.return_value.child.return_value.children = [shape]
        counts = streams(Path("test.mesh"), worker)
        self.assertEqual([x["triangle_indices"] for x in counts], [3, 6])
        self.assertEqual(counts[1]["mesh_index"], 1)
        mesh.properties["tri"][2] = 3
        with self.assertRaisesRegex(RuntimeError, "outside"):
            streams(Path("test.mesh"), worker)

    def test_sign_of_quaternion_can_flip_but_translation_must_match(self):
        tree = Mock()
        bone = SimpleNamespace(properties={"t": [1., 2., 3.], "q": [0., 0., 0., -1.], "s": [1.]})
        info = SimpleNamespace(child=lambda kind: bone, children=[bone])
        sample = SimpleNamespace(properties={"s": [1.]})
        tree.child.side_effect = {"info": info, "samples": sample}.get
        expected = {"Body": {"t": [1., 2., 3.], "q": [0., 0., 0., 1.]}}
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp, "idle.anim")
            path.write_bytes(b"fixture")
            _, roots = transform_report(path, tree, expected, 7)
            self.assertTrue(roots["serialized_readback_passed"])
            sample.properties["s"][0] = 1.2
            with self.assertRaisesRegex(RuntimeError, "scale"):
                transform_report(path, tree, expected, 7)
            sample.properties["s"][0] = 1.
            bone.properties["t"][1] = -2.
            with self.assertRaisesRegex(RuntimeError, "Initial Body"):
                transform_report(path, tree, expected, 7)
            self.assertEqual(path.read_bytes(), b"fixture")


if __name__ == "__main__":
    unittest.main()

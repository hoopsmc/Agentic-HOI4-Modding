"""The mounted rider contact check, on a synthetic box horse and block rider built here."""

from __future__ import annotations

import io
import math
import sys
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest.mock import patch

PIPELINE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PIPELINE))
sys.path.insert(0, str(PIPELINE / "tests"))

import check_rider_contact as contact
from test_unit_files import _obj, _prop

IDENTITY = [1, 0, 0, 0, 1, 0, 0, 0, 1]
FACES = [0, 2, 1, 1, 2, 3, 4, 5, 6, 5, 7, 6, 0, 1, 4, 1, 5, 4, 2, 6, 3, 3, 6, 7, 0, 4, 2, 2, 4, 6, 1, 3, 5, 3, 7, 5]


def write_mesh(path: Path, bones: list, boxes: list) -> None:
    """`bones`: (name, parent index or None, world position). `boxes`: (low, high, bone index)."""

    positions, triangles, joints = [], [], []
    for low, high, bone in boxes:
        base = len(positions) // 3
        for corner in range(8):
            positions += [high[axis] if corner >> axis & 1 else low[axis] for axis in range(3)]
            joints += [bone, -1, -1, -1]
        triangles += [base + i for i in FACES]
    count = len(positions) // 3
    data = b"@@b@" + _prop("pdxasset", "i", [1, 0]) + _obj("object", 1) + _obj("shape", 2) + _obj("mesh", 3)
    data += _prop("p", "f", positions) + _prop("tri", "i", triangles)
    data += _obj("skin", 4) + _prop("bones", "i", [4]) + _prop("ix", "i", joints) + _prop("w", "f", [1.0, 0.0, 0.0, 0.0] * count)
    data += _obj("skeleton", 3)
    for index, (name, parent, at) in enumerate(bones):
        data += _obj(name, 4) + _prop("ix", "i", [index])
        if parent is not None:
            data += _prop("pa", "i", [parent])
        data += _prop("tx", "f", IDENTITY + [-v for v in at])
    path.write_bytes(data)


def write_clip(path: Path, bones: list, keys: list) -> None:
    """One dict per key: bone name -> (world-rest offset, degrees about Z). Bones keep their local rest otherwise."""

    data = b"@@b@" + _prop("pdxasset", "i", [1, 0]) + _obj("info", 1) + _prop("fps", "f", [30.0]) + _prop("sa", "i", [len(keys)]) + _prop("j", "i", [len(bones)])
    rest = []
    for name, parent, at in bones:
        local = [a - (bones[parent][2][i] if parent is not None else 0) for i, a in enumerate(at)]
        rest.append(local)
        data += _obj(name, 2) + _prop("sa", "s", ["tq"]) + _prop("t", "f", local) + _prop("q", "f", [0, 0, 0, 1]) + _prop("s", "f", [1])
    data += _obj("samples", 1)
    translations, rotations = [], []
    for key in keys:
        for index, (name, _, _) in enumerate(bones):
            offset, degrees = key.get(name, ((0, 0, 0), 0))
            translations += [rest[index][i] + offset[i] for i in range(3)]
            half = math.radians(degrees) / 2
            rotations += [0, 0, math.sin(half), math.cos(half)]
    data += _prop("t", "f", translations) + _prop("q", "f", rotations)
    path.write_bytes(data)


# A horse 2 units tall at the back with the saddle node on top; a rider whose origin is its seat.
HORSE = [("Root", None, (0, 0, 0)), ("Saddle_Node", 0, (0, 2, 0))]
HORSE_BOXES = [((-2, 0, -0.5), (2, 2, 0.5), 0)]
RIDER = [("Root", None, (0, 0, 0)), ("Hips", 0, (0, 0, 0))]
RIDER_BOXES = [((-0.3, 0, -0.3), (0.3, 1.5, 0.3), 1)]
STILL = [{}, {}, {}]


def seat(**moves):
    """Rider keys: each move is an (x, y, z) offset of the hips."""

    return [{}] + [{"Hips": (offset, 0)} for offset in moves.values()]


class RiderContactTests(unittest.TestCase):
    def run_check(self, horse_clips: dict, rider_clips: dict, *extra: str):
        with tempfile.TemporaryDirectory() as folder:
            horse, rider = Path(folder) / "horse.mesh", Path(folder) / "rider.mesh"
            write_mesh(horse, HORSE, HORSE_BOXES)
            write_mesh(rider, RIDER, RIDER_BOXES)
            for role, keys in horse_clips.items():
                write_clip(Path(folder) / f"horse_{role}.anim", HORSE, keys)
            for role, keys in rider_clips.items():
                write_clip(Path(folder) / f"rider_{role}.anim", RIDER, keys)
            out = io.StringIO()
            with redirect_stdout(out):
                code = contact.main([str(horse), str(rider), *extra])
            return code, out.getvalue()

    def rules(self, output: str) -> set:
        return {line.split()[1] for line in output.splitlines() if line.startswith("ERROR")}

    def test_a_seated_rider_that_falls_to_the_ground_passes(self):
        # Sideways off the horse, then down: the fall's last pose lies on the ground beside it.
        fall = [{}, {"Hips": ((0, 0.2, 1.2), 0)}, {"Hips": ((0, -2.0, 1.2), 0)}]
        code, output = self.run_check({"idle": STILL, "attack": STILL, "death": STILL},
                                      {"idle": STILL, "attack": seat(a=(0, 0.01, 0), b=(0, 0, 0)), "death": fall})
        self.assertEqual(code, 0, output)
        self.assertIn("OK rider on horse: seat, penetration, ground and landing within", output)

    def test_a_rider_lifted_off_or_sunk_into_the_horse_fails(self):
        code, output = self.run_check({"idle": STILL, "attack": STILL},
                                      {"idle": STILL, "attack": seat(a=(0, 0.5, 0), b=(0, 0, 0))})
        self.assertEqual((code, self.rules(output)), (1, {"RIDER-OFF-SADDLE"}), output)
        self.assertIn("clip=horse_attack time=0.008s object=rider depth=0.5000", output)
        code, output = self.run_check({"idle": STILL, "attack": STILL},
                                      {"idle": STILL, "attack": seat(a=(0, -0.4, 0), b=(0, 0, 0))})
        self.assertEqual((code, self.rules(output)), (1, {"RIDER-THROUGH-MOUNT"}), output)

    def held(self, height: float):
        """The rider `height` from the saddle in every clip, the idle too."""

        keys = [{"Hips": ((0, height, 0), 0)}] * 3
        return self.run_check({"idle": STILL, "attack": STILL}, {"idle": keys, "attack": keys})

    def test_a_rider_that_floats_in_every_clip_fails(self):
        code, output = self.held(0.5)
        self.assertEqual((code, self.rules(output)), (1, {"RIDER-SEAT-GAP"}), output)
        self.assertIn("clip=horse_idle time=0.000s object=rider depth=0.5000", output)

    def test_a_rider_sunk_in_every_clip_fails_and_a_shallow_seat_only_warns(self):
        code, output = self.held(-0.8)
        self.assertEqual((code, self.rules(output)), (1, {"RIDER-SEAT-SUNK"}), output)
        self.assertIn("depth=0.8000 (53.3% of rider height)", output)
        code, output = self.held(-0.2)
        self.assertEqual(code, 0, output)
        self.assertIn("WARNING RIDER-SEAT-SUNK clip=horse_idle", output)
        self.assertIn("OK rider on horse: seat, penetration and ground within", output)

    def test_a_rider_upside_down_or_lying_in_every_clip_fails(self):
        for degrees in (90, 180):
            keys = [{"Hips": ((0, 0, 0), degrees)}] * 3
            code, output = self.run_check({"idle": STILL}, {"idle": keys})
            self.assertEqual(code, 1, output)
            self.assertIn(f"ERROR RIDER-SEAT-TILTED clip=horse_idle time=0.000s object=rider angle={degrees}deg", output)

    def test_a_rider_beside_its_seat_fails(self):
        clips = {"idle": STILL, "attack": STILL}
        code, output = self.run_check(clips, {"idle": STILL, "attack": seat(a=(-1.7, 0, 0), b=(0, 0, 0))})
        self.assertEqual((code, self.rules(output)), (1, {"RIDER-SLID"}), output)
        keys = [{"Hips": ((0, 0, 0.5), 0)}] * 3
        code, output = self.run_check(clips, {"idle": keys, "attack": keys})
        self.assertEqual((code, self.rules(output)), (1, {"RIDER-SEAT-OFF-NODE"}), output)

    def test_the_longer_clip_is_checked_to_its_end(self):
        dip = [{}] * 5 + [{"Hips": ((0, -0.8, 0), 0)}, {}]
        code, output = self.run_check({"idle": STILL, "attack": STILL}, {"idle": STILL, "attack": dip})
        self.assertEqual((code, self.rules(output)), (1, {"RIDER-THROUGH-MOUNT"}), output)
        fall = [{}, {"Hips": ((0, 0.2, 1.2), 0)}, {"Hips": ((0, 0.2, 1.2), 0)}, {"Hips": ((0, -2.0, 1.2), 0)}]
        code, output = self.run_check({"idle": STILL, "death": [{}, {}]}, {"idle": STILL, "death": fall})
        self.assertEqual(code, 0, output)
        self.assertIn("NOTE clip horse_death", output)

    def test_a_rider_without_an_idle_is_not_checked_and_a_missing_clip_is_named(self):
        for role in ("death", "attack"):
            code, output = self.run_check({"idle": STILL, "attack": STILL}, {role: STILL})
            self.assertEqual(code, 2, output)
            self.assertIn("ERROR cannot check: the rider has no idle clip", output)
        code, output = self.run_check({"idle": STILL, "attack": STILL}, {"idle": STILL})
        self.assertEqual(code, 0, output)
        self.assertIn("NOTE the rider has no attack clip; its idle is used", output)

    def test_files_that_cannot_be_checked_exit_2(self):
        for horse_boxes, horse_clips, reason in (([], {"idle": STILL}, "no visible triangles"), (HORSE_BOXES, {}, "anim files")):
            with patch(f"{__name__}.HORSE_BOXES", horse_boxes):
                code, output = self.run_check(horse_clips, {"idle": STILL})
            self.assertEqual(code, 2, output)
            self.assertIn("ERROR cannot check:", output)
            self.assertIn(reason, output)

    def test_a_fall_that_ends_in_the_air_or_in_the_ground_fails(self):
        for height, rule in ((-1.0, "RIDER-NOT-LANDED"), (-2.5, "RIDER-BELOW-GROUND")):
            fall = [{}, {"Hips": ((0, 0.2, 1.2), 0)}, {"Hips": ((0, height, 1.2), 0)}]
            code, output = self.run_check({"idle": STILL, "death": STILL}, {"idle": STILL, "death": fall})
            self.assertEqual((code, self.rules(output)), (1, {rule}), output)

    def test_a_dip_between_two_clean_keys_is_found(self):
        # A half turn keyed at its ends, well clear of the ground on both, passes through it halfway.
        swing = [{"Hips": ((0, -1.0, 3.0), 90)}, {"Hips": ((0, -1.0, 3.0), 270)}]
        code, output = self.run_check({"idle": STILL, "death": [{}, {}]}, {"idle": STILL, "death": swing}, "--steps", "1")
        self.assertNotIn("RIDER-BELOW-GROUND", self.rules(output), output)
        code, output = self.run_check({"idle": STILL, "death": [{}, {}]}, {"idle": STILL, "death": swing})
        self.assertIn("RIDER-BELOW-GROUND", self.rules(output), output)


if __name__ == "__main__":
    unittest.main()

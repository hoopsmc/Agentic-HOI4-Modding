"""Check that a mounted figure's rider stays in contact with its mount and the ground, clip by clip and between keys.

Usage (from the repository root):

    py -3.13 -B .tools/3d_pipeline/check_rider_contact.py <mount folder>/<mount>.mesh <rider folder>/<rider>.mesh --rider-scale 0.8

Give the two `.mesh` files. The clips are the `<mesh stem>_<role>.anim` files beside each. The rider is drawn on the
mount's `Saddle_Node` at `--rider-scale` (the rider entity's scale, which multiplies the mount's), as the game attaches
it. A mount clip plays against the rider clip of the same role, or the rider's idle. Both are sampled by time, `--steps`
times per key, interpolating each bone's local rotation and translation before the pose is composed, because a pose that
is fine on every key can still cut the floor or leave the saddle between two.

The first sample of the idle clip is the intended seat: what the legs overlap there and the gap under the seat there are
allowed in every clip. That pose is therefore checked itself, and its numbers are printed. Its seat depth is how far the
mount's surface above the seat vertices lies over them (the median). Errors, with `--tolerance` as a share of the rider's
height:

- RIDER-SEAT-GAP: in the intended seat the rider floats: the gap under the seat is over the tolerance.
- RIDER-SEAT-SUNK: in the intended seat the rider's seat depth is over 20% of its height. Over 10% is a WARNING.
- RIDER-OFF-SADDLE: the seat (the lowest vertices of the seat bone) is farther from the mount than in the intended seat.
  Not applied to a fall unless `--fall-seated`.
- RIDER-THROUGH-MOUNT: a rider vertex is deeper inside the mount than in the intended seat.
- RIDER-BELOW-GROUND: a rider vertex is below the mount's resting ground.
- RIDER-NOT-LANDED: a fall ends with the rider touching neither the ground nor the mount.

One line per finding: clip, first time it fails, the rider, the worst depth and when. Exit 1 on any error.
"""

from __future__ import annotations

import argparse
import re
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import List, Optional, Sequence, Tuple

import numpy as np

PIPELINE_ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(PIPELINE_ROOT))

from lib import pdx_binary, pdx_deform, pdx_motion
from tripo.clip_check import InsideTest

SEAT_SAMPLES = 48
BODY_SAMPLES = 1200
NEAREST = 64  # triangles measured exactly around each point that is deep inside the mount
SEAT_WARNING, SEAT_ERROR = 0.1, 0.2  # seat depth of the intended seat, as a share of the rider's height


@dataclass
class Finding:
    rule: str
    clip: str
    object: str
    first: float  # seconds
    depth: float  # worst, in the mount's mesh units
    share: float  # the same as a share of the rider's height
    worst: float  # seconds

    def line(self) -> str:
        return (f"ERROR {self.rule} clip={self.clip} time={self.first:.3f}s object={self.object} "
                f"depth={self.depth:.4f} ({100 * self.share:.1f}% of rider height) worst at {self.worst:.3f}s")


def between(anim: pdx_deform.Animation, steps: int) -> pdx_deform.Animation:
    """`anim` with `steps` samples per key: local translation and scale linear, rotation along the short arc."""

    frames = max(anim.frames, 1)
    at = np.arange((frames - 1) * steps + 1) / steps
    low = np.minimum(at.astype(int), frames - 1)
    high = np.minimum(low + 1, frames - 1)
    part = at - low
    channels = {}
    for name, channel in anim.channels.items():
        q0, q1 = channel["q"][low], channel["q"][high]
        q1 = np.where(np.einsum("ij,ij->i", q0, q1)[:, None] < 0, -q1, q1)
        channels[name] = {
            "t": channel["t"][low] + (channel["t"][high] - channel["t"][low]) * part[:, None],
            "q": q0 + (q1 - q0) * part[:, None],  # normalised when the matrix is built
            "s": channel["s"][low] + (channel["s"][high] - channel["s"][low]) * part,
        }
    return pdx_deform.Animation(fps=anim.fps * steps, frames=len(at), channels=channels)


def _clips(mesh_path: Path) -> dict:
    stem = mesh_path.stem
    others = [p.stem for p in mesh_path.parent.glob("*.mesh") if p.stem != stem and p.stem.startswith(stem + "_")]
    return {anim.stem[len(stem) + 1:]: anim for anim in sorted(mesh_path.parent.glob("*.anim"))
            if anim.stem.startswith(stem + "_") and not any(anim.stem.startswith(o + "_") for o in others)}


def _seat_bone(rider: pdx_deform.SkinnedMesh, dominant: np.ndarray, name: Optional[str]) -> int:
    if name:
        if name not in rider.bones:
            raise SystemExit(f"--seat-bone {name} is not a bone of the rider: {', '.join(rider.bones)}")
        return rider.bones.index(name)
    for index, bone in enumerate(rider.bones):
        if re.search(r"hips|pelvis", bone, re.IGNORECASE) and (dominant == index).any():
            return index
    raise SystemExit("No hips or pelvis bone with skinned vertices; name the seat bone with --seat-bone")


def _spread(indices: np.ndarray, count: int) -> np.ndarray:
    return indices[np.linspace(0, len(indices) - 1, min(count, len(indices))).round().astype(int)]


def _distance(points: np.ndarray, corners: np.ndarray) -> float:
    """`point_surface_distance`, without the triangles whose box is farther from the points than a centre already is."""

    centres = corners.mean(axis=1)
    reach = float(np.sqrt(max(((centres - points[0]) ** 2).sum(axis=1).min(), 0.0))) + 1e-9
    near = (corners.min(axis=1) <= points.max(axis=0) + reach).all(axis=1) & (corners.max(axis=1) >= points.min(axis=0) - reach).all(axis=1)
    return pdx_motion.point_surface_distance(points, corners[near])


class _Pair:
    """The mount and the rider posed together at one time, in the mount's mesh space (Y up)."""

    def __init__(self, mount_path: Path, rider_path: Path, node: str, scale: float, seat_bone: Optional[str]):
        self.mount = pdx_deform.load_mesh(mount_path)
        self.rider = pdx_deform.load_mesh(rider_path)
        if node in self.mount.bones:
            index = self.mount.bones.index(node)
            self.node, self.bind = index, np.linalg.inv(self.mount.inverse_bind[index])
        else:
            raise SystemExit(f"{mount_path.name} has no bone {node}")
        self.scale = scale
        self.surface = self.mount.triangles[~self.mount.collision[self.mount.triangles[:, 0]]]
        solid = np.unique(self.rider.triangles[~self.rider.collision[self.rider.triangles[:, 0]]])
        self.body = _spread(solid, BODY_SAMPLES)
        self.solid = solid
        dominant = pdx_deform.dominant_bones(self.rider)
        mine = solid[dominant[solid] == _seat_bone(self.rider, dominant, seat_bone)]
        if not len(mine):
            raise SystemExit("The seat bone carries no rider vertices")
        low = mine[np.argsort(self.rider.positions[mine, 1], kind="stable")]
        self.seat = _spread(low[: max(len(low) // 4, 1)], SEAT_SAMPLES)
        self.ground = float(self.mount.positions[np.unique(self.surface), 1].min())
        self.height = float(np.ptp(self.rider.positions[solid, 1])) * scale
        self._tested = (None, None)

    def at(self, mount_pose: np.ndarray, rider_pose: np.ndarray):
        horse = pdx_deform.skin(self.mount, mount_pose)
        socket = mount_pose[self.node] @ self.bind
        local = pdx_deform.skin(self.rider, rider_pose) * self.scale
        return horse, local @ socket[:3, :3].T + socket[:3, 3]

    def _inside(self, horse: np.ndarray, points: np.ndarray) -> np.ndarray:
        if self._tested[0] is not horse:  # one ray test per pose of the mount
            self._tested = (horse, InsideTest(horse[self.surface]))
        return self._tested[1](points)

    def seat_gap(self, horse: np.ndarray, rider: np.ndarray) -> float:
        """The gap under the seat, 0 when the seat is in the mount (that is for the penetration rule)."""

        corners = horse[self.surface]
        if self._inside(horse, rider[self.seat]).any():
            return 0.0
        return _distance(rider[self.seat], corners)

    def seat_depth(self, horse: np.ndarray, rider: np.ndarray) -> float:
        """How far below the mount's surface above it the seat is: the median over the seat vertices, 0 with nothing above.

        Measured straight up, because the distance to the nearest surface stops growing near the middle of the mount's body.
        A surface above the rider's head counts only for a vertex inside the mount, so a canopy does not."""

        points = rider[self.seat]
        a, b, c = horse[self.surface].transpose(1, 0, 2)
        det = (b[:, 2] - c[:, 2]) * (a[:, 0] - c[:, 0]) + (c[:, 0] - b[:, 0]) * (a[:, 2] - c[:, 2])
        upright = np.abs(det) <= 1e-12  # seen edge on from above
        a, b, c, det = a[~upright], b[~upright], c[~upright], det[~upright]
        x, z = points[:, 0, None] - c[:, 0], points[:, 2, None] - c[:, 2]
        u = ((b[:, 2] - c[:, 2]) * x + (c[:, 0] - b[:, 0]) * z) / det
        v = ((c[:, 2] - a[:, 2]) * x + (a[:, 0] - c[:, 0]) * z) / det
        height = u * a[:, 1] + v * b[:, 1] + (1 - u - v) * c[:, 1]
        above = height - points[:, 1, None]
        hit = (u >= -1e-9) & (v >= -1e-9) & (u + v <= 1 + 1e-9) & (above > 0)
        hit &= (height < rider[self.solid, 1].max()) | self._inside(horse, points)[:, None]
        return float(np.median(np.where(hit, above, 0.0).max(axis=1, initial=0.0)))

    def inside_depth(self, horse: np.ndarray, rider: np.ndarray, known: Optional[np.ndarray] = None) -> np.ndarray:
        """Each sampled rider vertex's depth inside the mount, 0 outside.

        With `known` (the intended depths), only vertices that can be deeper than intended by more than the deepest
        found so far are measured: the nearest triangle centre is on the surface, so no depth exceeds that distance."""

        corners = horse[self.surface]
        points = rider[self.body]
        depth = np.zeros(len(points))
        centres = corners.mean(axis=1)
        inside = np.nonzero(self._inside(horse, points))[0]
        squared = [((centres - points[i]) ** 2).sum(axis=1) for i in inside]
        bound = np.sqrt([row.min() for row in squared]) - (0 if known is None else known[inside])
        best = 0.0
        for k in np.argsort(-bound):
            if known is not None and bound[k] <= best:
                break
            i = inside[k]
            count = min(NEAREST, len(corners))
            near = np.argpartition(squared[k], count - 1)[:count]
            depth[i] = pdx_motion.point_surface_distance(points[i:i + 1], corners[near])
            if known is not None:
                best = max(best, depth[i] - known[i])
        return depth

    def resting_gap(self, horse: np.ndarray, rider: np.ndarray) -> float:
        """How far the rider is from resting on anything: the smaller of its height above ground and its gap to the mount."""

        above = float(rider[self.solid, 1].min()) - self.ground
        return min(max(above, 0.0), _distance(rider[self.body], horse[self.surface]))


def _intended_seat(pair: _Pair, horse: np.ndarray, rider: np.ndarray, seated_depth: np.ndarray, clip: str, name: str,
                   allowed: float) -> List[Finding]:
    """The findings on the pose every clip is measured against; prints its numbers, and the warning for a low seat."""

    gap, sunk = pair.seat_gap(horse, rider), pair.seat_depth(horse, rider)
    print(f"NOTE intended seat, first pose of {clip}: gap {100 * gap / pair.height:.1f}%, seat depth "
          f"{100 * sunk / pair.height:.1f}%, deepest overlap {100 * float(seated_depth.max()) / pair.height:.1f}% of rider height")
    findings = []
    if gap > allowed:
        findings.append(Finding("RIDER-SEAT-GAP", clip, name, 0.0, gap, gap / pair.height, 0.0))
    if sunk > SEAT_ERROR * pair.height:
        findings.append(Finding("RIDER-SEAT-SUNK", clip, name, 0.0, sunk, sunk / pair.height, 0.0))
    elif sunk > SEAT_WARNING * pair.height:
        print(f"WARNING RIDER-SEAT-SUNK clip={clip} object={name} depth={sunk:.4f} "
              f"({100 * sunk / pair.height:.1f}% of rider height): look at the seat, every clip is measured against it")
    return findings


def check(mount_path: Path, rider_path: Path, *, node: str = "Saddle_Node", rider_scale: float = 1.0, seat_bone: Optional[str] = None,
          falls: Sequence[str] = ("death",), fall_seated: bool = False, tolerance: float = 0.03, steps: int = 4) -> Tuple[List[Finding], bool]:
    """The findings, and whether a fall's landing was checked."""

    pair = _Pair(Path(mount_path), Path(rider_path), node, rider_scale, seat_bone)
    mount_clips, rider_clips = _clips(Path(mount_path)), _clips(Path(rider_path))
    if not mount_clips or not rider_clips:
        raise SystemExit("Both meshes need <mesh stem>_<role>.anim files beside them")
    missing = [role for role in falls if role not in mount_clips]
    if missing:
        print(f"NOTE no fall clip {', '.join(missing)} on the mount; the fall was not checked (name it with --fall)")

    def poses(path):
        return between(pdx_deform.load_anim(path), steps)

    seat_role = "idle" if "idle" in mount_clips else sorted(set(mount_clips) - set(falls) or mount_clips)[0]
    seat_clip = rider_clips.get(seat_role) or rider_clips.get("idle") or next(iter(rider_clips.values()))
    horse, rider = pair.at(pdx_deform.skinning_matrices(pair.mount, poses(mount_clips[seat_role]))[0],
                           pdx_deform.skinning_matrices(pair.rider, poses(seat_clip))[0])
    seated_gap, seated_depth = pair.seat_gap(horse, rider), pair.inside_depth(horse, rider)
    allowed = tolerance * pair.height
    seat_name = mount_clips[seat_role].stem
    findings = _intended_seat(pair, horse, rider, seated_depth, seat_name, Path(rider_path).stem, allowed)
    landing = False
    for role, mount_anim in mount_clips.items():
        rider_anim = rider_clips.get(role) or rider_clips.get("idle")
        if rider_anim is None:
            print(f"NOTE clip {mount_anim.stem}: the rider has neither {role} nor idle; skipped")
            continue
        falling = role in falls
        mounts, riders = poses(mount_anim), poses(rider_anim)
        mount_matrices = pdx_deform.skinning_matrices(pair.mount, mounts)
        rider_matrices = pdx_deform.skinning_matrices(pair.rider, riders)
        length = (riders.frames - 1) / riders.fps if riders.fps else 0.0
        over = {}  # rule -> (first seconds, worst depth, worst seconds)

        def note(rule: str, seconds: float, depth: float, over: dict = over) -> None:
            if depth > allowed:
                first, worst, when = over.get(rule, (seconds, 0.0, seconds))
                over[rule] = (first, max(worst, depth), seconds if depth > worst else when)

        horse = rider = None
        seconds = 0.0
        for index in range(mounts.frames):
            seconds = index / mounts.fps if mounts.fps else 0.0
            # A looping rider clip wraps; a fall holds its last pose.
            mine = min(seconds, length) if falling or not length else seconds % (length + 1e-9)
            horse, rider = pair.at(mount_matrices[index], rider_matrices[min(int(round(mine * riders.fps)), riders.frames - 1)])
            note("RIDER-BELOW-GROUND", seconds, pair.ground - float(rider[pair.solid, 1].min()))
            if not falling or fall_seated:
                note("RIDER-OFF-SADDLE", seconds, pair.seat_gap(horse, rider) - seated_gap)
            note("RIDER-THROUGH-MOUNT", seconds, float((pair.inside_depth(horse, rider, seated_depth) - seated_depth).max()))
        if falling:
            landing = True
            note("RIDER-NOT-LANDED", seconds, pair.resting_gap(horse, rider))
        findings.extend(Finding(rule, mount_anim.stem, Path(rider_path).stem,
                                first, worst, worst / pair.height, when) for rule, (first, worst, when) in over.items())
    return findings, landing


def main(argv: Optional[Sequence[str]] = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("mount", type=Path, help="the mount's .mesh, its clips beside it")
    parser.add_argument("rider", type=Path, help="the rider's .mesh, its clips beside it")
    parser.add_argument("--node", default="Saddle_Node", help="the mount bone the rider entity attaches to")
    parser.add_argument("--rider-scale", type=float, default=1.0, help="the rider entity's scale (it multiplies the mount's); vanilla cavalry riders use 0.8")
    parser.add_argument("--seat-bone", help="the rider bone that sits (default: the hips or pelvis)")
    parser.add_argument("--fall", action="append", metavar="ROLE", help="a role in which the rider may leave the saddle and must land (default: death; repeatable)")
    parser.add_argument("--fall-seated", action="store_true", help="the rider stays in the saddle during the fall")
    parser.add_argument("--tolerance", type=float, default=0.03, help="allowed beyond the intended seat, as a share of the rider's height")
    parser.add_argument("--steps", type=int, default=4, help="samples per key")
    args = parser.parse_args(argv)
    if args.rider_scale <= 0 or args.steps < 1 or args.tolerance < 0:
        parser.error("--rider-scale must be positive, --steps at least 1 and --tolerance not negative")
    try:
        findings, landing = check(args.mount, args.rider, node=args.node, rider_scale=args.rider_scale, seat_bone=args.seat_bone,
                         falls=args.fall or ("death",), fall_seated=args.fall_seated, tolerance=args.tolerance, steps=args.steps)
    except (OSError, pdx_binary.PdxFormatError) as error:
        print(f"ERROR cannot read: {error}")
        return 2
    for finding in findings:
        print(finding.line())
    if not findings:
        checked = "seat, penetration, ground and landing" if landing else "seat, penetration and ground"
        print(f"OK {args.rider.stem} on {args.mount.stem}: {checked} within {100 * args.tolerance:g}% of rider height, {args.steps} samples per key")
    return 1 if findings else 0


if __name__ == "__main__":
    sys.exit(main())

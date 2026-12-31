"""Check that a mounted figure's rider stays in contact with its mount and the ground, clip by clip and between keys.

Usage (from the repository root):

    py -3.13 -B .tools/3d_pipeline/check_rider_contact.py <mount folder>/<mount>.mesh <rider folder>/<rider>.mesh --rider-scale 0.8

Only a seated rider is supported: a standing figure, such as a crew on a deck, has nothing under its hips and fails here.

Give the two `.mesh` files. The clips are the `<mesh stem>_<role>.anim` files beside each. The rider is drawn on the
mount's `Saddle_Node` at `--rider-scale` (the rider entity's scale, which multiplies the mount's), as the game attaches
it. A mount clip plays against the rider clip of the same role, or the rider's idle, which the rider must have. Both are sampled
by time to the end of the longer one: after its end a fall holds its last pose and any other clip repeats, as the kit registers
its units (attack restarts itself). `--steps` times per key, interpolating each bone's local rotation and translation before the pose is composed, because a pose that
is fine on every key can still cut the floor or leave the saddle between two.

The first sample of the idle clip is the intended seat: what the legs overlap there and the gap under the seat there are
allowed in every clip. That pose is therefore checked itself, and its numbers are printed. Its seat depth is how far the
mount's surface above the seat vertices lies over them (the median). Errors, with `--tolerance` as a share of the rider's
height:

- RIDER-SEAT-GAP: in the intended seat the rider floats: the gap under the seat is over the tolerance.
- RIDER-SEAT-SUNK: in the intended seat the rider's seat depth is over 20% of its height. Over 10% is a WARNING.
- RIDER-SEAT-OFF-NODE: in the intended seat the hips are more than 10% of the rider's height ahead of, behind or beside the node.
- RIDER-SEAT-TILTED: in the intended seat the torso (hips to the middle of what is above them) is over 60 degrees from upright.
- RIDER-OFF-SADDLE: the seat (the lowest vertices of the seat bone) is farther from the mount than in the intended seat.
  Not applied to a fall unless `--fall-seated`.
- RIDER-SLID: the hips move more than 10% of the rider's height along or across the back from the intended seat.
- RIDER-TILTED: the torso tips over 60 degrees from upright. Like the two above it, not applied to a fall unless `--fall-seated`.
- RIDER-THROUGH-MOUNT: a rider vertex is deeper inside the mount than in the intended seat.
- RIDER-BELOW-GROUND: a rider vertex is below the mount's resting ground.
- RIDER-NOT-LANDED: a fall ends with the rider touching neither the ground nor the mount.

One line per finding: clip, first time it fails, the rider, the worst depth and when. Exit 1 on any error, 2 when the files
cannot be checked.

Not caught: a wrong rider size (the scale is `--rider-scale`, not read from the `.asset`), a rider that faces backwards or is
mirrored, a missing second rider (one run checks one). Where the mount's shells overlap (tack over the body) a point can read
as outside. Penetration tests 1200 sampled rider vertices, so a thin weapon can be missed. The seat gap is taken from the
closest seat vertex, so a seat that hangs low into the saddle can lift before it counts (one real unit passed at 14% of its
height).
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
SLIDE = 0.1  # how far the hips may sit or move beside, ahead of or behind the node, as a share of the rider's height
TILT = 60.0  # degrees the torso may lean from upright while seated


@dataclass
class Finding:
    rule: str
    clip: str
    object: str
    first: float  # seconds
    depth: float  # worst, in the mount's mesh units
    share: Optional[float]  # the same as a share of the rider's height; None for a tilt, whose `depth` is in degrees
    worst: float  # seconds

    def line(self) -> str:
        value = f"angle={self.depth:.0f}deg" if self.share is None else f"depth={self.depth:.4f} ({100 * self.share:.1f}% of rider height)"
        return f"ERROR {self.rule} clip={self.clip} time={self.first:.3f}s object={self.object} {value} worst at {self.worst:.3f}s"


class CannotCheck(Exception):
    """The files do not hold what the check needs."""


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
            raise CannotCheck(f"--seat-bone {name} is not a bone of the rider: {', '.join(rider.bones)}")
        return rider.bones.index(name)
    for index, bone in enumerate(rider.bones):
        if re.search(r"hips|pelvis", bone, re.IGNORECASE) and (dominant == index).any():
            return index
    raise CannotCheck("no hips or pelvis bone with skinned vertices; name the seat bone with --seat-bone")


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
            raise CannotCheck(f"{mount_path.name} has no bone {node}")
        self.scale = scale
        self.surface = self.mount.triangles[~self.mount.collision[self.mount.triangles[:, 0]]]
        solid = np.unique(self.rider.triangles[~self.rider.collision[self.rider.triangles[:, 0]]])
        self.body = _spread(solid, BODY_SAMPLES)
        self.solid = solid
        if not len(self.surface) or not len(solid):
            raise CannotCheck(f"{(rider_path if len(self.surface) else mount_path).name} has no visible triangles")
        dominant = pdx_deform.dominant_bones(self.rider)
        self.hips = _seat_bone(self.rider, dominant, seat_bone)
        mine = solid[dominant[solid] == self.hips]
        if not len(mine):
            raise CannotCheck("the seat bone carries no rider vertices")
        self.joint = np.linalg.inv(self.rider.inverse_bind[self.hips])
        self.upper = solid[self.rider.positions[solid, 1] > self.joint[1, 3]]
        if not len(self.upper):
            raise CannotCheck("the rider has nothing above its seat bone")
        self.turn = self.bind[:3, :3] / np.linalg.norm(self.bind[:3, :3], axis=0)  # the node's own axes to the mount's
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

    def posture(self, rider_pose: np.ndarray) -> Tuple[np.ndarray, float]:
        """Where the hips are from the node (x and z along the ground at rest, y up) and the torso's degrees from upright."""

        hips = (rider_pose[self.hips] @ self.joint)[:3, 3] * self.scale
        torso = self.turn @ (pdx_deform.skin(self.rider, rider_pose)[self.upper].mean(axis=0) * self.scale - hips)
        tilt = np.degrees(np.arccos(np.clip(torso[1] / max(float(np.linalg.norm(torso)), 1e-9), -1.0, 1.0)))
        return self.turn @ hips, float(tilt)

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


def _intended_seat(pair: _Pair, horse: np.ndarray, rider: np.ndarray, pose: np.ndarray, seated_depth: np.ndarray, clip: str,
                   name: str, allowed: float) -> Tuple[List[Finding], np.ndarray]:
    """The findings on the pose every clip is measured against, and where its hips are; prints its numbers."""

    gap, sunk = pair.seat_gap(horse, rider), pair.seat_depth(horse, rider)
    hips, tilt = pair.posture(pose)
    aside = float(np.hypot(hips[0], hips[2]))
    print(f"NOTE intended seat, first pose of {clip}: gap {100 * gap / pair.height:.1f}%, seat depth "
          f"{100 * sunk / pair.height:.1f}%, deepest overlap {100 * float(seated_depth.max()) / pair.height:.1f}%, hips "
          f"{100 * aside / pair.height:.1f}% beside the node (shares of rider height), torso {tilt:.0f} degrees from upright")
    findings = []
    for rule, value, limit in (("RIDER-SEAT-GAP", gap, allowed), ("RIDER-SEAT-SUNK", sunk, SEAT_ERROR * pair.height),
                               ("RIDER-SEAT-OFF-NODE", aside, SLIDE * pair.height)):
        if value > limit:
            findings.append(Finding(rule, clip, name, 0.0, value, value / pair.height, 0.0))
    if tilt > TILT:
        findings.append(Finding("RIDER-SEAT-TILTED", clip, name, 0.0, tilt, None, 0.0))
    if SEAT_WARNING * pair.height < sunk <= SEAT_ERROR * pair.height:
        print(f"WARNING RIDER-SEAT-SUNK clip={clip} object={name} depth={sunk:.4f} "
              f"({100 * sunk / pair.height:.1f}% of rider height): look at the seat, every clip is measured against it")
    return findings, hips


def _frame(anim: pdx_deform.Animation, seconds: float, hold: bool) -> int:
    """The sample of `anim` shown `seconds` after it starts: after its end a fall holds its last pose, any other clip repeats."""

    length = (anim.frames - 1) / anim.fps if anim.fps else 0.0
    if not length:
        return 0
    if seconds > length + 1e-9:
        seconds = length if hold else seconds % length
    return min(int(round(seconds * anim.fps)), anim.frames - 1)


def _clip_findings(pair: _Pair, mounts: pdx_deform.Animation, riders: pdx_deform.Animation, *, falling: bool, holds: bool,
                   seated: bool, hips: np.ndarray, seated_gap: float, seated_depth: np.ndarray, allowed: float) -> dict:
    """{rule: (first seconds, worst value, worst seconds)} of one pair of clips, sampled to the end of the longer one."""

    mount_matrices = pdx_deform.skinning_matrices(pair.mount, mounts)
    rider_matrices = pdx_deform.skinning_matrices(pair.rider, riders)
    rate = max(mounts.fps, riders.fps)
    length = max((clip.frames - 1) / clip.fps if clip.fps else 0.0 for clip in (mounts, riders))
    over: dict = {}

    def note(rule: str, seconds: float, value: float, limit: float = allowed) -> None:
        if value > limit:
            first, worst, when = over.get(rule, (seconds, 0.0, seconds))
            over[rule] = (first, max(worst, value), seconds if value > worst else when)

    horse = rider = None
    seconds = 0.0
    for index in range(int(np.ceil(length * rate - 1e-6)) + 1):
        seconds = min(index / rate, length) if rate else 0.0
        pose = rider_matrices[_frame(riders, seconds, holds)]
        horse, rider = pair.at(mount_matrices[_frame(mounts, seconds, falling)], pose)
        note("RIDER-BELOW-GROUND", seconds, pair.ground - float(rider[pair.solid, 1].min()))
        if seated:
            now, tilt = pair.posture(pose)
            note("RIDER-OFF-SADDLE", seconds, pair.seat_gap(horse, rider) - seated_gap)
            note("RIDER-SLID", seconds, float(np.hypot(now[0] - hips[0], now[2] - hips[2])), SLIDE * pair.height)
            note("RIDER-TILTED", seconds, tilt, TILT)
        note("RIDER-THROUGH-MOUNT", seconds, float((pair.inside_depth(horse, rider, seated_depth) - seated_depth).max()))
    if falling:
        note("RIDER-NOT-LANDED", seconds, pair.resting_gap(horse, rider))
    return over


def _fallbacks(mount_clips: dict, rider_clips: dict, falls: Sequence[str]) -> str:
    """The role whose first pose is the intended seat; prints a NOTE for everything that stands in or is left out."""

    if not mount_clips or not rider_clips:
        raise CannotCheck("both meshes need <mesh stem>_<role>.anim files beside them")
    if "idle" not in rider_clips:
        raise CannotCheck("the rider has no idle clip, so there is no intended seat")
    seat_role = "idle" if "idle" in mount_clips else sorted(set(mount_clips) - set(falls) or mount_clips)[0]
    if seat_role != "idle":
        print(f"NOTE the mount has no idle clip; the intended seat is taken on the first pose of its {seat_role}")
    missing = [role for role in falls if role not in mount_clips]
    if missing:
        print(f"NOTE no fall clip {', '.join(missing)} on the mount; the fall was not checked (name it with --fall)")
    for role in sorted(set(mount_clips) - set(rider_clips)):
        print(f"NOTE the rider has no {role} clip; its idle is used")
    for role in sorted(set(rider_clips) - set(mount_clips)):
        print(f"NOTE the mount has no {role} clip; the rider's {role} is not checked")
    return seat_role


def check(mount_path: Path, rider_path: Path, *, node: str = "Saddle_Node", rider_scale: float = 1.0, seat_bone: Optional[str] = None,
          falls: Sequence[str] = ("death",), fall_seated: bool = False, tolerance: float = 0.03, steps: int = 4) -> Tuple[List[Finding], bool]:
    """The findings, and whether a fall's landing was checked."""

    pair = _Pair(Path(mount_path), Path(rider_path), node, rider_scale, seat_bone)
    mount_clips, rider_clips = _clips(Path(mount_path)), _clips(Path(rider_path))
    seat_role = _fallbacks(mount_clips, rider_clips, falls)

    def poses(path):
        return between(pdx_deform.load_anim(path), steps)

    pose = pdx_deform.skinning_matrices(pair.rider, poses(rider_clips["idle"]))[0]
    horse, rider = pair.at(pdx_deform.skinning_matrices(pair.mount, poses(mount_clips[seat_role]))[0], pose)
    seated_gap, seated_depth = pair.seat_gap(horse, rider), pair.inside_depth(horse, rider)
    allowed = tolerance * pair.height
    name = Path(rider_path).stem
    findings, hips = _intended_seat(pair, horse, rider, pose, seated_depth, mount_clips[seat_role].stem, name, allowed)
    landing = False
    for role, mount_anim in mount_clips.items():
        falling = role in falls
        landing = landing or falling
        mounts, riders = poses(mount_anim), poses(rider_clips.get(role) or rider_clips["idle"])
        lengths = [(clip.frames - 1) / clip.fps if clip.fps else 0.0 for clip in (mounts, riders)]
        if abs(lengths[0] - lengths[1]) > 1 / 30:
            print(f"NOTE clip {mount_anim.stem}: mount {lengths[0]:.2f}s, rider {lengths[1]:.2f}s; checked to the longer one, the "
                  f"shorter {'holds its last pose' if falling else 'repeats'}, as the kit registers its units (only a fall holds)")
        over = _clip_findings(pair, mounts, riders, falling=falling, holds=falling and role in rider_clips,
                              seated=not falling or fall_seated, hips=hips, seated_gap=seated_gap, seated_depth=seated_depth,
                              allowed=allowed)
        findings.extend(Finding(rule, mount_anim.stem, name, first, worst, None if rule == "RIDER-TILTED" else worst / pair.height,
                                when) for rule, (first, worst, when) in over.items())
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
    except (CannotCheck, OSError, ValueError, KeyError, IndexError) as error:  # a PdxFormatError is a ValueError
        print(f"ERROR cannot check: {error}")
        return 2
    for finding in findings:
        print(finding.line())
    if not findings:
        checked = "seat, penetration, ground and landing" if landing else "seat, penetration and ground"
        print(f"OK {args.rider.stem} on {args.mount.stem}: {checked} within {100 * args.tolerance:g}% of rider height, {args.steps} samples per key")
    return 1 if findings else 0


if __name__ == "__main__":
    sys.exit(main())

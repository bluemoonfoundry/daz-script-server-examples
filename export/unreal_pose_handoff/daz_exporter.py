"""Export local bone quaternions in Z-up coordinates, nonzero morphs and shot metadata as JSON."""

from __future__ import annotations

import argparse
import json
import os
import sys
from typing import NoReturn

from dazpy import DazScene
from dazpy.math3 import Quat, Y_UP_TO_Z_UP

SCHEMA_VERSION = 1


def build_render_job(
    figure,
    *,
    character_id: str,
    camera_name: str,
    output_dir: str,
    output_filename: str,
    resolution: tuple[int, int],
    warmup_frames: int,
) -> dict:
    """Read the figure's current pose/morphs and assemble a render_job dict.

    Bone rotations are converted from DAZ's Y-up axis convention to
    Unreal's Z-up convention before being written out, so
    a downstream rig adapter can map them onto its bone hierarchy.
    """
    raw_bones = figure.bone_rotations_quat()
    bones_out = {}
    for name, q in raw_bones.items():
        remapped = Y_UP_TO_Z_UP.apply_quat(Quat.from_dict(q))
        bones_out[name] = remapped.to_dict()

    morphs_out = figure.morph_values(nonzero_only=True)

    return {
        "schema_version": SCHEMA_VERSION,
        "character_id": character_id,
        "bones": bones_out,
        "morphs": morphs_out,
        "render_config": {
            "camera_name": camera_name,
            "output_dir": output_dir,
            "output_filename": output_filename,
            "resolution": list(resolution),
            "warmup_frames": warmup_frames,
        },
    }


def _parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter
    )
    p.add_argument("--figure", help="Figure's internal DazScript name (mutually exclusive with --label)")
    p.add_argument("--label", help="Figure's user-visible label (default: use the current scene selection)")
    p.add_argument("--character-id", required=True, help="Target actor name/label in the Unreal level")
    p.add_argument("--camera-name", required=True, help="CineCameraActor name in the Unreal level")
    p.add_argument("--output-dir", required=True, help="Intended render directory, recorded as shot metadata")
    p.add_argument("--output-filename", required=True, help="Intended PNG filename in the shot metadata")
    p.add_argument("--resolution", nargs=2, type=int, default=[3840, 2160], metavar=("WIDTH", "HEIGHT"))
    p.add_argument("--warmup-frames", type=int, default=20, help="Frames to let Lumen/Path Tracer lighting converge before capture")
    p.add_argument("--out", default=os.path.join("temp", "render_job.json"), help="Path to write the render_job.json file")
    return p.parse_args()


def _fail(msg: str) -> NoReturn:
    print(f"ERROR: {msg}", file=sys.stderr)
    sys.exit(1)


if __name__ == "__main__":
    args = _parse_args()
    if args.figure and args.label:
        _fail("--figure and --label are mutually exclusive")

    scene = DazScene()
    try:
        if args.label:
            figure = scene.find_skeleton_by_label(args.label)
        elif args.figure:
            figure = scene.find_skeleton(args.figure)
        else:
            node = scene.primary_selection()
            label = node.label if node else None
            if not label:
                _fail("No figure selected in the scene, and no --figure/--label given.")
            figure = scene.find_skeleton_by_label(label)
    except Exception as exc:
        _fail(f"Could not find figure in scene: {exc}")

    job = build_render_job(
        figure,
        character_id=args.character_id,
        camera_name=args.camera_name,
        output_dir=args.output_dir,
        output_filename=args.output_filename,
        resolution=tuple(args.resolution),
        warmup_frames=args.warmup_frames,
    )

    out_dir = os.path.dirname(args.out)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    with open(args.out, "w") as f:
        json.dump(job, f, indent=2)

    print(f"Wrote {len(job['bones'])} bone(s) and {len(job['morphs'])} morph(s) -> {args.out}")

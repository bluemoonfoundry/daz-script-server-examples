"""Plan a three-point portrait session, then make a full-length proof and a headshot."""
import argparse
import json
from pathlib import Path

from dazpy import DazScene, recipe


def portrait(asset: str, output: Path) -> dict:
    """Use the same subject, lighting and aspect ratio in both proofs."""
    return {
        "recipe_version": 1,
        "id": "portrait-session",
        "assets": {"figure": {"path": asset}},
        "actors": {"sitter": {"asset": "figure", "position": [0, 0, 0]}},
        "lighting": {"rigs": {"studio": {"type": "three_point", "target": "sitter"}}},
        "cameras": {
            "wardrobe": {"frame": "sitter", "shot_type": "full_body", "focal_length": 50},
            "expression": {"frame": "sitter", "shot_type": "close_up", "focal_length": 85},
        },
        "shots": [
            {"id": name, "camera": name, "output": str(output / (name + ".png"))}
            for name in ("wardrobe", "expression")
        ],
        "render": {"engine": "iray", "resolution": [480, 640], "iray_samples": 24},
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("stage", choices=["validate", "plan", "apply", "proof"])
    parser.add_argument("--figure", default="/People/Genesis 9/Genesis 9.duf",
                        help="Installed figure path relative to a DAZ content library")
    parser.add_argument("--out", type=Path, default=Path("portrait-proofs"))
    args = parser.parse_args()
    spec = portrait(args.figure, args.out.resolve())
    if args.stage == "validate":
        report = recipe.validate(spec)
        print(json.dumps(report.to_dict(), indent=2))
        return 0 if report.ok else 1
    scene = DazScene()
    if args.stage == "plan":
        plan = recipe.plan(spec, scene)
        print(json.dumps(plan.to_dict(), indent=2))
        return 1 if plan.conflicts else 0
    if args.stage == "apply":
        result = recipe.apply(spec, scene)
        print(json.dumps(result.to_dict(), indent=2))
        return 0 if result.applied else 1
    checks = recipe.check(spec, scene)
    print(json.dumps(checks.to_dict(), indent=2))
    if not checks.ok:
        return 1
    results = recipe.render(spec, scene)
    for shot in results:
        print(shot.shot_id, shot.output, shot.result.error or "rendered")
    return 0 if all(shot.result.success for shot in results) else 1


if __name__ == "__main__":
    raise SystemExit(main())

"""Check a camera, render a low-resolution proof and collect its job artifacts."""
import argparse
from pathlib import Path

from dazpy import DazClient, DazScene, render


def progress(event: dict) -> None:
    """Show optional Iray details when the connected plugin supplies them."""
    message = f"{event.get('percent', 0)}% estimated"
    if "iteration" in event:
        message += f" | Iray iteration {event['iteration']}"
    if event.get("phase"):
        message += f" | {event['phase']}"
    print(message, flush=True)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("camera", help="A camera label in the open scene")
    parser.add_argument("--render-to", help="Absolute PNG path on the Studio host; omit for checks only")
    parser.add_argument("--collect", type=Path, default=Path("delivered-proofs"))
    args = parser.parse_args()
    with DazClient() as client:
        # Use the final aspect ratio when checking what the proof camera will see.
        report = DazScene(client).check(camera=args.camera, engine="iray", resolution=(640, 360))
        for finding in report.findings:
            print(f"{finding.severity}: {finding.message}")
        if not report.ok:
            return 1
        if not args.render_to:
            print("Camera check complete.")
            return 0
        proof = render(client, args.render_to, camera=args.camera, engine="iray",
                       width=640, height=360, iray_samples=24, on_progress=progress)
        if not proof.success:
            raise RuntimeError(proof.error)
        paths = client.download_artifacts(proof.request_id, args.collect / proof.request_id)
        if not paths:
            raise RuntimeError(f"No downloadable artifacts for {proof.request_id}")
        for path in paths:
            print(path)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

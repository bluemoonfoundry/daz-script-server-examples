"""Find horizontal drift during an animator-marked foot plant on a flat floor."""
import argparse
import csv
import math
import sys

from dazpy import DazClient


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("figure", help="Figure node name on the Studio host")
    parser.add_argument("bone", help="Internal name of the planted foot or toe bone")
    parser.add_argument("start", type=int, help="First planted frame")
    parser.add_argument("end", type=int, help="Last planted frame, inclusive")
    parser.add_argument("--tolerance", type=float, default=1.0, help="Allowed drift in centimetres")
    args = parser.parse_args()
    if args.end < args.start or not math.isfinite(args.tolerance) or args.tolerance < 0:
        parser.error("Choose an ordered frame interval and a finite, nonnegative tolerance.")

    writer = csv.writer(sys.stdout, lineterminator="\n")
    writer.writerow(["frame", "x_cm", "y_cm", "z_cm", "horizontal_drift_cm", "over_tolerance"])
    anchor = None
    exceeded = False
    with DazClient() as client:
        for first in range(args.start, args.end + 1, 32):
            frames = list(range(first, min(first + 32, args.end + 1)))
            sample = client.export_geometry_frames(frames, node=args.figure, bones=[args.bone], vertices=False)
            for frame, (x, y, z) in zip(frames, sample.bone(args.bone), strict=True):
                if anchor is None:
                    anchor = (x, z)
                drift = math.hypot(x - anchor[0], z - anchor[1])
                over = drift > args.tolerance
                exceeded |= over
                writer.writerow([frame, round(x, 3), round(y, 3), round(z, 3), round(drift, 3), int(over)])
    return 1 if exceeded else 0


if __name__ == "__main__":
    raise SystemExit(main())

"""Place a seated actor on a prop and review the fit of their costume."""
import argparse
import json

from dazpy import DazClient, DazScene, seat


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("figure", help="Scene name or label of a figure already in a seated pose")
    parser.add_argument("chair", help="Scene name or label of the seat prop")
    parser.add_argument("--floor", type=float, default=0.0, help="World height of the floor in cm")
    parser.add_argument("--drape", action="store_true", help="Run an animated dForce clothing drape")
    args = parser.parse_args()
    with DazClient() as client:
        result = seat.sit_on(DazScene(client), args.figure, args.chair,
                             floor=args.floor, include_clothing=True, drape_dforce=args.drape)
    print(json.dumps(result.to_dict(), indent=2))
    return 0 if result.passed and not result.warnings else 1


if __name__ == "__main__":
    raise SystemExit(main())

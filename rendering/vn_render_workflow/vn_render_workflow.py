"""Render a single proof (0), expression variants (A), a fill-light study (B),
or two actors with different expressions (C) from a local Studio scene.
Each pattern waits for its renders. B restores the light intensity afterwards.
Run with --help for options; use a working copy of your scene.
"""

from __future__ import annotations

import argparse
import os

from dazpy import DazClient
from dazpy import (
    DazScene,
    FigureMorphs,
    RenderBase,
    RenderResult,
    RenderVariant,
    render,
    render_variants,
)

# ── Defaults (edit these for your scene) ─────────────────────────────────────

OUT_DIR  = "vn-renders"
FIGURE   = "Genesis 9"
FIGURE2  = "Genesis 9.1"   # used in Pattern C — must exist in scene


# ── Pattern 0: Basic single render ───────────────────────────────────────────


def pattern_basic(client: DazClient, out_dir: str, figure: str, w: int, h: int) -> None:
    """Render the current scene once and print the result."""
    print("\n── Pattern 0: Basic single render ──")

    out_path = os.path.join(out_dir, "basic.png")
    result = render(client, out_path, width=w, height=h)

    _print_result(result)


# ── Pattern A: Batch morph variants ──────────────────────────────────────────


def pattern_a_batch_variants(
    client: DazClient, out_dir: str, figure: str, w: int, h: int
) -> None:
    """Render multiple morph combinations via /render/batch.

    This is the most efficient pattern when only morphs differ between renders:
    a single POST submits all variants, and the server executes them in order.
    Use `on_progress` to display a live completion counter.
    """
    print("\n── Pattern A: Batch morph variants ──")

    # Each variant specifies its own output path and morph values.
    variants = [
        RenderVariant(
            output_path=os.path.join(out_dir, "A_neutral.png"),
            figure=figure,
        ),
        RenderVariant(
            output_path=os.path.join(out_dir, "A_smile.png"),
            figure=figure,
            morphs={"Smile Full Face": 1.0},
        ),
        RenderVariant(
            output_path=os.path.join(out_dir, "A_sad.png"),
            figure=figure,
            morphs={"Mouth Frown": 0.8, "Brow Inner Up": 0.6},
        ),
        RenderVariant(
            output_path=os.path.join(out_dir, "A_surprised.png"),
            figure=figure,
            morphs={"Eyes Wide": 0.9, "Mouth Open": 0.5, "Brow Inner Up": 0.8},
        ),
    ]

    # Shared base: resolution and engine apply to every variant.
    base = RenderBase(width=w, height=h, engine="iray")

    def on_progress(done: int, total: int) -> None:
        print(f"  [{done}/{total}] render complete")

    results = render_variants(client, variants, base, on_progress=on_progress, timeout=600)

    for i, result in enumerate(results):
        _print_result(result, label=f"variant {i}")


# ── Pattern B: Interleaved scene setup ───────────────────────────────────────


def pattern_b_interleaved(
    client: DazClient, out_dir: str, fill_label: str, w: int, h: int
) -> None:
    """Compare three fill levels with the same framing, pose and key light."""
    fill = DazScene(client).find_light_by_label(fill_label)
    baseline = fill.intensity
    if baseline is None or baseline <= 0:
        raise ValueError(f"{fill_label!r} needs an adjustable, positive Intensity")
    try:
        for mood, factor in [("day", 1.0), ("dusk", 0.3), ("night", 0.05)]:
            fill.intensity = baseline * factor
            result = render(client, os.path.join(out_dir, f"B_{mood}.png"),
                            width=w, height=h, engine="iray", wait=True)
            _print_result(result, label=mood)
            if not result.success:
                raise RuntimeError(result.error)
    finally:
        fill.intensity = baseline


def pattern_c_multi_figure(
    client: DazClient, out_dir: str, figure: str, figure2: str, w: int, h: int
) -> None:
    """Render a two-character scene with different expressions per character.

    `render_variants()` and `render()` accept a `figures` list of
    `FigureMorphs` objects so both characters can be configured in one render
    submission — no extra scene changes required.
    """
    print("\n── Pattern C: Multi-figure scene ──")

    # Four shots covering common VN dialogue expressions.
    variants = [
        RenderVariant(
            output_path=os.path.join(out_dir, "C_both_neutral.png"),
            figures=[
                FigureMorphs(name=figure,  morphs={}),
                FigureMorphs(name=figure2, morphs={}),
            ],
        ),
        RenderVariant(
            output_path=os.path.join(out_dir, "C_a_happy_b_neutral.png"),
            figures=[
                FigureMorphs(name=figure,  morphs={"Smile Full Face": 1.0}),
                FigureMorphs(name=figure2, morphs={}),
            ],
        ),
        RenderVariant(
            output_path=os.path.join(out_dir, "C_a_neutral_b_angry.png"),
            figures=[
                FigureMorphs(name=figure,  morphs={}),
                FigureMorphs(name=figure2, morphs={"Anger": 0.8, "Brow Lower": 0.6}),
            ],
        ),
        RenderVariant(
            output_path=os.path.join(out_dir, "C_both_surprised.png"),
            figures=[
                FigureMorphs(name=figure,  morphs={"Eyes Wide": 0.9, "Mouth Open": 0.4}),
                FigureMorphs(name=figure2, morphs={"Eyes Wide": 0.7, "Mouth Open": 0.6}),
            ],
        ),
    ]

    base = RenderBase(width=w, height=h, engine="iray")

    def on_progress(done: int, total: int) -> None:
        print(f"  [{done}/{total}] render complete")

    results = render_variants(client, variants, base, on_progress=on_progress, timeout=600)

    for i, result in enumerate(results):
        _print_result(result, label=f"variant {i}")


# ── Helpers ───────────────────────────────────────────────────────────────────


def _print_result(result: RenderResult, label: str = "") -> None:
    tag = f" ({label})" if label else ""
    if result.success:
        size_kb = result.file_size_bytes / 1024 if result.file_size_bytes > 0 else 0
        print(f"  OK{tag}: {result.output_path}  {size_kb:.0f} KB  {result.duration_ms} ms")
    else:
        print(f"  FAIL{tag}: {result.error}")


# ── Entry point ───────────────────────────────────────────────────────────────


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter
    )
    parser.add_argument(
        "--pattern", choices=["0", "A", "B", "C"],
        help="Run only this pattern (default: run all)"
    )
    parser.add_argument("--out",     default=OUT_DIR,   help="Output directory")
    parser.add_argument("--figure",  default=FIGURE,    help="Primary figure label")
    parser.add_argument("--fill-light", default="Fill Light", help="Light label for the three fill studies in pattern B")
    parser.add_argument("--figure2", default=FIGURE2,   help="Second figure label (Pattern C)")
    parser.add_argument("--width",   type=int, default=None,  help="Render width in pixels (default: use scene render settings)")
    parser.add_argument("--height",  type=int, default=None, help="Render height in pixels (default: use scene render settings)")
    args = parser.parse_args()

    # 0 is the sentinel meaning "use whatever the scene has saved" in _render_api.
    w = args.width  or 0
    h = args.height or 0

    args.out = os.path.abspath(args.out)
    os.makedirs(args.out, exist_ok=True)

    client = DazClient()
    print("Using local DAZ Studio")
    print(f"Output directory: {args.out}")

    run_all = args.pattern is None
    p = args.pattern

    if run_all or p == "0":
        pattern_basic(client, args.out, args.figure, w, h)
    if run_all or p == "A":
        pattern_a_batch_variants(client, args.out, args.figure, w, h)
    if run_all or p == "B":
        pattern_b_interleaved(client, args.out, args.fill_light, w, h)
    if run_all or p == "C":
        pattern_c_multi_figure(client, args.out, args.figure, args.figure2, w, h)

    print("\nDone.")

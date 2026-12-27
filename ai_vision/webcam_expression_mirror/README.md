# Webcam Expression Mirror

**Compatibility** — Script Server v2.20.0 and source revision `96a1064`, with dazpy 2.20.0.

**Level:** Advanced
**Category:** AI/Vision

## Overview

Captures frames from your webcam, runs MediaPipe FaceLandmarker on each frame, and streams the resulting FACS morph values to a Genesis 9 figure at up to `--fps` updates per second.  The figure's expression updates live as your face moves.

## Prerequisites

- DAZ Studio with DazScriptServer plugin running
- `dazpy` installed (`pip install dazpy`)
- Basic Python knowledge

## Dependencies

From the repository root, run `python -m pip install -r ai_vision/webcam_expression_mirror/requirements.txt`.

## Usage

```bash
python ai_vision/webcam_expression_mirror/webcam_expression_mirror.py --help
```


### Arguments

| Argument | Default | Description |
|---|---|---|
| `--figure LABEL` | `Genesis 9` | Target figure label |
| `--scale FLOAT` | `1.0` | Global expression scale factor |
| `--camera N` | `0` | OpenCV camera index (try `1`, `2`, … for external webcams) |
| `--fps N` | `10` | Max DAZ Studio updates per second |
| `--smooth FLOAT` | `0.5` | EMA smoothing: `0` = raw/responsive, `0.9` = very smooth |


## Related Examples

- See main repository [README](../../README.md) for related examples

# Expression Transfer

**Compatibility** — Script Server v2.20.0 and source revision `96a1064`, with dazpy 2.20.0.

**Level:** Advanced
**Category:** AI/Vision

## Overview

Extracts a facial expression from a photo using MediaPipe FaceLandmarker, computes Action Unit (AU) magnitudes from landmark geometry entirely in Python, and applies the result to a Genesis 9 figure's FACS HD expression controls in a single HTTP call.

## Prerequisites

- DAZ Studio with DazScriptServer plugin running
- `dazpy` installed (`pip install dazpy`)
- Basic Python knowledge

## Dependencies

From the repository root, run `python -m pip install -r ai_vision/expression_transfer/requirements.txt`.

## Usage

```bash
python ai_vision/expression_transfer/expression_transfer.py expression.jpg --figure "Genesis 9"
```


### Arguments

| Argument | Default | Description |
|---|---|---|
| `image` | *(required unless `--list-properties`)* | Path to source image (JPEG, PNG, or any format OpenCV supports) |
| `--figure LABEL` | `Genesis 9` | Target figure label |
| `--scale FLOAT` | `1.0` | Global expression scale factor — reduce if morphs are over-driven |
| `--no-reset` | off | Blend onto the current expression instead of zeroing FACS first |
| `--list-properties` | off | List all numeric properties on the figure and exit |
| `--search TERM` | — | Filter `--list-properties` output by case-insensitive substring |


## Related Examples

- See main repository [README](../../README.md) for related examples

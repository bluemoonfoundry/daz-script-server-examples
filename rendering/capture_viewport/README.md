# Capture Viewport

**Compatibility** — Script Server v2.20.0 and source revision `96a1064`, with dazpy 2.20.0.

**Level:** Beginner
**Category:** Rendering

## Overview

Captures the active DAZ Studio 3D viewport to a file without triggering an iRay render.  Three modes cover the common use cases:

**SDK features used:**
- `DazViewport.capture()`
- `DazViewport.capture_sprite()`
- `DazViewport.is_available()`
- `DazViewport.get_size()`

## Prerequisites

- DAZ Studio with DazScriptServer plugin running
- `dazpy` installed (`pip install dazpy`)
- Basic Python knowledge

## Dependencies

From the repository root, run `python -m pip install -r rendering/capture_viewport/requirements.txt`.

## Usage

```bash
python rendering/capture_viewport/capture_viewport.py --mode clean --output reference.png
```


### Arguments

| Argument | Default | Description |
|---|---|---|
| `--mode {raw,clean,sprite}` | `clean` | Capture mode |
| `--output PATH` | *(required)* | Output file path (`.png` recommended) |
| `--backdrop R,G,B` | *(unchanged)* | Override viewport background colour during capture |
| `--no-alpha-matting` | off | Sprite mode: disable alpha matting (faster, lower edge quality) |
| `--daz-url URL` | `http://127.0.0.1:18811` | DAZ Studio script server URL |
| `--dry-run` | off | Print the plan without executing |


## Related Examples

- See main repository [README](../../README.md) for related examples

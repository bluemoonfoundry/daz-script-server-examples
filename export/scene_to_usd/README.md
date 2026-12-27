# Scene To Usd

**Compatibility** — Script Server v2.20.0 and source revision `96a1064`, with dazpy 2.20.0.

**Level:** Advanced
**Category:** Export

## Overview

Interrogates the live DAZ Studio scene through the HTTP API and writes a Pixar USD file — without touching the DAZ Studio UI, loading extra plugins, or modifying the scene.

**SDK features used:**
- `DazGeometry.bounding_box_posed()`
- `DazGeometry.face_vertex_indices_all()`
- `DazGeometry.vertex_positions_all()`
- `DazGeometry.uv_positions_all()`
- `DazScene.skeletons()`

## Prerequisites

- DAZ Studio with DazScriptServer plugin running
- `dazpy` installed (`pip install dazpy`)
- Basic Python knowledge

## Dependencies

From the repository root, run `python -m pip install -r export/scene_to_usd/requirements.txt`.

## Usage

```bash
python export/scene_to_usd/scene_to_usd.py --out scene.usda
```


### Arguments

| Argument | Default | Description |
|---|---|---|
| `--out FILE` | `scene.usda` | Output USD file (`.usda` = ASCII, `.usdc` = binary) |
| `--morphs` | off | Export active shape morphs as UsdSkel blend shapes |
| `--figure LABEL` | all figures | Export only the named figure |


## Related Examples

- See main repository [README](../../README.md) for related examples

# Animation Frame Dump

**Compatibility** — Script Server v2.20.0 and source revision `96a1064`, with dazpy 2.20.0.

**Level:** Intermediate
**Category:** Character

## Overview

Scrubs through the timeline entirely inside DazScript — `Scene.setFrame()` advances the playhead server-side, so the entire animation is captured in a single HTTP call with no per-frame round-trips.

## Prerequisites

- DAZ Studio with DazScriptServer plugin running
- `dazpy` installed (`pip install dazpy`)
- Basic Python knowledge

## Dependencies

No additional dependencies beyond `dazpy`.

## Usage

```bash
python character/animation_frame_dump/animation_frame_dump.py --figure "Genesis 9" --out anim.json
python character/animation_frame_dump/animation_frame_dump.py --figure "Genesis 9" --out anim.json --morphs
```


### Arguments

| Argument | Default | Description |
|---|---|---|
| `--figure LABEL` | `Genesis 9` | Figure label |
| `--out FILE` | `anim.json` | Output JSON file |


## Related Examples

- See main repository [README](../../README.md) for related examples

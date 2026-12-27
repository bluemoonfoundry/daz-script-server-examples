# Ik Bone To Target

**Compatibility** — Script Server v2.20.0 and source revision `96a1064`, with dazpy 2.20.0.

**Level:** Advanced
**Category:** Character

## Overview

Moves a specified bone on one figure toward a named target node using a simple iterative IK approach — useful for quick posing, reach tests, and interaction scripting.  Optionally restores the original pose afterward.

## Prerequisites

- DAZ Studio with DazScriptServer plugin running
- `dazpy` installed (`pip install dazpy`)
- Basic Python knowledge

## Dependencies

No additional dependencies beyond `dazpy`.

## Usage

```bash
python character/ik_bone_to_target/ik_bone_to_target.py --source MadisonG9 --bone r_hand --target HandTarget
python character/ik_bone_to_target/ik_bone_to_target.py --source BobG8 --bone lFoot --target AliceG8 --restore
python character/ik_bone_to_target/ik_bone_to_target.py --source MadisonG9 --bone r_hand --target HandTarget --dry-run
```


### Arguments

| Argument | Default | Description |
|---|---|---|
| `--source LABEL` | *(required)* | Figure whose bone should move |
| `--bone NAME` | *(required)* | Effector bone to move toward the target |
| `--target LABEL` | *(required)* | Target scene node (any node — figure, prop, null) |
| `--restore` | off | Restore the original bone rotation after printing the result |


## Related Examples

- See main repository [README](../../README.md) for related examples

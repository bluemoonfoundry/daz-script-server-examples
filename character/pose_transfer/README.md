# Pose Transfer

**Compatibility** — Script Server v2.20.0 and source revision `96a1064`, with dazpy 2.20.0.

**Level:** Intermediate
**Category:** Character

## Overview

Reads every bone's local Euler rotation from a source figure in one pass, then applies matching rotations to a destination figure inside a single undo step (Ctrl+Z in DAZ Studio undoes the entire transfer).

## Prerequisites

- DAZ Studio with DazScriptServer plugin running
- `dazpy` installed (`pip install dazpy`)
- Basic Python knowledge

## Dependencies

No additional dependencies beyond `dazpy`.

## Usage

```bash
python character/pose_transfer/pose_transfer.py
```

## Related Examples

- See main repository [README](../../README.md) for related examples

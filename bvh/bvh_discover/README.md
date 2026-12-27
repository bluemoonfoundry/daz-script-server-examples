# BVH Discover

**Compatibility** — Script Server v2.20.0 and source revision `96a1064`, with dazpy 2.20.0.

**Level:** Intermediate
**Category:** BVH

## Overview

Connects to a running DAZ Studio instance, reads every bone name from a specified figure, and emits a ready-to-paste CANONICAL_TO_DAZ block for bvh_bone_maps.py. Lets you verify or extend bone-name mapping tables for any DAZ generation without manually browsing the rig.

**SDK features used:**
- Bone querying and enumeration
- DAZ generation auto-detection
- Bone name validation

## Prerequisites

- DAZ Studio with DazScriptServer plugin running
- `dazpy` installed (`pip install dazpy`)
- Basic Python knowledge

## Dependencies

No additional dependencies beyond `dazpy`.

## Usage

```bash
python bvh/bvh_discover/bvh_discover.py
```

## Related Examples

- See main repository [README](../../README.md) for related examples

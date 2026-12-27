# BVH Import

**Compatibility** — Script Server v2.20.0 and source revision `96a1064`, with dazpy 2.20.0.

**Level:** Advanced
**Category:** BVH

## Overview

Parses a BVH motion capture file entirely in Python, retargets the bone rotations to the DAZ Studio internal naming for the detected generation, and drives the live rig one frame at a time over HTTP. Demonstrates pure-Python BVH parsing and frame-by-frame animation application via HTTP.

**SDK features used:**
- BVH file parsing and retargeting
- Euler rotation conversion
- Frame-by-frame animation application
- Batch bone rotation updates

## Prerequisites

- DAZ Studio with DazScriptServer plugin running
- `dazpy` installed (`pip install dazpy`)
- Basic Python knowledge

## Dependencies

No additional dependencies beyond `dazpy`.

## Usage

```bash
python bvh/bvh_import/bvh_import.py bvh/A_test.bvh --figure "Genesis 9"
```

## Related Examples

- See main repository [README](../../README.md) for related examples

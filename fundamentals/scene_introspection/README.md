# Scene Introspection

**Compatibility** — Script Server v2.20.0 and source revision `96a1064`, with dazpy 2.20.0.

**Level:** Beginner
**Category:** Fundamentals

## Overview

Read-only dump of the entire scene hierarchy and world-space transforms. Output is JSON and can be piped to `jq` or redirected to a file.

## Prerequisites

- DAZ Studio with DazScriptServer plugin running
- `dazpy` installed (`pip install dazpy`)
- Basic Python knowledge

## Dependencies

No additional dependencies beyond `dazpy`.

## Usage

```bash
python fundamentals/scene_introspection/scene_introspection.py
python fundamentals/scene_introspection/scene_introspection.py | jq '.tree[0]'
```

## Related Examples

- See main repository [README](../../README.md) for related examples

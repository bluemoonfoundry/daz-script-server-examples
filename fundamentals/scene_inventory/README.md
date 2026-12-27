# Scene Inventory

**Compatibility** — Script Server v2.20.0 and source revision `96a1064`, with dazpy 2.20.0.

**Level:** Intermediate
**Category:** Fundamentals

## Overview

Collects a structured report for every node in the scene — type, label, world position, visibility, material names, vertex count, and (for figures) bone and morph counts.  Everything is gathered in a single DazScript call.

## Prerequisites

- DAZ Studio with DazScriptServer plugin running
- `dazpy` installed (`pip install dazpy`)
- Basic Python knowledge

## Dependencies

No additional dependencies beyond `dazpy`.

## Usage

```bash
python fundamentals/scene_inventory/scene_inventory.py
python fundamentals/scene_inventory/scene_inventory.py --out inventory.json --pretty
```


### Arguments

| Argument | Default | Description |
|---|---|---|
| `--out FILE` | stdout | Write JSON to this file instead of stdout |


## Related Examples

- See main repository [README](../../README.md) for related examples

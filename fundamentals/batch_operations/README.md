# Batch Operations

**Compatibility** — Script Server v2.20.0 and source revision `96a1064`, with dazpy 2.20.0.

**Level:** Intermediate
**Category:** Fundamentals

## Overview

Shows how `Batch` bundles multiple independent DazScript reads into a single HTTP round-trip.  Reading label, bone count, and morph count for N figures normally costs 3N calls; with `Batch` it costs 1.

**SDK features used:**
- `Batch`
- `Batch.add()`
- `BatchFuture.value`
- `DazScene.skeletons()`

## Prerequisites

- DAZ Studio with DazScriptServer plugin running
- `dazpy` installed (`pip install dazpy`)
- Basic Python knowledge

## Dependencies

No additional dependencies beyond `dazpy`.

## Usage

```bash
python fundamentals/batch_operations/batch_operations.py
python fundamentals/batch_operations/batch_operations.py --compare
```


### Arguments

| Argument | Default | Description |
|---|---|---|
| `--compare` | off | Also run the per-call version and print the call-count comparison |


## Related Examples

- See main repository [README](../../README.md) for related examples

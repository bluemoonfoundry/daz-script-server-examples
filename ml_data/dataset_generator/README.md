# Dataset Generator

**Compatibility** — Script Server v2.20.0 and source revision `96a1064`, with dazpy 2.20.0.

**Level:** Intermediate
**Category:** ML/Data

## Overview

Randomises a set of expression morphs on a Genesis 9 figure and renders each variation to a numbered PNG.  A JSON sidecar is written alongside the images so the dataset is fully reproducible.  Suitable as a starting point for generating LoRA training data.

## Prerequisites

- DAZ Studio with DazScriptServer plugin running
- `dazpy` installed (`pip install dazpy`)
- Basic Python knowledge

## Dependencies

No additional dependencies beyond `dazpy`.

## Usage

```bash
python ml_data/dataset_generator/dataset_generator.py
python ml_data/dataset_generator/dataset_generator.py --count 100 --out C:/dataset --size 512
```


### Arguments

| Argument | Default | Description |
|---|---|---|
| `--count N` | `10` | Number of randomised renders to produce |
| `--out DIR` | `y:/tmp/` | Output directory |


## Related Examples

- See main repository [README](../../README.md) for related examples

# Character State

**Compatibility** — Script Server v2.20.0 and source revision `96a1064`, with dazpy 2.20.0.

**Level:** Intermediate
**Category:** Character

## Overview

Saves a character's complete state — shape morphs, expression / FACS controls, and bone rotations — to a JSON file.  Restores it on demand. Only non-default values are stored so the file stays compact.

## Prerequisites

- DAZ Studio with DazScriptServer plugin running
- `dazpy` installed (`pip install dazpy`)
- Basic Python knowledge

## Dependencies

No additional dependencies beyond `dazpy`.

## Usage

```bash
python character/character_state/character_state.py save    --figure "Genesis 9" --out state.json
python character/character_state/character_state.py restore --figure "Genesis 9" --file state.json
```


### Arguments

| Argument | Default | Description |
|---|---|---|
| `--figure LABEL` | `Genesis 9` | Figure label as shown in the Scene panel |
| `--out FILE` | `state.json` | Output JSON file |


## Related Examples

- See main repository [README](../../README.md) for related examples

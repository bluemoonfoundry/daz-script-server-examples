# Check a planted foot

**Compatibility** — Script Server v2.20.0 and source revision `96a1064`, with dazpy 2.20.0.

Choose an interval in which a foot should stay put on a flat floor. Pass the figure’s node name and the internal foot or toe bone name for that rig. This example reads world-space bone origins through the geometry frames endpoint. The server restores the playhead after each batch.

```sh
python animation/foot_plant_review/foot_plant_review.py Genesis9 l_foot 18 31 --tolerance 1.0 > plant.csv
```

Plot `horizontal_drift_cm` or jump to frames marked `over_tolerance`. Each row measures XZ distance from the first sample. Exit code 1 flags drift over the threshold. Heel rolls and deliberate pivots can move the bone origin while the sole stays in contact, so review those frames visually.

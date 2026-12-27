# Hand off a pose for Unreal

**Compatibility** — Script Server v2.20.0 and source revision `96a1064`, with dazpy 2.20.0.

Select a posed figure in Studio, or identify it with `--label`. Export the pose at the current playhead and name the intended actor, camera and output shot:

```sh
python export/unreal_pose_handoff/daz_exporter.py --label "Hero" --character-id Hero --camera-name CloseUp --output-dir renders --output-filename hero.png --out pose.json
```

The DAZ side reads bone-local quaternions and nonzero morph values. The JSON uses DAZ bone names and a Z-up basis, plus metadata for a downstream renderer. Your Unreal rig adapter must map the hierarchy, rest orientations and morph targets. Running this command produces `pose.json`. The earlier headless consumer applied local rotations in world space and has been retired.

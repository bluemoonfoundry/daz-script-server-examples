# Stage a seated costume

**Compatibility** — Script Server v2.20.0 and source revision `96a1064`, with dazpy 2.20.0.

Open a working copy with a chair, a dressed figure and a seated pose already applied. This workflow moves and turns the actor onto the seat. It measures the gap under the pelvis, checks the skin and clothing for intersections, and flags feet or hems below the floor.

```sh
python character/seated_costume/seated_costume.py "Genesis 9" "Chair"
```

Review the result in profile. Correct the leg pose if the heels cross the floor, or change `--floor` for a raised set. For a final wardrobe pass, run the same command with `--drape` on a working copy with simulatable dForce clothing. That option runs an animated cloth simulation. The JSON records measured fit and warnings. Exit code 1 marks a result that needs attention.

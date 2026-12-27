# Stage a portrait session

**Compatibility** — Script Server v2.20.0 and source revision `96a1064`, with dazpy 2.20.0.

Make a pair of proofs with one sitter and one three-point rig. The 50 mm full-body view shows wardrobe and silhouette. The 85 mm close-up shows expression. Both shots use the same 480 × 640 frame.

```sh
python rendering/portrait_session/portrait_session.py validate
python rendering/portrait_session/portrait_session.py plan
python rendering/portrait_session/portrait_session.py apply
python rendering/portrait_session/portrait_session.py proof
```

Validate the recipe offline first. In Studio, open a working scene and install Genesis 9 Starter Essentials, or pass `--figure` with your figure’s library-relative DUF path on each command. `plan` inspects the scene and reports proposed changes. `apply` loads the subject and creates the lights and cameras. Review the setup in Studio, then use `proof` to check and render `wardrobe.png` and `expression.png` under `portrait-proofs/`. Run on the Studio workstation or supply an output directory visible there with `--out` at every stage.

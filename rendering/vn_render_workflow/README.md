# Explore expressions and lighting for a story beat

**Compatibility** — Script Server v2.20.0 and source revision `96a1064`, with dazpy 2.20.0.

Open a working copy of a staged scene. Pattern **0** renders it as framed. **A** compares expression morphs on one character. **B** keeps the framing fixed and renders three versions using 100%, 30% and 5% of a named fill light’s starting intensity, then restores it. **C** gives two actors different reactions in the same frame.

```sh
python rendering/vn_render_workflow/vn_render_workflow.py --pattern 0
python rendering/vn_render_workflow/vn_render_workflow.py --pattern B --fill-light "Portrait Fill"
python rendering/vn_render_workflow/vn_render_workflow.py --pattern C --figure "Alice" --figure2 "Bob"
```

For A and C, match the morph names in the script to installed controls. B needs an adjustable fill light with positive intensity. The default output is `vn-renders/` on the local workstation. Set `--out` to change it. Width and height default to the scene settings.

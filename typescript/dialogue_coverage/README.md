# Plan a dialogue scene

**Compatibility** — Script Server v2.20.0 and `96a1064`, daz-ts 0.4.1, Node.js 22.18+.

Two actors face each other across their marks. Three dialogue beats give the editor a reason to cut from the establishing shot into closer coverage. Edit the marks, lines and frame ranges in `dialogue.ts` to match your scene.

```sh
npm install --prefix typescript
node typescript/dialogue_coverage/dialogue.ts
node typescript/dialogue_coverage/dialogue.ts --place-cameras
```

The first run prints the coverage plan and continuity findings as JSON without connecting to Studio. The final command creates cameras in the open scene using those same marks. Position the actors at the specified coordinates and review the camera views in Studio.

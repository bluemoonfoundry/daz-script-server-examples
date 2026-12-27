# DAZ Script Server examples

Choose a workflow by what you want to make or inspect. Each example links to its inputs, run command and output.

**Compatibility.** The catalog uses [Script Server v2.20.0](https://github.com/bluemoonfoundry/daz-script-server/releases/tag/v2.20.0) as its release baseline. We also compared the source at [96a1064](https://github.com/bluemoonfoundry/daz-script-server/commit/96a1064865867e3467539e6ed23960931d7b3a4b). The TypeScript operator handoff requires the SDK from that commit. The [feature and verification guide](docs/VERIFICATION.md) lists differences, external dependencies and what was exercised.

## Try a workflow

Run commands from the repository root. For local Python examples, use Python 3.10+ and install the SDK from a sibling Script Server checkout at the chosen revision:

```sh
python -m pip install ../daz-script-server
python rendering/portrait_session/portrait_session.py validate
```

Validation runs offline. For live steps, open DAZ Studio with Script Server enabled. Both SDKs default to the local server and use Studio’s local token file. Use a working copy for examples that load figures, change poses, place cameras or render. Individual READMEs describe any extra packages, content, models or services.

For TypeScript, use Node.js 22.18+ to run the source directly:

```sh
npm install --prefix typescript
node typescript/dialogue_coverage/dialogue.ts
```

The dialogue example prints a shot list offline. Use its camera-placement switch when the actors are on their marks. For a first live Python check, run `python fundamentals/raw_script/raw_script.py`.

## Inspect and protect a working scene

- [Check the connection](fundamentals/raw_script/) — Read the current selection using a short DazScript.
- [Explore the scene tree](fundamentals/scene_introspection/) — Inspect parentage and world transforms.
- [Inventory a scene](fundamentals/scene_inventory/) — Save a node-by-node report for handoff.
- [Save a working copy](fundamentals/scene_save_copy/) — Write a separate DUF before changing a scene.
- [Batch scene reads](fundamentals/batch_operations/) — Compare individual requests with a batched read.
- [Watch a session](fundamentals/scene_event_monitor/) — Follow live scene changes as they happen.
- [Check an operator handoff](typescript/session_handoff/) — Read dialog state and registered script names. TypeScript SDK at **96a1064**.

## Pose characters and direct performances

- [Save a performance](character/character_state/) — Capture and reapply a character’s pose and expression.
- [Transfer a pose](character/pose_transfer/) — Copy matching local bone rotations between figures.
- [Place a hand or foot](character/ik_bone_to_target/) — Align a limb to a target in the scene.
- [Work from an expression reference](ai_vision/expression_transfer/) — Map facial landmarks from a photograph to morph controls.
- [Block a pose from a photograph](ai_vision/pose_transfer_photo/) — Estimate body landmarks and solve a figure’s pose.
- [Perform expressions live](ai_vision/webcam_expression_mirror/) — Drive facial controls from a webcam.
- [Stage a seated costume](character/seated_costume/) — Place a pre-posed actor on a chair, review contact and optionally drape dForce clothing.

## Edit and review motion

- [Compare mocap naming conventions](bvh/bvh_bone_maps/) — Inspect the offline mapping tables.
- [Identify a rig](bvh/bvh_discover/) — Compare a live figure’s bone names with known mappings.
- [Rehearse motion capture](bvh/bvh_import/) — Apply BVH motion to a figure, optionally rendering frames.
- [Record a take](character/animation_frame_dump/) — Save evaluated bone rotations across the timeline.
- [Edit takes](animation/animation_mixing/) — Trim, blend or combine captured clips.
- [Find an in-between](animation/pose_interpolation/) — Interpolate between two saved character states.
- [Bake a performance](animation/keyframe_baking/) — Write evaluated values as keys.
- [Check a planted foot](animation/foot_plant_review/) — Measure sideways drift across a chosen contact interval.

## Frame, light and review shots

- [Stage a portrait session](rendering/portrait_session/) — Plan a lighting rig and render wardrobe and expression proofs.
- [Plan a dialogue scene](typescript/dialogue_coverage/) — Arrange three beats into coverage and review continuity before placing cameras. TypeScript.
- [Explore a story beat](rendering/vn_render_workflow/) — Compare expressions, fill levels and two-character reactions.
- [Capture a reference](rendering/capture_viewport/) — Make a clean screenshot or extract a transparent sprite.
- [Compare angles](rendering/multi_camera_render/) — Render the same scene from several cameras.
- [Review a silhouette](rendering/turntable/) — Rotate a figure in even increments for a turntable.
- [Deliver a camera proof](rendering/proof_delivery/) — Check framing and lighting, then collect a low-resolution render by job ID.

## Produce variants and image sets

- [Compare material colors](rendering/material_color_variations/) — Render colorways of one surface.
- [Compare expressions](rendering/batch_render_morph_variations/) — Render a matrix of morph settings.
- [Build a character sprite set](rendering/sprite_matrix/) — Combine poses, expressions and camera angles with optional ComfyUI stylization.
- [Develop a viewport sketch](rendering/comfyui_enhance/) — Send a captured or existing image through a local ComfyUI workflow.
- [Generate labeled expression references](ml_data/dataset_generator/) — Render randomized morph combinations with their values.

## Measure and exchange assets

- [Measure a figure](geometry/body_measurements/) — Estimate circumferences from horizontal slices through the posed mesh.
- [Inspect a mesh](geometry/geometry_analysis/) — Compare bounds and examine topology.
- [Export a USD scene](export/scene_to_usd/) — Write supported scene geometry and attributes for another DCC.
- [Hand off a pose for Unreal](export/unreal_pose_handoff/) — Export local quaternions, morph values and shot metadata as JSON.

See [Contributing](CONTRIBUTING.md) for guidance on adding a workflow.

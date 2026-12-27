# Develop a viewport sketch with ComfyUI

**Compatibility** — Script Server v2.20.0 and source revision `96a1064`, with dazpy 2.20.0.

Use a Studio viewport capture as the input to an img2img pass. Install this example’s dependencies and load the checkpoint named in `config.py` on a running ComfyUI instance. The capture uses the current viewport size. Studio and the client must share the snapshot location.

```sh
python -m pip install -r rendering/comfyui_enhance/requirements.txt
python rendering/comfyui_enhance/main.py --output study.png --dry-run
python rendering/comfyui_enhance/main.py --output study.png
python rendering/comfyui_enhance/main.py --snapshot-path sketch.png --output variation.png --denoise 0.35
```

The final command uses an existing image and requires only the ComfyUI service. Lower denoise values preserve more of the original composition. `--checkpoint` selects another installed checkpoint.

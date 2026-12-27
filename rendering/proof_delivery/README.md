# Deliver a camera proof

**Compatibility** — Script Server v2.20.0 and source revision `96a1064`, with dazpy 2.20.0.

Select a camera label from the working scene. The first command reports framing and lighting findings for a 640 × 360 Iray proof. It leaves the shot available for adjustments.

```sh
python rendering/proof_delivery/proof_delivery.py "Hero Camera"
python rendering/proof_delivery/proof_delivery.py "Hero Camera" --render-to C:/proofs/hero.png --collect delivered-proofs
```

For delivery, supply a writable absolute PNG path on the **Studio host** in an existing directory. The example waits for the job and downloads its available artifacts to **the client** under `delivered-proofs/<request-id>/`. Review the warnings before rendering. Errors stop submission. Both versions can report progress. The plugin at `96a1064` can also supply Iray phase and iteration for a single frame.

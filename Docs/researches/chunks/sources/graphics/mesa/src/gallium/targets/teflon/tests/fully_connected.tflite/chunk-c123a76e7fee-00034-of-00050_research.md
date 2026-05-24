### CHUNK Notes — `sources/graphics/mesa/src/gallium/targets/teflon/tests/fully_connected.tflite` (bytes `8650752-8912896`)

- **Purpose (from file path + chunk characteristics):** This is a TensorFlow Lite model artifact used by Mesa Gallium `teflon` tests, likely validating `FULLY_CONNECTED` operator behavior in the target backend.
- **What this chunk contains:** The chunk is high-entropy binary data with no stable human-readable identifiers. At this offset (late in an ~8.9MB file), it is most likely **tensor buffer payload** (weights/activations constants), not operator metadata text.
- **Important symbols/configuration visible here:** None directly readable in this slice. No extractable names, op codes, tensor names, or quantization params are visible from raw bytes alone.
- **Dependencies / format coupling:** Interpreted by the TensorFlow Lite FlatBuffer schema and runtime/tooling. In this repo context, it is coupled to the Mesa test harness that loads this `.tflite` file.
- **Integration role:** Test input fixture for backend correctness/regression; model contents drive expected numerical/operator execution paths for fully connected layers.
- **Risks:**
  - Opaque binary diffs (hard to review correctness in PRs).
  - Large fixture size increases repo/test footprint.
  - Silent behavioral drift if model replaced without synchronized golden/expectation updates.
  - Potential backend-specific sensitivity if quantized buffers change.
- **Study notes / next inspection steps:**
  - Use TFLite/FlatBuffer tools (`flatc`, Netron, or `tflite_model_analyzer`) to extract subgraphs, operators, tensor shapes, and quantization details.
  - Track artifact hash and provenance in test docs to make updates auditable.
  - For future diffs, compare decoded model structure separately from raw buffer changes.

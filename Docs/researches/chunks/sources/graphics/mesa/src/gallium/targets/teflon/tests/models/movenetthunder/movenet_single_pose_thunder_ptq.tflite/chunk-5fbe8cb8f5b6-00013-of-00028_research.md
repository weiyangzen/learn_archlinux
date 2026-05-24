### Chunk Analysis: `movenet_single_pose_thunder_ptq.tflite` (bytes `3145728-3407872`)

**Purpose**
- This is a binary slice from a TensorFlow Lite model asset used in Mesa Gallium `teflon` target tests.
- Based on filename/path, the full file is the **MoveNet Single Pose Thunder (PTQ)** model, likely used as a regression/integration test input.

**Important symbols/configuration visible in this chunk**
- No human-readable operator names, tensor names, or schema fields are visible in this slice.
- Data pattern is predominantly dense binary with many byte values consistent with **quantized parameter/buffer regions** (expected for a `*_ptq.tflite` model).
- This chunk appears to be **model payload**, not high-level FlatBuffer metadata.

**Dependencies**
- Requires a TensorFlow Lite-compatible loader/runtime in the surrounding test stack.
- Integrated through Mesa `teflon` test infrastructure under `src/gallium/targets/teflon/tests/models/...`.

**Integration role**
- Serves as a static test model file for backend validation (load/execute/compare behavior).
- Likely exercises quantized inference paths relevant to teflon/Gallium ML test coverage.

**Risks**
- Opaque binary chunk: hard to review in code diff; accidental corruption is difficult to detect without validation tooling.
- Model provenance/licensing and checksum tracking are important for reproducibility.
- PTQ models are sensitive to runtime quantization behavior; backend differences can cause subtle test variance.

**Study notes**
- To extract actionable metadata from the full file, use tools such as:
  - `strings` (quick sanity check),
  - Netron (graph/op/tensor inspection),
  - TFLite Python interpreter (`get_input_details`, `get_output_details`),
  - FlatBuffer/TFLite schema tooling for buffer/operator tables.
- For this chunk specifically, treat it as **weight/constant data region** unless full-file parsing proves otherwise.

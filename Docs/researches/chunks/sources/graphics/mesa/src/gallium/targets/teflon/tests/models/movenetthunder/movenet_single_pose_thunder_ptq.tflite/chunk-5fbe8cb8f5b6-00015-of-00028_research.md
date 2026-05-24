### CHUNK: `movenet_single_pose_thunder_ptq.tflite` (bytes `3670016-3932160`)

- **Purpose**
  - This chunk is from a binary TensorFlow Lite FlatBuffer model asset used in tests: MoveNet SinglePose Thunder, post-training quantized (`ptq`), likely for pose-estimation inference validation/perf checks.

- **What this chunk contains**
  - Predominantly high-entropy non-text bytes, consistent with serialized tensor data (weights/biases/quantized buffers), not human-readable source logic.
  - No reliable code symbols or function identifiers are extractable from this slice alone.

- **Important symbols/configuration visible or inferable**
  - From filename/path only: `single_pose`, `thunder`, `ptq`, `.tflite`.
  - In this chunk itself: no stable textual metadata; expected FlatBuffer tables/offsets and quantized tensor payloads are present but not directly interpretable without schema-aware tooling.

- **Dependencies**
  - Requires a TFLite-compatible interpreter/runtime for loading and execution.
  - Likely depends on quantized operator/kernel support in the test/runtime environment.

- **Integration role in repo**
  - Acts as a test fixture model under `gallium/targets/teflon/tests/models/...`.
  - Enables end-to-end model-loading/inference checks for the teflon test path without requiring model download at test time.

- **Risks**
  - Binary corruption at these offsets can silently break model parsing or produce invalid inference output.
  - Quantized model behavior is sensitive to runtime kernel implementation; cross-backend differences can cause output drift.
  - Large binary blobs in-repo increase clone/test I/O cost and can complicate diff/review provenance tracking.

- **Study notes**
  - Use schema-aware inspection (`flatc` with TFLite schema, Netron, or `tflite_model_analyzer`) to map these bytes to specific tensors/operators.
  - Record hash/version of the model file in test docs to detect accidental replacement.
  - Pair this binary-level review with test code that asserts expected input/output tensor specs and tolerance bounds.

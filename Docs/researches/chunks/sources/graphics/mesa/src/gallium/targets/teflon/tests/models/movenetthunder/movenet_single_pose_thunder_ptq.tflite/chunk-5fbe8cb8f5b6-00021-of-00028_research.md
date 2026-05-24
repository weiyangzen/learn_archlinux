### CHUNK: `movenet_single_pose_thunder_ptq.tflite` (bytes `5242880-5505024`)

**Purpose**
- This chunk is part of a binary TensorFlow Lite model asset used by Mesa Gallium `teflon` test data (`tests/models/movenetthunder`).
- From filename only, it is intended to be MoveNet Thunder single-pose, post-training-quantized (`ptq`) model input for inference/testing.

**What is observable in this chunk**
- Data is high-entropy binary, consistent with packed model weights/tensors rather than source code or config text.
- No reliable human-readable symbols, op names, tensor names, or metadata are recoverable from this slice alone.
- This is a middle segment; FlatBuffer header/schema tables are likely elsewhere in the file.

**Important symbols/configuration**
- Not directly extractable from this chunk.
- Filename-derived hints (not byte-confirmed here): `single_pose`, `thunder`, `ptq` suggest a specific model variant and quantization mode.

**Dependencies**
- Requires a TFLite-compatible loader/interpreter in the teflon test path.
- Depends on surrounding Mesa test harness logic that knows expected input/output tensor formats and preprocessing/postprocessing.

**Integration role**
- Acts as a test fixture/model artifact, not executable source.
- Likely used to validate teflon backend correctness/perf against a fixed known model.

**Risks**
- Binary opacity: hard to review for correctness/security without schema-aware tooling.
- Asset drift risk: replacing file with a different export can silently change behavior.
- Quantization/runtime mismatch risk if harness assumptions (dtype/scale/zero-point/layout) differ from embedded model metadata.
- Repository weight/maintenance burden from large binary fixtures.

**Study notes**
- For meaningful reverse inspection, parse the full `.tflite` with FlatBuffer/TFLite tools (e.g., Netron, `flatc`, or TFLite model analyzer).
- Validate provenance/version/hash in test docs so fixture updates are explicit and reviewable.
- Since this is a partial chunk, defer architectural/operator conclusions until header+subgraph metadata is inspected.

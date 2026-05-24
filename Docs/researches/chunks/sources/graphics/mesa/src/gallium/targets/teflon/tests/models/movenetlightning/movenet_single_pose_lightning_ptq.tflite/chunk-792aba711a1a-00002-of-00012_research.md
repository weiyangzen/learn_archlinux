## CHUNK: `movenet_single_pose_lightning_ptq.tflite` (bytes `262144-524288`)

- **Purpose (inferred from path/name)**: Middle segment of a TensorFlow Lite **MoveNet SinglePose Lightning PTQ** model used as a test asset under Mesa Gallium `teflon` target tests.
- **What this chunk contains**: Predominantly non-text binary data (high-entropy bytes), consistent with packed model buffers (likely tensor weights/quantized parameters and/or intermediate FlatBuffer sections). No stable human-readable symbols are visible in this slice.
- **Important symbols/config in this chunk**: None directly extractable from the provided bytes; no clear strings, op names, tensor names, or metadata fields can be reliably identified here.
- **Dependencies**:
  - TFLite FlatBuffer model format tooling/runtime for parsing (`tensorflow/lite` ecosystem).
  - Mesa `gallium/targets/teflon/tests` harness that loads this model as fixture input.
- **Integration role**: Acts as immutable model payload for inference/validation tests; this chunk is part of the full `.tflite` binary required at runtime by those tests.
- **Risks**:
  - Binary corruption is hard to review/diff in source control.
  - Version drift (model replaced without metadata) can silently change test behavior/perf.
  - Large binary assets can increase repo size and CI checkout cost.
- **Study notes**:
  - Analyze the **full file** with `flatc`/TFLite model analyzer/Netron rather than raw bytes.
  - Record and track checksum (e.g., SHA-256) plus model metadata externally.
  - If test determinism matters, pin expected input/output tensors and quantization scales from parsed metadata, not from raw chunk inspection.

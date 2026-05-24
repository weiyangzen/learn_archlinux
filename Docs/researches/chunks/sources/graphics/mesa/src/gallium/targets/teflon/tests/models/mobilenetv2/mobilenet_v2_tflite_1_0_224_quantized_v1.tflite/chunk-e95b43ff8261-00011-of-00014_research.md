## `mobilenet_v2_tflite_1_0_224_quantized_v1.tflite` (chunk `2621440-2883584`)

- **Purpose (inferred from path/name):** Binary test model artifact for Teflon/Gallium tests, specifically TensorFlow Lite MobileNetV2 (`1.0`, `224`, `quantized`, `v1`).
- **What this chunk appears to contain:** Predominantly opaque binary payload with high-entropy bytes, consistent with embedded tensor buffers (likely quantized weights/bias data and related packed parameters) rather than code or readable metadata.
- **Important symbols/configuration visible in this chunk:** No reliable code symbols or plain-text config keys are extractable from the raw bytes. Model-level config is only inferable from filename.
- **Dependencies:** Requires a TFLite FlatBuffer consumer (runtime/parser) in the Mesa Teflon test path; this file is data-only and depends on test harness logic elsewhere to load/execute/validate.
- **Integration role:** Acts as a fixed model fixture for inference/compatibility testing in `gallium/targets/teflon/tests`, likely as a reproducible reference model.
- **Risks:** Binary blobs are hard to review in diffs, easy to corrupt unnoticed, and difficult to inspect manually at chunk level; checksum/inference-based validation is needed after updates.
- **Study notes:** For actionable inspection, parse the full `.tflite` with FlatBuffer tooling (`schema.fbs` + model inspector) to enumerate operators, tensor shapes, quant scales/zero-points, and confirm this region maps to expected buffer indices.

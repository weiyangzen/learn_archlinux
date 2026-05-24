### `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/movenetthunder/movenet_single_pose_thunder_ptq.tflite` (chunk `00012/00028`, bytes `2883584-3145728`)

- **Purpose (from path + filename):** Test model artifact for MoveNet SinglePose **Thunder** in **PTQ** (`.tflite`) format, likely used by Gallium/Teflon test coverage for ML inference paths.
- **What this chunk contains:** This slice is almost entirely high-entropy binary data with no readable schema/operator strings, consistent with **embedded tensor buffers** (quantized weights/constants) rather than FlatBuffer metadata tables.
- **Important symbols/config visible here:** None directly recoverable in this chunk. Model-level identifiers are only inferable from filename: `movenet_single_pose_thunder_ptq`.
- **Dependencies / runtime assumptions:** Requires TensorFlow Lite-compatible loader/runtime; in this repo location, likely exercised by Mesa Teflon test harness (and potentially backend delegation paths outside this chunk).
- **Integration role:** Serves as a fixed binary test input so backend/compiler/runtime changes can be validated against a stable pose-estimation model workload.
- **Risks / maintenance concerns:**  
  - Binary corruption is hard to review in diffs.  
  - Provenance/licensing and checksum tracking are important for reproducibility.  
  - Any silent model swap or re-quantization can change accuracy/perf baselines.
- **Study notes:** Use binary-aware tooling (`file`, `strings`, TFLite model analyzer, FlatBuffer parser, `sha256sum`) on the full file to extract operator graph, tensor dtypes/scales, input/output signatures, and verify artifact integrity.

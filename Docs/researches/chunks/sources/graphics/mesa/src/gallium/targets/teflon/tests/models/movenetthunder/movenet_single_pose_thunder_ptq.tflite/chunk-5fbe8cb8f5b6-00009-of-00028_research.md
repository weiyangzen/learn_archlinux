## File: `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/movenetthunder/movenet_single_pose_thunder_ptq.tflite` (chunk `00009/00028`, bytes `2097152-2359296`)

### Purpose
- This is a TensorFlow Lite model asset (`.tflite`) for MoveNet Thunder single-pose, PTQ (post-training quantized), used as test data in Gallium/Teflon model tests.
- This specific chunk is a **middle binary segment** of the model blob, not model header/metadata.

### Important symbols/configuration visible in this chunk
- No reliable human-readable symbols, tensor names, op names, or FlatBuffer table labels are visible in this slice.
- Byte pattern is dense/high-entropy with small-value clusters, consistent with packed quantized tensor buffers (likely weights/activations params), but exact tensor mapping is not recoverable from this chunk alone.

### Dependencies
- Runtime dependency is the TFLite execution stack used by the Teflon test harness.
- Exact op set/delegates cannot be confirmed from this chunk (would require FlatBuffer metadata regions or model introspection tooling).

### Integration role
- Functions as a static test model artifact under `targets/teflon/tests/models/...`.
- Likely loaded by automated model/inference tests to validate backend correctness/perf/compatibility.

### Risks
- Binary-only chunk is non-reviewable by eye; corruption is hard to detect without checksums or load/inference smoke tests.
- Large embedded model assets increase repo size and can impact CI checkout/cache performance.
- PTQ models can be sensitive to runtime quantization implementation differences across backends.

### Study notes
- For actionable analysis, inspect non-weight regions (start/end chunks) or run a FlatBuffer parser (`flatc`/Netron/TFLite tooling) to extract:
  - input/output tensor specs
  - operator list and versions
  - quantization scales/zero-points
  - model-level metadata/signatures.
- This chunk alone is best treated as opaque tensor payload data.

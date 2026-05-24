## `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/mobilenetv1/mobilenet_v1_1_224_quant.tflite` (chunk 0–262144)

### Purpose
This chunk is the beginning of a TensorFlow Lite model artifact used by Mesa Gallium `teflon` tests.  
From the filename, it is MobileNetV1 (width 1.0, input 224x224) in a quantized format.

### Important symbols/configuration seen
- File starts with `TFL3`, which matches TFLite FlatBuffer model format.
- Early bytes look like FlatBuffer table/offset metadata, followed by a very large binary payload.
- Most of this chunk is dense non-text tensor data (likely quantized weights/buffers; inferred from filename and byte distribution).

### Dependencies
- Requires a TFLite-capable loader/runtime in the test stack.
- Depends on FlatBuffer-compatible parsing of `.tflite` models.
- Consumed by Mesa `gallium/targets/teflon/tests` model-loading/inference paths.

### Integration role
- Acts as a fixed test model asset for backend/runtime validation.
- Enables regression checks using a realistic CNN workload instead of synthetic kernels.

### Risks / constraints
- Binary asset integrity is critical; accidental text-mode edits or line-ending conversion will corrupt it.
- Quantized model compatibility can break if runtime/operator support drifts.
- Large embedded binaries increase repo weight and can complicate diffs/reviews.
- Provenance/license cannot be confirmed from chunk bytes alone.

### Study notes
- To get substantive architecture/operator details, parse full file with TFLite schema tooling (not visible from raw chunk alone).
- Useful follow-ups:
  - extract model metadata (inputs/outputs, tensor dtypes/shapes, op list),
  - record checksum and exact file size for reproducibility,
  - map required ops to `teflon` backend coverage to anticipate test failures.

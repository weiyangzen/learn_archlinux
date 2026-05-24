## CHUNK Notes: `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/yolox/yolox_nano_full_integer_quant.tflite` (bytes `0-262144`)

### Purpose
This chunk is the beginning of a TensorFlow Lite FlatBuffer model file (`TFL3`) for a **YOLOX-Nano full-integer quantized** network, likely used as a fixed test asset for Gallium `teflon` model-loading/execution tests.

### Important symbols / configuration seen in chunk
- FlatBuffer/TFLite header marker: `TFL3`.
- Signature-related names: `serving_default`.
- Tensor names:
  - Input: `images`
  - Output: `output_0`
- Metadata keys:
  - `CONVERSION_METADATA`
  - `min_runtime_version` (appears in metadata area)
- Runtime/version-like strings present:
  - `2.17.0`
  - `2.1.0`
- Payload after metadata is mostly dense binary weight data, consistent with quantized tensors.

### Dependencies and format implications
- Requires a TFLite-compatible loader/interpreter that understands this schema version.
- Full-integer quantized model implies backend/runtime support for integer quant ops (typically int8/uint8 tensors with quant params, int32 accumulators).

### Integration role in repo
- Located under `targets/teflon/tests/models/yolox`, so this is almost certainly a **golden model artifact** consumed by automated tests (import, inference path validation, backend correctness/regression checks).

### Risks / maintenance concerns
- Binary blobs are hard to diff/review; accidental corruption is not human-visible.
- Runtime compatibility risk if test environment TFLite runtime is older/newer than expected metadata constraints.
- Quantized models can be backend-sensitive (rounding/saturation differences), so cross-device determinism may vary.

### Study notes
- For deeper analysis, inspect with `flatc`/TFLite schema tools or Netron to extract:
  - operator list,
  - tensor dtypes/shapes,
  - quantization scales/zero-points.
- Add/verify checksum in CI to detect silent binary changes.
- Keep this asset version-pinned with documented source/export command for reproducibility.

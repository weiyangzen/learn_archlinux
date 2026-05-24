## CHUNK: `yolox_nano_full_integer_quant.tflite` (bytes `2097152-2359296`)

### Purpose (from chunk + path context)
This chunk is part of a TensorFlow Lite FlatBuffer model asset used under `gallium/targets/teflon/tests/models`, likely as test inference input for YOLOX-nano integer-quantized execution paths.

### Important symbols / configuration visible in this chunk
- No stable human-readable layer/operator names are visible in this range.
- Byte patterns are dominated by non-text numeric payloads, consistent with:
  - Quantized tensor buffers (likely `int8`/`uint8` weights or activations).
  - Per-tensor/per-channel quantization parameters (scales/zero-points) stored as packed binary arrays.
- Large repeated high values (notably many `0x7f`) suggest saturated quantized values in some tensors.

### Dependencies
- Requires a TFLite runtime/parser compatible with the model’s FlatBuffer schema version.
- Test harness likely depends on this exact binary for deterministic outputs (backend correctness/regression checks).
- Any quantization behavior depends on integer kernel support in the runtime/backend used by Teflon tests.

### Integration role
- This file is a static model fixture, not executable source.
- It likely feeds automated model tests validating:
  - Operator coverage for quantized inference.
  - Numeric stability/accuracy baselines.
  - Backend-specific kernel correctness in Mesa Gallium Teflon target tests.

### Risks
- Binary fixture corruption is hard to detect by visual diff; small byte changes can silently alter outputs.
- If runtime/schema/kernel versions drift, tests may fail due to compatibility or quantization semantics changes.
- High saturation regions may hide clipping-sensitive regressions unless golden outputs are strict and per-layer checks exist.

### Study notes
- This specific chunk appears to be mostly tensor payload, not metadata tables.
- To analyze meaningfully, inspect full FlatBuffer with tools like Netron / `flatc` / TFLite model analyzer.
- Useful next steps:
  - Extract tensor metadata (dtype, shapes, scales, zero-points).
  - Map this byte range to named tensors.
  - Confirm checksum/version pinning for reproducible CI behavior.

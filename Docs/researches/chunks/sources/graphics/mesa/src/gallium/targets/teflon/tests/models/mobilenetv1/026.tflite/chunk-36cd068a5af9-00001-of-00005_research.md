## CHUNK `chunk-36cd068a5af9-00001-of-00005`  
**Source:** `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/mobilenetv1/026.tflite` (bytes `0-262144`)

### Purpose
Partial binary payload of a TensorFlow Lite model used as test data for Mesa Gallium `teflon` model-based tests. This file is one of many numbered MobileNetV1 artifacts and is not source code.

### Important symbols/config visible in this chunk
- FlatBuffer/TFLite signature at offset `0x04`: `TFL3` (valid TFLite container marker).
- Root table offset at bytes `0x00..0x03`: `0x24`.
- File size in repo: `1,053,776` bytes; this chunk is only the first ~256 KiB.
- Early bytes show dense integer/byte arrays typical of tensor buffers, quantization params, and FlatBuffer vectors.
- Large printable-like regions in this chunk are embedded data blobs, not reliable semantic metadata.

### Dependencies
- Consumed by TFLite C API path in `teflon` tests:
  - `TfLiteModelCreate(buf, buf_size)` in `test_teflon.cpp`
  - `run_model(... EXECUTOR_CPU ...)` vs `run_model(... EXECUTOR_NPU ...)`
- Test discovery expects `.tflite` files under `TEFLON_TEST_DATA/models/**`:
  - `get_model_files()` recursively collects files
  - `Models` test turns `mobilenetv1_026` into `mobilenetv1/026.tflite`

### Integration role
- Acts as fixed inference fixture for differential validation (CPU reference vs delegate/NPU execution).
- Included in the model corpus that parameterized GoogleTest suite runs automatically when `TEST_MODELS` is enabled.

### Risks
- Binary artifact fragility: any byte-level change can alter outputs or make model unreadable.
- Large corpus cost: model-based test runtime/storage can grow significantly.
- Limited reviewability: semantic model intent is opaque without schema decode tools (`flatc`, TFLite tooling).
- Environment coupling: tests depend on correct `TEFLON_TEST_DATA` layout and delegate availability/config.

### Study notes
- Treat this as immutable golden input unless explicitly regenerating test datasets.
- For deeper analysis, decode with TFLite schema tools rather than inspecting raw bytes.
- When triaging failures, first validate:
  1. file integrity/size,
  2. `TEFLON_TEST_DATA` path mapping (`mobilenetv1/026.tflite`),
  3. CPU vs NPU output tolerance behavior in `test_teflon.cpp`.

## CHUNK `chunk-c123a76e7fee-00019-of-00050` — `sources/graphics/mesa/src/gallium/targets/teflon/tests/fully_connected.tflite` (bytes `4718592-4980736`)

### Purpose
Binary chunk from a large TensorFlow Lite FlatBuffer test asset (`fully_connected.tflite`, ~13 MB) used as a **template model** for fully-connected operator tests in Mesa Gallium `teflon` target.

### Important symbols/configuration (from integration code)
- Loader:
  - `read_model("fully_connected.tflite", model)` in [`test_executor.cpp`](\/home\/sansha\/Github\/learn_archlinux\/sources\/graphics\/mesa\/src\/gallium\/targets\/teflon\/test_executor.cpp:347)
- Patcher:
  - `patch_fully_connected(...)` updates op options, tensor shapes/types, and rewrites weight/bias buffers in-memory before execution ([`test_executor.cpp`](\/home\/sansha\/Github\/learn_archlinux\/sources\/graphics\/mesa\/src\/gallium\/targets\/teflon\/test_executor.cpp:277))
- Generator:
  - `fully_connected_generate_model(...)` repacks patched `ModelT` back to FlatBuffer (`"TFL3"` identifier) ([`test_executor.cpp`](\/home\/sansha\/Github\/learn_archlinux\/sources\/graphics\/mesa\/src\/gallium\/targets\/teflon\/test_executor.cpp:340))

### What this chunk likely contains (bounded inference)
- Opaque FlatBuffer bytes from mid/late file offset; consistent with:
  - large constant buffers (likely weight data),
  - serialized tensor/op metadata tables.
- No human-readable schema fields in this dump; interpretation depends on TFLite schema + unpack path, not direct text parsing.

### Dependencies
- TFLite FlatBuffer schema/codegen:
  - `tflite-schema-v2.15.0.fbs`
  - generated header `tflite-schema-v2.15.0_generated.h`
- Runtime/test harness:
  - TFLite C API for invoke path,
  - optional delegate via `TEFLON_TEST_DELEGATE`,
  - test data root via `TEFLON_TEST_DATA`.

### Integration role
- Serves as a canonical FC model fixture under `teflon/tests`.
- Test flow:
  1. Read this `.tflite` fixture from `TEFLON_TEST_DATA`.
  2. Patch dimensions/types/randomized params per test case.
  3. Execute via reference/delegate backends.
  4. Compare outputs with configured tolerance in gtest suite.

### Risks
- **Binary opacity risk**: corruption or accidental regen is hard to review in diffs.
- **Schema/version coupling**: fixture + generated schema/header must stay compatible.
- **Size/IO cost**: large fixture (13 MB) increases test-data footprint and load time.
- **Determinism sensitivity**: tests rely on seeded random patching, but fixture structural expectations must remain stable.

### Study notes
- Treat this file as a **data artifact**, not source logic.
- For behavior understanding, prioritize:
  - [`patch_fully_connected`](\/home\/sansha\/Github\/learn_archlinux\/sources\/graphics\/mesa\/src\/gallium\/targets\/teflon\/test_executor.cpp:277),
  - [`fully_connected_generate_model`](\/home\/sansha\/Github\/learn_archlinux\/sources\/graphics\/mesa\/src\/gallium\/targets\/teflon\/test_executor.cpp:340),
  - FC test parametrization in [`test_teflon.cpp`](\/home\/sansha\/Github\/learn_archlinux\/sources\/graphics\/mesa\/src\/gallium\/targets\/teflon\/test_teflon.cpp:561).
- If deeper binary inspection is needed, use FlatBuffers tooling (`flatc`) against the project’s TFLite schema instead of raw byte views.

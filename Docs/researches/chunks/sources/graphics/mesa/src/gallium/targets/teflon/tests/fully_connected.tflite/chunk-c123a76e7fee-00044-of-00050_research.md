### CHUNK `chunk-c123a76e7fee-00044-of-00050`  
**Source file:** `/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/targets/teflon/tests/fully_connected.tflite`  
**Chunk byte range:** `11272192-11534336` (256 KiB of a 12,848,288-byte binary)

- **Purpose (file-level):** Seed TensorFlow Lite model template used by teflon fully-connected tests; loaded and patched at runtime rather than generated from scratch.
- **Chunk observations:** This slice is opaque binary payload (no readable schema/table text), consistent with tensor buffer data region in a FlatBuffer `.tflite` model.
- **Important symbols/configuration (from surrounding code):**
  - `read_model("fully_connected.tflite", model)` in `/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/targets/teflon/test_executor.cpp`
  - `patch_fully_connected(...)` mutates input/weight/bias/output tensor shapes/types and rewrites weight+bias buffer bytes.
  - `fully_connected_generate_model(...)` repacks to FlatBuffer with `"TFL3"` identifier.
  - `TEFLON_TEST_DATA` env var must point to test-data directory containing this file.
- **Dependencies:** FlatBuffers + TFLite schema-generated types (`tflite::ModelT`), TensorFlow Lite C API runtime in test executor.
- **Integration role:** Acts as a structural baseline model for `FullyConnected` gtests in `/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/targets/teflon/test_teflon.cpp`; runtime randomness (`srand(seed)`) + patching produce per-test variants and optional cache artifacts.
- **Risks:**
  - Binary blob is non-reviewable and hard to diff.
  - Any schema/version mismatch can break unpack/pack silently at runtime.
  - Corruption in this late payload region may only surface during inference/delegate execution.
  - Large fixture size increases repo/test-data footprint.
- **Study notes:** For deeper inspection, decode with the repo’s `test_model_generation.py` + `flatc --json` path to verify operator/tensor mapping and confirm this region corresponds to buffer data, not metadata tables.

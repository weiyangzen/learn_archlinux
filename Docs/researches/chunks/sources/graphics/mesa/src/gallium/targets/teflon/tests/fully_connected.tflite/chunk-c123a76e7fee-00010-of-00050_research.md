## Chunk Review: `tests/fully_connected.tflite` (bytes `2359296-2621440`)

- **Purpose**
  - This chunk is part of a large TensorFlow Lite FlatBuffer fixture (`12,848,288` bytes) used by teflon tests as a template model for fully-connected generation.

- **What this chunk appears to contain**
  - The byte window is mostly non-text binary payload (`printable_ascii_frac ≈ 0.072`, entropy `≈ 6.48 bits/byte`).
  - No printable strings were found at offsets inside this exact range, and the local hex pattern looks like dense signed-byte-like data, consistent with tensor buffer content (likely quantized weights/params), not schema tables or op names.
  - File header at offset `0` is valid TFLite FlatBuffer (`TFL3`), confirming container format.

- **Important symbols/configuration tied to this file**
  - `test_executor.cpp` uses `read_model("fully_connected.tflite", model)` and `patch_fully_connected(...)` before repacking with `builder.Finish(..., "TFL3")`.
  - TFLite schema dependency is explicit: `tflite-schema-v2.15.0.fbs` / generated header.
  - Runtime execution depends on TFLite C API / delegate path in teflon test harness.

- **Dependencies and integration role**
  - Integrated with `src/gallium/targets/teflon/test_executor.cpp` model-generation pipeline.
  - Serves as a stable binary base model that gets programmatically patched for test parameters (`input_size`, `output_channels`, signedness), then executed by interpreter/delegate paths.

- **Risks**
  - Binary fixture is opaque in review; semantic diffs are hard without FlatBuffer decoding.
  - Strong coupling to schema/runtime expectations (`TFL3`, v2.15 schema); version drift can silently break patch logic.
  - Corruption in this region would likely surface only at runtime (unpack/invoke failures or incorrect numerics), not compile time.

- **Study notes**
  - For deeper attribution of this range to specific tensors, decode with `flatc` + schema and map `buffers[]` offsets/lengths to file positions.
  - Since this chunk has no visible strings and high binary density, treat it as data-plane content rather than metadata/control-plane structure.

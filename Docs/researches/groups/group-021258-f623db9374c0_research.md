### FILE: `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/inception/030.tflite`

**Purpose**
- Quantized InceptionV1 test artifact for TEFLON model-level delegate validation (CPU vs NPU output comparison), specifically around `Mixed_4c/Branch_0` and related folded conv/bias paths.

**Important symbols / configuration seen in file**
- FlatBuffer magic + marker: `TFL3`, `MLIR Converted.`
- Embedded tensor/op names include:
  - `InceptionV1/.../Mixed_4c/Branch_0/Conv2d_0a_1x1/...`
  - `.../BatchNorm_Fold/bias`
  - `.../weights_quant/FakeQuantWithMinMaxVars`
  - `InceptionV1/.../Mixed_4b/concat`
- Indicates folded BN + quantized conv weights path, not a raw float training graph.

**Dependencies**
- Loaded by TEFLON tests through TensorFlow Lite C API (`TfLiteModelCreate`, interpreter invoke).
- Requires runtime env/config:
  - `TEFLON_TEST_DATA` for discovery path
  - `TEFLON_TEST_DELEGATE` for NPU delegate library
  - Optional cache controls via `TEFLON_ENABLE_CACHE`

**Integration role in repo**
- Auto-discovered by `test_teflon.cpp` under `TEFLON_TEST_DATA/models/**.tflite`.
- Participates in `Models` parameterized suite (`test_name` built as `<dir>_<stem>`).
- Executed through shared `test_model_file(..., TOLERANCE=8, use_cache=true)` flow.

**Risks**
- Binary model, large opaque parameter blobs; difficult to review semantically without schema tooling.
- Generic `file(1)` can misclassify (this one was identified as DiskCopy by signature heuristics despite being TFLite), so validation should rely on `TFL3`/TFLite parsing, not MIME guesses.
- Any schema/version mismatch with bundled generated schema (`tflite-schema-v2.15.0_generated.h`) could break unpack/interpret paths.

**Study notes**
- This slice appears to stress 1x1 conv branch behavior with quantized/folded tensors and concat boundary around `Mixed_4b`.
- Useful follow-up: dump operator/tensor table with a FlatBuffer-aware inspector to confirm op order and quant params.

---

### FILE: `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/inception/031.tflite`

**Purpose**
- Second quantized InceptionV1 test artifact, complementary to `030`, targeting `Mixed_4c/Branch_1` path and nearby folded conv nodes.

**Important symbols / configuration seen in file**
- FlatBuffer/TFLite markers present: `TFL3`, `MLIR Converted.`
- Embedded names include:
  - `InceptionV1/.../Mixed_4c/Branch_1/Conv2d_0a_1x1/...`
  - `.../BatchNorm_Fold/bias`
  - `.../weights_quant/FakeQuantWithMinMaxVars`
  - `InceptionV1/.../Mixed_4b/concat`
  - Reference to `Mixed_4e/Branch_0/.../Conv2D_Fold`
- Large printable-looking body from `strings` is still model payload bytes, not trustworthy textual metadata.

**Dependencies**
- Same TEFLON test stack as above (TfLite C API + optional delegate plugin via `TEFLON_TEST_DELEGATE`).
- Depends on test data layout under `TEFLON_TEST_DATA/models/inception/031.tflite`.

**Integration role in repo**
- Auto-enumerated with other `.tflite` fixtures in `Models` suite.
- Compared CPU vs NPU with per-element tolerance (`8` for integer paths; float uses scaled threshold).

**Risks**
- Opaque binary payload can hide subtle quantization edge cases; regressions may only surface at runtime compare stage.
- Apparent high volume of printable byte runs can mislead manual inspection; use schema-aware decoding tools for real analysis.
- Cache reuse (`/var/cache/teflon_tests/...`) can mask input/output regeneration effects if not controlled.

**Study notes**
- Paired with `030`, this likely broadens branch coverage within same Inception block (`Branch_0` vs `Branch_1`) while keeping similar folded/quantized op patterns.
- Good candidate pair for differential debugging when only one branch fails NPU parity.

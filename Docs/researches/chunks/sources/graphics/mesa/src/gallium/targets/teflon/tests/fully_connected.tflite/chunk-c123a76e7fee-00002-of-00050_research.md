## CHUNK: `sources/graphics/mesa/src/gallium/targets/teflon/tests/fully_connected.tflite` (bytes 262144–524288)

**Purpose**
- This chunk is part of a large binary TensorFlow Lite FlatBuffer model used as a **template test asset** for fully-connected tests in the Gallium `teflon` target.
- The model is loaded and unpacked by `read_model("fully_connected.tflite", ...)`, then modified by `patch_fully_connected(...)`, and repacked for execution.

**Important symbols/configuration visible from available context**
- File-level markers from string scan: `TFL3`, `serving_default`, `PartitionedCall:0`, `image_bchw_bgr`.
- The specific chunk itself is opaque binary payload; no safe operator-level decoding is possible from this slice alone.
- Load path depends on env var `TEFLON_TEST_DATA` (`read_model` asserts it exists).
- Test-time model mutation is controlled by:
  - `input_size`
  - `output_channels`
  - `is_signed` (switches tensor type between `INT8` and `UINT8`)
- Related runtime env options in executor path:
  - `TEFLON_TEST_DELEGATE` (delegate shared library)
  - `TEFLON_ENABLE_CACHE` (cache toggle)

**Dependencies**
- TensorFlow Lite schema/generated types (`tflite-schema-v2.15.0_generated.h`)
- FlatBuffers pack/unpack flow
- TensorFlow Lite C API runtime/delegate path in `test_executor.cpp`

**Integration role**
- This `.tflite` file is not just static inference input; it is a **base graph artifact** used by generator code (`fully_connected_generate_model`) to produce parameterized test models.
- It sits in `tests/` and is tightly coupled to operator-index assumptions (`patch_fully_connected(0, ...)`).

**Risks**
- Binary artifact is hard to diff/review; silent model changes are difficult to audit.
- Schema/runtime drift risk (asset format vs linked TFLite schema/runtime version).
- Large test asset size (~12.8 MB) increases repo and CI I/O cost.
- Runtime failure risk if `TEFLON_TEST_DATA` is missing or points to mismatched assets.
- Test reproducibility risk if random weight/bias generation is not deterministically seeded elsewhere.

**Study notes**
- For deeper analysis, inspect full model structure with FlatBuffer tooling or Netron; this chunk alone is insufficient for reliable op/tensor reconstruction.
- Cross-check `patch_fully_connected` tensor indices and expected shapes against decoded graph to ensure template and patch logic stay aligned.

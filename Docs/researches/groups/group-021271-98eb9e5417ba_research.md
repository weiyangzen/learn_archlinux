### `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/micronetlarge/012.tflite`

- **Purpose**: Binary TensorFlow Lite (`TFL3`) test artifact used by Teflon model-op tests; likely one shard from the `micronetlarge` model set.
- **Important symbols/config**:
  - Header contains `TFL3` flatbuffer identifier.
  - Extracted op/name strings include `Conv2D`, `BiasAdd`, `AvgPool`, and long `StatefulPartitionedCall/.../PartitionedCall_24/25/...` names.
  - Contains `unknown_55`/`unknown_551` labels, suggesting exported graph internals not normalized for readability.
  - Size is `3472` bytes (larger than `013.tflite`, likely more tensors/weights in this shard).
- **Dependencies**:
  - Loaded by Teflon C++ test harness via filesystem discovery and `.tflite` extension filtering in [`test_teflon.cpp`](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/targets/teflon/test_teflon.cpp:580) and [`test_teflon.cpp`](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/targets/teflon/test_teflon.cpp:595).
  - Requires `TEFLON_TEST_DATA` env var and path layout `.../models/<family>/<stem>.tflite`.
- **Integration role**: Participates in parameterized `Models.Op` coverage; test case name is formed as `micronetlarge_012`, then mapped back to `micronetlarge/012.tflite`.
- **Risks**:
  - Binary-only asset: hard to review semantically in code review, easy to drift without provenance.
  - Operator/name strings imply graph-export coupling (`PartitionedCall_*`), so regeneration with different toolchain versions may change names/order and break expectations.
- **Study notes**:
  - For deeper inspection, decode with TFLite schema (`tflite-schema-v2.15.0.fbs`) and flatbuffer tooling instead of raw `strings`.
  - Keep hash/metadata tracking for these shards to detect silent model updates.

### `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/micronetlarge/013.tflite`

- **Purpose**: Small TensorFlow Lite (`TFL3`) test artifact in same `micronetlarge` sequence, likely a focused/end-stage op shard.
- **Important symbols/config**:
  - Extracted strings: `Identity`, `Squeeze`, plus `Conv2D`/`BiasAdd` partition-call naming.
  - Size is `816` bytes, indicating a much smaller graph fragment than `012.tflite`.
- **Dependencies**:
  - Same Teflon test discovery/execution path as above via `Models.Op` in [`test_teflon.cpp`](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/targets/teflon/test_teflon.cpp:580).
- **Integration role**: Provides additional op-shape/graph-pattern coverage (notably `Squeeze`/`Identity`) within the `micronetlarge` model family.
- **Risks**:
  - Tiny shard may be sensitive to interpreter/backend behavior changes around shape ops (`Squeeze`) and pass-through nodes (`Identity`).
  - No embedded human-readable provenance (generator commit/tool version) in visible strings.
- **Study notes**:
  - Compare decoded tensor shapes/op options against `012.tflite` to understand why this shard is split and what edge case it targets.
  - If failures appear only on certain drivers, correlate with `Models.Op/micronetlarge_013` in CI skip/fail policy files.

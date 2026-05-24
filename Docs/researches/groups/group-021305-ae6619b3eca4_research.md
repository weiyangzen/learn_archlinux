## FILE: `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/movenetlightning/062.tflite`

- **Purpose**
  - TFLite FlatBuffer test model fragment for MoveNet Lightning (`TFL3` header), likely targeting the MobileNetV2-FPN feature extractor around `block_15_expand` and `block_14_add`.

- **Important symbols / configuration observed**
  - Signature/input entry: `serving_default`
  - Conversion tag: `MLIR Converted.`
  - Subgraph name string: `main`
  - Prominent op/name anchors:
    - `.../block_15_expand/Conv2D`
    - `.../block_15_expand_BN/FusedBatchNormV3`
    - `.../block_15_expand_relu/Relu6`
    - `.../block_16_depthwise...`
    - `.../block_14_add/add`
  - File size in repo: **182,928 bytes**

- **Dependencies**
  - Consumed by Mesa teflon test harness via TensorFlow Lite C API (`TfLiteModelCreate`) and executed on CPU + NPU paths (`run_model` in `test_teflon.cpp`).

- **Integration role**
  - Discovered dynamically by `get_model_files()` under `TEFLON_TEST_DATA/models`.
  - Executed by `Models` parameterized tests as `movenetlightning/062.tflite`.
  - Uses cache path pattern `/var/cache/teflon_tests/movenetlightning_062` when model caching is enabled.

- **Risks**
  - Binary-only artifact: hard to review diffs/intent without FlatBuffer decode tooling.
  - Tight coupling to specific graph node names may break with upstream model re-export/re-quantization.
  - Tolerance-based CPU/NPU compare can hide small numerical regressions or intermittently fail on backend changes.

- **Study notes**
  - Decode with FlatBuffer/TFLite tooling (`schema.fbs`, Netron, flatc) to recover exact tensor shapes/types/op ordering.
  - Compare with neighboring shards (`061`, `063`, `064`, `066`, `067`) to map this fragment’s position in the staged MoveNet test set.

---

## FILE: `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/movenetlightning/063.tflite`

- **Purpose**
  - Smaller TFLite FlatBuffer fragment (`TFL3`) focused on MoveNet Lightning depthwise stage transitions around `block_15_depthwise` (and carries references to adjacent expand/depthwise nodes).

- **Important symbols / configuration observed**
  - Signature/input entry: `serving_default`
  - Conversion tag: `MLIR Converted.`
  - Subgraph name string: `main`
  - Prominent op/name anchors:
    - `.../block_15_depthwise/depthwise`
    - `.../block_15_depthwise_BN/FusedBatchNormV3`
    - `.../block_15_depthwise_relu/Relu6`
    - `.../block_16_depthwise/depthwise`
    - Also includes `block_15_expand...` name chain in metadata
  - File size in repo: **38,784 bytes**

- **Dependencies**
  - Same test-path dependency as above: TensorFlow Lite model loading + teflon CPU/NPU execution/compare.

- **Integration role**
  - Auto-discovered and run as `movenetlightning/063.tflite` in `TEST_MODELS`.
  - Acts as a targeted operator-pattern regression sample (depthwise+BN+ReLU6 style sequence).

- **Risks**
  - Fragmentary model context can make failures harder to root-cause (graph slice vs full-network behavior).
  - Node-name drift risk is high for generated MLIR/TFLite exports.
  - Provenance/version of source checkpoint is not embedded in human-readable form here.

- **Study notes**
  - Correlate `063` with `062`/`064` to reconstruct pipeline ordering across `block_15`/`block_16`.
  - If failures occur, dump CPU/NPU outputs (`TEFLON_DUMP_OUTPUT=1`) and inspect tensor-level divergence per output index.

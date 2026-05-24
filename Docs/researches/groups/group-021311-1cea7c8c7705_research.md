### `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/movenetthunder/033.tflite`
- **Purpose**: TFLite (`TFL3`) test model shard for MoveNet Thunder feature-extractor internals, centered on **block 7 project/depthwise** paths.
- **Important symbols/configuration**:
  - Signature/input name: `serving_default`
  - Visible op/name groups:
    - `.../block_7_project_BN/FusedBatchNormV3`
    - `.../block_7_project/Conv2D`
    - `.../block_9_project/Conv2D`
    - `.../block_7_depthwise/depthwise`
    - `.../block_7_depthwise_BN/FusedBatchNormV3`
    - `.../block_7_depthwise_relu/Relu6`
    - References to `block_10_depthwise...` also appear in tensor naming.
  - Converter marker: `MLIR Converted.`
- **Dependencies**: Depends on upstream tensors from MobileNetV2/FPN blocks (notably block 7 and block 9 namespaces visible in names).
- **Integration role**: Acts as a mid-pipeline operator-validation artifact in Mesa teflon tests (conv/depthwise/bn/relu path).
- **Risks**:
  - Binary-only artifact; behavior review is opaque without FlatBuffer tooling.
  - Possible converter/runtime mismatch risk (`MLIR Converted` vs backend op support).
  - If quantized (likely), sensitivity to scale/zero-point interpretation.
- **Study notes**:
  - Use `flatc`/Netron/TFLite schema parsing to confirm tensor dtypes, quant params, and exact IO.
  - Map this shard’s outputs to the next numbered shard(s) to verify handoff tensors.

---

### `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/movenetthunder/034.tflite`
- **Purpose**: Residual merge shard implementing **block 7 add**.
- **Important symbols/configuration**:
  - Signature/input name: `serving_default`
  - Primary op/name: `.../block_7_add/add`
  - Input lineage strings include:
    - `.../block_7_project_BN/...; .../block_7_project/Conv2D ...`
    - `.../block_6_project_BN/...; .../block_6_project/Conv2D ...`
  - Converter marker: `MLIR Converted.`
- **Dependencies**: Two upstream projected branches (block 6 and block 7) with shape-compatible tensors for elementwise add.
- **Integration role**: Validates residual connection correctness between neighboring MobileNet blocks in teflon test flow.
- **Risks**:
  - Shape/broadcast mismatches would fail hard at runtime.
  - Minimal shard means issues can hide in upstream quantization alignment.
- **Study notes**:
  - Confirm both add operands’ shapes, dtype, and quant scales are identical/compatible.
  - Good checkpoint model for debugging branch-merge errors.

---

### `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/movenetthunder/035.tflite`
- **Purpose**: Expansion stage shard for **block 8 expand Conv2D + BN + ReLU6**, fed by block 7 residual output.
- **Important symbols/configuration**:
  - Signature/input name: `serving_default`
  - Visible names:
    - `.../block_8_expand/Conv2D`
    - `.../block_8_expand_BN/FusedBatchNormV3`
    - `.../block_8_expand_relu/Relu6`
    - Input reference: `.../block_7_add/add`
    - Additional namespace references to `block_10_depthwise...`
  - Converter marker: `MLIR Converted.`
- **Dependencies**: Requires output from prior residual-add shard (`034`) and associated trained constants.
- **Integration role**: Starts block 8 feature expansion in the staged MoveNet test sequence.
- **Risks**:
  - Heavy constant payload; easy to regress via conversion/version drift.
  - Backend kernels must support Conv2D + fused/adjacent BN/ReLU6 semantics used here.
- **Study notes**:
  - Verify whether BN is represented as explicit op or fused params after conversion.
  - Correlate output tensor names with `036` depthwise inputs.

---

### `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/movenetthunder/036.tflite`
- **Purpose**: Depthwise stage shard for **block 8 depthwise Conv + BN + ReLU6**.
- **Important symbols/configuration**:
  - Signature/input name: `serving_default`
  - Visible names:
    - `.../block_8_depthwise/depthwise`
    - `.../block_8_depthwise_BN/FusedBatchNormV3`
    - `.../block_8_depthwise_relu/Relu6`
    - Also references `.../block_8_expand...` lineage and `block_10_depthwise...` namespaces.
  - Converter marker: `MLIR Converted.`
- **Dependencies**: Consumes block 8 expanded features (from prior shard) and depthwise filter/bias constants.
- **Integration role**: Continues block 8 execution path, validating depthwise kernel behavior in teflon backend tests.
- **Risks**:
  - Depthwise op support/perf is backend-sensitive; common failure hotspot.
  - Quantized depthwise paths (if used) are particularly sensitive to per-channel quant metadata.
- **Study notes**:
  - Inspect per-channel quantization metadata for depthwise weights.
  - Validate exact IO contract with adjacent shards (`035` producer, later consumer).

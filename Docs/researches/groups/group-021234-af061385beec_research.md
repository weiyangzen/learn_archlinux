### `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/efficientdet/031.tflite`

**Purpose**
- Binary TensorFlow Lite (`TFL3`) EfficientDet test model artifact used by Gallium `teflon` target tests.

**Important symbols / configuration**
- FlatBuffer metadata markers: `TFL3`, `MLIR Converted.`, subgraph `main`.
- Model block/tensor names indicate EfficientNet-Lite backbone pieces, e.g.:
  - `efficientnet-lite0/blocks_8/conv2d_1/Conv2D`
  - `efficientnet-lite0/blocks_8/tpu_batch_normalization_2/FusedBatchNormV3`
  - `efficientnet-lite0/blocks_10/conv2d_1/Conv2D`
- Includes custom postprocess op string: `TFLite_Detection_PostProcess`.

**Dependencies**
- Requires TFLite FlatBuffer interpreter support.
- Requires registration/support for `TFLite_Detection_PostProcess` custom op.
- Test-side dependency on Mesa teflon model-loading/inference path.

**Integration role**
- Serves as a fixed regression model input for backend/operator compatibility checks in teflon tests.

**Risks**
- Opaque binary: hard to review semantic changes in diffs.
- Custom postprocess op can fail if backend/runtime custom-op wiring is missing.
- Large embedded weight blobs increase repo size and review cost.

**Study notes**
- Best inspected with `flatc`/TFLite schema tools or Netron, not raw text dump.
- Useful anchor strings for quick sanity checks: `TFL3`, `main`, `TFLite_Detection_PostProcess`, `blocks_8/...`.

---

### `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/efficientdet/032.tflite`

**Purpose**
- Another TFLite EfficientDet binary fixture in the same teflon test family (likely variant targeting a nearby operator slice).

**Important symbols / configuration**
- Same structural markers: `TFL3`, `MLIR Converted.`, `main`.
- Block names shift to later backbone sections, e.g.:
  - `efficientnet-lite0/blocks_9/conv2d/Conv2D`
  - `efficientnet-lite0/blocks_11/depthwise_conv2d/depthwise`
  - `efficientnet-lite0/blocks_9/tpu_batch_normalization/FusedBatchNormV3`
- Also contains `TFLite_Detection_PostProcess`.

**Dependencies**
- Same runtime requirements as `031.tflite` (TFLite + custom postprocess op).
- Test framework must support these Conv2D/Depthwise/BatchNorm patterns.

**Integration role**
- Expands coverage around block-9/block-11 operator patterns for teflon backend validation.

**Risks**
- Binary-only artifact makes provenance and intent hard to trace without external model tooling.
- Possible backend divergence on depthwise/BN fusion behavior across variants.

**Study notes**
- Compare `031/032/033` with a model visualizer to map which op neighborhood each file stresses.
- Keep a generated op list per model to make regressions auditable.

---

### `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/efficientdet/033.tflite`

**Purpose**
- Third EfficientDet TFLite binary in the sequence, likely a targeted variant for additional depthwise/BN/relu paths.

**Important symbols / configuration**
- Standard markers present: `TFL3`, `MLIR Converted.`, `main`.
- Notable strings include:
  - `efficientnet-lite0/blocks_9/depthwise_conv2d/depthwise`
  - `efficientnet-lite0/blocks_9/tpu_batch_normalization_1/FusedBatchNormV3`
  - `efficientnet-lite0/blocks_11/depthwise_conv2d/depthwise`
- Includes `TFLite_Detection_PostProcess`.

**Dependencies**
- TFLite runtime + custom detection postprocess registration.
- Mesa teflon test harness for loading/executing this FlatBuffer.

**Integration role**
- Complements `031` and `032` by testing adjacent block-9 path variants (notably `_1` BN/depthwise naming), helping catch operator-lowering edge cases.

**Risks**
- Name-level similarity across files can hide meaningful graph differences.
- If test expectations are coarse (only pass/fail), subtle numerical drift may go unnoticed.

**Study notes**
- Build a small metadata extractor (inputs/outputs/op codes/tensor dtypes/shapes) for these binaries to make future updates reviewable.
- For backend debugging, start from the explicit op-name strings above to locate corresponding graph segments quickly.

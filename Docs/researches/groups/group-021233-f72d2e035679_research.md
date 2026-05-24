### `023.tflite`
- **Purpose:** Large EfficientDet subgraph shard centered on `blocks_6` output projection (`conv2d_1`) and handoff toward `blocks_7`.
- **Important symbols/config:** `TFL3`, `MLIR Converted.`, `main`, `efficientnet-lite0/blocks_6/tpu_batch_normalization_2/FusedBatchNormV3`, `blocks_6/conv2d_1/Conv2D(1)`, `blocks_7/conv2d_1/Conv2D`, `TFLite_Detection_PostProcess`.
- **Dependencies:** TFLite FlatBuffer loader + kernels for Conv2D/BatchNorm-style fused ops/Relu6/depthwise path references; custom postprocess op registration.
- **Integration role:** Represents a heavy middle-stage compute chunk in the EfficientNet-lite backbone path used by teflon regression.
- **Risks:** Binary-only artifact (hard to diff), op-name aliases (`Conv2D` vs `Conv2D1`) can confuse graph mapping, custom postprocess op portability issues.
- **Study notes:** Use schema decode (`flatc`/TFLite analyzer) to map exact tensor indices and confirm where `blocks_6` → `blocks_7` boundary sits.

### `024.tflite`
- **Purpose:** Small checkpoint shard focused on residual/add connectivity.
- **Important symbols/config:** `efficientnet-lite0/blocks_6/Add`, plus cross-block references from `blocks_5/6 ... tpu_batch_normalization_2 ... conv2d_1 ...` and `blocks_7/conv2d_1`.
- **Dependencies:** TFLite Add + referenced conv/bn kernels; includes `TFLite_Detection_PostProcess` metadata block.
- **Integration role:** Likely validates skip-connection stitching between neighboring MBConv blocks.
- **Risks:** Minimal graph context means failures may be ambiguous (operator issue vs wiring issue).
- **Study notes:** Compare with `028.tflite` (also add-focused) to understand how add checkpoints are split.

### `025.tflite`
- **Purpose:** Large shard around `blocks_7` expansion/activation path.
- **Important symbols/config:** `blocks_7/Relu6`, `blocks_7/tpu_batch_normalization/FusedBatchNormV3`, `blocks_7/conv2d/Conv2D`, references to `blocks_8/.../depthwise`.
- **Dependencies:** Conv2D + BN-fused path + Relu6 + downstream depthwise compatibility.
- **Integration role:** Transition chunk from `blocks_6/Add` into `blocks_7` compute and onward to `blocks_8` branch.
- **Risks:** Large constant buffers increase fragility for schema/op-version mismatch.
- **Study notes:** Decode op list to verify whether this shard is pre-depthwise (expansion) or post-skip projection in block 7.

### `026.tflite`
- **Purpose:** Large depthwise-focused shard for `blocks_7`.
- **Important symbols/config:** `blocks_7/Relu6_1`, `blocks_7/tpu_batch_normalization_1/FusedBatchNormV3`, `blocks_7/depthwise_conv2d/depthwise`, links to `blocks_8/depthwise_conv2d/depthwise`.
- **Dependencies:** DepthwiseConv2D path support, BN-fused support, Relu6.
- **Integration role:** Exercises depthwise stage behavior and inter-block depthwise continuity.
- **Risks:** Depthwise op support gaps in delegates are common; naming overlap with adjacent shards can hide boundary bugs.
- **Study notes:** Correlate with `027.tflite` to separate depthwise stage from pointwise projection stage in block 7.

### `027.tflite`
- **Purpose:** Large shard around `blocks_7` projection/output (`conv2d_1`) and `tpu_batch_normalization_2`.
- **Important symbols/config:** `blocks_7/tpu_batch_normalization_2/FusedBatchNormV3`, `blocks_7/conv2d_1/Conv2D(1)`, plus context strings for `blocks_7` depthwise + `Relu6_1`.
- **Dependencies:** Pointwise Conv2D + BN-fused path; custom postprocess block present.
- **Integration role:** Complements `026` by covering the post-depthwise projection/output side of block 7.
- **Risks:** Alias names (`Conv2D`/`Conv2D1`) can break scripted operator matching.
- **Study notes:** Treat `026` + `027` as a pair when debugging block-7 regressions.

### `028.tflite`
- **Purpose:** Small residual/add checkpoint for later backbone stage.
- **Important symbols/config:** `efficientnet-lite0/blocks_7/Add`, `efficientnet-lite0/blocks_6/Add`, and references to `blocks_7 ... tpu_batch_normalization_2 ... conv2d_1`.
- **Dependencies:** Add kernel and surrounding tensor compatibility; includes `TFLite_Detection_PostProcess`.
- **Integration role:** Verifies skip-path merge behavior after block 7.
- **Risks:** Small shard may pass while full-path fails if tensor quant params differ upstream/downstream.
- **Study notes:** Useful as a quick isolate test before running larger block-7/8 shards.

### `029.tflite`
- **Purpose:** Large shard centered on `blocks_8` conv path.
- **Important symbols/config:** `blocks_8/Relu6`, `blocks_8/tpu_batch_normalization/FusedBatchNormV3`, `blocks_8/conv2d/Conv2D`, `blocks_8/depthwise_conv2d/depthwise`.
- **Dependencies:** Conv2D + BN-fused + Relu6 + depthwise interop in the same stage family.
- **Integration role:** Main compute coverage for block-8 entry/expansion branch.
- **Risks:** Dense constants and long op chain make failure localization harder without decoded op indices.
- **Study notes:** Use alongside `030` to cover both block-8 expansion and projection/depthwise continuation.

### `030.tflite`
- **Purpose:** Large shard for block-8 depthwise/projection continuation.
- **Important symbols/config:** `blocks_8/Relu6_1`, `blocks_8/tpu_batch_normalization_1/FusedBatchNormV3`, `blocks_8/depthwise_conv2d/depthwise`, and grouped string with `blocks_8/tpu_batch_normalization_1 ... depthwise`.
- **Dependencies:** Depthwise + BN-fused + activation support; `TFLite_Detection_PostProcess` metadata block included.
- **Integration role:** Completes block-8 operator coverage after `029` by targeting depthwise/output-side path.
- **Risks:** Very large opaque binary; easy to miss subtle op-version drift across runtimes/delegates.
- **Study notes:** For deterministic debugging, decode to JSON and record op order + tensor quant params for `029/030` together.

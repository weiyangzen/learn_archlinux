### `078.tflite`
- **Purpose:** Test slice around MobileDet backbone transition from `C5_1_Conv2d_4_1x1_128` into `C5_2_Conv2d_3_3x3_s2_256`, ending in detection postprocess wiring.
- **Important symbols/config:** `Relu6`, `Conv2D_Fold_bias`, `weights_quant/FakeQuantWithMinMaxVars`, `TFLite_Detection_PostProcess`, `TOCO Converted`, `TFL3`.
- **Dependencies/integration:** Depends on quantized TFLite kernels plus custom detection postprocess op; integrates as a feature-map producer stage for SSD heads.
- **Risks/study notes:** Custom op availability and quant params are the main compatibility risks; use Netron/flatc to confirm tensor scales and exact op ordering.

### `079.tflite`
- **Purpose:** Depthwise branch test for `C5_2_Conv2d_4_3x3_s2_256_depthwise` with linkage back to `C5_1_Conv2d_4_1x1_128`.
- **Important symbols/config:** `depthwise_Fold_bias`, `weights_quant/FakeQuantWithMinMaxVars`, `Relu6`, `TFLite_Detection_PostProcess`.
- **Dependencies/integration:** Requires depthwise conv + quantized activation support; acts as a backbone-to-head boundary checkpoint.
- **Risks/study notes:** Depthwise kernel mapping is a likely delegate edge case; verify per-channel quant handling.

### `080.tflite`
- **Purpose:** Combined standard+depthwise `C5_2_Conv2d_4_3x3_s2_256` path validation.
- **Important symbols/config:** `Conv2D_Fold_bias`, `weights_quant/FakeQuantWithMinMaxVars`, depthwise `Relu6`, postprocess custom op.
- **Dependencies/integration:** Exercises both Conv2D and depthwise Conv2D kernels before detection postprocess.
- **Risks/study notes:** Good file for checking operator partitioning consistency between regular/depthwise conv.

### `081.tflite`
- **Purpose:** Transition test from `C5_1_Conv2d_5_1x1_64` toward `C5_2_Conv2d_4_3x3_s2_256`.
- **Important symbols/config:** `C5_1_...1x1_64/Relu6`, `Conv2D_Fold_bias`, `weights_quant/FakeQuantWithMinMaxVars`.
- **Dependencies/integration:** Quantized conv stack feeding SSD pipeline with postprocess attached.
- **Risks/study notes:** Narrow-channel stage (`64`) can expose quant precision/regression issues.

### `082.tflite`
- **Purpose:** Depthwise test at `C5_2_Conv2d_5_3x3_s2_128_depthwise`.
- **Important symbols/config:** `depthwise_Fold_bias`, `weights_quant/FakeQuantWithMinMaxVars`, preceding `C5_1_...1x1_64/Relu6`.
- **Dependencies/integration:** Backbone depthwise block used before predictor heads.
- **Risks/study notes:** Check stride-2 depthwise behavior and boundary padding handling on target NPU.

### `083.tflite`
- **Purpose:** Non-depthwise companion for `C5_2_Conv2d_5_3x3_s2_128`, with linked depthwise activation.
- **Important symbols/config:** `Conv2D_Fold_bias`, `weights_quant/FakeQuantWithMinMaxVars`, depthwise/regular `Relu6`.
- **Dependencies/integration:** Validates mixed conv variants in same stage before detection heads.
- **Risks/study notes:** Useful for comparing output drift between regular and depthwise implementations.

### `084.tflite`
- **Purpose:** Box head test: `BoxPredictor_0/BoxEncodingPredictor_depthwise` plus feature input `IBN_5/add`.
- **Important symbols/config:** `depthwise_Fold_bias`, `weights_quant/FakeQuantWithMinMaxVars`, `Relu6`, `IBN_5/add`.
- **Dependencies/integration:** First box-prediction branch for SSD-style multi-scale detection.
- **Risks/study notes:** Misalignment between IBN feature tensor layout and depthwise kernel expectations is a key risk.

### `085.tflite`
- **Purpose:** Class head test: `BoxPredictor_0/ClassPredictor_depthwise` on same `IBN_5/add` feature source.
- **Important symbols/config:** `ClassPredictor_depthwise/Relu6`, `depthwise_Fold_bias`, quant fake-quant weights.
- **Dependencies/integration:** Paired classification branch for predictor level 0.
- **Risks/study notes:** Keep box/class branch quantization consistent; mismatch can break postprocess scoring quality.

### `086.tflite`
- **Purpose:** Box head level 1: `BoxPredictor_1/BoxEncodingPredictor_depthwise` with `IBN_10/Conv_1/add_fold`.
- **Important symbols/config:** Depthwise bias fold, fake-quant weights, `Relu6`, folded add source tensor.
- **Dependencies/integration:** Multi-scale predictor stage after deeper feature fusion.
- **Risks/study notes:** `_add_fold` naming suggests fusion assumptions; delegate fusion differences can change numerics.

### `087.tflite`
- **Purpose:** Class head level 1: `BoxPredictor_1/ClassPredictor_depthwise` on `IBN_10/Conv_1/add_fold`.
- **Important symbols/config:** Depthwise class predictor tensors + quantized weights.
- **Dependencies/integration:** Complements file 086 for class logits at same scale.
- **Risks/study notes:** Validate that class and box heads consume identical feature-map geometry.

### `088.tflite`
- **Purpose:** Box head level 2 with source from `C5_2_Conv2d_2_3x3_s2_512`.
- **Important symbols/config:** `BoxPredictor_2/BoxEncodingPredictor_depthwise/*`, `C5_2_...512/Relu6`.
- **Dependencies/integration:** Higher-channel feature map branch in SSD pyramid.
- **Risks/study notes:** Larger channel depth (`512`) can stress memory layout and tiling limits.

### `089.tflite`
- **Purpose:** Class head level 2 paired with file 088.
- **Important symbols/config:** `BoxPredictor_2/ClassPredictor_depthwise/*`, same `C5_2_...512` source.
- **Dependencies/integration:** Class logits branch at predictor scale 2.
- **Risks/study notes:** Cross-check output tensor order expected by `TFLite_Detection_PostProcess`.

### `090.tflite`
- **Purpose:** Box head level 3 from `C5_2_Conv2d_3_3x3_s2_256`.
- **Important symbols/config:** `BoxPredictor_3/BoxEncodingPredictor_depthwise/*`, `Relu6`.
- **Dependencies/integration:** Mid-scale SSD anchor branch.
- **Risks/study notes:** Stride/anchor coupling errors here usually manifest as shifted boxes.

### `091.tflite`
- **Purpose:** Class head level 3 paired with file 090.
- **Important symbols/config:** `BoxPredictor_3/ClassPredictor_depthwise/*`, quantized depthwise weights.
- **Dependencies/integration:** Provides class predictions for predictor scale 3.
- **Risks/study notes:** Ensure per-level class tensor shapes remain postprocess-compatible.

### `092.tflite`
- **Purpose:** Box head level 4 from `C5_2_Conv2d_4_3x3_s2_256`.
- **Important symbols/config:** `BoxPredictor_4/BoxEncodingPredictor_depthwise/*`.
- **Dependencies/integration:** Another SSD feature level feeding box deltas.
- **Risks/study notes:** Similar numeric path to level 3; useful for A/B regression across adjacent scales.

### `093.tflite`
- **Purpose:** Class head level 4 paired with file 092.
- **Important symbols/config:** `BoxPredictor_4/ClassPredictor_depthwise/*`, quantized constants.
- **Dependencies/integration:** Class branch at same feature level as file 092.
- **Risks/study notes:** Watch for silent channel-order bugs in depthwise class predictor kernels.

### `094.tflite`
- **Purpose:** Box head level 5 from `C5_2_Conv2d_5_3x3_s2_128`.
- **Important symbols/config:** `BoxPredictor_5/BoxEncodingPredictor_depthwise/*`, `C5_2_...128/Relu6`.
- **Dependencies/integration:** Fine/coarse final pyramid box-encoding branch.
- **Risks/study notes:** Lower channel count can magnify quant clipping effects.

### `095.tflite`
- **Purpose:** Class head level 5 paired with file 094.
- **Important symbols/config:** `BoxPredictor_5/ClassPredictor_depthwise/*`.
- **Dependencies/integration:** Final class-logit branch before postprocess merge.
- **Risks/study notes:** Confirm consistency with level-5 box tensor ordering.

### `096.tflite`
- **Purpose:** Non-depthwise box head op test (`BoxEncodingPredictor/Conv2D_bias` + `BiasAdd`) feeding depthwise stage output.
- **Important symbols/config:** `BoxPredictor_0/BoxEncodingPredictor/BiasAdd`, `Conv2D_bias`, fake-quant weights, downstream `..._depthwise/Relu6`.
- **Dependencies/integration:** Isolates regular Conv2D predictor piece inside level-0 box branch.
- **Risks/study notes:** Good for debugging fused Conv2D+BiasAdd correctness independently of full head.

### `097.tflite`
- **Purpose:** Reshape micro-test for level-0 box branch (`BoxPredictor_0/Reshape`) plus `BoxEncodingPredictor/BiasAdd`.
- **Important symbols/config:** `Reshape`, `Reshape/shape`, `BiasAdd`, `TFLite_Detection_PostProcess`.
- **Dependencies/integration:** Verifies tensor layout conversion expected before postprocess inputs.
- **Risks/study notes:** Wrong reshape semantics can pass kernel tests but fail final decode/NMS.

### `098.tflite`
- **Purpose:** Non-depthwise class head op test (`ClassPredictor/Conv2D_bias` + `BiasAdd`) tied to depthwise class stage.
- **Important symbols/config:** `BoxPredictor_0/ClassPredictor/BiasAdd`, `Conv2D_bias`, fake-quant weights, `...ClassPredictor_depthwise/Relu6`.
- **Dependencies/integration:** Isolates regular class Conv2D path for predictor 0.
- **Risks/study notes:** Class bias/scale errors directly affect confidence ranking in postprocess.

### `099.tflite`
- **Purpose:** Reshape micro-test for level-0 class branch (`Reshape_1`) with `ClassPredictor/BiasAdd`.
- **Important symbols/config:** `BoxPredictor_0/Reshape_1`, `Reshape_1/shape`, `ClassPredictor/BiasAdd`.
- **Dependencies/integration:** Checks class tensor flatten/reorder before postprocess.
- **Risks/study notes:** Shape tensor mismatch is a common source of postprocess input incompatibility.

### `100.tflite`
- **Purpose:** Non-depthwise box head op test for predictor level 1 (`BoxPredictor_1/BoxEncodingPredictor/*`).
- **Important symbols/config:** `Conv2D_bias`, `BiasAdd`, fake-quant weights, downstream `..._depthwise/Relu6`.
- **Dependencies/integration:** Same pattern as file 096 but for predictor 1 tensors.
- **Risks/study notes:** Cross-level consistency checks (0 vs 1) are useful for detecting scale-specific regressions.

### `101.tflite`
- **Purpose:** Reshape micro-test for level-1 box branch (`BoxPredictor_1/Reshape`) with `BoxEncodingPredictor/BiasAdd`.
- **Important symbols/config:** `Reshape`, `Reshape/shape`, `BiasAdd`, postprocess op retained.
- **Dependencies/integration:** Validates predictor-1 tensor formatting into detection head contract.
- **Risks/study notes:** Compare reshape metadata with file 097 to ensure per-level shape expectations are explicit and stable.

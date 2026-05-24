## `043.tflite`
- **Purpose:** Quantized TFLite micro-model for MobileNetV2 `expanded_conv_12/expand` path, likely used to validate one stage in Mesa teflon model tests.
- **Important symbols/configuration:** `TFL3`, `TOCO Converted.`, op names like `MobilenetV2/expanded_conv_12/expand/Relu6`, `Conv2D_Fold_bias`, `weights_quant/FakeQuantWithMinMaxVars`, plus upstream input marker `MobilenetV2/expanded_conv_11/add`.
- **Dependencies:** TFLite FlatBuffer reader + quantized Conv2D/Relu6 execution support in the teflon test stack.
- **Integration role:** Serves as a checkpoint model bridging block 11 output (`add`) into block 12 expand conv.
- **Risks:** Binary-only artifact (hard to diff/review), quantization scale/min-max coupling is fragile, and silent breakage is possible if kernels or tensor layout assumptions change.
- **Study notes:** Use `strings`, `flatc --raw-binary`, or Netron to verify tensor shapes/scales and confirm exact operator ordering.

## `044.tflite`
- **Purpose:** Quantized test model for MobileNetV2 `expanded_conv_12/depthwise` segment.
- **Important symbols/configuration:** `MobilenetV2/expanded_conv_12/depthwise/Relu6`, `depthwise_Fold_bias`, `depthwise/weights_quant/FakeQuantWithMinMaxVars`, and trailing `expanded_conv_12/expand/Relu6` marker.
- **Dependencies:** Quantized DepthwiseConv2D + Relu6 kernel path in TFLite-compatible runtime used by Mesa teflon tests.
- **Integration role:** Focuses on depthwise stage behavior in block 12, likely chained after expand.
- **Risks:** Depthwise kernel edge cases (channel multiplier/layout) and quant param mismatch can cause subtle accuracy drift.
- **Study notes:** Validate per-channel quantization fields and depthwise tensor metadata against neighboring block files (`043`, `045`).

## `045.tflite`
- **Purpose:** Quantized test model for `expanded_conv_12/project` stage and residual preparation.
- **Important symbols/configuration:** `project/add_fold`, `project/Conv2D_Fold_bias`, `project/weights_quant/FakeQuantWithMinMaxVars`, plus `expanded_conv_12/depthwise/Relu6`.
- **Dependencies:** Quantized Conv2D (projection) + Add handling + folded bias support.
- **Integration role:** Represents the projection/output side of block 12, likely feeding later residual/add paths.
- **Risks:** `add_fold` indicates graph folding/optimization assumptions; backend differences can diverge numerically.
- **Study notes:** Compare with `046.tflite` (add-focused) to understand where residual combine is isolated vs fused.

## `046.tflite`
- **Purpose:** Minimal add-path model connecting block outputs.
- **Important symbols/configuration:** Contains mostly `MobilenetV2/expanded_conv_12/add`, `expanded_conv_11/add`, and `expanded_conv_12/project/add_fold`; much smaller than neighboring files.
- **Dependencies:** Quantized Add op correctness (scale/zero-point alignment across two inputs).
- **Integration role:** Likely a focused regression artifact for residual addition compatibility between adjacent blocks.
- **Risks:** Add quantization rescale bugs are common and may only appear on specific zero-point combinations.
- **Study notes:** Good candidate for fast sanity tests since graph is small and operator scope is narrow.

## `047.tflite`
- **Purpose:** Quantized model for MobileNetV2 `expanded_conv_13/expand` stage.
- **Important symbols/configuration:** `expanded_conv_13/expand/Relu6`, `Conv2D_Fold_bias`, `weights_quant/FakeQuantWithMinMaxVars`, and dependency input `expanded_conv_12/add`; large embedded weight blob.
- **Dependencies:** Quantized Conv2D + Relu6 kernels, FlatBuffer parsing, and stable handling of large constant buffers.
- **Integration role:** Starts next block (13) using output of block 12 residual add.
- **Risks:** Large binary constants increase repo weight and make corruption/rebase issues harder to detect; quantized weight interpretation must remain consistent.
- **Study notes:** Track this file alongside `048.tflite` to validate block-13 expand→depthwise progression.

## `048.tflite`
- **Purpose:** Quantized depthwise-stage model for block 13, plus expand marker.
- **Important symbols/configuration:** `expanded_conv_13/depthwise/Relu6`, `depthwise_Fold_bias`, `depthwise/weights_quant/FakeQuantWithMinMaxVars`, and `expanded_conv_13/expand/Relu6`.
- **Dependencies:** Quantized DepthwiseConv2D support and correct per-tensor/per-channel quant metadata consumption.
- **Integration role:** Covers mid-block 13 execution after expand; complements `047.tflite` and likely precedes project/add files not shown here.
- **Risks:** Spatial/channel metadata mistakes in depthwise ops can pass parsing but fail numerically.
- **Study notes:** Confirm tensor dimension hints and channel counts with FlatBuffer schema tools; correlate outputs against reference TFLite interpreter for regression baselines.

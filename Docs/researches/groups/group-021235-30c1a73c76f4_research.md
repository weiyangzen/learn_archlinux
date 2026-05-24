### `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/efficientdet/034.tflite`
- **Purpose**: Large TFLite (`TFL3`) EfficientDet test artifact, likely covering a real backbone slice plus detection head/postprocess path.
- **Important symbols / config seen in dump**:
  - `MLIR Converted.`, `main`
  - `efficientnet-lite0/blocks_9/conv2d_1/Conv2D`
  - `efficientnet-lite0/blocks_9/tpu_batch_normalization_2/FusedBatchNormV3`
  - `efficientnet-lite0/blocks_10/conv2d_1/Conv2D`
  - `TFLite_Detection_PostProcess`
- **Dependencies**:
  - TFLite FlatBuffer parser/runtime.
  - Custom op registration for `TFLite_Detection_PostProcess`.
  - Kernel support for Conv2D + fused BN-style patterns used by EfficientNet-Lite blocks.
- **Integration role**: High-coverage binary fixture for Mesa Gallium `teflon` model tests; likely validates import/lowering/execution on realistic quantized data.
- **Risks**:
  - Binary opacity (hard to review diffs).
  - Custom postprocess op can become a portability/runtime failure point.
  - Quantized weights/activations are sensitive to backend numeric differences.
- **Study notes**:
  - Run FlatBuffer schema decode (`flatc`) or Netron to extract exact op list/tensor dtypes.
  - Verify whether this file is expected to execute full postprocess or only compile/lower.

---

### `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/efficientdet/035.tflite`
- **Purpose**: Much smaller EfficientDet fixture; likely a focused/reduced testcase around block transitions and residual/add behavior.
- **Important symbols / config seen**:
  - `MLIR Converted.`, `main`
  - `efficientnet-lite0/blocks_9/Add`
  - `efficientnet-lite0/blocks_8/.../FusedBatchNormV3`
  - `efficientnet-lite0/blocks_10/conv2d_1/Conv2D`
  - `TFLite_Detection_PostProcess`
- **Dependencies**:
  - Same TFLite runtime + custom postprocess op dependency chain.
  - Support for Add + Conv/Bn-related nodes.
- **Integration role**: Fast smoke/regression input in the same EfficientDet family, likely used to isolate a narrower pattern than 034/036/037.
- **Risks**:
  - Small fixture may hide issues only present in larger tensor layouts.
  - Still carries custom postprocess dependency.
- **Study notes**:
  - Good candidate for quick bisect test.
  - Compare node/tensor graph against 034 to identify what was minimized.

---

### `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/efficientdet/036.tflite`
- **Purpose**: Large EfficientDet fixture emphasizing block-10 Conv/BN/Relu6 pathway (and related branch references), with full detection postprocess symbol present.
- **Important symbols / config seen**:
  - `MLIR Converted.`, `main`
  - `efficientnet-lite0/blocks_10/Relu6`
  - `efficientnet-lite0/blocks_10/tpu_batch_normalization/FusedBatchNormV3`
  - `efficientnet-lite0/blocks_10/conv2d/Conv2D`
  - `efficientnet-lite0/blocks_9/Add` (also present)
  - `TFLite_Detection_PostProcess`
- **Dependencies**:
  - TFLite runtime with EfficientNet-style Conv/BN/Relu support.
  - Custom postprocess op path.
- **Integration role**: Broad regression coverage for backend handling of larger quantized operator chains and tensor buffers.
- **Risks**:
  - Large embedded buffers increase repo churn and review difficulty.
  - Potential backend divergence on fused/quantized math.
- **Study notes**:
  - Decode and diff against 037 to map “Conv2D branch vs depthwise branch” coverage split.

---

### `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/efficientdet/037.tflite`
- **Purpose**: Large EfficientDet fixture centered on block-10 **depthwise** path (`Relu6_1` / `tpu_batch_normalization_1` / `depthwise_conv2d`), plus detection postprocess symbol.
- **Important symbols / config seen**:
  - `MLIR Converted.`, `main`
  - `efficientnet-lite0/blocks_10/Relu6_1`
  - `efficientnet-lite0/blocks_10/tpu_batch_normalization_1/FusedBatchNormV3`
  - `efficientnet-lite0/blocks_10/depthwise_conv2d/depthwise`
  - `efficientnet-lite0/blocks_11/depthwise_conv2d/depthwise`
  - `TFLite_Detection_PostProcess`
- **Dependencies**:
  - TFLite runtime + depthwise-conv kernel support.
  - Custom `TFLite_Detection_PostProcess` support.
- **Integration role**: Complements 036 by stressing depthwise-conv-heavy branch behavior in the same model family.
- **Risks**:
  - Depthwise kernels are often backend-specific hot spots (layout/quantization edge cases).
  - Same binary-review and custom-op portability concerns.
- **Study notes**:
  - Prioritize side-by-side operator/tensor metadata extraction with 036 for backend coverage mapping.
  - Confirm whether test harness expects exact numeric outputs or only successful compilation/execution.

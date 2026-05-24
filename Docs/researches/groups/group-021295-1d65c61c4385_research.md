### `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/mobilenetv2/054.tflite`

- **Purpose**: Binary TensorFlow Lite fixture (`TFL3`, `TOCO Converted.`) for a MobileNetV2 subgraph around `expanded_conv_15/expand`, likely used to validate backend import/execution for quantized expand-conv behavior.
- **Important symbols/configuration visible in blob**:
  - `MobilenetV2/expanded_conv_15/expand/Relu6`
  - `MobilenetV2/expanded_conv_15/expand/Conv2D_Fold_bias`
  - `MobilenetV2/expanded_conv_15/expand/weights_quant/FakeQuantWithMinMaxVars`
  - `MobilenetV2/expanded_conv_14/add`
  - Indicates folded bias + fake-quantized weights + ReLU6 activation in this stage.
- **Dependencies**:
  - TFLite FlatBuffer model loader/schema.
  - Runtime kernels for quantized `Conv2D` and `Relu6` (and likely `Add` link from prior block).
  - Mesa Gallium `teflon` test harness that consumes `.tflite` fixtures.
- **Integration role**:
  - Serves as a static regression input for teflon target tests.
  - Likely covers expand branch semantics in `expanded_conv_15`, especially quantized path correctness.
- **Risks**:
  - Opaque binary fixture; hard to review in diffs and easy to silently corrupt.
  - Legacy `TOCO` conversion path may lock in older op/version behavior.
  - Quantized correctness depends on exact scale/zero-point handling; backend mismatches can pass shape checks but fail numerically.
- **Study notes**:
  - Decode with Netron or TFLite analyzer to confirm op versions, tensor dtypes, scales, and fused activation flags.
  - Compare against `055.tflite` to map block progression (`expand` vs `depthwise`) within the same MobileNetV2 stage.

---

### `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/mobilenetv2/055.tflite`

- **Purpose**: Companion TFLite fixture for MobileNetV2 `expanded_conv_15/depthwise` path; appears focused on quantized depthwise convolution + activation.
- **Important symbols/configuration visible in blob**:
  - `MobilenetV2/expanded_conv_15/depthwise/Relu6`
  - `MobilenetV2/expanded_conv_15/depthwise/depthwise_Fold_bias`
  - `MobilenetV2/expanded_conv_15/depthwise/weights_quant/FakeQuantWithMinMaxVars`
  - Also contains `MobilenetV2/expanded_conv_15/expand/Relu6` reference, suggesting pipeline continuity.
- **Dependencies**:
  - TFLite runtime support for quantized `DepthwiseConv2D` + `Relu6`.
  - FlatBuffer parser and teflon-side execution/verification utilities.
- **Integration role**:
  - Extends test coverage from expand-conv to depthwise-conv in the same MBV2 bottleneck block.
  - Useful for backend kernels where depthwise implementation is separate/high-risk from standard conv.
- **Risks**:
  - Depthwise quantization behavior is often backend-specific; per-channel/per-tensor handling errors are common.
  - Binary-only artifact limits maintainability and traceability without external visualization tools.
- **Study notes**:
  - Validate whether weights use per-channel quantization and which op version is encoded.
  - Pairwise-run with `054.tflite` to isolate failures: expand stage vs depthwise stage in `expanded_conv_15`.

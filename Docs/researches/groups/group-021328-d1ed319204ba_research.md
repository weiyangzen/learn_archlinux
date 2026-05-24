## `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/ssdmobilenetv2/058.tflite`

- **Purpose**: Binary TFLite test model artifact for SSD MobileNetV2 path in Gallium `teflon` tests. Header `TFL3` and trailer string `MLIR Converted.` indicate a FlatBuffer TFLite model produced by MLIR conversion.
- **Important symbols/config**:
  - Node/tensor name strings include `FeatureExtractor/MobilenetV2/expanded_conv_15/expand/...`.
  - Quantization/folding traces: `FakeQuantWithMinMaxVars`, `BatchNorm_Fold/bias`, `Conv2D_Fold`.
  - Contains `TFLite_Detection_PostProcess` (custom postprocess op block present).
- **Dependencies**:
  - TFLite FlatBuffer schema/runtime.
  - Ops implied by names: `Conv2D`, `Relu6`, folded BN/quantized weights.
  - Custom op implementation for `TFLite_Detection_PostProcess`.
- **Integration role**: Likely a fixed regression/conformance input for teflon backend tests around expanded-conv + detection-postprocess compatibility.
- **Risks**:
  - Opaque binary; difficult to review in code diffs.
  - Custom postprocess op can fail on runtimes/delegates lacking support.
  - Model provenance/versioning not visible from blob alone.
- **Study notes**:
  - Open with Netron or `flatc` + TFLite schema to extract operator list, tensor shapes, quant params.
  - Correlate named ops with teflon test expectations (pass/fail criteria, delegated op coverage).

## `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/ssdmobilenetv2/059.tflite`

- **Purpose**: Another TFLite SSD MobileNetV2 test artifact (`TFL3`, `MLIR Converted.`), adjacent to `058` and likely used for variant coverage.
- **Important symbols/config**:
  - Includes `expanded_conv_15/depthwise/...` names (`depthwise_Fold`, `BatchNorm_Fold/bias`, `Relu6`) and also `expanded_conv_15/expand/...`.
  - Quantization marker strings again include `weights_quant/FakeQuantWithMinMaxVars`.
  - `TFLite_Detection_PostProcess` is present.
- **Dependencies**:
  - Same TFLite runtime/FlatBuffer requirements.
  - Additional reliance on depthwise-convolution path support (`DepthwiseConv2D`-style kernels, folded quantized params).
  - Custom detection postprocess op support.
- **Integration role**: Likely complements `058` by stressing depthwise branch behavior in SSD MobileNetV2 while retaining detection postprocess stage.
- **Risks**:
  - Same binary opacity/reviewability issue.
  - Backend differences in depthwise quantized kernel support may cause flaky cross-platform outcomes.
  - Large blob assets increase repo weight and can mask accidental corruption.
- **Study notes**:
  - Diff `058` vs `059` at FlatBuffer op/tensor level (not raw bytes) to identify exact coverage delta.
  - Validate which ops are delegated vs CPU fallback in teflon tests to ensure intended backend coverage.

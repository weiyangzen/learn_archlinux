### FILE: `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/mobilenetv2/058.tflite`
- **Purpose**: Appears to be a quantized TFLite fixture for the `expanded_conv_16/expand` part of MobileNetV2, with an input dependency on `expanded_conv_15/add`.
- **Important symbols/config**: `TFL3` header, `TOCO Converted.` marker, and embedded op/tensor names:
  - `MobilenetV2/expanded_conv_16/expand/Relu6`
  - `MobilenetV2/expanded_conv_16/expand/Conv2D_Fold_bias`
  - `MobilenetV2/expanded_conv_16/expand/weights_quant/FakeQuantWithMinMaxVars`
  - `MobilenetV2/expanded_conv_15/add`
- **Dependencies**: TensorFlow Lite FlatBuffer loader/runtime; Mesa `teflon` Gallium test harness that consumes `.tflite` assets by path.
- **Integration role**: Likely validates backend handling of an expand (1x1) conv + activation in a late MobileNetV2 bottleneck block.
- **Risks**: Binary-only artifact (hard to review/diff), converter is legacy (`TOCO`), quantized weights are opaque and sensitive to accidental regeneration.
- **Study notes**: Confirm exact tensor shapes/op order with `flatc` or Netron; this file is weight-heavy and best treated as a frozen golden input.

### FILE: `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/mobilenetv2/059.tflite`
- **Purpose**: Appears to target the `expanded_conv_16/depthwise` stage of MobileNetV2.
- **Important symbols/config**: `TFL3`, `TOCO Converted.`, and names:
  - `MobilenetV2/expanded_conv_16/depthwise/Relu6`
  - `MobilenetV2/expanded_conv_16/depthwise/depthwise_Fold_bias`
  - `MobilenetV2/expanded_conv_16/depthwise/weights_quant/FakeQuantWithMinMaxVars`
  - `MobilenetV2/expanded_conv_16/expand/Relu6` (likely upstream tensor linkage)
- **Dependencies**: Same TFLite runtime/parsing path and Mesa teflon test infrastructure.
- **Integration role**: Complements `058.tflite` by isolating the depthwise leg of the same bottleneck block.
- **Risks**: Same binary opacity and quantization fragility; cross-file stage coupling means shape/name drift can silently break tests.
- **Study notes**: Compare op/tensor interface between `058` and `059` to verify expand→depthwise handoff coverage.

### FILE: `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/mobilenetv2/062.tflite`
- **Purpose**: Very small fixture around MobileNetV2 head transition into logits.
- **Important symbols/config**:
  - `MobilenetV2/Logits/AvgPool`
  - `MobilenetV2/Conv_1/Relu6`
  - `TFL3`, `TOCO Converted.`
- **Dependencies**: TFLite interpreter support for pooling/activation ops; teflon model test runner.
- **Integration role**: Likely exercises the feature-head reduction path (post-feature conv activation into global pooling).
- **Risks**: Minimal symbol surface makes semantic intent easy to misread without shape metadata.
- **Study notes**: Verify whether this represents a standalone 2-op graph or a sliced subgraph feeding later logits tests.

### FILE: `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/mobilenetv2/064.tflite`
- **Purpose**: Final logits/output-side fixture.
- **Important symbols/config**:
  - `output`
  - `MobilenetV2/Logits/Squeeze_shape`
  - `MobilenetV2/Logits/Conv2d_1c_1x1/BiasAdd`
  - `TFL3`, `TOCO Converted.`
- **Dependencies**: TFLite ops for conv+bias and shape/squeeze handling; teflon backend output validation.
- **Integration role**: Likely validates final classifier head tensor shaping and named output emission.
- **Risks**: Output naming/shape constant (`Squeeze_shape`) changes can break downstream expectations even if numerics still run.
- **Study notes**: Check exact output tensor rank/dtype in Netron/FlatBuffer dump to confirm expected contract for test assertions.

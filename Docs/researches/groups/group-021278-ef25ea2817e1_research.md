## `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/mobiledet/052.tflite`

- **Purpose**: TFLite FlatBuffer (`TFL3`, `TOCO Converted`) test model artifact for MobileDet/EdgeTPU-style graph pieces, likely used to exercise teflon model ingestion/execution paths.
- **Important symbols/config**:
  - `FeatureExtractor/MobileDetEdgeTPU/IBN_5/Conv_1/add_fold`
  - `.../Conv2D_Fold_bias`
  - `.../weights_quant/FakeQuantWithMinMaxVars`
  - `.../SeparableConv2d/Relu6`
  - `TFLite_Detection_PostProcess`
- **Dependencies**: TFLite FlatBuffer parser + kernels for Conv/SeparableConv/Relu6 and a resolver for custom op `TFLite_Detection_PostProcess`.
- **Integration role**: Covers quantized conv + separable conv + detection postprocess in one asset; useful as a broader operator-chain regression target.
- **Risks**:
  - Custom op support mismatch (`TFLite_Detection_PostProcess`) can fail load/runtime.
  - Legacy TOCO conversion may differ from newer converter behavior.
  - Binary-only artifact is hard to diff/review.
- **Study notes**: Good candidate for validating quantized path handling (`FakeQuantWithMinMaxVars`) and folded-bias tensor import.

## `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/mobiledet/053.tflite`

- **Purpose**: Smaller TFLite MobileDet fragment focused on add/fused outputs plus postprocess.
- **Important symbols/config**:
  - `FeatureExtractor/MobileDetEdgeTPU/IBN_5/add`
  - `FeatureExtractor/MobileDetEdgeTPU/IBN_4/add`
  - `.../IBN_5/Conv_1/add_fold`
  - `TFLite_Detection_PostProcess`
- **Dependencies**: TFLite interpreter path for elementwise add + postprocess custom op.
- **Integration role**: Lightweight regression sample to test add-node naming/lookup and downstream postprocess integration with less weight payload.
- **Risks**:
  - If test harness assumes only built-in ops, this file still needs custom postprocess registration.
  - Very compact model may not catch conv/depthwise kernel regressions.
- **Study notes**: Useful for fast smoke tests around graph wiring and postprocess output contracts.

## `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/mobiledet/054.tflite`

- **Purpose**: TFLite model variant centered on `IBN_6/Conv` quantized conv path plus cross-stage add and postprocess.
- **Important symbols/config**:
  - `FeatureExtractor/MobileDetEdgeTPU/IBN_6/Conv/Relu6`
  - `.../Conv2D_Fold_bias`
  - `.../weights_quant/FakeQuantWithMinMaxVars`
  - `FeatureExtractor/MobileDetEdgeTPU/IBN_5/add`
  - `TFLite_Detection_PostProcess`
- **Dependencies**: Quantized Conv2D + Relu6 + add support; custom postprocess op.
- **Integration role**: Expands coverage from IBN_5 to IBN_6 block naming and folded conv weight ingestion.
- **Risks**:
  - Quantization scale/zero-point interpretation errors can silently skew outputs.
  - Mixed block references (`IBN_6` and `IBN_5`) can expose brittle node-selection logic.
- **Study notes**: Good for checking operator mapping keyed by tensor/node names, not just op type.

## `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/mobiledet/055.tflite`

- **Purpose**: Larger TFLite variant emphasizing `IBN_6` separable conv + conv sequence with quantized tensors and detection postprocess.
- **Important symbols/config**:
  - `FeatureExtractor/MobileDetEdgeTPU/IBN_6/SeparableConv2d/Relu6`
  - `.../SeparableConv2d/depthwise_Fold_bias`
  - `.../SeparableConv2d/weights_quant/FakeQuantWithMinMaxVars`
  - `FeatureExtractor/MobileDetEdgeTPU/IBN_6/Conv/Relu6`
  - `TFLite_Detection_PostProcess`
- **Dependencies**: Depthwise/separable conv kernel support, quantized weight handling, Relu6, custom postprocess op.
- **Integration role**: Stronger coverage for depthwise branch import/execution (often a distinct backend path) before detection heads.
- **Risks**:
  - Depthwise-specific layout/stride assumptions are common failure points.
  - Large binary payload increases repo bloat and complicates provenance tracking.
- **Study notes**: Prioritize this file when validating separable/depthwise lowering and folded-bias correctness end-to-end.

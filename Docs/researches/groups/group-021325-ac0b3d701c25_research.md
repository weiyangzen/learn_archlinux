### FILE: `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/ssdmobilenetv2/050.tflite`

- **Purpose**
  - Large SSD MobileNetV2 test fixture (`159,920` bytes) in TFLite flatbuffer format (`TFL3` + `MLIR Converted.` marker).
  - Appears to exercise detection graph paths including feature extractor, class predictor, and postprocess.

- **Important symbols / configuration**
  - `TFLite_Detection_PostProcess` (custom detection postprocessing op path).
  - `FeatureExtractor/MobilenetV2/expanded_conv_13/...` (expand/depthwise folded conv + batchnorm bias paths).
  - `BoxPredictor_0/ClassPredictor/...`
  - Quantization/folding hints in names:
    - `weights_quant/FakeQuantWithMinMaxVars`
    - `BatchNorm_Fold`
    - `add_fold`
  - Contains both `biases` and `biases1` class predictor bias tensors.

- **Dependencies**
  - TFLite runtime/flatbuffer model loader.
  - Detection postprocess support (`TFLite_Detection_PostProcess`).
  - Mesa teflon test harness model execution path.

- **Integration role**
  - Auto-discovered by `test_teflon.cpp` recursive `.tflite` scan under `TEFLON_TEST_DATA/models`.
  - Participates as one parameterized model test case (`ssdmobilenetv2_050` style naming via directory+stem).

- **Risks**
  - Binary fixture is opaque and difficult to diff/review semantically.
  - Postprocess custom op availability is a hard runtime dependency.
  - Quantized/folded naming suggests sensitivity to numeric tolerance and delegate/kernel behavior.

- **Study notes**
  - Best treated as a mid/large subgraph fixture for SSD MobileNetV2 detection path validation.
  - Compare with `052.tflite` for additional depthwise-stage coverage and `051.tflite` for minimal control-case behavior.

---

### FILE: `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/ssdmobilenetv2/051.tflite`

- **Purpose**
  - Very small SSD MobileNetV2-derived fixture (`992` bytes), likely a minimal subgraph/unit graph.
  - Includes postprocess symbol while carrying little tensor payload.

- **Important symbols / configuration**
  - `BoxPredictor_0/Reshape_1`
  - `BoxPredictor_0/Reshape_1/shape`
  - `BoxPredictor_0/ClassPredictor/act_quant/FakeQuantWithMinMaxVars`
  - `BoxPredictor_0/ClassPredictor/BiasAdd;.../Conv2D;.../biases1`
  - `TFLite_Detection_PostProcess`
  - `MLIR Converted.` marker.

- **Dependencies**
  - Same TFLite + detection postprocess runtime stack as other SSD fixtures.
  - Quantization-aware activation path implied by `act_quant/FakeQuantWithMinMaxVars`.

- **Integration role**
  - Auto-picked by teflon model test enumeration as an independent test case.
  - Likely acts as a tiny/fast sanity fixture around predictor reshape+quantized class predictor + postprocess presence.

- **Risks**
  - Small models may overfit test expectations and miss integration behavior seen in larger shards.
  - If postprocess/custom op registration changes, even this minimal fixture can fail early.

- **Study notes**
  - Useful as a quick regression detector for shape/reshape + quant metadata handling.
  - Pair with `050`/`052` to separate “graph wiring correctness” from “large weight/data path” issues.

---

### FILE: `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/ssdmobilenetv2/052.tflite`

- **Purpose**
  - Medium SSD MobileNetV2 fixture (`9,264` bytes) with clear depthwise/expand stage symbols and substantial embedded tensor bytes.
  - Sits between tiny control fixture (`051`) and larger graph/data fixture (`050`).

- **Important symbols / configuration**
  - `FeatureExtractor/MobilenetV2/expanded_conv_13/depthwise/...`
  - `FeatureExtractor/MobilenetV2/expanded_conv_13/expand/...`
  - `.../depthwise/weights_quant/FakeQuantWithMinMaxVars`
  - `.../BatchNorm_Fold/bias`
  - `TFLite_Detection_PostProcess`
  - `MLIR Converted.` marker.
  - Contains long non-text payload consistent with quantized/packed tensor data.

- **Dependencies**
  - TFLite model loader + quantized op execution support.
  - Detection postprocess custom op path.
  - Delegate/kernel support for folded depthwise+expand conv patterns.

- **Integration role**
  - Auto-discovered model fixture in teflon test suite.
  - Likely targets specific expanded_conv_13 depthwise/expand folded-quant execution behavior.

- **Risks**
  - Folded+quantized depthwise patterns are common delegate divergence points.
  - Binary payload changes are hard to audit without flatbuffer decode tools.

- **Study notes**
  - Good candidate for focused debugging when failures cluster around depthwise conv or folded BN handling.
  - Compare symbol overlap with `050` to identify whether failures are stage-specific vs broader SSD pipeline issues.

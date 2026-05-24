### `080.tflite`
- **Purpose:** Large quantized SSD MobileNetV2 fixture centered on late **FeatureExtractor** conv blocks, likely for runtime/kernel validation with realistic weight payloads.
- **Important symbols/config:** `TFL3`, `MLIR Converted.`, `main`, `TFLite_Detection_PostProcess`, and layer names under `FeatureExtractor/MobilenetV2/layer_19_1_Conv2d_3_1x1_128` plus `layer_19_2_Conv2d_2_3x3_s2_512` (`Conv2D_Fold`, `BatchNorm_Fold/bias`, `weights_quant/FakeQuantWithMinMaxVars`, `Relu6`, `add_fold`).
- **Dependencies:** TFLite FlatBuffer loader, quantized Conv2D path, fused/folded BN handling, custom detection-postprocess op.
- **Integration role:** Serves as a heavyweight test model in `gallium/targets/teflon/tests/models/ssdmobilenetv2` for inference correctness/perf behavior on quantized detection networks.
- **Risks:** Binary corruption risk if edited as text; custom op availability mismatch; silent regressions if op versions or quant params drift.
- **Study notes:** Use FlatBuffer tooling (`flatc`, Netron) to confirm tensor shapes/scales and custom-op options; this file contains substantial raw tensor data.

### `082.tflite`
- **Purpose:** Quantized detection-head fixture for **BoxEncodingPredictor** and adjacent feature-extractor stage.
- **Important symbols/config:** `BoxPredictor_3/BoxEncodingPredictor/{Conv2D,BiasAdd,biases,biases1,weights_quant/FakeQuantWithMinMaxVars}` and `FeatureExtractor/...layer_19_2_Conv2d_3_3x3_s2_256` + `..._4_3x3_s2_256`; includes `TFLite_Detection_PostProcess`.
- **Dependencies:** Same TFLite quantized conv stack + detection postprocess custom op.
- **Integration role:** Likely isolates box-regression branch behavior while keeping enough backbone context to run postprocess.
- **Risks:** If tests assume exact tensor naming/order, regenerated models can break harnesses without code changes.
- **Study notes:** Compare against `085/086/087` to separate box-encoding vs class-prediction fixtures.

### `083.tflite`
- **Purpose:** Small fixture focused on reshape/activation-quant path of box-encoding head.
- **Important symbols/config:** `BoxPredictor_3/Reshape`, `BoxPredictor_3/BoxEncodingPredictor/act_quant/FakeQuantWithMinMaxVars`, `BoxPredictor_0/Reshape/shape`, and `TFLite_Detection_PostProcess`.
- **Dependencies:** Reshape handling + quantized activation metadata + custom postprocess op registration.
- **Integration role:** Lightweight sanity fixture for graph plumbing (reshape/shape tensors) rather than heavy weight execution.
- **Risks:** Shape-constant mismatch is a common failure mode; small fixtures can pass while larger weight-backed cases fail.
- **Study notes:** Good candidate for quick parser/op-coverage checks.

### `084.tflite`
- **Purpose:** Another minimal reshape/act-quant fixture, variant of `083`.
- **Important symbols/config:** `BoxPredictor_3/Reshape`, `.../act_quant/FakeQuantWithMinMaxVars` and `...FakeQuantWithMinMaxVars1`, plus detection postprocess.
- **Dependencies:** Same as `083`; requires handling of similarly named quant nodes (`...` and `...1`).
- **Integration role:** Likely validates naming/constant-variant robustness in minimal graphs.
- **Risks:** Duplicate-like symbol variants can expose fragile string-based matching in test harnesses.
- **Study notes:** Diff with `083` to see exactly what node/constant variation is being exercised.

### `085.tflite`
- **Purpose:** Large quantized fixture for **ClassPredictor** branch (classification logits side) with substantial tensor payload.
- **Important symbols/config:** `BoxPredictor_3/ClassPredictor/{Conv2D,BiasAdd,biases,biases1,weights_quant/FakeQuantWithMinMaxVars}` plus `FeatureExtractor/...layer_19_2_Conv2d_3_3x3_s2_256` and `..._4_3x3_s2_256`; includes `TFLite_Detection_PostProcess`.
- **Dependencies:** Quantized conv kernels, bias handling, fake-quant metadata interpretation, detection postprocess custom op.
- **Integration role:** Complements box-encoding fixtures by stressing class-head path with realistic data volume.
- **Risks:** Large binary fixtures increase repo weight and can mask small semantic drift; hard to review without tooling.
- **Study notes:** Pair with `082` to compare class vs box head coverage.

### `086.tflite`
- **Purpose:** Small class-head reshape fixture.
- **Important symbols/config:** `BoxPredictor_3/Reshape_1`, `BoxPredictor_3/ClassPredictor/act_quant/FakeQuantWithMinMaxVars`, `BoxPredictor_0/Reshape_1/shape`, `ClassPredictor/BiasAdd`, plus detection postprocess; snippet also shows feature-extractor symbols (`layer_19_1_Conv2d_4_1x1_128`, `layer_19_2_Conv2d_3_3x3_s2_256`).
- **Dependencies:** Reshape + quantized metadata + Conv2D/bias + custom postprocess.
- **Integration role:** Fast regression target for class-head tensor-shape wiring.
- **Risks:** Mixed presence of lightweight and backbone symbols can complicate assumptions about “minimal” scope.
- **Study notes:** Useful for checking `_Reshape_1` path specifically (distinct from box-encoding reshape fixtures).

### `087.tflite`
- **Purpose:** Minimal variant of class-head reshape quant fixture.
- **Important symbols/config:** `Reshape_1`, `ClassPredictor/act_quant/FakeQuantWithMinMaxVars` and `...Vars1`, plus `TFLite_Detection_PostProcess`.
- **Dependencies:** Same as `086`; variant tests for node-name duplication/versioned suffixes.
- **Integration role:** Likely catches parser/runtime issues tied to similarly named quant nodes.
- **Risks:** Easy to treat as duplicate and remove, but may guard a specific edge case.
- **Study notes:** Diff directly with `086` for exact graph delta.

### `088.tflite`
- **Purpose:** Large quantized feature/backbone fixture with heavy tensor payload (comparable to `080/085`), including layer-19 conv blocks.
- **Important symbols/config:** `FeatureExtractor/MobilenetV2/layer_19_1_Conv2d_4_1x1_128/...` (`Relu6`, `add_fold`, `Conv2D_Fold`, `BatchNorm_Fold/bias`, `weights_quant/FakeQuantWithMinMaxVars`) and `layer_19_2_Conv2d_3_3x3_s2_256` chain; includes `TFLite_Detection_PostProcess`.
- **Dependencies:** Quantized inference path + folded conv/bn support + postprocess custom op.
- **Integration role:** Provides realistic numeric stress for the `_4_1x1_128` branch and downstream detection path.
- **Risks:** Very large binary; brittle if tests depend on exact byte identity; hard to audit without model introspection tools.
- **Study notes:** Compare against `080` to map `_3_1x1_128` vs `_4_1x1_128` coverage and ensure both branches are represented.

### [062.tflite](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/targets/teflon/tests/models/ssdmobilenetv2/062.tflite)
- **Purpose:** Quantized SSD MobileNetV2 fragment centered on `expanded_conv_16/expand` (plus nearby `expanded_conv_15/add` activation data).
- **Important symbols/config:** `TFL3`, `MLIR Converted.`, `main`, `FeatureExtractor/MobilenetV2/expanded_conv_16/expand/*`, `Conv2D_Fold`, `BatchNorm_Fold/bias`, `weights_quant/FakeQuantWithMinMaxVars`, `TFLite_Detection_PostProcess`.
- **Dependencies:** TFLite FlatBuffer runtime, quantized conv kernels, custom detection postprocess op.
- **Integration role:** Serves as a backend test artifact for folded Conv+BN+ReLU6 path in SSD feature extractor.
- **Risks/study notes:** Binary-only visibility; verify exact tensor shapes/scales with a FlatBuffer inspector (`schema.fbs` + `flatc`/Netron) before relying on precision assumptions.

### [063.tflite](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/targets/teflon/tests/models/ssdmobilenetv2/063.tflite)
- **Purpose:** Variant focused on `expanded_conv_16/depthwise` path, with both depthwise and expand-related folded symbols present.
- **Important symbols/config:** `expanded_conv_16/depthwise/Relu6`, `depthwise_Fold`, `depthwise/BatchNorm_Fold/bias`, `depthwise/weights_quant/FakeQuantWithMinMaxVars`, plus `expanded_conv_16/expand/*`.
- **Dependencies:** Quantized depthwise-conv support, folded BN handling, TFLite detection postprocess.
- **Integration role:** Complements `062` to cover depthwise stage behavior in same block.
- **Risks/study notes:** Mixed symbol set suggests partial/intermediate graph extraction; confirm producer/consumer edge order from full operator table.

### [066.tflite](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/targets/teflon/tests/models/ssdmobilenetv2/066.tflite)
- **Purpose:** Box regression head slice (`BoxPredictor_1/BoxEncodingPredictor`) with upstream `FeatureExtractor/MobilenetV2/Conv_1`.
- **Important symbols/config:** `BoxEncodingPredictor/BiasAdd`, `.../Conv2D`, `biases1`, `weights_quant/FakeQuantWithMinMaxVars`, `FeatureExtractor/MobilenetV2/Conv_1/*`.
- **Dependencies:** Quantized Conv2D path for predictor heads, folded feature-extractor ops, postprocess custom op.
- **Integration role:** Exercises handoff between feature extractor output and a box-encoding predictor branch.
- **Risks/study notes:** Multiple predictor/folded names in one blob can hide exact tensor ownership; map tensor indices before debugging kernel mismatches.

### [067.tflite](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/targets/teflon/tests/models/ssdmobilenetv2/067.tflite)
- **Purpose:** Small reshape-focused artifact for `BoxPredictor_1` box-encoding output formatting.
- **Important symbols/config:** `BoxPredictor_1/Reshape`, `BoxPredictor_0/Reshape/shape`, `.../act_quant/FakeQuantWithMinMaxVars`, plus `BoxEncodingPredictor/BiasAdd`.
- **Dependencies:** Reshape op semantics, quant activation range metadata, postprocess custom op.
- **Integration role:** Likely validates tensor layout conversion before concatenation/postprocess.
- **Risks/study notes:** Tiny model likely omits broader context; shape constants are critical and should be checked explicitly.

### [068.tflite](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/targets/teflon/tests/models/ssdmobilenetv2/068.tflite)
- **Purpose:** Another minimal reshape/activation-quant variant for `BoxPredictor_1`.
- **Important symbols/config:** `BoxPredictor_1/Reshape`, `FakeQuantWithMinMaxVars` and `FakeQuantWithMinMaxVars1`.
- **Dependencies:** Same as `067`, with emphasis on alternate quantized activation tensor variant.
- **Integration role:** Differential test case for near-identical graph with slight quant node naming/data differences.
- **Risks/study notes:** Suffix `1` usually means cloned/fused node during conversion; confirm min/max values differ, not just names.

### [070.tflite](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/targets/teflon/tests/models/ssdmobilenetv2/070.tflite)
- **Purpose:** Class prediction branch reshape for `BoxPredictor_1` (`Reshape_1` + `ClassPredictor`).
- **Important symbols/config:** `BoxPredictor_1/Reshape_1`, `ClassPredictor/act_quant/FakeQuantWithMinMaxVars`, `ClassPredictor/BiasAdd`, shape tensor for predictor 0.
- **Dependencies:** Quantized class-head Conv/Bias path, reshape correctness, postprocess op.
- **Integration role:** Mirrors box-encoding tests but for logits/class channels.
- **Risks/study notes:** Class tensor channel count sensitivity is high; verify shape constant aligns with class count expected by postprocess.

### [071.tflite](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/targets/teflon/tests/models/ssdmobilenetv2/071.tflite)
- **Purpose:** Variant of class-reshape artifact with `FakeQuantWithMinMaxVars1`.
- **Important symbols/config:** `Reshape_1`, `ClassPredictor/act_quant/FakeQuantWithMinMaxVars1` and non-`1` counterpart.
- **Dependencies:** Same as `070`, likely alternate quant parameters.
- **Integration role:** Pairwise comparison case against `070`.
- **Risks/study notes:** If backend caches kernels by op-name pattern, `...Vars1` variants can expose naming/caching bugs.

### [074.tflite](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/targets/teflon/tests/models/ssdmobilenetv2/074.tflite)
- **Purpose:** Large weight-heavy artifact for `BoxPredictor_2/BoxEncodingPredictor` plus deeper feature layer (`layer_19_2_Conv2d_2_3x3_s2_512`).
- **Important symbols/config:** `BoxPredictor_2/.../Conv2D`, `biases/biases1`, `weights_quant/FakeQuantWithMinMaxVars`, `FeatureExtractor/.../3x3_s2_512/*`.
- **Dependencies:** Quantized conv kernels with large constant tensors, folded BN, postprocess custom op.
- **Integration role:** Stress case for predictor-2 branch and deeper feature-map stage.
- **Risks/study notes:** Very large embedded data and unusual ASCII-like payload indicate dense constant blobs; inspect tensor dtypes/scales to avoid misreading them as text/compression artifacts.

### [075.tflite](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/targets/teflon/tests/models/ssdmobilenetv2/075.tflite)
- **Purpose:** Small box-encoding reshape artifact for `BoxPredictor_2`.
- **Important symbols/config:** `BoxPredictor_2/Reshape`, `BoxPredictor_0/Reshape/shape`, `BoxEncodingPredictor/act_quant/FakeQuantWithMinMaxVars`, `BiasAdd`.
- **Dependencies:** Reshape + quantized activation path.
- **Integration role:** Predictor-2 counterpart of `067`.
- **Risks/study notes:** Shape tensor reuse from predictor 0 appears intentional; verify this sharing is safe in backend import code.

### [076.tflite](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/targets/teflon/tests/models/ssdmobilenetv2/076.tflite)
- **Purpose:** Predictor-2 reshape quantization variant (`FakeQuant...` + `FakeQuant...1`).
- **Important symbols/config:** `BoxPredictor_2/Reshape`, both FakeQuant name variants.
- **Dependencies:** Same reshape/quant runtime path.
- **Integration role:** Pairwise differential against `075`.
- **Risks/study notes:** Keep this pair in regression runs; tiny variant models are useful for isolating quant-range propagation bugs.

### [078.tflite](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/targets/teflon/tests/models/ssdmobilenetv2/078.tflite)
- **Purpose:** Predictor-2 class-head reshape artifact (`Reshape_1` + `ClassPredictor`).
- **Important symbols/config:** `BoxPredictor_2/Reshape_1`, `ClassPredictor/act_quant/FakeQuantWithMinMaxVars`, `ClassPredictor/BiasAdd`, predictor-0 shape tensor.
- **Dependencies:** Quantized class head, reshape, postprocess.
- **Integration role:** Predictor-2 counterpart of `070`.
- **Risks/study notes:** Verify class-channel layout and anchor ordering stay consistent across predictor index changes.

### [079.tflite](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/targets/teflon/tests/models/ssdmobilenetv2/079.tflite)
- **Purpose:** Predictor-2 class-head quant variant using `FakeQuantWithMinMaxVars1`.
- **Important symbols/config:** `Reshape_1`, `ClassPredictor/act_quant/FakeQuantWithMinMaxVars1` plus non-`1` node.
- **Dependencies:** Same as `078`.
- **Integration role:** Differential pair for class predictor quantization on predictor 2.
- **Risks/study notes:** Good candidate for A/B backend validation (same graph shape, slightly different quant metadata).

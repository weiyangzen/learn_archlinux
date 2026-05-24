### `020.tflite`
- **Purpose:** MobileDet EdgeTPU TFLite fixture centered on `FusedConv_6/Conv` plus upstream residual input from `FusedConv_5/add`.
- **Important symbols/config:** `TFL3`, `TOCO Converted.`, `FeatureExtractor/MobileDetEdgeTPU/FusedConv_6/Conv/Relu6`, `.../Conv2D_Fold_bias`, `.../weights_quant/FakeQuantWithMinMaxVars`, `TFLite_Detection_PostProcess`.
- **Dependencies:** TFLite FlatBuffer runtime, quantized conv kernels, and registered `TFLite_Detection_PostProcess` custom op.
- **Integration role:** Exercises fused-conv + quant params + detection-postprocess path in teflon model loading/execution tests.
- **Risks/study notes:** Binary-only fixture (no human-readable graph metadata here); strongly coupled to custom-op availability and exact quantization semantics.

### `021.tflite`
- **Purpose:** Variant focused on `FusedConv_6/Conv_1` branch (`add_fold`) while retaining `FusedConv_6/Conv/Relu6`.
- **Important symbols/config:** `.../FusedConv_6/Conv_1/add_fold`, `.../Conv_1/Conv2D_Fold_bias`, `.../Conv_1/weights_quant/FakeQuantWithMinMaxVars`, `TFLite_Detection_PostProcess`.
- **Dependencies:** Same TFLite + quantized op stack; `Conv_1` path support is explicitly exercised.
- **Integration role:** Complements `020` by covering alternate branch naming/layout for the same stage.
- **Risks/study notes:** Easy to misread as duplicate of `020`; branch-specific tensor names are the key differentiator.

### `022.tflite`
- **Purpose:** Compact fixture emphasizing additive junctions (`FusedConv_6/add`, `FusedConv_5/add`, `FusedConv_6/Conv_1/add_fold`) and postprocess.
- **Important symbols/config:** Minimal symbol set; still `TFL3` + `TOCO Converted.` + `TFLite_Detection_PostProcess`.
- **Dependencies:** TFLite interpreter and postprocess op; fewer embedded weight blobs than large variants.
- **Integration role:** Likely lightweight smoke/regression case for graph plumbing around add/folded-add nodes.
- **Risks/study notes:** Sparse internal detail makes debugging numerical mismatches harder; useful mainly for connectivity/operator coverage.

### `023.tflite`
- **Purpose:** Progressed stage fixture centered on `FusedConv_7/Conv` with upstream `FusedConv_6/add`.
- **Important symbols/config:** `.../FusedConv_7/Conv/Relu6`, `.../Conv2D_Fold_bias`, `.../weights_quant/FakeQuantWithMinMaxVars`, `.../FusedConv_6/add`.
- **Dependencies:** Quantized conv support and detection postprocess custom op.
- **Integration role:** Extends fused-conv coverage one block deeper than `020/021`.
- **Risks/study notes:** Similar structure to earlier files, so accidental file substitution can go unnoticed without tensor-name checks.

### `024.tflite`
- **Purpose:** `FusedConv_7/Conv_1` branch variant (parallel to `021` but for stage 7).
- **Important symbols/config:** `.../FusedConv_7/Conv_1/add_fold`, `.../Conv_1/Conv2D_Fold_bias`, `.../Conv_1/weights_quant/FakeQuantWithMinMaxVars`, `.../FusedConv_7/Conv/Relu6`.
- **Dependencies:** Same TFLite quantized path + custom detection op.
- **Integration role:** Branch-specific coverage for stage-7 conv layout.
- **Risks/study notes:** High naming similarity across files; test harnesses should assert exact expected tensor/operator strings.

### `025.tflite`
- **Purpose:** Compact stage-7 add-path fixture (`FusedConv_7/add`, `FusedConv_6/add`, `FusedConv_7/Conv_1/add_fold`).
- **Important symbols/config:** Minimal structure + `TFLite_Detection_PostProcess`.
- **Dependencies:** TFLite graph execution and postprocess custom op.
- **Integration role:** Lightweight regression target for residual/add linkage around stage 7.
- **Risks/study notes:** Reduced payload is good for fast tests but weak for deep kernel validation.

### `026.tflite`
- **Purpose:** Transition fixture from fused-conv stack into `IBN/Conv`.
- **Important symbols/config:** `.../IBN/Conv/Relu6`, `.../IBN/Conv/Conv2D_Fold_bias`, `.../IBN/Conv/weights_quant/FakeQuantWithMinMaxVars`, upstream `.../FusedConv_7/add`.
- **Dependencies:** Quantized conv kernels, TFLite runtime, detection postprocess custom op.
- **Integration role:** Covers boundary between `FusedConv_*` and `IBN` blocks.
- **Risks/study notes:** Boundary-stage fixtures are good at surfacing tensor-shape/order mismatches in backend importers.

### `027.tflite`
- **Purpose:** IBN separable-conv fixture (depthwise path) with prior `IBN/Conv`.
- **Important symbols/config:** `.../IBN/SeparableConv2d/Relu6`, `.../depthwise_Fold_bias`, `.../weights_quant/FakeQuantWithMinMaxVars`, plus `.../IBN/Conv/Relu6`.
- **Dependencies:** Depthwise/separable quantized kernels + custom detection postprocess.
- **Integration role:** Adds separable-conv operator coverage (not just standard conv) for teflon tests.
- **Risks/study notes:** Depthwise quantization and channel-layout handling are common backend failure points.

### `028.tflite`
- **Purpose:** IBN `Conv_1` branch fixture after separable-conv stage.
- **Important symbols/config:** `.../IBN/Conv_1/add_fold`, `.../IBN/Conv_1/Conv2D_Fold_bias`, `.../IBN/Conv_1/weights_quant/FakeQuantWithMinMaxVars`, upstream `.../IBN/SeparableConv2d/Relu6`.
- **Dependencies:** TFLite quantized conv support; detection postprocess custom op.
- **Integration role:** Branch coverage for IBN-stage pointwise/folded-add path.
- **Risks/study notes:** Naming overlap with non-IBN `Conv_1` fixtures can confuse automated fixture selection if matching is too loose.

### `029.tflite`
- **Purpose:** Next block transition into `IBN_1/Conv`, fed by `IBN/Conv_1/add_fold`.
- **Important symbols/config:** `.../IBN_1/Conv/Relu6`, `.../IBN_1/Conv/Conv2D_Fold_bias`, `.../IBN_1/Conv/weights_quant/FakeQuantWithMinMaxVars`, `.../IBN/Conv_1/add_fold`.
- **Dependencies:** Quantized conv kernels and postprocess custom op.
- **Integration role:** Verifies stage-to-stage handoff from `IBN` to `IBN_1`.
- **Risks/study notes:** Large embedded parameter payloads make diffs noisy; rely on extracted operator/tensor signatures for review.

### `030.tflite`
- **Purpose:** `IBN_1` separable-conv fixture (depthwise branch) paired with `IBN_1/Conv/Relu6`.
- **Important symbols/config:** `.../IBN_1/SeparableConv2d/Relu6`, `.../depthwise_Fold_bias`, `.../weights_quant/FakeQuantWithMinMaxVars`, plus `.../IBN_1/Conv/Relu6`.
- **Dependencies:** Quantized depthwise/separable support + `TFLite_Detection_PostProcess`.
- **Integration role:** Extends separable-conv validation into the next IBN stage; likely part of progressive layer-by-layer coverage.
- **Risks/study notes:** Custom postprocess + quantized depthwise together make runtime compatibility sensitive (op registration + kernel implementation parity).

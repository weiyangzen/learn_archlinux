### `114.tflite`
- **Purpose:** Serialized TFLite subgraph fragment for **MobileDet BoxPredictor_4 class head**, including learned class conv weights/bias and post-processing hook.
- **Important symbols/config:** `TFL3`, `TOCO Converted.`, `BoxPredictor_4/ClassPredictor/BiasAdd`, `.../Conv2D_bias`, `.../weights_quant/FakeQuantWithMinMaxVars`, `..._depthwise/Relu6`, `TFLite_Detection_PostProcess`.
- **Dependencies:** TFLite FlatBuffer interpreter + resolver support for `TFLite_Detection_PostProcess` (custom op path in many runtimes).
- **Integration role:** Supplies one detection scale’s class logits path (predictor 4) in the full multiscale detector pipeline.
- **Risks:** Opaque binary constants; quantized weight metadata must match kernel expectations; missing custom op registration breaks inference.
- **Study notes:** This is one of the “heavy” files (large embedded tensors), likely used to validate quantized class-head execution.

### `115.tflite`
- **Purpose:** Compact graph variant around **BoxPredictor_4 reshape/class output wiring**.
- **Important symbols/config:** `BoxPredictor_4/Reshape_1`, `BoxPredictor_4/Reshape_1/shape`, `BoxPredictor_4/ClassPredictor/BiasAdd`, `TFLite_Detection_PostProcess`.
- **Dependencies:** Same TFLite runtime/custom postprocess op support.
- **Integration role:** Structural test for shape handling and handoff from class-head tensor to detection postprocess.
- **Risks:** Shape tensor mismatch can silently corrupt score layout.
- **Study notes:** Good file to inspect graph topology without large parameter noise.

### `116.tflite`
- **Purpose:** Serialized fragment for **BoxPredictor_5 box-encoding head** (location regression branch).
- **Important symbols/config:** `BoxPredictor_5/BoxEncodingPredictor/BiasAdd`, `.../Conv2D_bias`, `.../weights_quant/FakeQuantWithMinMaxVars`, `..._depthwise/Relu6`, `TFLite_Detection_PostProcess`.
- **Dependencies:** Quantized conv/depthwise kernels + postprocess op.
- **Integration role:** Provides box coordinate deltas for predictor level 5.
- **Risks:** Quantization scale/zero-point inconsistencies can degrade localization even if graph executes.
- **Study notes:** Another tensor-heavy artifact; complements class-head files by covering box regression.

### `117.tflite`
- **Purpose:** Compact wiring graph for **BoxPredictor_5 reshape/box-encoding output path**.
- **Important symbols/config:** `BoxPredictor_5/Reshape`, `.../Reshape/shape`, `BoxPredictor_5/BoxEncodingPredictor/BiasAdd`, `TFLite_Detection_PostProcess`.
- **Dependencies:** TFLite reshape + postprocess support.
- **Integration role:** Verifies tensor layout conversion before postprocess.
- **Risks:** Wrong reshape dimensions propagate invalid box decoding.
- **Study notes:** Structural companion to `116.tflite`.

### `118.tflite`
- **Purpose:** **Multiscale box tensor aggregation** graph.
- **Important symbols/config:** `BoxPredictor_0/Reshape` … `BoxPredictor_5/Reshape`, `concat`, `TFLite_Detection_PostProcess`.
- **Dependencies:** Concat semantics across all predictor levels must align.
- **Integration role:** Merges per-level box predictions into unified tensor for postprocess.
- **Risks:** Any per-level shape drift breaks concat; ordering bugs change anchor alignment.
- **Study notes:** Key integration point between per-head outputs and final detection decode.

### `119.tflite`
- **Purpose:** Small adaptor graph for **squeeze + concat** prior to postprocess.
- **Important symbols/config:** `Squeeze`, `Squeeze_shape`, `concat`, `TFLite_Detection_PostProcess`.
- **Dependencies:** Correct squeeze axis assumptions.
- **Integration role:** Removes singleton dimensions and re-packs tensors for downstream decode.
- **Risks:** Axis misconfiguration can change semantic dimensions (batch/box/class confusion).
- **Study notes:** Useful for validating runtime handling of rank changes.

### `120.tflite`
- **Purpose:** Serialized fragment for **BoxPredictor_5 class head** with embedded quantized parameters.
- **Important symbols/config:** `BoxPredictor_5/ClassPredictor/BiasAdd`, `.../Conv2D_bias`, `.../weights_quant/FakeQuantWithMinMaxVars`, `..._depthwise/Relu6`, `TFLite_Detection_PostProcess`.
- **Dependencies:** Quantized class conv kernels + custom postprocess op.
- **Integration role:** Provides class logits at predictor level 5.
- **Risks:** Large opaque parameter block; any converter/runtime mismatch on fake-quant conventions can skew scores.
- **Study notes:** Class-head analogue of `116.tflite` at another branch.

### `121.tflite`
- **Purpose:** Compact graph for **BoxPredictor_5 class reshape path**.
- **Important symbols/config:** `BoxPredictor_5/Reshape_1`, `.../shape`, `BoxPredictor_5/ClassPredictor/BiasAdd`, `TFLite_Detection_PostProcess`.
- **Dependencies:** Reshape correctness + postprocess op.
- **Integration role:** Connects class-head output to global detection tensor format.
- **Risks:** Mis-shaped class tensor can corrupt class-count interpretation.
- **Study notes:** Structural companion to `120.tflite`.

### `122.tflite`
- **Purpose:** **Multiscale class tensor aggregation** graph (reshape_1 variants).
- **Important symbols/config:** `BoxPredictor_0/Reshape_1` … `BoxPredictor_5/Reshape_1`, `concat_1`, `TFLite_Detection_PostProcess`.
- **Dependencies:** Consistent class channel dimensions across all predictors.
- **Integration role:** Combines per-level class outputs for final decode/NMS.
- **Risks:** Predictor ordering or class-dim mismatch causes class-anchor misalignment.
- **Study notes:** Class-side counterpart to `118.tflite`.

### `123.tflite`
- **Purpose:** Minimal postprocess-front graph for **score conversion + concat_1**.
- **Important symbols/config:** `convert_scores`, `concat_1`, `TFLite_Detection_PostProcess`.
- **Dependencies:** Runtime support for whatever op `convert_scores` maps to in this FlatBuffer.
- **Integration role:** Last-stage score normalization/reformat before detection postprocess.
- **Risks:** If `convert_scores` precision/scale differs from training assumptions, confidence calibration shifts.
- **Study notes:** Best candidate for isolating score-path behavior in tests due to tiny graph surface.

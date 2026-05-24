## `090.tflite`
- **Purpose:** Box-encoding head slice for SSD MobileNetV2 (regression path), with embedded quantized params.
- **Important symbols/config:** `BoxPredictor_4/BoxEncodingPredictor/*`, `BoxPredictor_5/BoxEncodingPredictor/*`, `FeatureExtractor/MobilenetV2/layer_19_2_Conv2d_4_3x3_s2_256/*`, `TFLite_Detection_PostProcess`, `MLIR Converted.`, `TFL3`.
- **Dependencies:** TFLite FlatBuffer runtime + custom detection postprocess op.
- **Integration role:** Produces/feeds encoded box predictions from late feature map stage into postprocess.
- **Risks:** Opaque binary diffing; custom op availability required; quantized constants tightly coupled to expected scales.
- **Study notes:** Inspect in Netron / `tflite_model_analyzer` to confirm tensor I/O and anchor alignment.

## `091.tflite`
- **Purpose:** Small reshape/activation-quant test fragment for box encoding.
- **Important symbols/config:** `BoxPredictor_4/Reshape`, `.../act_quant/FakeQuantWithMinMaxVars`, `BoxPredictor_0/Reshape/shape`, `BoxPredictor_4/BoxEncodingPredictor/BiasAdd`.
- **Dependencies:** TFLite ops (`RESHAPE`) + detection postprocess.
- **Integration role:** Validates reshape path before concatenation/postprocess.
- **Risks:** Shape constant mismatch can silently corrupt decode.
- **Study notes:** Compare with `092.tflite` (`FakeQuant...Vars1`) to track quantization variant behavior.

## `092.tflite`
- **Purpose:** Variant of box reshape quant path (dual fake-quant naming observed).
- **Important symbols/config:** `FakeQuantWithMinMaxVars` and `FakeQuantWithMinMaxVars1` on `BoxPredictor_4/Reshape`.
- **Dependencies:** Same as `091`.
- **Integration role:** Likely alternate calibration/version of same reshape stage.
- **Risks:** Minor naming/version drift may hide semantic quant differences.
- **Study notes:** Diff operator metadata (not raw bytes) against `091`.

## `093.tflite`
- **Purpose:** Large class-predictor weight blob + associated conv/bias for detection classes.
- **Important symbols/config:** `BoxPredictor_4/ClassPredictor/*`, `BoxPredictor_5/ClassPredictor/*`, `weights_quant/FakeQuantWithMinMaxVars`, plus `layer_19_2_Conv2d_4_3x3_s2_256`.
- **Dependencies:** TFLite conv kernels + detection postprocess.
- **Integration role:** Classification branch counterpart to box-encoding branch.
- **Risks:** Very large embedded constants; difficult provenance/review.
- **Study notes:** Map to channel/class count in Netron to ensure head dimensions match label set.

## `094.tflite`
- **Purpose:** Compact reshape fragment for class predictor (`Reshape_1` path).
- **Important symbols/config:** `BoxPredictor_4/Reshape_1`, `ClassPredictor/act_quant/FakeQuantWithMinMaxVars`, `BoxPredictor_0/Reshape_1/shape`.
- **Dependencies:** TFLite reshape + postprocess op.
- **Integration role:** Prepares class logits layout.
- **Risks:** Incorrect reshape axis/order causes class misalignment.
- **Study notes:** Pair with `095.tflite` to inspect quant variant effect.

## `095.tflite`
- **Purpose:** Variant of `094` with `FakeQuantWithMinMaxVars1`.
- **Important symbols/config:** `BoxPredictor_4/Reshape_1; ...FakeQuantWithMinMaxVars1`.
- **Dependencies:** Same as `094`.
- **Integration role:** Alternate quantized class-reshape path.
- **Risks:** Calibration mismatch between `Vars`/`Vars1` versions.
- **Study notes:** Verify output tensor metadata equality except quant params.

## `096.tflite`
- **Purpose:** Backbone feature-extractor slice with quantized conv/bn-fold artifacts.
- **Important symbols/config:** `layer_19_1_Conv2d_5_1x1_64/*`, `layer_19_2_Conv2d_4_3x3_s2_256/*`, `Conv2D_Fold`, `BatchNorm_Fold/bias`, `weights_quant/FakeQuantWithMinMaxVars`.
- **Dependencies:** TFLite conv kernels; downstream detection heads/postprocess.
- **Integration role:** Supplies late-stage feature map activations to predictor heads.
- **Risks:** Folded BN + quant weights are brittle to retraining/export changes.
- **Study notes:** Confirm this file’s tensors are consumed by head files (`090`, `093`).

## `097.tflite`
- **Purpose:** Another large feature-extractor quantized block (different layer index variant).
- **Important symbols/config:** `layer_19_2_Conv2d_5_3x3_s2_128/*` and `layer_19_1_Conv2d_5_1x1_64/*`.
- **Dependencies:** Same TFLite conv/quant stack.
- **Integration role:** Provides alternate feature scale feeding predictors.
- **Risks:** Layer-index confusion (`..._4_...256` vs `..._5_...128`) can break multi-scale SSD wiring.
- **Study notes:** Build a predictor-to-feature-map mapping table across files `096–100`.

## `098.tflite`
- **Purpose:** BoxPredictor_5 box-encoding conv/bias weights + feature slice reference.
- **Important symbols/config:** `BoxPredictor_5/BoxEncodingPredictor/*`, `weights_quant/FakeQuantWithMinMaxVars`, and `layer_19_2_Conv2d_5_3x3_s2_128/*`.
- **Dependencies:** TFLite conv + postprocess op.
- **Integration role:** Regression head for predictor level 5.
- **Risks:** Predictor-specific constants can be swapped accidentally with nearby levels.
- **Study notes:** Cross-check with `099/100` reshape outputs for same predictor id (`5`).

## `099.tflite`
- **Purpose:** Small reshape stage for `BoxPredictor_5` box-encoding activations.
- **Important symbols/config:** `BoxPredictor_5/Reshape`, `...act_quant/FakeQuantWithMinMaxVars`, `BoxPredictor_0/Reshape/shape`.
- **Dependencies:** TFLite reshape + postprocess.
- **Integration role:** Layout conversion before global concat.
- **Risks:** Shared shape constants may mask predictor-specific layout needs.
- **Study notes:** Compare with `100` (`Vars1`) and with `101` concat inputs.

## `100.tflite`
- **Purpose:** Quantization variant of `099`.
- **Important symbols/config:** `BoxPredictor_5/Reshape; ...FakeQuantWithMinMaxVars1` and base `...Vars`.
- **Dependencies:** Same as `099`.
- **Integration role:** Alternate/paired calibration path for predictor-5 reshape.
- **Risks:** Variant drift may cause inconsistent scale among predictors.
- **Study notes:** Validate dequantized ranges if test harness supports dump.

## `101.tflite`
- **Purpose:** Multi-input concat stage for box-encoding reshaped outputs across predictors.
- **Important symbols/config:** `concat`, plus `BoxPredictor_[0..5]/Reshape; ...BoxEncodingPredictor/act_quant/FakeQuantWithMinMaxVars1`.
- **Dependencies:** TFLite `CONCATENATION` + postprocess.
- **Integration role:** Aggregates all SSD predictor-level box tensors before decode/NMS.
- **Risks:** Input ordering errors directly corrupt anchor-to-box mapping.
- **Study notes:** Treat this as key topology checkpoint; verify concat axis and predictor order.

## `102.tflite`
- **Purpose:** Squeeze + concat staging fragment.
- **Important symbols/config:** `Squeeze`, `Squeeze1`, `concat`.
- **Dependencies:** TFLite `SQUEEZE`, `CONCATENATION`, postprocess.
- **Integration role:** Dimensionality cleanup before merged detection tensors enter postprocess.
- **Risks:** Wrong squeeze dims can drop semantic axes.
- **Study notes:** Extract squeeze `squeeze_dims` in a parser; names alone are insufficient.

## `103.tflite`
- **Purpose:** Final squeeze-only variant near postprocess boundary.
- **Important symbols/config:** `Squeeze1`, `Squeeze2`.
- **Dependencies:** TFLite `SQUEEZE` + postprocess.
- **Integration role:** Likely final shape normalization for one detection branch.
- **Risks:** Very small graph fragments can hide implicit assumptions from upstream tensors.
- **Study notes:** Analyze jointly with `102` and `101` to reconstruct end-of-head tensor pipeline.

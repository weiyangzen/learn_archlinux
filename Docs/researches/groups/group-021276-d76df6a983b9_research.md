## `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/mobiledet/040.tflite`
- **Purpose:** TFLite (`TFL3`) model artifact for a MobileDetEdgeTPU subgraph centered on `IBN_2` separable-conv/conv paths.
- **Important symbols/configuration:** `.../IBN_2/SeparableConv2d/Relu6`, `.../depthwise_Fold_bias`, `.../weights_quant/FakeQuantWithMinMaxVars`, `.../IBN_2/Conv/Relu6`, `TFLite_Detection_PostProcess`, `TOCO Converted.`.
- **Dependencies:** TFLite FlatBuffer runtime plus custom op registration for `TFLite_Detection_PostProcess`; quantized-kernel support implied by `FakeQuantWithMinMaxVars`.
- **Integration role:** Likely one numbered stage in Mesa teflon model tests for MobileDet; this file exercises fused depthwise/conv + detection postprocess path.
- **Risks:** Delegate incompatibility for custom postprocess op, quantization-scale sensitivity, and low observability because tensor metadata/options are not decoded here.
- **Study notes:** Decode with FlatBuffer/TFLite tooling to confirm exact tensor dtypes/shapes and custom postprocess options.

## `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/mobiledet/041.tflite`
- **Purpose:** Next MobileDetEdgeTPU stage emphasizing `IBN_2/Conv_1` folded ops.
- **Important symbols/configuration:** `.../IBN_2/Conv_1/add_fold`, `.../Conv2D_Fold_bias`, `.../weights_quant/FakeQuantWithMinMaxVars`, `.../IBN_2/SeparableConv2d/Relu6`, `TFLite_Detection_PostProcess`.
- **Dependencies:** Same TFLite + custom detection-postprocess requirement; quantized inference path implied.
- **Integration role:** Complements `040` by covering `Conv_1` folded branch behavior in `IBN_2`.
- **Risks:** Folded-add/bias correctness is hard to validate from raw bytes; custom op remains a portability constraint.
- **Study notes:** Compare op/tensor graph against `040` to map stage-to-stage structural changes in `IBN_2`.

## `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/mobiledet/042.tflite`
- **Purpose:** Transition artifact introducing `IBN_3` conv while still referencing prior `IBN_2` folded output.
- **Important symbols/configuration:** `.../IBN_3/Conv/Relu6`, `.../IBN_3/Conv/Conv2D_Fold_bias`, `.../IBN_3/Conv/weights_quant/FakeQuantWithMinMaxVars`, `.../IBN_2/Conv_1/add_fold`, `TFLite_Detection_PostProcess`.
- **Dependencies:** TFLite runtime, custom postprocess op, quantized kernels.
- **Integration role:** Appears to bridge block progression from `IBN_2` to `IBN_3` in the staged test set.
- **Risks:** Cross-stage handoff (`IBN_2` → `IBN_3`) can hide shape/scale mismatch issues not visible from string-level inspection.
- **Study notes:** Verify producer/consumer tensor links between `IBN_2/Conv_1/add_fold` and `IBN_3` nodes via model analyzer.

## `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/mobiledet/043.tflite`
- **Purpose:** `IBN_3` separable-conv-focused artifact analogous to earlier `IBN_2` separable stage.
- **Important symbols/configuration:** `.../IBN_3/SeparableConv2d/Relu6`, `.../depthwise_Fold_bias`, `.../weights_quant/FakeQuantWithMinMaxVars`, `.../IBN_3/Conv/Relu6`, `TFLite_Detection_PostProcess`.
- **Dependencies:** Same TFLite custom-op + quantized path requirements.
- **Integration role:** Exercises `IBN_3` depthwise/fused separable branch with detection output op present.
- **Risks:** Same custom-op portability risk; fused depthwise bias/quant params can be a common regression source in alternate delegates/backends.
- **Study notes:** Diff node/operator list against `040` to confirm whether this is a stage-shifted analog (`IBN_2` → `IBN_3`).

## `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/mobiledet/044.tflite`
- **Purpose:** `IBN_3/Conv_1` folded-ops artifact, parallel to `041` but in later block.
- **Important symbols/configuration:** `.../IBN_3/Conv_1/add_fold`, `.../Conv2D_Fold_bias`, `.../weights_quant/FakeQuantWithMinMaxVars`, `.../IBN_3/SeparableConv2d/Relu6`, `TFLite_Detection_PostProcess`.
- **Dependencies:** TFLite runtime with custom op support and quantized execution.
- **Integration role:** Likely validates folded `Conv_1` behavior for `IBN_3` stage in the numbered test sequence.
- **Risks:** Folded constant correctness and quantization scales are opaque in raw dump; custom postprocess still a backend constraint.
- **Study notes:** Pairwise compare with `041` to isolate block-index differences versus structural equivalence.

## `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/mobiledet/045.tflite`
- **Purpose:** Very small TFLite artifact focused on add/fold connectivity near the tail of staged blocks.
- **Important symbols/configuration:** `.../IBN_3/add`, `.../IBN_2/Conv_1/add_fold`, `.../IBN_3/Conv_1/add_fold`, `TFLite_Detection_PostProcess`, `TOCO Converted.`.
- **Dependencies:** TFLite runtime and custom postprocess op; minimal constant payload compared with prior files.
- **Integration role:** Likely a lightweight checkpoint to validate residual/add wiring and folded outputs before/with detection postprocess.
- **Risks:** Because it is compact, missing context (upstream tensors/anchors/options) can mislead interpretation; still blocked on custom-op availability.
- **Study notes:** Use this as a graph-structure sanity case: enumerate tensors/operators and map add-node inputs to preceding numbered artifacts (`041`/`044`).

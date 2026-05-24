### `031.tflite`
- **Purpose**: Binary TFLite (`TFL3`) fixture for MobileDet EdgeTPU path; appears to hold a folded `Conv_1` block plus quantized weights/bias and a `SeparableConv2d/Relu6` activation tensor.
- **Important symbols/config**:
  - `FeatureExtractor/MobileDetEdgeTPU/IBN_1/Conv_1/add_fold`
  - `.../Conv2D_Fold_bias`
  - `.../weights_quant/FakeQuantWithMinMaxVars`
  - `.../SeparableConv2d/Relu6`
  - `TFLite_Detection_PostProcess` custom op present.
  - Header includes `TOCO Converted.` (legacy converter lineage).
- **Dependencies**: TFLite FlatBuffer reader + support for `TFLite_Detection_PostProcess`; quantized tensor handling is required.
- **Integration role**: Test asset under Mesa `gallium/targets/teflon` for inference-path validation (likely constant/activation regression coverage).
- **Risks**: Opaque binary constants; converter is old (`TOCO`); custom-op availability is mandatory; quantization scales/zero-points are not human-auditable from this dump.
- **Study notes**: Decode with `flatc`/Netron/`tflite_model_analyzer` to extract tensor shapes, op graph order, and quant params.

### `032.tflite`
- **Purpose**: Small TFLite fixture focused on additive/folded feature tensors around IBN/Conv paths.
- **Important symbols/config**:
  - `.../IBN_1/add`
  - `.../IBN/Conv_1/add_fold`
  - `.../IBN_1/Conv_1/add_fold`
  - Includes `TFLite_Detection_PostProcess`.
  - `TOCO Converted.` marker.
- **Dependencies**: Standard TFLite runtime + custom detection postprocess op.
- **Integration role**: Lightweight regression fixture for intermediate add/fold outputs in the same MobileDet EdgeTPU pipeline.
- **Risks**: Minimal metadata in raw dump; semantic meaning of each tensor depends on external harness expectations.
- **Study notes**: Compare tensor names against adjacent fixtures (`031`, `033+`) to map stage boundaries.

### `033.tflite`
- **Purpose**: Larger TFLite fixture centered on `FusedConv_8/Conv` block with quantized weights/bias and downstream add.
- **Important symbols/config**:
  - `.../FusedConv_8/Conv/Relu6`
  - `.../Conv2D_Fold_bias`
  - `.../weights_quant/FakeQuantWithMinMaxVars`
  - `.../IBN_1/add`
  - `TFLite_Detection_PostProcess` present; `TOCO Converted.`.
- **Dependencies**: Quantized Conv/Relu runtime support + custom postprocess op.
- **Integration role**: Heavier constant/activation fixture likely used to validate fused-conv quantized behavior in teflon tests.
- **Risks**: Large binary payload increases corruption/version-drift risk; unclear provenance without model manifest.
- **Study notes**: Use this as the “fused conv baseline” when diffing with `034` (conv_1 variant).

### `034.tflite`
- **Purpose**: Large fixture for `FusedConv_8/Conv_1` folded-conv path (bias + fake-quant weights) plus `Conv/Relu6` tensor.
- **Important symbols/config**:
  - `.../FusedConv_8/Conv_1/add_fold`
  - `.../Conv_1/Conv2D_Fold_bias`
  - `.../Conv_1/weights_quant/FakeQuantWithMinMaxVars`
  - `.../FusedConv_8/Conv/Relu6`
  - `TFLite_Detection_PostProcess`; `TOCO Converted.`.
- **Dependencies**: TFLite quantized kernels and custom detection postprocess implementation.
- **Integration role**: Companion to `033` for nearby fused-conv stage coverage (Conv vs Conv_1 branches).
- **Risks**: Same binary opacity/custom-op dependency risks; possible mismatch if runtime tensor naming assumptions changed.
- **Study notes**: Good candidate for pairwise tensor-stat checks against `033` to isolate Conv vs Conv_1 differences.

### `035.tflite`
- **Purpose**: Small fixture with additive outputs around `FusedConv_8` and `IBN_1`, including `Conv_1/add_fold`.
- **Important symbols/config**:
  - `.../FusedConv_8/add`
  - `.../IBN_1/add`
  - `.../FusedConv_8/Conv_1/add_fold`
  - `TFLite_Detection_PostProcess`; `TOCO Converted.`.
- **Dependencies**: Standard TFLite execution + custom postprocess op.
- **Integration role**: Lightweight stage-output/regression check near fused-conv and IBN merge points.
- **Risks**: Sparse introspection from raw bytes; potential false confidence if only name-level checks are used.
- **Study notes**: Treat as an intermediate-output fixture; validate by loading in analyzer and recording expected tensor shapes/ranges.

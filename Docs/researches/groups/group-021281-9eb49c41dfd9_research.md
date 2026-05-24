## `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/mobiledet/065.tflite`

- **Purpose**
  - Quantized MobileDet-derived TFLite test artifact (inferred from embedded names like `FeatureExtractor/MobileDetEdgeTPU/...` and `TOCO Converted.`).
  - Appears to exercise a `Conv` path plus detection postprocess.

- **Important symbols / configuration**
  - `FeatureExtractor/MobileDetEdgeTPU/IBN_9/Conv/Relu6`
  - `.../Conv/Conv2D_Fold_bias`
  - `.../Conv/weights_quant/FakeQuantWithMinMaxVars`
  - `FeatureExtractor/MobileDetEdgeTPU/IBN_8/add`
  - `TFLite_Detection_PostProcess` (custom op)
  - Presence of folded bias + fake-quant names suggests post-training quantized/fused graph.

- **Dependencies**
  - TFLite FlatBuffer runtime (`TFL3` header).
  - Custom op registration for `TFLite_Detection_PostProcess`.
  - Any teflon test harness that maps quantized conv/add/postprocess kernels.

- **Integration role**
  - Likely one of several near-neighbor model variants used to validate teflon operator coverage and regression behavior on MobileDet-like detection graphs.

- **Risks**
  - Binary-only artifact: hard to diff semantically in code review.
  - Custom postprocess op can fail if delegate/kernel registration differs.
  - Quantization/folding assumptions may differ across runtimes and produce subtle accuracy drift.

- **Study notes**
  - Run `flatc --raw-binary` / TFLite Model Analyzer / Netron to extract exact tensor dtypes/shapes.
  - Compare this file against `066/067/068` specifically around `IBN_9` block to map per-file operator focus.

---

## `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/mobiledet/066.tflite`

- **Purpose**
  - Another MobileDetEdgeTPU quantized test model variant, likely emphasizing separable-conv path in addition to standard conv.

- **Important symbols / configuration**
  - `FeatureExtractor/MobileDetEdgeTPU/IBN_9/SeparableConv2d/Relu6`
  - `.../SeparableConv2d/depthwise_Fold_bias`
  - `.../SeparableConv2d/weights_quant/FakeQuantWithMinMaxVars`
  - Also includes `.../IBN_9/Conv/Relu6`
  - `TFLite_Detection_PostProcess`
  - Indicates fused depthwise separable conv + quantized weights/bias.

- **Dependencies**
  - TFLite runtime + FlatBuffer schema compatibility.
  - Depthwise/separable conv kernel support in teflon path.
  - Detection postprocess custom op support.

- **Integration role**
  - Expands test matrix beyond plain conv: verifies depthwise/separable operator handling and fusion interactions before postprocess.

- **Risks**
  - Depthwise quantization edge cases (scale/zero-point alignment) are common failure points.
  - Multiple op families in one model can obscure root cause when failures happen.
  - Binary artifacts are difficult to maintain without accompanying provenance metadata.

- **Study notes**
  - Extract op list and tensor quant params, then compare numerically with `065` to isolate separable-conv deltas.
  - Confirm whether teflon path executes depthwise on delegate or falls back.

---

## `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/mobiledet/067.tflite`

- **Purpose**
  - MobileDet variant that appears to include both `Conv_1` folded-add path and separable-conv path; likely a richer fusion/regression case.

- **Important symbols / configuration**
  - `FeatureExtractor/MobileDetEdgeTPU/IBN_9/Conv_1/add_fold`
  - `.../Conv_1/Conv2D_Fold_bias`
  - `.../Conv_1/weights_quant/FakeQuantWithMinMaxVars`
  - `.../IBN_9/SeparableConv2d/Relu6`
  - `TFLite_Detection_PostProcess`
  - Suggests explicit folded residual/add pattern plus quantized conv block.

- **Dependencies**
  - TFLite runtime and quantized conv/add/depthwise support.
  - Custom postprocess op registration.
  - Test harness capable of running fused-add style graphs.

- **Integration role**
  - Likely targets fused add/conv behavior (`add_fold`) while still preserving downstream detection pipeline structure.

- **Risks**
  - Fusion-sensitive graph: runtime differences in fold handling may alter numerics.
  - Mixed patterns (`Conv_1`, separable conv, postprocess) can increase nondeterministic regression surface.
  - Without source model/export script, reproducibility is weak.

- **Study notes**
  - Validate whether `add_fold` is represented as explicit `ADD` op or compiled into conv params in this artifact.
  - Compare outputs vs `065/066` on fixed input to detect fusion-related drift.

---

## `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/mobiledet/068.tflite`

- **Purpose**
  - Very small TFLite model fragment/variant (much shorter payload) likely focused on add/folded-add behavior plus postprocess hook.

- **Important symbols / configuration**
  - `FeatureExtractor/MobileDetEdgeTPU/IBN_9/add`
  - `FeatureExtractor/MobileDetEdgeTPU/IBN_8/add`
  - `FeatureExtractor/MobileDetEdgeTPU/IBN_9/Conv_1/add_fold`
  - `TFLite_Detection_PostProcess`
  - Minimal operator surface compared with 065–067.

- **Dependencies**
  - TFLite FlatBuffer runtime.
  - Add op support and any fusion handling for `add_fold`.
  - Detection postprocess custom op registration.

- **Integration role**
  - Likely acts as a compact regression target for add/fold behavior in teflon tests, reducing noise from larger conv-heavy graphs.

- **Risks**
  - If used as representative of full MobileDet behavior, it may under-cover conv/depthwise paths.
  - Custom postprocess dependency still present despite otherwise small graph.
  - Binary-only model can hide accidental export/version changes.

- **Study notes**
  - Use as a fast sanity model in CI for add-path regressions.
  - Pair with 065–067 for full coverage (conv, separable conv, fold, postprocess).

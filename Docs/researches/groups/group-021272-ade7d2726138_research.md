### FILE: `.../mobiledet/000.tflite`
- **Purpose:** Likely the entry/stem slice of MobileDet (`normalized_input_image_tensor` -> first `Conv/Relu6`).
- **Important symbols/config:** `FeatureExtractor/MobileDetEdgeTPU/Conv/Relu6`, `Conv2D_Fold_bias`, `weights_quant/FakeQuantWithMinMaxVars`, `TFLite_Detection_PostProcess`, `TOCO Converted`, `TFL3`.
- **Dependencies:** TFLite FlatBuffer runtime + support for quantized conv and `TFLite_Detection_PostProcess` custom op.
- **Integration role:** Provides initial feature extraction and keeps the shared detection postprocess signature used across test shards.
- **Risks:** Quantization scale mismatch at model boundaries; custom postprocess availability is required even for partial-stage fixtures.
- **Study notes:** Confirm exact input/output tensor contracts with FlatBuffer schema or Netron before chaining with later shards.

### FILE: `.../mobiledet/001.tflite`
- **Purpose:** Early TuckerConv stage after stem conv.
- **Important symbols/config:** `TuckerConv/Conv/Relu6`, `TuckerConv/Conv/Conv2D_Fold_bias`, quant tensor `FakeQuantWithMinMaxVars`; also references prior `.../Conv/Relu6`.
- **Dependencies:** Quantized Conv2D + bias fold handling + custom postprocess.
- **Integration role:** Introduces TuckerConv block while preserving naming continuity with stem outputs.
- **Risks:** Folded bias / quant params are easy to desync if regenerated independently from adjacent shards.
- **Study notes:** Track tensor naming continuity (`Conv/Relu6` to `TuckerConv/...`) as a key join point.

### FILE: `.../mobiledet/002.tflite`
- **Purpose:** Next TuckerConv expansion (`Conv_1`) stage.
- **Important symbols/config:** `TuckerConv/Conv_1/Relu6`, `Conv_1/Conv2D_Fold_bias`, `Conv_1/weights_quant/...`; retains `TuckerConv/Conv/Relu6`.
- **Dependencies:** Same quantized conv stack + postprocess.
- **Integration role:** Adds depth in TuckerConv path, likely preparing residual/add fold in next shard.
- **Risks:** Intermediate activation naming (`Conv` vs `Conv_1`) can break scripted graph stitching if pattern-matched loosely.
- **Study notes:** Verify whether output tensor rank/channels changed before consuming in `003`.

### FILE: `.../mobiledet/003.tflite`
- **Purpose:** TuckerConv `Conv_2` add-fold transition.
- **Important symbols/config:** `TuckerConv/Conv_2/add_fold`, `Conv_2/Conv2D_Fold_bias`, quant weights; consumes `TuckerConv/Conv_1/Relu6`.
- **Dependencies:** Quantized conv + folded add semantics + postprocess.
- **Integration role:** Bridges TuckerConv compute to fused/add-style representation used in later files.
- **Risks:** `add_fold` implies fused arithmetic assumptions; incorrect zero-point alignment can silently skew outputs.
- **Study notes:** Validate add-fold operand scales and broadcast assumptions.

### FILE: `.../mobiledet/004.tflite`
- **Purpose:** First explicit `FusedConv` block.
- **Important symbols/config:** `FusedConv/Conv/Relu6`, `FusedConv/Conv/Conv2D_Fold_bias`, quant weights; references `TuckerConv/Conv_2/add_fold`.
- **Dependencies:** Fused quantized conv kernels + postprocess.
- **Integration role:** Transition from TuckerConv naming to FusedConv pipeline.
- **Risks:** Backend coverage differences between TuckerConv-style decomposition and FusedConv lowering.
- **Study notes:** Compare operator support matrix in teflon backend for this first fused boundary.

### FILE: `.../mobiledet/005.tflite`
- **Purpose:** `FusedConv/Conv_1` add-fold stage.
- **Important symbols/config:** `FusedConv/Conv_1/add_fold`, `Conv_1/Conv2D_Fold_bias`, quant weights; carries `FusedConv/Conv/Relu6`.
- **Dependencies:** Quantized conv + add-fold + postprocess.
- **Integration role:** Continues fused block progression, likely residual-friendly representation.
- **Risks:** Multiple fold points increase brittleness for per-file golden comparisons.
- **Study notes:** Keep per-stage calibration data if debugging numeric drift.

### FILE: `.../mobiledet/006.tflite`
- **Purpose:** `FusedConv_1/Conv` stage (new fused block index).
- **Important symbols/config:** `FusedConv_1/Conv/Relu6`, `Conv2D_Fold_bias`, quant weights; references `FusedConv/Conv_1/add_fold`.
- **Dependencies:** Quantized fused conv + postprocess.
- **Integration role:** Starts next fused block family (`FusedConv_1`).
- **Risks:** Block-index changes (`FusedConv` -> `FusedConv_1`) can break simplistic filename-based stage mappers.
- **Study notes:** Map block indices explicitly rather than inferring from filename order only.

### FILE: `.../mobiledet/007.tflite`
- **Purpose:** `FusedConv_1/Conv_1` add-fold continuation.
- **Important symbols/config:** `FusedConv_1/Conv_1/add_fold`, corresponding bias + quant tensors, plus `FusedConv_1/Conv/Relu6`.
- **Dependencies:** Quantized add-fold path + postprocess.
- **Integration role:** Completes second op within `FusedConv_1` block.
- **Risks:** Add-fold tensor compatibility (shape/scale) is a frequent failure point.
- **Study notes:** Check operand provenance when validating this shard against full-model outputs.

### FILE: `.../mobiledet/008.tflite`
- **Purpose:** Small merge/bridge shard dominated by add ops.
- **Important symbols/config:** `FusedConv_1/add`, `FusedConv/Conv_1/add_fold`, `FusedConv_1/Conv_1/add_fold`; minimal payload vs conv shards.
- **Dependencies:** Quantized ADD + postprocess.
- **Integration role:** Likely residual merge between `FusedConv` and `FusedConv_1` paths.
- **Risks:** Tiny “glue” shards are easy to overlook but can dominate correctness if skipped in tests.
- **Study notes:** Treat as topology-critical even though weight payload is small.

### FILE: `.../mobiledet/009.tflite`
- **Purpose:** `FusedConv_2/Conv` compute stage.
- **Important symbols/config:** `FusedConv_2/Conv/Relu6`, bias + quant tensors; consumes `FusedConv_1/add`.
- **Dependencies:** Quantized fused conv + postprocess.
- **Integration role:** Begins `FusedConv_2` block using prior residual output.
- **Risks:** Residual-to-conv handoff may carry different activation scale than straight conv outputs.
- **Study notes:** Verify input quant params inherited from `FusedConv_1/add`.

### FILE: `.../mobiledet/010.tflite`
- **Purpose:** `FusedConv_2/Conv_1` add-fold stage.
- **Important symbols/config:** `FusedConv_2/Conv_1/add_fold`, corresponding bias + quant tensors, plus `FusedConv_2/Conv/Relu6`.
- **Dependencies:** Quantized conv + fold + postprocess.
- **Integration role:** Second op in `FusedConv_2` block.
- **Risks:** Folded-op lowering may differ across delegate backends.
- **Study notes:** Check whether this shard is used to validate fusion correctness specifically.

### FILE: `.../mobiledet/011.tflite`
- **Purpose:** Small add-merge shard for `FusedConv_2`.
- **Important symbols/config:** `FusedConv_2/add`, `FusedConv_1/add`, `FusedConv_2/Conv_1/add_fold`.
- **Dependencies:** Quantized ADD + postprocess.
- **Integration role:** Residual merge output feeding next fused family.
- **Risks:** Wrong branch ordering in add can pass shape checks but fail numerically.
- **Study notes:** Preserve operand ordering from FlatBuffer graph, not name sorting.

### FILE: `.../mobiledet/012.tflite`
- **Purpose:** `FusedConv_3/Conv` compute stage.
- **Important symbols/config:** `FusedConv_3/Conv/Relu6`, bias + quant tensors; input references `FusedConv_2/add`.
- **Dependencies:** Quantized fused conv + postprocess.
- **Integration role:** Starts `FusedConv_3` block.
- **Risks:** Progressive quant error accumulation over many residual stages.
- **Study notes:** Compare per-stage outputs against full-model checkpoints, not only final detections.

### FILE: `.../mobiledet/013.tflite`
- **Purpose:** `FusedConv_3/Conv_1` add-fold stage.
- **Important symbols/config:** `FusedConv_3/Conv_1/add_fold`, bias + quant tensors, and `FusedConv_3/Conv/Relu6`.
- **Dependencies:** Quantized conv/fold + postprocess.
- **Integration role:** Completes second op in `FusedConv_3`.
- **Risks:** Consistency of folded constants across toolchain versions (`TOCO Converted`) may vary.
- **Study notes:** Pin converter/runtime versions when regenerating fixtures.

### FILE: `.../mobiledet/014.tflite`
- **Purpose:** Add-merge bridge for `FusedConv_3`.
- **Important symbols/config:** `FusedConv_3/add`, `FusedConv_2/add`, `FusedConv_3/Conv_1/add_fold`.
- **Dependencies:** Quantized ADD + postprocess.
- **Integration role:** Residual output joining for transition to next block.
- **Risks:** Merge shards can hide regressions if only conv-heavy files are tested.
- **Study notes:** Include explicit add-op accuracy checks in CI.

### FILE: `.../mobiledet/015.tflite`
- **Purpose:** `FusedConv_4/Conv` stage with substantial weights.
- **Important symbols/config:** `FusedConv_4/Conv/Relu6`, `Conv2D_Fold_bias`, quant weights; consumes `FusedConv_3/add`.
- **Dependencies:** Quantized fused conv + postprocess.
- **Integration role:** Starts `FusedConv_4`; metadata shifts (notably repeated `(` bytes) suggest a later-resolution stage.
- **Risks:** Potential spatial/channel transition point, so shape assumptions are fragile.
- **Study notes:** Confirm tensor dimensions explicitly before chaining with `016`.

### FILE: `.../mobiledet/016.tflite`
- **Purpose:** `FusedConv_4/Conv_1` add-fold continuation.
- **Important symbols/config:** `FusedConv_4/Conv_1/add_fold`, bias + quant tensors, with `FusedConv_4/Conv/Relu6`.
- **Dependencies:** Quantized fold path + postprocess.
- **Integration role:** Second op in `FusedConv_4` block.
- **Risks:** If this is after a downsample/reshape step, add-fold compatibility is especially sensitive.
- **Study notes:** Validate both tensor shape and quant scale, not just operator presence.

### FILE: `.../mobiledet/017.tflite`
- **Purpose:** `FusedConv_5/Conv` stage.
- **Important symbols/config:** `FusedConv_5/Conv/Relu6`, bias + quant tensors; input from `FusedConv_4/Conv_1/add_fold`.
- **Dependencies:** Quantized fused conv + postprocess.
- **Integration role:** Begins `FusedConv_5` family.
- **Risks:** Deep-stage activations may have tighter numeric margins; backend precision differences surface here.
- **Study notes:** Useful shard for stress-testing long-chain quantized inference.

### FILE: `.../mobiledet/018.tflite`
- **Purpose:** `FusedConv_5/Conv_1` add-fold stage.
- **Important symbols/config:** `FusedConv_5/Conv_1/add_fold`, bias + quant tensors, plus `FusedConv_5/Conv/Relu6`.
- **Dependencies:** Quantized fold path + postprocess.
- **Integration role:** Completes second op in `FusedConv_5`.
- **Risks:** Mixed naming/data payload density implies this may combine compute + topology constraints; easy to mis-handle in custom parsers.
- **Study notes:** Verify parser robustness on long symbol names and large constant sections.

### FILE: `.../mobiledet/019.tflite`
- **Purpose:** Final small merge shard in this group.
- **Important symbols/config:** `FusedConv_5/add`, `FusedConv_4/Conv_1/add_fold`, `FusedConv_5/Conv_1/add_fold`, and `TFLite_Detection_PostProcess`.
- **Dependencies:** Quantized ADD + postprocess.
- **Integration role:** Likely residual closure/output handoff after `FusedConv_5`.
- **Risks:** End-of-block merge errors can distort final detection logits/boxes while earlier layers still look healthy.
- **Study notes:** Treat this as a high-value checkpoint for end-to-end parity before postprocess.

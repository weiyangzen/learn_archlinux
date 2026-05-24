### FILE: `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/yolox/118.tflite`
- **Purpose:** Quantized YOLOX subgraph block producing `model_6/tf.math.add_71/Add...Const_9` from earlier conv/relu features.
- **Important symbols/config:** `TFL3`, `serving_default`, `main`, `MLIR Converted`; key tensors include `...relu_54...convolution_54...Const_28` and output `...add_71...convolution_57...Const_9`; has `tfl.pseudo_qconst12/13`.
- **Dependencies:** Consumes prior feature map from the `_54` branch and embedded quantized weights/bias blobs.
- **Integration role:** One of the last head-conv outputs later merged by concat in downstream files.
- **Risks:** Large packed weight payload; quant scale/zero-point mismatch here would corrupt all later detection heads.
- **Study notes:** Treat as opaque FlatBuffer unless decoded via schema/`flatc`; name strings are the reliable mapping anchors.

### FILE: `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/yolox/119.tflite`
- **Purpose:** Intermediate YOLOX head conv+add+relu stage (`relu_49 -> relu_51`).
- **Important symbols/config:** `model_6/tf.nn.relu_49...Const_51` and output `model_6/tf.nn.relu_51...Const_39`; `tfl.pseudo_qconst10/11`.
- **Dependencies:** Depends on prior conv block outputs; internal constants carry quantized parameters.
- **Integration role:** Feeds later blocks (notably file 120 and related branches).
- **Risks:** Hidden activation clipping from quantized ReLU can reduce objectness/class signal.
- **Study notes:** Similar structural template to 120/121; good candidate for pattern-based parser tests.

### FILE: `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/yolox/120.tflite`
- **Purpose:** Next head block producing `relu_55` from `relu_51`.
- **Important symbols/config:** Input path `...relu_51...Const_39`; output path `...relu_55...Const_27`; includes `tfl.pseudo_qconst8/9`.
- **Dependencies:** Directly chained from file 119-style output naming.
- **Integration role:** Shared source for subsequent branch outputs (`add_72`, `add_73`) in files 121/122.
- **Risks:** Branch fan-out means one error propagates into multiple detection heads.
- **Study notes:** Confirm op ordering (conv/add/relu) when comparing CPU vs delegate traces.

### FILE: `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/yolox/121.tflite`
- **Purpose:** Produces `model_6/tf.math.add_72/Add...Const_11`.
- **Important symbols/config:** Input `...relu_55...Const_27`; output `...add_72...convolution_58...Const_11`; `tfl.pseudo_qconst6/7`.
- **Dependencies:** Consumes shared `relu_55` feature.
- **Integration role:** One of three tensors later concatenated by file 123.
- **Risks:** Per-branch quantization divergence vs sibling branch (`add_73`) can skew merged channel ranges.
- **Study notes:** Compare with 122; mostly sibling branch with different conv index/const.

### FILE: `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/yolox/122.tflite`
- **Purpose:** Produces `model_6/tf.math.add_73/Add...Const_10`.
- **Important symbols/config:** Input `...relu_55...Const_27`; output `...add_73...convolution_59...Const_10`; `tfl.pseudo_qconst4/5`.
- **Dependencies:** Parallel sibling to file 121 from same upstream feature.
- **Integration role:** Another concat input for file 123.
- **Risks:** If branch constants drift, concat result may have inconsistent calibration across channels.
- **Study notes:** Small footprint indicates narrowly scoped final head op.

### FILE: `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/yolox/123.tflite`
- **Purpose:** Concatenates multiple head outputs into `model_6/tf.concat_10/concat`.
- **Important symbols/config:** Inputs include `...add_71...Const_9`, `...add_73...Const_10`, `...add_72...Const_11`; output `tf.concat_10/concat`.
- **Dependencies:** Explicitly depends on files 118/121/122 outputs.
- **Integration role:** Merge point before spatial/channel reordering.
- **Risks:** Axis mismatch is a high-impact failure (silent shape-valid but semantically wrong layout).
- **Study notes:** Critical checkpoint for validating tensor ordering assumptions.

### FILE: `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/yolox/124.tflite`
- **Purpose:** Transpose on concat output (`tf.compat.v1.transpose/transpose`).
- **Important symbols/config:** Input `tf.concat_10/concat`; output transpose tensor; contains `arith.constant3` (transpose perm).
- **Dependencies:** Direct consumer of file 123.
- **Integration role:** Layout conversion before slicing/decoding logic.
- **Risks:** Wrong permutation causes downstream slicing on wrong axes.
- **Study notes:** Verify perm constant during delegate lowering.

### FILE: `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/yolox/125.tflite`
- **Purpose:** Strided slice + concat helper stage (`tf.strided_slice_1`, `tf.concat_13`).
- **Important symbols/config:** Operators `StridedSlice`, `concat`; constants `arith.constant4/5/6` likely begin/end/stride-like control tensors.
- **Dependencies:** Depends on a reordered tensor from prior transpose path.
- **Integration role:** Extracts a head sub-tensor (likely one semantic component) and repacks it.
- **Risks:** Slice parameter off-by-one can silently alter channel count.
- **Study notes:** This file is a compact control-op block, good for boundary-condition tests.

### FILE: `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/yolox/126.tflite`
- **Purpose:** Applies `tf.math.sigmoid_1/Sigmoid` to sliced tensor.
- **Important symbols/config:** Input `tf.strided_slice_1/StridedSlice`; output `tf.math.sigmoid_1/Sigmoid`.
- **Dependencies:** Consumes file 125 slice output.
- **Integration role:** Converts logits to probabilities for one prediction component.
- **Risks:** Quantized sigmoid approximation precision can affect confidence thresholds.
- **Study notes:** Isolated unary op; useful for activation accuracy checks.

### FILE: `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/yolox/127.tflite`
- **Purpose:** Transpose of sigmoid branch (`tf.compat.v1.transpose_9/transpose`).
- **Important symbols/config:** Input `tf.math.sigmoid_1/Sigmoid`; includes `arith.constant3` permutation.
- **Dependencies:** Directly follows file 126.
- **Integration role:** Aligns branch tensor orientation before later merge/scatter logic.
- **Risks:** Branch-specific transpose mismatch creates hard-to-debug decode errors.
- **Study notes:** Same structural motif as other transpose-only micro-models.

### FILE: `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/yolox/128.tflite`
- **Purpose:** Second slice+concat helper branch (`tf.strided_slice_2`, `tf.concat_15`).
- **Important symbols/config:** Constants `arith.constant4/5/6`; small tensor extents vs earlier branch.
- **Dependencies:** Consumes another transposed/reordered head tensor path.
- **Integration role:** Prepares second prediction component for sigmoid.
- **Risks:** Duplicate logic across branches can diverge subtly if constants differ.
- **Study notes:** Compare directly against file 125 for parity.

### FILE: `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/yolox/129.tflite`
- **Purpose:** Applies `tf.math.sigmoid_2/Sigmoid`.
- **Important symbols/config:** Input `tf.strided_slice_2/StridedSlice`; output sigmoid tensor.
- **Dependencies:** Consumer of file 128.
- **Integration role:** Probability transform for second sliced prediction component.
- **Risks:** Saturation/rounding in quantized sigmoid impacts NMS prefilter quality.
- **Study notes:** Mirrors file 126 with different tensor IDs.

### FILE: `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/yolox/130.tflite`
- **Purpose:** Transpose on second sigmoid branch (`transpose_17`).
- **Important symbols/config:** Input `tf.math.sigmoid_2/Sigmoid`; permutation via `arith.constant3`.
- **Dependencies:** Consumer of file 129.
- **Integration role:** Normalizes layout for downstream decode merge.
- **Risks:** Any axis mismatch here desynchronizes branch alignment at scatter/reshape stage.
- **Study notes:** Pairwise equivalent to file 127 at operator level.

### FILE: `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/yolox/131.tflite`
- **Purpose:** Another strided-slice branch (`tf.strided_slice`) feeding `tf.concat_10/concat`.
- **Important symbols/config:** `arith.constant4/5/6`; names align with unsuffixed sigmoid path.
- **Dependencies:** Sits on the same post-concat/transpose decode family as 125/128.
- **Integration role:** Prepares base (unsuffixed) prediction slice.
- **Risks:** Name reuse (`concat_10`) across files can confuse tooling if keyed only by op name.
- **Study notes:** Track by file index + tensor name, not name alone.

### FILE: `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/yolox/132.tflite`
- **Purpose:** Applies unsuffixed `tf.math.sigmoid/Sigmoid`.
- **Important symbols/config:** Input `tf.strided_slice/StridedSlice`; output sigmoid tensor.
- **Dependencies:** Consumes file 131 slice output.
- **Integration role:** Third sigmoidized component in decode pipeline.
- **Risks:** Mixed suffix/non-suffix naming increases chance of wiring wrong branch in harness scripts.
- **Study notes:** Unary op micro-model; good sanity checkpoint.

### FILE: `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/yolox/133.tflite`
- **Purpose:** Transpose for unsuffixed sigmoid branch (`transpose_1`).
- **Important symbols/config:** Input `tf.math.sigmoid/Sigmoid`; `arith.constant3` permutation.
- **Dependencies:** Direct successor to file 132.
- **Integration role:** Finalizes branch layout before scatter/update assembly stages.
- **Risks:** If one transpose branch differs from others, assembled boxes/classes misalign.
- **Study notes:** Structural twin of 127/130.

### FILE: `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/yolox/135.tflite`
- **Purpose:** Starts tensor assembly with `tf.tensor_scatter_nd_update_1/TensorScatterUpdate` plus `transpose_8/transpose1`.
- **Important symbols/config:** Includes `tfl.pseudo_qconst2`; two ops: transpose + tensor scatter update.
- **Dependencies:** Uses transposed branch tensor(s) and small quant const payload.
- **Integration role:** First scatter-update pass that writes decoded pieces into a target tensor.
- **Risks:** Scatter index/value shape mismatch can pass parsing but fail at runtime on delegate.
- **Study notes:** First clear transition from per-branch activation ops to final decode composition.

### FILE: `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/yolox/136.tflite`
- **Purpose:** Adds second scatter stage (`TensorScatterUpdate1`) after prior update.
- **Important symbols/config:** Ops present: `TensorScatterUpdate`, `TensorScatterUpdate1`, and `transpose_8/transpose`.
- **Dependencies:** Chains from file 135 output and another transpose input.
- **Integration role:** Incremental in-place build-up of final decoded tensor.
- **Risks:** Multi-stage scatter is order-sensitive; wrong op scheduling changes final tensor content.
- **Study notes:** Good place to validate deterministic op execution order in backend.

### FILE: `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/yolox/138.tflite`
- **Purpose:** Third scatter stage (`TensorScatterUpdate2`) with `transpose2`.
- **Important symbols/config:** Contains `TensorScatterUpdate2`, `transpose_8/transpose2`, and upstream `TensorScatterUpdate1`.
- **Dependencies:** Continues from file 136 chain.
- **Integration role:** Final scatter accumulation before reshape.
- **Risks:** Compound quantization + scatter writes can amplify small index/layout bugs.
- **Study notes:** Confirm all three scatter stages consume/output compatible shapes.

### FILE: `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/yolox/139.tflite`
- **Purpose:** Reshapes assembled scatter output (`tf.reshape_5/Reshape`) to final layout.
- **Important symbols/config:** Input `TensorScatterUpdate2`; `arith.constant9` carries reshape target shape.
- **Dependencies:** Terminal consumer of file 138 output.
- **Integration role:** Produces final decoded tensor shape expected by post-processing/tests.
- **Risks:** Reshape constant mismatch can preserve element count yet break semantic indexing.
- **Study notes:** Final checkpoint for end-to-end branch alignment and decode tensor contract.

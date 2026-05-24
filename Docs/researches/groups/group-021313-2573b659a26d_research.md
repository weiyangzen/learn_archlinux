### [041.tflite](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/targets/teflon/tests/models/movenetthunder/041.tflite)
- **Purpose:** Mid-pipeline MoveNet Thunder shard focused on block 9 project/depthwise compute; binary size is large for this group (~81 KB), consistent with embedded weights.
- **Important symbols/config:** `serving_default`, `MLIR Converted.`, and op/tensor names for `block_9_project_BN/FusedBatchNormV3`, `block_9_project/Conv2D(1)`, `block_9_depthwise_relu/Relu6`, `block_9_depthwise_BN/FusedBatchNormV3`, `block_9_depthwise/depthwise`, plus references to `block_10_depthwise_*`.
- **Dependencies:** TFLite FlatBuffer (`TFL3`), MLIR-exported graph metadata, and Teflon model-test loader (via `TEFLON_TEST_DATA/models/...` in `test_teflon.cpp`).
- **Integration role:** Supplies block-9 feature transform outputs that are later used by residual/add and downstream block-10/test-head shards.
- **Risks:** Binary-only reviewability; naming inconsistency (`Conv2D` vs `Conv2D1`) can confuse graph matching; hard to detect semantic drift without shape/opcode decode.
- **Study notes:** Decode with `flatc --json` + TFLite schema to confirm exact op ordering, tensor indices, and which `block_10_*` references are inputs vs outputs.

### [042.tflite](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/targets/teflon/tests/models/movenetthunder/042.tflite)
- **Purpose:** Tiny residual-add shard (~1.7 KB) for block 9 skip connection behavior.
- **Important symbols/config:** `block_9_add/add` output marker, inputs named `block_9_project_BN/.../Conv2D1` and `block_8_add/add`, plus `serving_default`, `MLIR Converted.`.
- **Dependencies:** Depends logically on outputs from preceding block-8 and block-9 project shards.
- **Integration role:** Validates the elementwise merge boundary (`block_9_add/add`) used by later compute shards.
- **Risks:** Very small shard may hide precision/quantization edge cases at add boundaries; easy to miss if only testing heavy conv shards.
- **Study notes:** Treat as a control-point model for residual correctness and delegate fallback behavior on ADD ops.

### [043.tflite](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/targets/teflon/tests/models/movenetthunder/043.tflite)
- **Purpose:** Head/neck-style conv shard (~11 KB) tied to `conv2d_1` and `separable_conv2d` after `block_9_add/add`.
- **Important symbols/config:** `conv2d_1/Conv2D`, `conv2d_1/BiasAdd`, `separable_conv2d/.../depthwise`, `conv2d_1/bias`, plus `block_9_add/add`, `serving_default`, `MLIR Converted.`.
- **Dependencies:** Consumes block-9 merged feature (`block_9_add/add`) and includes conv+bias/depthwise parameters.
- **Integration role:** Exercises non-MBConv branch logic on top of backbone output, useful for delegate coverage beyond plain block expansion.
- **Risks:** Multiple naming variants (`bias` vs `bias1`) suggest export/version differences; can cause brittle string-based tooling.
- **Study notes:** Verify tensor shape/channel expectations from JSON decode before using as canonical conv-head reference.

### [044.tflite](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/targets/teflon/tests/models/movenetthunder/044.tflite)
- **Purpose:** Large block-10 expansion shard (~96 KB), likely one of the heaviest compute segments in this local range.
- **Important symbols/config:** `block_10_expand/Conv2D`, `block_10_expand_BN/FusedBatchNormV3`, `block_10_expand_relu/Relu6`, references to `block_10_depthwise_*`, input marker `block_9_add/add`, plus `MLIR Converted.`.
- **Dependencies:** Requires block-9 merged input; carries substantial parameter payload for block-10 expand path.
- **Integration role:** Transitions from block-9 residual output into block-10 expanded feature space for subsequent depthwise stage.
- **Risks:** High binary payload increases repo/test artifact size and slows binary diff workflows; boundary naming overlaps with next shard (045), which can blur responsibility.
- **Study notes:** Pair analysis with 045 to understand exact split between expand-stage output and depthwise-stage execution.

### [045.tflite](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/targets/teflon/tests/models/movenetthunder/045.tflite)
- **Purpose:** Block-10 depthwise-focused shard (~28 KB), smaller than expand shard but still parameterized.
- **Important symbols/config:** Primary names include `block_10_depthwise/depthwise`, `block_10_depthwise_BN/FusedBatchNormV3`, `block_10_depthwise_relu/Relu6`; also embeds long upstream descriptor including `block_10_expand_*` and `block_10_expand/Conv2D`; has `serving_default`, `MLIR Converted.`.
- **Dependencies:** Consumes expanded block-10 features from prior stage (044) and applies depthwise/Bn/ReLU sequence.
- **Integration role:** Continues MBConv pipeline after expansion, isolating depthwise path behavior for delegate/test validation.
- **Risks:** Split-stage coupling with 044 means mismatched assumptions (shape/layout/quant params) may only appear in cross-shard execution.
- **Study notes:** Validate in sequence with neighboring shards; standalone inspection is insufficient to reason about full block-10 semantics.

### `059.tflite`
- **Purpose:** Binary TFLite fragment for MoveNet Thunder feature extractor around **block 14 depthwise + expand** path.
- **Important symbols/configuration:** `TFL3` header, `serving_default`, `main`, `MLIR Converted.`; op/tensor names include `block_14_depthwise_relu/Relu6`, `block_14_depthwise_BN/FusedBatchNormV3`, `block_14_depthwise/depthwise`, `block_14_expand_relu/Relu6`, `block_14_expand_BN/FusedBatchNormV3`, `block_14_expand/Conv2D`, plus links to `block_16_depthwise(_BN)`.
- **Dependencies:** Depends on upstream tensors feeding block 14; explicitly references block 16 depthwise tensors, so it is not an isolated toy model.
- **Integration role:** Acts as a realistic operator/tensor payload for teflon delegate tests of fused BN/Relu/Conv/depthwise behavior on MobileNetV2-FPN-style layers.
- **Risks:** Opaque binary diffs; shape/type mismatches are hard to review by eye; any schema/runtime version mismatch can fail load/execute.
- **Study notes:** Decode with Mesa’s bundled TFLite schema to inspect operator codes/tensors/signatures; validate tensor connectivity against neighboring block-14/15/16 fragments.

### `061.tflite`
- **Purpose:** Small graph centered on **block_14_add/add** and project-conv handoff toward block 15.
- **Important symbols/configuration:** `serving_default`, `main`, `MLIR Converted.`; names include `block_14_add/add`, `block_14_project_BN/FusedBatchNormV3`, `block_14_project/Conv2D`, `block_15_project/Conv2D`, and `block_13_project_BN/FusedBatchNormV3`.
- **Dependencies:** Connects outputs from prior project paths (block 13/14) into block 15 project path.
- **Integration role:** Exercises residual/addition + project-conv transitions, likely used to validate graph partitioning and add/conv correctness in delegate execution.
- **Risks:** Add nodes are sensitive to exact tensor shape/layout alignment; subtle broadcast/quantization differences can cause silent accuracy drift.
- **Study notes:** Confirm whether add inputs are same-rank/same-shape in decoded graph JSON; compare with neighboring `059/063/065` flow.

### `063.tflite`
- **Purpose:** Binary fragment for **block 15 depthwise + expand** sequence.
- **Important symbols/configuration:** `TFL3`, `serving_default`, `main`, `MLIR Converted.`; symbols include `block_15_depthwise_relu/Relu6`, `block_15_depthwise_BN/FusedBatchNormV3`, `block_15_depthwise/depthwise`, `block_15_expand_relu/Relu6`, `block_15_expand_BN/FusedBatchNormV3`, `block_15_expand/Conv2D`, with downstream references to `block_16_depthwise(_BN)`.
- **Dependencies:** Requires block 15 input activations and references block 16 tensors for continuity.
- **Integration role:** Companion to `059.tflite`, moving one stage deeper in the backbone to test repeated depthwise/expand motifs under teflon delegate.
- **Risks:** Large embedded constant buffers are hard to audit; corruption/regeneration changes are difficult to review in PRs.
- **Study notes:** Verify operator ordering and tensor indices against `059` to ensure expected stage-to-stage progression (block14 -> block15 -> block16).

### `065.tflite`
- **Purpose:** Small residual/project fragment for **block_15_add/add** and **block_15_project** path.
- **Important symbols/configuration:** `serving_default`, `main`, `MLIR Converted.`; key names: `block_15_add/add`, `block_15_project_BN/FusedBatchNormV3`, `block_15_project/Conv2D`, and dependency on `block_14_add/add`.
- **Dependencies:** Pulls prior residual output (`block_14_add/add`) and current block-15 project branch.
- **Integration role:** Validates residual merge + projection continuity between block 14 and block 15.
- **Risks:** Regression risk if tensor naming/order changes across generated model shards; tiny files can still fail due to signature/schema mismatch.
- **Study notes:** Decode and confirm signature input/output tensors match how teflon test harness feeds this shard.

### `067.tflite`
- **Purpose:** Fragment focused on **block 16 depthwise + expand**.
- **Important symbols/configuration:** `TFL3`, `serving_default`, `main`, `MLIR Converted.`; names include `block_16_depthwise_relu/Relu6`, `block_16_depthwise_BN/FusedBatchNormV3`, `block_16_depthwise/depthwise`, `block_16_expand_relu/Relu6`, `block_16_expand_BN/FusedBatchNormV3`, `block_16_expand/Conv2D`.
- **Dependencies:** Self-referential within block 16 but still depends on incoming activations from prior blocks.
- **Integration role:** Extends the same MBConv-style test pattern into block 16; useful for checking repeated-kernel behavior and delegate stability on deeper layers.
- **Risks:** Binary-only storage impedes semantic review; inference differences can appear only at runtime/accuracy checks.
- **Study notes:** Treat as continuation of the `059 -> 063 -> 067` depthwise/expand chain; inspect with schema tools to map exact tensor I/O and operator versions.

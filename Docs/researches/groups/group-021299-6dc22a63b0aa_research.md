### `032.tflite`
- **Purpose:** Depthwise stage for MobileNetV2 block 7 in the MoveNet Lightning feature extractor path.
- **Important symbols/configuration:** `TFL3`, `MLIR Converted`, signature `serving_default`; key tensors include `block_7_depthwise/depthwise`, `block_7_depthwise_BN/FusedBatchNormV3`, `block_7_depthwise_relu/Relu6`, plus lineage references to `block_7_expand/Conv2D`.
- **Dependencies:** Depends on prior block-7 expand output (from earlier shard) and constant buffers embedded in this file.
- **Integration role:** Entry point of this work item’s block-7 bottleneck sequence before project/add shards (`033`/`034`).
- **Risks:** Binary-only diffability; tensor shapes/types are not directly visible in this dump; name-coupling to adjacent shards is strict.
- **Study notes:** Validate in Netron/`flatc` that input/output tensor indices line up with `033.tflite`.

### `033.tflite`
- **Purpose:** Project stage for block 7 (`1x1 Conv2D` + fused BN path naming).
- **Important symbols/configuration:** Tensors include `block_7_project/Conv2D1`, `block_7_project_BN/FusedBatchNormV3`; upstream lineage references block-7 depthwise tensors.
- **Dependencies:** Consumes block-7 depthwise output from `032`; uses internal weight/bias/buffer constants.
- **Integration role:** Produces projected branch tensor used by residual add in `034`.
- **Risks:** `Conv2D1` naming indicates split/export artifact; mismatched expected tensor names can break scripted chain execution.
- **Study notes:** Confirm this shard exposes exactly one logical project op path and the output is the add input expected by `034`.

### `034.tflite`
- **Purpose:** Residual merge for block 7 (`block_7_add/add`).
- **Important symbols/configuration:** Output tensor name `block_7_add/add`; references both `block_7_project_BN/.../Conv2D1` and `block_6_project_BN/.../Conv2D1`.
- **Dependencies:** Requires projected branch from `033` and skip branch from prior block-6 add/projection lineage.
- **Integration role:** Closes block-7 bottleneck and creates the residual tensor that seeds block 8.
- **Risks:** Add nodes are sensitive to tensor shape/scale parity; any upstream mismatch will fail here first.
- **Study notes:** Check that both add inputs share compatible shape/type metadata in decoded schema.

### `035.tflite`
- **Purpose:** Expand stage for block 8.
- **Important symbols/configuration:** `block_8_expand/Conv2D`, `block_8_expand_BN/FusedBatchNormV3`, `block_8_expand_relu/Relu6`; input lineage references `block_7_add/add`.
- **Dependencies:** Consumes residual output from `034`.
- **Integration role:** Starts block-8 bottleneck expansion before depthwise/project (`036`/`037`).
- **Risks:** Large embedded constant payload; opaque binary makes regression triage harder if weights drift.
- **Study notes:** Compare tensor naming continuity `block_7_add` -> `block_8_expand` for chain correctness.

### `036.tflite`
- **Purpose:** Depthwise stage for block 8.
- **Important symbols/configuration:** `block_8_depthwise/depthwise`, BN, and `Relu6`; upstream references to `block_8_expand/Conv2D`.
- **Dependencies:** Requires block-8 expand output from `035`.
- **Integration role:** Middle of block-8 bottleneck prior to projection (`037`).
- **Risks:** Depthwise kernels are backend-sensitive; this is a likely hotspot for NPU/CPU divergence.
- **Study notes:** Use this shard for isolated depthwise-conv correctness/perf checks.

### `037.tflite`
- **Purpose:** Project stage for block 8.
- **Important symbols/configuration:** `block_8_project/Conv2D1`, `block_8_project_BN/FusedBatchNormV3`; upstream references block-8 depthwise tensors.
- **Dependencies:** Consumes `036` output; constant buffers included.
- **Integration role:** Produces projected branch for residual add in `038`.
- **Risks:** Same naming/export fragility as other `Conv2D1` project shards.
- **Study notes:** Verify output tensor id maps to first add input in `038`.

### `038.tflite`
- **Purpose:** Residual merge for block 8 (`block_8_add/add`).
- **Important symbols/configuration:** Add output `block_8_add/add`; inputs reference `block_8_project...` and `block_7_add/add`.
- **Dependencies:** Needs projected branch from `037` plus skip branch from `034`.
- **Integration role:** Closes block 8 and feeds block 9 expansion.
- **Risks:** Cross-block skip dependency (`block_7_add`) increases ordering sensitivity in harnesses.
- **Study notes:** Good checkpoint shard for validating residual topology reconstruction.

### `039.tflite`
- **Purpose:** Expand stage for block 9.
- **Important symbols/configuration:** `block_9_expand/Conv2D`, BN, `Relu6`; input lineage points to `block_8_add/add`.
- **Dependencies:** Consumes output from `038`.
- **Integration role:** Starts block-9 bottleneck sequence.
- **Risks:** Another large constant blob; difficult to review with text diffs alone.
- **Study notes:** Confirm naming progression `block_8_add` -> `block_9_expand` matches model graph intent.

### `040.tflite`
- **Purpose:** Depthwise stage for block 9.
- **Important symbols/configuration:** `block_9_depthwise/depthwise`, BN, `Relu6`; lineage references `block_9_expand/Conv2D`.
- **Dependencies:** Requires `039` output.
- **Integration role:** Middle stage of block 9 before project in `041`.
- **Risks:** Depthwise op support/perf differences across teflon backends may surface here.
- **Study notes:** Pair this with `036` for cross-block depthwise behavior comparison.

### `041.tflite`
- **Purpose:** Project stage for block 9.
- **Important symbols/configuration:** `block_9_project/Conv2D1`, `block_9_project_BN/FusedBatchNormV3`; upstream depthwise references.
- **Dependencies:** Consumes `040` output.
- **Integration role:** Produces projected branch for residual add in `042`.
- **Risks:** Exported `Conv2D1` naming and per-shard tensor indexing can cause brittle automation.
- **Study notes:** Validate this output is consumed as first add operand in `042`.

### `042.tflite`
- **Purpose:** Residual merge for block 9 (`block_9_add/add`).
- **Important symbols/configuration:** Add output `block_9_add/add`; inputs reference `block_9_project...` and `block_8_add/add`.
- **Dependencies:** Requires projected path from `041` and skip path from `038`.
- **Integration role:** Final residual closure of this sequence before head conv shard.
- **Risks:** Add compatibility (shape/type) and chain-order errors are most visible at this junction.
- **Study notes:** Treat as structural checkpoint before transition from bottleneck stack to head conv.

### `043.tflite`
- **Purpose:** Post-bottleneck head convolution stage (`conv2d_1`) with explicit bias add.
- **Important symbols/configuration:** Tensors include `conv2d_1/Conv2D`, `conv2d_1/BiasAdd`, and `conv2d_1/bias1`; input lineage references `block_9_add/add`.
- **Dependencies:** Consumes `042` output; includes conv weights and bias constants in-file.
- **Integration role:** Transitions from stacked residual blocks into the next feature-extractor/head branch.
- **Risks:** Unlike block project shards, this includes explicit bias handling (`BiasAdd`), which can expose backend numeric/ordering inconsistencies.
- **Study notes:** Decode schema to verify whether `BiasAdd` is separate op or fused in export/runtime path; this affects delegate kernel mapping.

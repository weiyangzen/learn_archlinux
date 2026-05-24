### `167.tflite`
- **Purpose:** Large EfficientDet class-head shard; mostly packed parameters/constants with minimal readable graph text.
- **Important symbols/config:** `class_net/class-predict/BiasAdd`, `.../separable_conv2d`, `.../separable_conv2d_4`, `.../separable_conv2d/depthwise`, `BiasAdd_4`; `MLIR Converted`; `TFLite_Detection_PostProcess`.
- **Dependencies/integration:** Depends on TFLite ops for separable/depthwise conv and custom postprocess; integrates as class prediction block in teflon EfficientDet tests.
- **Risks/study notes:** Binary-heavy and hard to diff; likely weight-only deltas. Verify with FlatBuffer tooling (`flatc`/Netron) when debugging numeric regressions.

### `168.tflite`
- **Purpose:** Small graph slice around FPN cell-2 feature resample and one fused conv path.
- **Important symbols/config:** `fpn_cells/cell_2/fnode4/resample_2_8_9/max_pooling2d_10/MaxPool`; `fnode3/op_after_combine8/.../FusedBatchNormV3`, `BiasAdd`, `separable_conv2d`; `class_net/.../depthwise`.
- **Dependencies/integration:** TFLite MaxPool + folded BN/conv path; ends with `TFLite_Detection_PostProcess`.
- **Risks/study notes:** Operator naming implies tightly coupled FPN wiring; wrong tensor routing/order will silently change detections.

### `169.tflite`
- **Purpose:** FPN add/combine slice linking `fnode4`, `fnode2`, and `cell_1/fnode4` conv blocks.
- **Important symbols/config:** `fpn_cells/cell_2/fnode4/add_n/add`; `fnode2/op_after_combine7/...`; `cell_1/fnode4/op_after_combine9/...`.
- **Dependencies/integration:** Requires Add + separable conv stacks and shared class depthwise tensors.
- **Risks/study notes:** Multiple cross-cell merges increase shape-consistency risk; confirm all branch tensor dims at merge points.

### `170.tflite`
- **Purpose:** Activation + merge path around FPN node 4.
- **Important symbols/config:** `.../op_after_combine9/Relu6`, `.../add_n/add_1`, `.../resample_2_8_9/.../MaxPool`, `.../add_n/add`.
- **Dependencies/integration:** Uses Relu6, Add, MaxPool; includes standard detection postprocess tail.
- **Risks/study notes:** Relu6 placement is behavior-critical for quant-like clipping behavior even in float pipelines.

### `171.tflite`
- **Purpose:** Weight-rich depthwise block for `fnode4/op_after_combine9` plus class depthwise shard.
- **Important symbols/config:** `.../conv/separable_conv2d/depthwise1`, `.../conv/separable_conv2d/depthwise`, `class_net/class-predict/separable_conv2d_4/depthwise35`, `Relu6`, `add_n/add_1`.
- **Dependencies/integration:** Depthwise kernels feed both FPN node conv and class head branch.
- **Risks/study notes:** Large embedded constants suggest this file is a frequent source of checksum/serialization drift.

### `172.tflite`
- **Purpose:** FPN node-4 conv+BN fused segment with substantial parameter payload.
- **Important symbols/config:** `fnode4/op_after_combine9/bn/FusedBatchNormV3`, `.../conv/bias`, `.../BiasAdd`, `.../conv/separable_conv2d`, `.../depthwise1`.
- **Dependencies/integration:** Integrates immediately before/with node-4 activation/merge files.
- **Risks/study notes:** If BN folding is regenerated with different tooling, outputs may shift despite same topology.

### `173.tflite`
- **Purpose:** Bridge between box head (`box-0`) and class/FPN paths.
- **Important symbols/config:** `box_net/box-0/separable_conv2d_1/depthwise`, `box_net/box-0/separable_conv2d_4/depthwise`, `class_net/.../depthwise34`, plus `fnode4/op_after_combine9` references.
- **Dependencies/integration:** Shares class depthwise resources while introducing first box branch depthwise weights.
- **Risks/study notes:** Mixed box/class symbols in one artifact can obscure ownership when bisecting failures.

### `174.tflite`
- **Purpose:** Box head 0 post-activation/fused-conv stage.
- **Important symbols/config:** `box_net/Relu6_3`, `box-0-bn-4/FusedBatchNormV3`, `box-0/BiasAdd_1`, `box-0/separable_conv2d_11`, `box-0/separable_conv2d_1/depthwise`.
- **Dependencies/integration:** Standard TFLite conv/activation ops with shared class depthwise dependency.
- **Risks/study notes:** Head index (`box-0`) indicates anchor-scale-specific logic; accidental remap breaks multi-scale box output ordering.

### `175.tflite`
- **Purpose:** Box head 1 depthwise block and associated class shard link.
- **Important symbols/config:** `box-1/separable_conv2d_1/depthwise`, `box-1/separable_conv2d_4/depthwise`, `class_net/.../depthwise33`.
- **Dependencies/integration:** Continues per-head box pipeline sequence (head-1 variant).
- **Risks/study notes:** File also contains carry-over references to prior head symbols; verify actual subgraph boundaries with a FlatBuffer inspector.

### `176.tflite`
- **Purpose:** Fuller box head 1 fused conv path with large constants.
- **Important symbols/config:** `box_net/Relu6_4`, `box-1-bn-4/FusedBatchNormV3`, `box-1/BiasAdd_1`, `box-1/separable_conv2d_11`, `box-1/separable_conv2d_1`.
- **Dependencies/integration:** Mirrors head-0 pattern with head-1 parameters.
- **Risks/study notes:** Large numeric payload makes textual review ineffective; rely on op/tensor dumps for root cause analysis.

### `177.tflite`
- **Purpose:** Box head 2 depthwise + class depthwise connector shard.
- **Important symbols/config:** `box-2/separable_conv2d_1/depthwise`, `box-2/separable_conv2d_4/depthwise`, `class_net/.../depthwise32`.
- **Dependencies/integration:** Part of per-level box prediction stack.
- **Risks/study notes:** Similar naming across heads increases copy/paste/config mismatch risk during model updates.

### `178.tflite`
- **Purpose:** Fuller box head 2 fused stage with heavy parameters.
- **Important symbols/config:** `box_net/Relu6_5`, `box-2-bn-4/FusedBatchNormV3`, `box-2/BiasAdd_1`, `box-2/separable_conv2d_11`, `box-2/separable_conv2d_1`.
- **Dependencies/integration:** Head-2 counterpart to 174/176.
- **Risks/study notes:** Ensure head index and anchor mapping remain consistent through postprocess expectations.

### `179.tflite`
- **Purpose:** FPN extension to `fnode5` via resample path plus upstream conv reference.
- **Important symbols/config:** `fnode5/resample_2_9_10/max_pooling2d_11/MaxPool`; `fnode4/op_after_combine9/.../separable_conv2d`.
- **Dependencies/integration:** Adds higher-level FPN node connection before detection heads.
- **Risks/study notes:** MaxPool resample semantics can differ from resize-based variants; check model parity assumptions.

### `180.tflite`
- **Purpose:** Box prediction aggregation/output conv shard.
- **Important symbols/config:** `box_net/box-predict/BiasAdd_1`, `.../separable_conv2d_4`, `.../separable_conv2d_1`, `.../bias`, plus `BiasAdd_4`.
- **Dependencies/integration:** Likely final box logits convolution branch before `TFLite_Detection_PostProcess`.
- **Risks/study notes:** Contains multiple BiasAdd variants; verify which output tensor is consumed by postprocess input ordering.

### `181.tflite`
- **Purpose:** Class head 0 depthwise subgraph plus shared FPN link.
- **Important symbols/config:** `class_net/class-0/separable_conv2d_1/depthwise`, `class_net/class-0/separable_conv2d_4/depthwise`, `class_net/.../depthwise30`.
- **Dependencies/integration:** Begins per-class-head staged outputs tied to FPN node-4 features.
- **Risks/study notes:** Per-head class shards must align channel count/class ordering exactly with postprocess/class decode logic.

### `182.tflite`
- **Purpose:** Fuller class head 0 fused stage with large constants.
- **Important symbols/config:** `class_net/Relu6_3`, `class-0-bn-4/FusedBatchNormV3`, `class-0/BiasAdd_1`, `class-0/separable_conv2d_11`, `class-0/separable_conv2d_1`.
- **Dependencies/integration:** Class-head analogue of box head fused files.
- **Risks/study notes:** BN+bias fusion differences are a likely source of cross-runtime drift.

### `183.tflite`
- **Purpose:** Class head 1 depthwise-focused shard.
- **Important symbols/config:** `class-1/separable_conv2d_1/depthwise`, `class-1/separable_conv2d_4/depthwise`, `class_net/.../depthwise29`.
- **Dependencies/integration:** Sequential head variant for class prediction branch.
- **Risks/study notes:** Repetitive topology across heads means silent parameter mis-assignment is easy; validate tensor names, not just op counts.

### `184.tflite`
- **Purpose:** Fuller class head 1 fused stage.
- **Important symbols/config:** `class_net/Relu6_4`, `class-1-bn-4/FusedBatchNormV3`, `class-1/BiasAdd_1`, `class-1/separable_conv2d_11`, `class-1/separable_conv2d_1`.
- **Dependencies/integration:** Carries head-1-specific class weights through the same pipeline template.
- **Risks/study notes:** Large binary section limits code-review effectiveness; use structured graph dumps in CI artifacts.

### `185.tflite`
- **Purpose:** Class head 2 depthwise shard.
- **Important symbols/config:** `class-2/separable_conv2d_1/depthwise`, `class-2/separable_conv2d_4/depthwise`, `class_net/.../depthwise28`.
- **Dependencies/integration:** Third class-head scale branch.
- **Risks/study notes:** Confirm that head index to feature-level mapping matches EfficientDet design in test harness.

### `186.tflite`
- **Purpose:** Fuller class head 2 fused stage with high parameter volume.
- **Important symbols/config:** `class_net/Relu6_5`, `class-2-bn-4/FusedBatchNormV3`, `class-2/BiasAdd_1`, `class-2/separable_conv2d_11`, `class-2/separable_conv2d_1`.
- **Dependencies/integration:** Final per-head class fused path before shared predictor blocks.
- **Risks/study notes:** Any mismatch with 185’s depthwise shard will appear as late-stage class confidence distortion.

### `187.tflite`
- **Purpose:** Class predictor depthwise stage near final predictor consolidation.
- **Important symbols/config:** `class_net/class-predict/separable_conv2d_1/depthwise`, `class_net/.../depthwise27`, `.../depthwise110`.
- **Dependencies/integration:** Feeds final class predictor conv blocks, then detection postprocess.
- **Risks/study notes:** Multiple depthwise IDs suggest split kernels/variants; inspect tensor indices carefully during debugging.

### `188.tflite`
- **Purpose:** Large class predictor output shard (bias + separable conv) with extensive constants.
- **Important symbols/config:** `class_net/class-predict/BiasAdd_1`, `.../separable_conv2d_4`, `.../separable_conv2d_1`, `.../bias`, plus `BiasAdd_4`.
- **Dependencies/integration:** Central to final class logits generation in EfficientDet test model.
- **Risks/study notes:** Similar to `167.tflite`; potential duplicate/alternate export variant. Confirm checksum and consumer path to avoid loading wrong shard.

### `189.tflite`
- **Purpose:** Minimal FPN node-5 resample + prior node conv reference.
- **Important symbols/config:** `fnode5/resample_2_9_10/max_pooling2d_11/MaxPool`; `fnode4/op_after_combine9/...`.
- **Dependencies/integration:** Lightweight connectivity test artifact.
- **Risks/study notes:** Sparse graph means regressions here likely indicate wiring/shape issues, not learned weights.

### `190.tflite`
- **Purpose:** FPN node-5 merge with two upstream fused-conv contributors.
- **Important symbols/config:** `fnode5/add_n/add`; `fnode1/op_after_combine6/...`; `cell_1/fnode5/op_after_combine10/...`.
- **Dependencies/integration:** Cross-cell fusion point before class/box branches consume node-5 feature.
- **Risks/study notes:** Multi-input add node is sensitive to tensor layout consistency across cell levels.

### `191.tflite`
- **Purpose:** FPN node-5 activation/add/resample control slice.
- **Important symbols/config:** `fnode5/op_after_combine10/Relu6`, `add_n/add_1`, `resample_2_9_10/.../MaxPool`, `add_n/add`.
- **Dependencies/integration:** Companion to 189/190 around node-5 control flow.
- **Risks/study notes:** Relu6 + add ordering differences can alter activation range and downstream box/class logits.

### `192.tflite`
- **Purpose:** Node-5 depthwise-heavy shard plus class predictor depthwise link.
- **Important symbols/config:** `fnode5/op_after_combine10/conv/separable_conv2d/depthwise1`, `.../depthwise`, `class_net/.../depthwise26`, `Relu6/add_n/add_1`.
- **Dependencies/integration:** Connects FPN node-5 conv internals with class predictor chain.
- **Risks/study notes:** Dense constant region likely stores kernels; treat as binary artifact, not hand-editable source.

### `193.tflite`
- **Purpose:** Node-5 fused BN/conv parameter shard (final file in this batch).
- **Important symbols/config:** `fnode5/op_after_combine10/bn/FusedBatchNormV3`, `.../conv/bias`, `.../BiasAdd`, `.../conv/separable_conv2d`, `.../depthwise1`.
- **Dependencies/integration:** Completes node-5 conv stack and feeds into final prediction/postprocess chain.
- **Risks/study notes:** Same structural pattern as earlier fused-node files; useful anchor for automated consistency checks across node-4/node-5 exports.

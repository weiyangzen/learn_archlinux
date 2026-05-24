### 000.tflite
- Purpose: entry preprocessing shard for `serving_default_input:0`.
- Important symbols/config: `Cast`, signature name `serving_default`, metadata `MLIR Converted`.
- Dependencies/integration role: likely first stage before quantized backbone shards.
- Risks/study notes: verify source/target dtype for `Cast`; wrong assumption here propagates to every later shard.

### 001.tflite
- Purpose: explicit quantization handoff after initial cast path.
- Important symbols/config: `tfl.quantize`, `Cast`, `serving_default_input:0`.
- Dependencies/integration role: bridges float-ish input path into uint8/int8 operator chain.
- Risks/study notes: quantization scale/zero-point mismatch will create global accuracy drift.

### 002.tflite
- Purpose: arithmetic normalization micro-shard.
- Important symbols/config: ops `sub`, `Reshape`, `tfl.quantize`.
- Dependencies/integration role: likely adjusts tensor layout/value offset before first feature-extractor conv.
- Risks/study notes: check reshape target shape consistency with downstream conv expectations.

### 003.tflite
- Purpose: value scaling/offset stage.
- Important symbols/config: symbols `truediv_1;truediv_1/y1`, `sub`.
- Dependencies/integration role: continues input normalization path before core CNN blocks.
- Risks/study notes: division constant handling is sensitive to quantized rounding behavior.

### 004.tflite
- Purpose: final preprocessing arithmetic before backbone start.
- Important symbols/config: `sub_1`, constant-like `truediv_1;truediv_1/y1`.
- Dependencies/integration role: last small pre-backbone shard feeding Conv1 path.
- Risks/study notes: confirm op order (`sub` vs `div`) matches original training graph semantics.

### 005.tflite
- Purpose: first feature extractor convolution block.
- Important symbols/config: `Conv1/Conv2D`, `bn_Conv1/FusedBatchNormV3`, `Conv1_relu/Relu6`, depthwise tensor name `separable_conv2d_1/.../depthwise`.
- Dependencies/integration role: takes normalized input and produces first backbone activations.
- Risks/study notes: this is the first large weight-bearing shard; kernel format/layout errors are high-impact.

### 006.tflite
- Purpose: expanded depthwise stage after Conv1.
- Important symbols/config: `expanded_conv_depthwise/depthwise`, `expanded_conv_depthwise_BN/FusedBatchNormV3`, `expanded_conv_depthwise_relu/Relu6`.
- Dependencies/integration role: receives output of 005 and prepares projection path input.
- Risks/study notes: depthwise channel multiplier assumptions must match driver kernel implementation.

### 007.tflite
- Purpose: projection conv for expanded depthwise output.
- Important symbols/config: `expanded_conv_project/Conv2D1`, `expanded_conv_project_BN/FusedBatchNormV3`.
- Dependencies/integration role: closes early MobileNetV2-style bottleneck and feeds block-1 expand.
- Risks/study notes: 1x1 projection precision loss can bottleneck downstream keypoint quality.

### 008.tflite
- Purpose: block 1 expand stage.
- Important symbols/config: `block_1_expand/Conv2D`, `block_1_expand_BN`, `block_1_expand_relu/Relu6`, plus referenced depthwise path names.
- Dependencies/integration role: starts first repeated inverted-residual pattern.
- Risks/study notes: mixed naming (includes `kpt_regress_0/...`) suggests graph fusion/splitting artifacts; treat names as provenance, not strict block boundary.

### 009.tflite
- Purpose: block 1 depthwise stage.
- Important symbols/config: `block_1_depthwise/depthwise`, `block_1_depthwise_BN`, `block_1_depthwise_relu/Relu6`.
- Dependencies/integration role: consumes block-1 expand output and feeds projection stage.
- Risks/study notes: stride/padding correctness here affects spatial alignment for later residual adds.

### 010.tflite
- Purpose: block 1 projection stage.
- Important symbols/config: `block_1_project/Conv2D1`, `block_1_project_BN/FusedBatchNormV3`.
- Dependencies/integration role: generates residual branch endpoint used by later adds.
- Risks/study notes: verify output tensor shape/channels preserved for skip compatibility.

### 011.tflite
- Purpose: block 2 expand stage.
- Important symbols/config: `block_2_expand/Conv2D`, `block_2_expand_BN`, `block_2_expand_relu/Relu6`.
- Dependencies/integration role: begins next bottleneck sequence from block-1 projection output.
- Risks/study notes: cross-reference names to `block_3_depthwise_*` in same shard indicate partitioning by converter, not necessarily semantic block isolation.

### 012.tflite
- Purpose: block 2 depthwise stage.
- Important symbols/config: `block_2_depthwise/depthwise`, `block_2_depthwise_BN`, `block_2_depthwise_relu/Relu6`.
- Dependencies/integration role: middle stage in block-2 bottleneck.
- Risks/study notes: depthwise quantization sensitivity remains a common delegate mismatch point.

### 013.tflite
- Purpose: block 2 projection stage.
- Important symbols/config: `block_2_project/Conv2D1`, `block_2_project_BN/FusedBatchNormV3`.
- Dependencies/integration role: outputs tensor used by residual add in 014.
- Risks/study notes: projection output datatype must exactly match add peer tensor.

### 014.tflite
- Purpose: residual merge for block 2.
- Important symbols/config: `block_2_add/add` with two upstream tensors (`block_2_project...` and `block_1_project...`).
- Dependencies/integration role: first explicit skip-connection merge in this file set.
- Risks/study notes: add requires identical shape/quant params; any mismatch causes hard delegate fallback/failure.

### 015.tflite
- Purpose: side conv branch (`conv2d_3`) after block_2 residual.
- Important symbols/config: `conv2d_3/Conv2D`, `conv2d_3/BiasAdd`, `conv2d_3/bias1`.
- Dependencies/integration role: likely auxiliary/FPN-style feature adaptation path.
- Risks/study notes: bias quantization and accumulation width are key correctness checks.

### 016.tflite
- Purpose: block 3 expand stage from `block_2_add/add`.
- Important symbols/config: `block_3_expand/Conv2D`, `block_3_expand_BN`, `block_3_expand_relu/Relu6`.
- Dependencies/integration role: resumes main backbone progression after residual merge.
- Risks/study notes: ensure proper handoff from add output scale to conv input scale.

### 017.tflite
- Purpose: block 3 depthwise stage.
- Important symbols/config: `block_3_depthwise/depthwise`, `block_3_depthwise_BN`, `block_3_depthwise_relu/Relu6`.
- Dependencies/integration role: intermediary in block-3 bottleneck before projection.
- Risks/study notes: large packed weight buffer; kernel loader/indexing bugs here are expensive to debug.

### 018.tflite
- Purpose: block 3 projection stage.
- Important symbols/config: `block_3_project/Conv2D1`, `block_3_project_BN/FusedBatchNormV3`, reference to `separable_conv2d_1/...`.
- Dependencies/integration role: produces tensor feeding block-4 expand path.
- Risks/study notes: confirm this projection’s output channels match downstream expand input channels.

### 019.tflite
- Purpose: block 4 expand stage.
- Important symbols/config: `block_4_expand/Conv2D`, `block_4_expand_BN`, `block_4_expand_relu/Relu6`.
- Dependencies/integration role: starts next repeated bottleneck group from block-3 projection output.
- Risks/study notes: name references to `block_6_depthwise_*` imply converter-level naming leakage; don’t over-interpret as execution order change.

### 020.tflite
- Purpose: block 4 depthwise stage.
- Important symbols/config: `block_4_depthwise/depthwise`, `block_4_depthwise_BN`, `block_4_depthwise_relu/Relu6`.
- Dependencies/integration role: middle of block-4 bottleneck.
- Risks/study notes: depthwise stride/padding here impacts later residual compatibility.

### 021.tflite
- Purpose: block 4 projection stage.
- Important symbols/config: `block_4_project/Conv2D1`, `block_4_project_BN/FusedBatchNormV3`.
- Dependencies/integration role: generates one input for residual add in 022.
- Risks/study notes: projection output quant params should be checked against skip path tensor before add.

### 022.tflite
- Purpose: residual merge for block 4.
- Important symbols/config: `block_4_add/add` combining `block_4_project...` and `block_3_project...`.
- Dependencies/integration role: skip connection consolidating two backbone paths.
- Risks/study notes: add op is a common delegate conformance checkpoint; validate byte-exact CPU/NPU parity around this node.

### 023.tflite
- Purpose: block 5 expand stage.
- Important symbols/config: `block_5_expand/Conv2D`, `block_5_expand_BN`, `block_5_expand_relu/Relu6`.
- Dependencies/integration role: starts block-5 bottleneck from `block_4_add`.
- Risks/study notes: large tensor sizes increase memory pressure; good target for bandwidth profiling.

### 024.tflite
- Purpose: block 5 depthwise stage.
- Important symbols/config: `block_5_depthwise/depthwise`, `block_5_depthwise_BN`, `block_5_depthwise_relu/Relu6`.
- Dependencies/integration role: core spatial filtering stage before block-5 projection.
- Risks/study notes: depthwise quantized kernel correctness remains critical; watch for per-channel scale handling.

### 025.tflite
- Purpose: block 5 projection stage.
- Important symbols/config: `block_5_project/Conv2D1`, `block_5_project_BN/FusedBatchNormV3`.
- Dependencies/integration role: outputs tensor merged in 026 residual add.
- Risks/study notes: projection/skip shape invariants must hold exactly.

### 026.tflite
- Purpose: residual merge for block 5.
- Important symbols/config: `block_5_add/add` combining `block_5_project...` and `block_4_add/add`.
- Dependencies/integration role: closes block-5 skip connection and feeds subsequent branches.
- Risks/study notes: this is a graph synchronization point; mismatched tensor metadata causes cascade failures downstream.

### 027.tflite
- Purpose: side conv branch (`conv2d_2`) from `block_5_add`.
- Important symbols/config: `conv2d_2/Conv2D`, `conv2d_2/BiasAdd`, `conv2d_2/bias1`.
- Dependencies/integration role: likely feature adaptation/head-prep branch parallel to main bottleneck chain.
- Risks/study notes: verify this branch’s output is consumed where expected; easy to overlook in shard-by-shard testing.

### 028.tflite
- Purpose: block 6 expand stage.
- Important symbols/config: `block_6_expand/Conv2D`, `block_6_expand_BN`, `block_6_expand_relu/Relu6`.
- Dependencies/integration role: main-path progression from block-5 residual output.
- Risks/study notes: high channel counts and weight volume make this a good stress test for NPU tiling.

### 029.tflite
- Purpose: block 6 depthwise stage.
- Important symbols/config: `block_6_depthwise/depthwise`, `block_6_depthwise_BN`, `block_6_depthwise_relu/Relu6`.
- Dependencies/integration role: depthwise middle stage before block-6 projection.
- Risks/study notes: very large buffers; check for memory alignment/offset bugs in delegate serialization.

### 030.tflite
- Purpose: block 6 projection stage and transition toward later separable path.
- Important symbols/config: `block_6_project/Conv2D1`, `block_6_project_BN/FusedBatchNormV3`, `separable_conv2d/.../depthwise`.
- Dependencies/integration role: terminal of block-6 bottleneck, upstream of block-7 expand.
- Risks/study notes: tensor naming changes (`separable_conv2d` vs `separable_conv2d_1`) may indicate graph stage transition; confirm runtime mapping table handles both.

### 031.tflite
- Purpose: block 7 expand stage (input from block-6 projection) with references into later block-10 depthwise path.
- Important symbols/config: `block_7_expand/Conv2D`, `block_7_expand_BN`, `block_7_expand_relu/Relu6`, referenced `block_10_depthwise_*`.
- Dependencies/integration role: continues deeper backbone chain; this file is where this work item segment ends.
- Risks/study notes: cross-block naming (`block_10_*`) within a block-7 shard is a partition artifact candidate; validate actual execution topology from subgraph indices, not names alone.

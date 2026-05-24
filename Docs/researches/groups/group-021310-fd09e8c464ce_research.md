## [024.tflite](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/targets/teflon/tests/models/movenetthunder/024.tflite)
- Purpose: Serialized TFLite subgraph chunk around `block_5_depthwise`/`block_5_expand` path (MobileNetV2-style expand/depthwise stage in MoveNet Thunder).
- Important symbols/configuration: `TFL3` header, `serving_default`, `main`, `MLIR Converted.`, long op-name strings including `.../block_5_depthwise_relu/Relu6`, `.../block_5_depthwise_BN/FusedBatchNormV3`, and references to `block_6_depthwise`.
- Dependencies: Consumes tensors produced by prior block-5 expand/depthwise ops; forwards into block-6 depthwise-related nodes.
- Integration role: One of many sliced model artifacts used by Mesa Teflon tests to validate delegated execution on real graph fragments.
- Risks: Binary-only inspection hides exact op list/quant params; cross-node name chains make this fragile if graph-export naming changes.
- Study notes: Decode with FlatBuffer schema/Netron to confirm operator count, tensor shapes, quant scales, and exact input/output tensor indices.

## [025.tflite](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/targets/teflon/tests/models/movenetthunder/025.tflite)
- Purpose: Subgraph centered on `block_5_project/Conv2D` and `block_5_project_BN` (projection phase after block-5 depthwise).
- Important symbols/configuration: `.../block_5_project_BN/FusedBatchNormV3`, `.../block_5_project/Conv2D1`, plus upstream references to `block_5_depthwise_*` and `block_6_depthwise_*`.
- Dependencies: Takes block-5 depthwise path output; feeds residual/add path and then block-6 expansion chain.
- Integration role: Represents pointwise projection behavior and its constants; useful for testing conv/bias/bn folding behavior in delegate.
- Risks: `Conv2D` vs `Conv2D1` suffixes suggest graph-export aliasing; may complicate deterministic mapping in tooling.
- Study notes: Verify whether BN is separate op or already folded into conv weights in this artifact.

## [026.tflite](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/targets/teflon/tests/models/movenetthunder/026.tflite)
- Purpose: Residual add micrograph for `block_5_add/add`.
- Important symbols/configuration: Clear dual-input naming: `block_5_project_BN/.../Conv2D1` and `block_4_add/add`; contains `MLIR Converted.` + minimal graph metadata.
- Dependencies: Requires shape-compatible tensors from previous residual branch (`block_4_add`) and current projected branch (`block_5_project_BN`).
- Integration role: Validates elementwise add path and residual wiring correctness in isolated form.
- Risks: Any upstream quantization or shape drift breaks add compatibility immediately.
- Study notes: This file is a good anchor for tracing stage boundaries in the sliced model set.

## [027.tflite](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/targets/teflon/tests/models/movenetthunder/027.tflite)
- Purpose: Conv branch around `conv2d_2/Conv2D` + `conv2d_2/BiasAdd`, likely a feature-head/FPN side path.
- Important symbols/configuration: Names include `separable_conv2d_1/.../depthwise`, `conv2d_2/bias` (and `bias1` variant), and upstream `block_5_add/add`.
- Dependencies: Appears to consume block-5 residual output and depthwise-feature tensors; emits biased conv feature map.
- Integration role: Exercises standard conv+bias execution outside pure MBConv residual flow.
- Risks: Bias tensor naming inconsistency (`bias` vs `bias1`) can confuse automated symbol matching.
- Study notes: Confirm whether this artifact is part of backbone continuation or a detection/keypoint head branch.

## [028.tflite](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/targets/teflon/tests/models/movenetthunder/028.tflite)
- Purpose: `block_6_expand/Conv2D` stage artifact (expand phase after block-5 residual output).
- Important symbols/configuration: `block_6_expand_relu/Relu6`, `block_6_expand_BN/FusedBatchNormV3`, `block_6_expand/Conv2D`, with explicit input reference to `block_5_add/add`.
- Dependencies: Upstream dependency on `block_5_add`; downstream handoff to block-6 depthwise path.
- Integration role: Captures high-channel expansion step; typically weight-heavy and important for delegate conv throughput.
- Risks: Large constant payload makes this sensitive to corruption and increases test artifact size.
- Study notes: Check if per-channel quantization is used (common for performance-critical conv paths).

## [029.tflite](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/targets/teflon/tests/models/movenetthunder/029.tflite)
- Purpose: `block_6_depthwise` stage (depthwise conv + BN + ReLU6 chain).
- Important symbols/configuration: `block_6_depthwise_relu/Relu6`, `block_6_depthwise_BN/FusedBatchNormV3`, `block_6_depthwise/depthwise`, and upstream `block_6_expand_*` names.
- Dependencies: Consumes expanded block-6 activation; feeds block-6 project stage.
- Integration role: Validates depthwise execution path, usually a key accelerator capability checkpoint.
- Risks: Depthwise kernel layout/quant details are opaque in raw dump; mismatch with delegate kernel expectations is a common failure mode.
- Study notes: Confirm stride/padding and tensor channel count via schema decode; not safely inferable from this raw snippet alone.

## [030.tflite](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/targets/teflon/tests/models/movenetthunder/030.tflite)
- Purpose: Projection-stage artifact around `block_6_project_BN` and `block_6_project/Conv2D1`.
- Important symbols/configuration: Contains unusual mixed naming: `block_6_project_BN/.../block_6_project/Conv2D1` plus `block_9_project/Conv2D` in the same symbol chain.
- Dependencies: Upstream references to block-6 depthwise outputs; downstream likely into block-7 expand.
- Integration role: Bridge from depthwise stage back to narrower channels before next block family.
- Risks: Cross-block symbol (`block_9_project`) suggests graph-cut/export aliasing; easy source of misinterpretation in manual audits.
- Study notes: Treat node names as opaque IDs unless verified against full graph topology.

## [031.tflite](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/targets/teflon/tests/models/movenetthunder/031.tflite)
- Purpose: `block_7_expand` artifact (next MBConv expand step).
- Important symbols/configuration: `block_7_expand_relu/Relu6`, `block_7_expand_BN/FusedBatchNormV3`, `block_7_expand/Conv2D`, with input chain naming `block_6_project_BN/.../block_6_project/Conv2D1`; also references `block_10_depthwise_*`.
- Dependencies: Consumes projected block-6 output; connected (at least by naming) to later block-10 depthwise tensors.
- Integration role: Continues backbone progression into higher-capacity stage, likely at changed spatial/channel regime.
- Risks: Non-local name references (`block_10_*`) make boundary assumptions risky without full model map.
- Study notes: Validate whether this slice includes only expand op or a larger fused subgraph.

## [032.tflite](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/targets/teflon/tests/models/movenetthunder/032.tflite)
- Purpose: `block_7_depthwise` artifact (depthwise stage following 031’s expand).
- Important symbols/configuration: `block_7_depthwise_relu/Relu6`, `block_7_depthwise_BN/FusedBatchNormV3`, `block_7_depthwise/depthwise`, with upstream `block_7_expand_*` and non-local `block_10_depthwise_*` references.
- Dependencies: Takes block-7 expanded activations; participates in path that later interacts with block-10-named tensors.
- Integration role: Depthwise-heavy slice for delegate correctness/perf testing on realistic MoveNet Thunder fragments.
- Risks: Very large embedded constants and opaque quant metadata; hard to reason about numerics from hex dump alone.
- Study notes: Best next step is structured extraction (operators, tensors, quantization params) to build a verified stage-by-stage dependency table.

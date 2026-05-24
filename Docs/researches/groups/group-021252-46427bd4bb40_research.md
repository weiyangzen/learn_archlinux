### [230.tflite](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/targets/teflon/tests/models/efficientdet/230.tflite)
- **Purpose**: Large EfficientDet subgraph snapshot; contains substantial packed parameters and intermediate class-head ops.
- **Important symbols/config**: `class_net/class-predict/...separable_conv2d_3/_4`, `BiasAdd_3/_4`, `TFLite_Detection_PostProcess`, `MLIR Converted`.
- **Dependencies**: Prior class-head depthwise/pointwise outputs; TFLite runtime with custom detection postprocess op support.
- **Integration role**: Core class-prediction stage plus postprocess handoff tensor wiring.
- **Risks**: Huge binary blob; hard to diff/review; quantization/packing mismatches can silently break outputs.
- **Study notes**: Treat as parameter-heavy artifact; inspect with `flatc`/Netron if tensor-level validation is needed.

### [231.tflite](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/targets/teflon/tests/models/efficientdet/231.tflite)
- **Purpose**: Small graph fragment around FPN cell-2 feature combine and max-pool resample path.
- **Important symbols/config**: `fpn_cells/cell_2/fnode7/...max_pooling2d_13/MaxPool`, `fnode6/op_after_combine11/...`, `class_net/.../depthwise`.
- **Dependencies**: FPN feature maps from earlier nodes; class depthwise tensor.
- **Integration role**: Bridges FPN combine output into later class-head computations.
- **Risks**: FPN node-index coupling (`fnode6/7`) is brittle across model revisions.
- **Study notes**: Good anchor for validating resample semantics in backend tests.

### [232.tflite](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/targets/teflon/tests/models/efficientdet/232.tflite)
- **Purpose**: FPN add+activation subgraph (`add_n` + `Relu6`) with resample linkage.
- **Important symbols/config**: `fnode7/op_after_combine12/Relu6`, `fnode7/add_n/add`, `MaxPool`, `FusedBatchNormV3`.
- **Dependencies**: Cell-1/2 feature combine inputs and class depthwise path.
- **Integration role**: Produces activated fused FPN feature consumed by head convs.
- **Risks**: Relu6 clipping can hide numeric issues when validating quantized kernels.
- **Study notes**: Compare outputs here before/after backend changes to catch activation drift.

### [233.tflite](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/targets/teflon/tests/models/efficientdet/233.tflite)
- **Purpose**: Depthwise parameter-focused fragment for `fnode7 op_after_combine12`.
- **Important symbols/config**: `.../conv/separable_conv2d/depthwise1`, `.../depthwise`, `Relu6`, `add_n`.
- **Dependencies**: Same FPN combine path as 232.
- **Integration role**: Supplies concrete depthwise weights and wiring for one FPN-head step.
- **Risks**: Weight tensor corruption would only surface downstream in class/box scores.
- **Study notes**: Binary size suggests this file is mostly constants rather than graph complexity.

### [234.tflite](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/targets/teflon/tests/models/efficientdet/234.tflite)
- **Purpose**: Another expanded `fnode7 op_after_combine12` shard with BN/bias/conv tensors.
- **Important symbols/config**: `FusedBatchNormV3`, `conv/bias`, `BiasAdd`, `separable_conv2d`, `depthwise1`.
- **Dependencies**: FPN fused input and class depthwise activations.
- **Integration role**: Full op bundle (BN + conv + activation path) for one class-side feature node.
- **Risks**: Mixed op fusion assumptions may differ by backend (BN folding vs runtime BN).
- **Study notes**: Use for fusion-regression tests in teflon target.

### [235.tflite](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/targets/teflon/tests/models/efficientdet/235.tflite)
- **Purpose**: Box-head depthwise fragment (`box-0`) plus linkage from class/FPN path.
- **Important symbols/config**: `box_net/box-0/separable_conv2d_4/depthwise1`, `class_net/.../depthwise7`.
- **Dependencies**: Shared FPN feature map feeding first box branch.
- **Integration role**: Starts box prediction branch for one scale/location set.
- **Risks**: Cross-head coupling (class tensor names present in box shard) can confuse test wiring.
- **Study notes**: Distinguish head ownership by symbol prefix (`box_net` vs `class_net`).

### [236.tflite](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/targets/teflon/tests/models/efficientdet/236.tflite)
- **Purpose**: Box branch op bundle around `box-0` with `Relu6` and BN path.
- **Important symbols/config**: `box_net/Relu6_12`, `box-0-bn-7/FusedBatchNormV3`, `box-0/BiasAdd_4`, `separable_conv2d_41`.
- **Dependencies**: Box-0 depthwise output and corresponding FPN feature.
- **Integration role**: Produces finalized box-0 logits/features before reshape/postprocess stages.
- **Risks**: Relu6 + quantized BN ordering mistakes can alter bounding-box regression stability.
- **Study notes**: Validate op order exactly as encoded in names when reproducing graph.

### [237.tflite](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/targets/teflon/tests/models/efficientdet/237.tflite)
- **Purpose**: Box branch depthwise shard for `box-1`.
- **Important symbols/config**: `box_net/box-1/separable_conv2d_4/depthwise1`, `class_net/.../depthwise6`.
- **Dependencies**: Next FPN scale input.
- **Integration role**: Adds second scale box-head depthwise computation.
- **Risks**: Scale-index mismatch (`box-1` mapping) can swap anchor-level outputs.
- **Study notes**: Keep per-scale files aligned with post-concat ordering later.

### [238.tflite](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/targets/teflon/tests/models/efficientdet/238.tflite)
- **Purpose**: Full `box-1` op bundle (BN/bias/add/conv).
- **Important symbols/config**: `Relu6_13`, `box-1-bn-7/FusedBatchNormV3`, `BiasAdd_4`, `separable_conv2d_41`.
- **Dependencies**: `box-1` depthwise path and FPN output at its scale.
- **Integration role**: Produces second-scale box logits.
- **Risks**: Quantized constants differ per scale; accidental reuse breaks calibration.
- **Study notes**: Compare to 236 to verify only scale-specific parameters differ.

### [239.tflite](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/targets/teflon/tests/models/efficientdet/239.tflite)
- **Purpose**: Box branch depthwise shard for `box-2`.
- **Important symbols/config**: `box_net/box-2/separable_conv2d_4/depthwise1`, `class_net/.../depthwise5`.
- **Dependencies**: Third FPN scale feature.
- **Integration role**: Third box scale contribution before concat.
- **Risks**: Name-based automation can mis-handle numeric suffixes (`box-2` vs `box-0/1`).
- **Study notes**: Useful for per-scale unit tests isolating depthwise kernels.

### [240.tflite](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/targets/teflon/tests/models/efficientdet/240.tflite)
- **Purpose**: Full `box-2` op bundle with activation/BN/conv path.
- **Important symbols/config**: `Relu6_14`, `box-2-bn-7/FusedBatchNormV3`, `BiasAdd_4`, `separable_conv2d_41`.
- **Dependencies**: `box-2` depthwise tensor + FPN.
- **Integration role**: Final per-scale box branch output in this sequence.
- **Risks**: Last-scale output errors propagate directly into decoded boxes.
- **Study notes**: Cross-check output tensor order against concat model files (260/264).

### [241.tflite](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/targets/teflon/tests/models/efficientdet/241.tflite)
- **Purpose**: Shared `box-predict` depthwise stage (post per-scale branches).
- **Important symbols/config**: `box_net/box-predict/separable_conv2d_4/depthwise1`, references to `class_net/.../depthwise4`.
- **Dependencies**: Aggregated box-head feature inputs.
- **Integration role**: Moves from per-scale box branches into predictor-specific conv path.
- **Risks**: Cross-reference to class symbols indicates tightly packed export; easy to misread ownership.
- **Study notes**: Treat symbol names as exporter artifacts, not strict modular boundaries.

### [242.tflite](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/targets/teflon/tests/models/efficientdet/242.tflite)
- **Purpose**: Box-predict parameter-heavy artifact with bias/add/conv tensors.
- **Important symbols/config**: `box_net/box-predict/BiasAdd_4`, `separable_conv2d_4`, `bias11`.
- **Dependencies**: Output of `box-predict` depthwise op.
- **Integration role**: Final box predictor linearization before reshape/postprocess path.
- **Risks**: Large constant payload; silent corruption highly impactful.
- **Study notes**: Likely contains dominant box-regression kernel weights.

### [243.tflite](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/targets/teflon/tests/models/efficientdet/243.tflite)
- **Purpose**: Class branch depthwise shard for `class-0`.
- **Important symbols/config**: `class_net/class-0/separable_conv2d_4/depthwise1`, `class-predict/.../depthwise3`.
- **Dependencies**: Class-head per-scale feature stream.
- **Integration role**: First class-scale depthwise component.
- **Risks**: Scale-order errors here shift class logits across anchors.
- **Study notes**: Mirrors box branch pattern but in class namespace.

### [244.tflite](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/targets/teflon/tests/models/efficientdet/244.tflite)
- **Purpose**: Full class `class-0` op bundle (Relu6 + BN + conv + bias).
- **Important symbols/config**: `class_net/Relu6_12`, `class-0-bn-7/FusedBatchNormV3`, `BiasAdd_4`, `separable_conv2d_41`.
- **Dependencies**: `class-0` depthwise output.
- **Integration role**: Produces first class-scale logits/features.
- **Risks**: Activation/fusion ordering differences across backends can change confidence calibration.
- **Study notes**: Pair with 243 for complete class-0 path.

### [245.tflite](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/targets/teflon/tests/models/efficientdet/245.tflite)
- **Purpose**: Class depthwise shard for `class-1`.
- **Important symbols/config**: `class_net/class-1/separable_conv2d_4/depthwise1`, `class-predict/.../depthwise2`.
- **Dependencies**: Second class-scale features.
- **Integration role**: Adds class-1 scale depthwise path.
- **Risks**: Inconsistent quant params across scales can bias class distribution.
- **Study notes**: Structurally parallel to 243.

### [246.tflite](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/targets/teflon/tests/models/efficientdet/246.tflite)
- **Purpose**: Full class `class-1` op bundle and predictor feed-forward.
- **Important symbols/config**: `class_net/Relu6_13`, `class-1-bn-7/FusedBatchNormV3`, `BiasAdd_4`, `separable_conv2d_41`.
- **Dependencies**: `class-1` depthwise output.
- **Integration role**: Generates class-1 scale logits.
- **Risks**: File is very large; difficult manual regression auditing.
- **Study notes**: Compare with 244/248 to ensure only scale-specific constants differ.

### [247.tflite](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/targets/teflon/tests/models/efficientdet/247.tflite)
- **Purpose**: Class depthwise shard for `class-2`.
- **Important symbols/config**: `class_net/class-2/separable_conv2d_4/depthwise1`, `class-predict/.../depthwise1`.
- **Dependencies**: Third class-scale features.
- **Integration role**: Third class-scale depthwise path.
- **Risks**: Name collisions (`depthwise1` suffix reuse) can confuse scripted extraction.
- **Study notes**: Keep full tensor path strings when indexing artifacts.

### [248.tflite](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/targets/teflon/tests/models/efficientdet/248.tflite)
- **Purpose**: Full class `class-2` op bundle.
- **Important symbols/config**: `Relu6_14`, `class-2-bn-7/FusedBatchNormV3`, `BiasAdd_4`, `separable_conv2d_41`.
- **Dependencies**: `class-2` depthwise output.
- **Integration role**: Completes per-scale class branch set.
- **Risks**: Any mismatch here affects final class concat uniformly.
- **Study notes**: Final class-scale block before predictor-level tensors.

### [249.tflite](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/targets/teflon/tests/models/efficientdet/249.tflite)
- **Purpose**: Predictor depthwise bundle for final class prediction head (`depthwise210` naming).
- **Important symbols/config**: `class_net/class-predict/separable_conv2d_4/depthwise210`, `.../depthwise110`.
- **Dependencies**: Aggregated class branch features.
- **Integration role**: Final class-predict depthwise stage feeding bias-add logits.
- **Risks**: Non-standard suffixes (`210/110`) suggest export-specific naming; easy to mis-map.
- **Study notes**: Validate tensor linkage via flatbuffer indices, not just names.

### [250.tflite](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/targets/teflon/tests/models/efficientdet/250.tflite)
- **Purpose**: Very large class-predict bias/add/conv parameter artifact (final class logits stage).
- **Important symbols/config**: `class_net/class-predict/BiasAdd_4`, `separable_conv2d_4`, `bias11`, `TFLite_Detection_PostProcess`.
- **Dependencies**: Output from predictor depthwise stage (249).
- **Integration role**: Produces final class logits before reshape/concat and postprocess.
- **Risks**: High-impact constant blob; difficult diffability and provenance tracking.
- **Study notes**: Keep checksum/versioning strict for this file in CI.

### [251.tflite](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/targets/teflon/tests/models/efficientdet/251.tflite)
- **Purpose**: Small reshape fragment for class outputs.
- **Important symbols/config**: `Reshape`, `Reshape_8/shape`, input from `class-predict/BiasAdd`.
- **Dependencies**: Final class logits tensor.
- **Integration role**: Converts class logits to postprocess-friendly layout.
- **Risks**: Wrong reshape shape breaks downstream concat/detection decode.
- **Study notes**: One-op utility model; good for shape-contract tests.

### [252.tflite](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/targets/teflon/tests/models/efficientdet/252.tflite)
- **Purpose**: Small reshape fragment for box outputs.
- **Important symbols/config**: `Reshape_1`, `Reshape_9/shape`, source from `box-predict/BiasAdd`.
- **Dependencies**: Final box logits/regression tensor.
- **Integration role**: Box tensor layout normalization before concat/postprocess.
- **Risks**: Shape mismatch can swap coordinate channels.
- **Study notes**: Mirror of 251 in box namespace.

### [253.tflite](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/targets/teflon/tests/models/efficientdet/253.tflite)
- **Purpose**: Class reshape for another predictor slice (`BiasAdd_1`).
- **Important symbols/config**: `Reshape_2`, `Reshape_8/shape`, `separable_conv2d_1`.
- **Dependencies**: Class predictor sub-branch 1.
- **Integration role**: Part of multi-slice class output assembly.
- **Risks**: Slice ordering errors cause class-channel interleaving bugs.
- **Study notes**: Likely one of several parallel head slices (see 255/257/259).

### [254.tflite](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/targets/teflon/tests/models/efficientdet/254.tflite)
- **Purpose**: Box reshape counterpart to 253 (`BiasAdd_1`).
- **Important symbols/config**: `Reshape_3`, `Reshape_9/shape`, `box-predict/separable_conv2d_1`.
- **Dependencies**: Box predictor sub-branch 1.
- **Integration role**: Box slice layout preparation.
- **Risks**: Box/class slice count skew can break final concat alignment.
- **Study notes**: Keep class/box reshape indices paired.

### [255.tflite](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/targets/teflon/tests/models/efficientdet/255.tflite)
- **Purpose**: Class reshape for sub-branch 2 (`BiasAdd_2`).
- **Important symbols/config**: `Reshape_4`, `Reshape_8/shape`, `separable_conv2d_2`.
- **Dependencies**: Class predictor sub-branch 2.
- **Integration role**: Adds class slice into later concat sequence.
- **Risks**: Incorrect branch indexing creates silent permutation bugs.
- **Study notes**: Sequence appears incremental: `_1/_2/_3/_4`.

### [256.tflite](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/targets/teflon/tests/models/efficientdet/256.tflite)
- **Purpose**: Box reshape for sub-branch 2 (`BiasAdd_2`).
- **Important symbols/config**: `Reshape_5`, `Reshape_9/shape`, `box-predict/separable_conv2d_2`.
- **Dependencies**: Box predictor sub-branch 2.
- **Integration role**: Box slice layout prep for concat.
- **Risks**: Same as 255; especially ordering consistency across class/box heads.
- **Study notes**: Lightweight model, mostly metadata + one reshape op.

### [257.tflite](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/targets/teflon/tests/models/efficientdet/257.tflite)
- **Purpose**: Class reshape for sub-branch 3 (`BiasAdd_3`).
- **Important symbols/config**: `Reshape_6`, `Reshape_8/shape`, `separable_conv2d_3`.
- **Dependencies**: Class predictor sub-branch 3.
- **Integration role**: Penultimate class slice before final branch.
- **Risks**: Off-by-one in concat ordering.
- **Study notes**: Naming suggests intended merge with 251/253/255/259.

### [258.tflite](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/targets/teflon/tests/models/efficientdet/258.tflite)
- **Purpose**: Box reshape for sub-branch 3 (`BiasAdd_3`).
- **Important symbols/config**: `Reshape_7`, `Reshape_9/shape`, `box-predict/separable_conv2d_3`.
- **Dependencies**: Box predictor sub-branch 3.
- **Integration role**: Penultimate box slice for merge.
- **Risks**: Shape/axis mismatches surface only at final decode stage.
- **Study notes**: Pair with class-side 257 for branch-3 validation.

### [259.tflite](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/targets/teflon/tests/models/efficientdet/259.tflite)
- **Purpose**: Class reshape for final predictor branch (`BiasAdd_4` + `bias11`).
- **Important symbols/config**: `Reshape_8`, `Reshape_8/shape`, `class-predict/separable_conv2d_4`.
- **Dependencies**: Final class predictor branch output.
- **Integration role**: Final class slice entering class concat.
- **Risks**: Last branch omission truncates class channels.
- **Study notes**: Likely terminal reshape consumed by concat in 260/261 path.

### [260.tflite](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/targets/teflon/tests/models/efficientdet/260.tflite)
- **Purpose**: Multi-input concat + reshape aggregator graph.
- **Important symbols/config**: `concat`, inputs from `Reshape`, `Reshape_2/4/6/8`.
- **Dependencies**: Multiple reshaped head slices.
- **Integration role**: Reassembles split head outputs into one contiguous tensor.
- **Risks**: Input ordering in concat is critical; metadata-only mistakes change semantics.
- **Study notes**: Central join point for sharded-head testing.

### [261.tflite](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/targets/teflon/tests/models/efficientdet/261.tflite)
- **Purpose**: Concat + `Sigmoid` stage.
- **Important symbols/config**: `concat`, `Sigmoid`.
- **Dependencies**: Aggregated logits from prior concat/reshape pipeline.
- **Integration role**: Applies probability activation before postprocess.
- **Risks**: Precision differences in sigmoid implementation affect confidence thresholds.
- **Study notes**: Small but high-sensitivity op for numerical parity tests.

### [262.tflite](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/targets/teflon/tests/models/efficientdet/262.tflite)
- **Purpose**: Two-step sigmoid-related fragment (`Sigmoid` and `Sigmoid1`).
- **Important symbols/config**: `Sigmoid1`, `Sigmoid`.
- **Dependencies**: Prior activated or concatenated logits.
- **Integration role**: Secondary activation/refinement stage in split export.
- **Risks**: Double-activation risk if integrated incorrectly.
- **Study notes**: Verify call graph to ensure this is not redundantly chained with 261.

### [263.tflite](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/targets/teflon/tests/models/efficientdet/263.tflite)
- **Purpose**: Box-predict reshape (`Reshape_9`) tied to `BiasAdd_4`.
- **Important symbols/config**: `Reshape_9`, `box-predict/BiasAdd_4`, `bias11`.
- **Dependencies**: Final box predictor output.
- **Integration role**: Final box tensor formatting before merge/postprocess.
- **Risks**: Misread as generic reshape; actually branch-terminal layout op.
- **Study notes**: Complements class-side `Reshape_8` patterns.

### [264.tflite](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/targets/teflon/tests/models/efficientdet/264.tflite)
- **Purpose**: `concat_1` aggregator over odd-numbered reshapes (`Reshape_1/3/5/7/9`).
- **Important symbols/config**: `concat_1`, multiple reshape inputs.
- **Dependencies**: Box-side reshaped slices.
- **Integration role**: Reassembles split box outputs.
- **Risks**: Branch count/order must match class-side assembly and decode assumptions.
- **Study notes**: Key file for validating box concat axis/order.

### [265.tflite](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/targets/teflon/tests/models/efficientdet/265.tflite)
- **Purpose**: Final lightweight graph with `concat_1` and `tfl.dequantize`.
- **Important symbols/config**: `tfl.dequantize`, `concat_1`.
- **Dependencies**: Quantized concatenated outputs from prior stage.
- **Integration role**: Converts assembled quantized outputs to dequantized form for downstream postprocess or comparison.
- **Risks**: Dequant scale/zero-point mismatch causes large decode drift.
- **Study notes**: Critical endpoint for backend quantization correctness checks.

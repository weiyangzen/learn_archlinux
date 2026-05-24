# group-021322-d769bae63560 research notes
Scope note: all findings are from visible FlatBuffer strings in each binary snippet (no full graph decode).

### `000.tflite`
- **Purpose**: Stem block model shard (initial `Conv/Relu6`) for SSD MobileNetV2.
- **Important symbols/config**: `normalized_input_image_tensor`, `FeatureExtractor/MobilenetV2/Conv/*`, `Conv2D_Fold`, `BatchNorm_Fold/bias`, `weights_quant/FakeQuantWithMinMaxVars`, `TFLite_Detection_PostProcess`, `MLIR Converted`, subgraph `main`.
- **Dependencies**: TFLite runtime + custom postprocess op; quantized weight tensors.
- **Integration role**: Entry-point style shard (only file explicitly naming normalized input tensor).
- **Risks**: Binary-only review; postprocess params not human-readable here.
- **Study notes**: Decode with `flatc --raw-binary` or Netron to confirm tensor shapes and quant scales.

### `001.tflite`
- **Purpose**: Early depthwise block shard (`expanded_conv/depthwise`) plus stem references.
- **Important symbols/config**: `expanded_conv/depthwise/*`, `depthwise_Fold`, `BatchNorm_Fold/bias`, `weights_quant/FakeQuantWithMinMaxVars`, stem `Conv/*`.
- **Dependencies**: Same TFLite/custom-op stack; quantized kernels.
- **Integration role**: Bridges stem conv output into first MobileNetV2 depthwise stage.
- **Risks**: Cross-reference to other block tensors suggests tight ordering assumptions.
- **Study notes**: Validate expected input/output channels against neighboring shard 000/002.

### `002.tflite`
- **Purpose**: `expanded_conv/project` projection shard.
- **Important symbols/config**: `expanded_conv/project/add_fold`, `project/Conv2D_Fold`, `project/BatchNorm_Fold/bias(1)`, quant fake-quant symbols; also references depthwise block names.
- **Dependencies**: Quantized pointwise conv path + postprocess op.
- **Integration role**: Projects depthwise features into residual-compatible width.
- **Risks**: Presence of both `bias` and `bias1` labels may indicate fused variant handling differences.
- **Study notes**: Confirm whether this shard exports residual add input for later tiny add-only shards.

### `003.tflite`
- **Purpose**: `expanded_conv_1/expand` stage shard.
- **Important symbols/config**: `expanded_conv_1/expand/{Relu6,add_fold,Conv2D_Fold,BatchNorm_Fold/bias}`, plus upstream `expanded_conv/project/*`.
- **Dependencies**: TFLite quantized conv + fold-fused BN.
- **Integration role**: Starts block-1 expansion branch after block-0 projection.
- **Risks**: References to `expanded_conv_12/project/Conv2D_Fold` in names imply reused/folded naming from training graph; can confuse tooling.
- **Study notes**: Map canonical layer index vs exported string names before automated diffing.

### `004.tflite`
- **Purpose**: `expanded_conv_1/depthwise` shard.
- **Important symbols/config**: `depthwise_Fold`, `BatchNorm_Fold/bias`, fake-quant symbols; paired with `expanded_conv_1/expand/*`.
- **Dependencies**: Depthwise kernel support in backend.
- **Integration role**: Depthwise stage of block 1, following 003.
- **Risks**: Backend bugs usually surface here first (depthwise stride/padding edge cases).
- **Study notes**: Prioritize kernel validation on this shard for teflon backend bring-up.

### `005.tflite`
- **Purpose**: `expanded_conv_1/project` shard with detection head coupling.
- **Important symbols/config**: `expanded_conv_1/project/*`, `BoxPredictor_5/BoxEncodingPredictor/Conv2D`.
- **Dependencies**: Pointwise projection + box-predictor path references.
- **Integration role**: Connects feature extractor block-1 output into predictor-related branch.
- **Risks**: Mixing backbone and predictor symbols increases shape/anchor mismatch risk if reordered.
- **Study notes**: Verify tensor consumers in downstream shards include both residual and predictor inputs.

### `006.tflite`
- **Purpose**: `expanded_conv_2/expand` shard.
- **Important symbols/config**: `expanded_conv_2/expand/*`, plus incoming `expanded_conv_1/project/*`.
- **Dependencies**: Quantized pointwise conv.
- **Integration role**: Begins block-2 expansion stage.
- **Risks**: Large quantized blobs; hard to sanity-check without decompilation.
- **Study notes**: Use graph extraction to confirm activation range and relu6 clamp placement.

### `007.tflite`
- **Purpose**: `expanded_conv_2/depthwise` shard.
- **Important symbols/config**: `expanded_conv_2/depthwise/*`, fake-quant depthwise weights.
- **Dependencies**: Depthwise operator correctness.
- **Integration role**: Middle of block-2 feature transform.
- **Risks**: Potential mismatch between depthwise channel multiplier and projected channels.
- **Study notes**: Compare tensor dims with 006 output + 008 input once decoded.

### `008.tflite`
- **Purpose**: `expanded_conv_2/project` shard with predictor coupling.
- **Important symbols/config**: `expanded_conv_2/project/*`, `BoxPredictor_5/BoxEncodingPredictor/Conv2D`.
- **Dependencies**: Pointwise projection and predictor branch.
- **Integration role**: Produces block-2 projected output and feeds residual/add path.
- **Risks**: Shared predictor symbol may hide branching assumptions.
- **Study notes**: Check whether this shard is used for regression head calibration tests.

### `009.tflite`
- **Purpose**: Tiny residual-add shard (`expanded_conv_2/add`).
- **Important symbols/config**: `FeatureExtractor/MobilenetV2/expanded_conv_2/add` + references to block-1 and block-2 project add-fold outputs.
- **Dependencies**: Elementwise add op + matching quant params.
- **Integration role**: Explicit residual merge point between consecutive blocks.
- **Risks**: Add requires exact scale/zero-point compatibility; common quantization failure point.
- **Study notes**: Good minimal target for quantized ADD backend validation.

### `010.tflite`
- **Purpose**: `expanded_conv_3/expand` shard.
- **Important symbols/config**: `expanded_conv_3/expand/*`, input ref from `expanded_conv_2/add`.
- **Dependencies**: Quantized expand conv path.
- **Integration role**: Starts block-3 after residual merge.
- **Risks**: Wrong residual output selection can silently skew feature maps.
- **Study notes**: Confirm producer-consumer wiring from 009 in harness manifest.

### `011.tflite`
- **Purpose**: `expanded_conv_3/depthwise` shard.
- **Important symbols/config**: `expanded_conv_3/depthwise/{Relu6,add_fold,depthwise_Fold,BatchNorm_Fold/bias}`.
- **Dependencies**: Depthwise backend kernel.
- **Integration role**: Block-3 middle transform.
- **Risks**: Depthwise + relu6 fusion may differ across backends.
- **Study notes**: Compare numerics against CPU reference with per-channel tolerance.

### `012.tflite`
- **Purpose**: `expanded_conv_3/project` shard.
- **Important symbols/config**: `expanded_conv_3/project/*`, includes both `bias` and `bias1` variants.
- **Dependencies**: Pointwise projection + quant fake-quant params.
- **Integration role**: Block-3 projection output for next block/add stage.
- **Risks**: Ambiguous bias naming can complicate automated tensor matching scripts.
- **Study notes**: Normalize tensor names when building regression tooling.

### `013.tflite`
- **Purpose**: `expanded_conv_4/expand` shard.
- **Important symbols/config**: `expanded_conv_4/expand/*`, receives from `expanded_conv_3/project/*`.
- **Dependencies**: Quantized expand conv.
- **Integration role**: Begins block-4 transformations.
- **Risks**: Layer-index jumps in names (`expanded_conv_6/depthwise` refs) may mislead naive dependency parsing.
- **Study notes**: Build dependency graph from tensor IDs, not only string prefixes.

### `014.tflite`
- **Purpose**: `expanded_conv_4/depthwise` shard.
- **Important symbols/config**: `expanded_conv_4/depthwise/*`, depthwise fake-quant.
- **Dependencies**: Depthwise op + relu6.
- **Integration role**: Block-4 depthwise stage.
- **Risks**: Potential stride/padding mismatch if backend op mapping differs from TFLite semantics.
- **Study notes**: Add stride/padding assertions in test harness metadata.

### `015.tflite`
- **Purpose**: `expanded_conv_4/project` shard.
- **Important symbols/config**: `expanded_conv_4/project/*`, references `expanded_conv_5/project/Conv2D_Fold`.
- **Dependencies**: Pointwise projection path.
- **Integration role**: Block-4 projected output before residual-add shard.
- **Risks**: Cross-block symbol references suggest fused-training naming; can hide true boundaries.
- **Study notes**: Track by op order and tensor indices, not symbol text alone.

### `016.tflite`
- **Purpose**: Tiny residual-add shard (`expanded_conv_4/add`).
- **Important symbols/config**: `expanded_conv_4/add`, links block-3 and block-4 project paths.
- **Dependencies**: Quantized ADD.
- **Integration role**: Residual merge for transition into block 5.
- **Risks**: Quantized add saturation/clipping issues.
- **Study notes**: Use this as a minimal additive correctness test vector.

### `017.tflite`
- **Purpose**: `expanded_conv_5/expand` shard.
- **Important symbols/config**: `expanded_conv_5/expand/*`, input from `expanded_conv_4/add`.
- **Dependencies**: Pointwise expand conv.
- **Integration role**: Begins block-5.
- **Risks**: If add output scale is off, downstream conv numerics drift heavily.
- **Study notes**: Check end-to-end block output against reference after this stage.

### `018.tflite`
- **Purpose**: `expanded_conv_5/depthwise` shard.
- **Important symbols/config**: `expanded_conv_5/depthwise/*`, depthwise fake-quant tensors.
- **Dependencies**: Depthwise kernel path.
- **Integration role**: Block-5 depthwise transform.
- **Risks**: Backend-specific depthwise optimizations may change rounding.
- **Study notes**: Capture per-channel error stats, not just aggregate MSE.

### `019.tflite`
- **Purpose**: `expanded_conv_5/project` shard.
- **Important symbols/config**: `expanded_conv_5/project/{add_fold,Conv2D_Fold,BatchNorm_Fold/bias(1)}`.
- **Dependencies**: Pointwise projection + quant params.
- **Integration role**: Produces block-5 projected output.
- **Risks**: Projected output scale must match residual add consumer (020/021 path).
- **Study notes**: Confirm quant metadata consistency at handoff.

### `020.tflite`
- **Purpose**: Tiny add-focused shard (`expanded_conv_5/add`) with prior add references.
- **Important symbols/config**: `expanded_conv_5/add`, `expanded_conv_4/add`, plus block-5 project add-fold.
- **Dependencies**: Elementwise add.
- **Integration role**: Residual merge point into block-6 expand.
- **Risks**: Multiple add sources raise risk of miswired test harness inputs.
- **Study notes**: Explicitly document expected tensor input order in test code.

### `021.tflite`
- **Purpose**: `expanded_conv_6/expand` shard.
- **Important symbols/config**: `expanded_conv_6/expand/*`, input from `expanded_conv_5/add`.
- **Dependencies**: Quantized expand conv + relu6.
- **Integration role**: Starts block-6.
- **Risks**: Large packed constants; easy to mismatch file-to-layer mapping.
- **Study notes**: Keep an external index mapping shard file -> logical layer.

### `022.tflite`
- **Purpose**: `expanded_conv_6/depthwise` shard.
- **Important symbols/config**: `expanded_conv_6/depthwise/*`, depthwise fake-quant.
- **Dependencies**: Depthwise kernel + folded BN bias.
- **Integration role**: Block-6 middle stage.
- **Risks**: Depthwise rounding differences can affect detection head confidence.
- **Study notes**: Include this shard in backend conformance suite with strict reference.

### `023.tflite`
- **Purpose**: `expanded_conv_6/project` shard with bridge to later conv.
- **Important symbols/config**: `expanded_conv_6/project/*`, `layer_19_1_Conv2d_5_1x1_64/Conv2D_Fold`.
- **Dependencies**: Projection conv and later head/backbone link tensor.
- **Integration role**: Transition from block-6 into block-7 and higher-level feature path.
- **Risks**: Cross-layer bridge symbol implies this output is reused; breakage has broad impact.
- **Study notes**: Mark as high-value checkpoint tensor for debugging.

### `024.tflite`
- **Purpose**: `expanded_conv_7/expand` shard.
- **Important symbols/config**: `expanded_conv_7/expand/*`, references `expanded_conv_10/depthwise/depthwise_Fold`.
- **Dependencies**: Expand conv path + relu6.
- **Integration role**: Begins block-7 stage.
- **Risks**: Forward references in symbol names may confuse static analyzers.
- **Study notes**: Resolve dependencies by tensor graph, not lexical layer number.

### `025.tflite`
- **Purpose**: `expanded_conv_7/depthwise` shard.
- **Important symbols/config**: `expanded_conv_7/depthwise/*`, depthwise fake-quant.
- **Dependencies**: Depthwise kernel support.
- **Integration role**: Block-7 depthwise transform.
- **Risks**: Quantized depthwise precision sensitivity in later detection features.
- **Study notes**: Compare output drift vs block-6 depthwise to spot cumulative error.

### `026.tflite`
- **Purpose**: `expanded_conv_7/project` shard with layer-19 bridge reference.
- **Important symbols/config**: `expanded_conv_7/project/*`, `layer_19_1_Conv2d_5_1x1_64/Conv2D_Fold`.
- **Dependencies**: Projection conv + shared downstream consumer.
- **Integration role**: Produces block-7 projected features for residual add and later head.
- **Risks**: Shared consumer coupling increases integration fragility.
- **Study notes**: Validate both residual and non-residual consumer paths.

### `027.tflite`
- **Purpose**: Tiny residual-add shard (`expanded_conv_7/add`).
- **Important symbols/config**: `expanded_conv_7/add`, refs to block-6 and block-7 project add-fold outputs.
- **Dependencies**: Quantized ADD.
- **Integration role**: Merge point before block-8 expand.
- **Risks**: Incorrect input tensor ordering can pass shape checks but fail numerically.
- **Study notes**: Add deterministic per-input checksum checks in tests.

### `028.tflite`
- **Purpose**: `expanded_conv_8/expand` shard.
- **Important symbols/config**: `expanded_conv_8/expand/*`, linked to `expanded_conv_10/depthwise/depthwise_Fold`.
- **Dependencies**: Expand conv + quant params.
- **Integration role**: Starts block-8 transformation.
- **Risks**: Reused downstream depthwise symbol reference hints non-local coupling.
- **Study notes**: Track this shard as part of path leading into deeper feature maps.

### `029.tflite`
- **Purpose**: `expanded_conv_8/depthwise` shard.
- **Important symbols/config**: `expanded_conv_8/depthwise/*`, depthwise fake-quant symbols.
- **Dependencies**: Depthwise backend op.
- **Integration role**: Block-8 depthwise stage.
- **Risks**: Depthwise numeric instability compounded by preceding residual chain.
- **Study notes**: Keep per-shard golden outputs to isolate regression quickly.

### `030.tflite`
- **Purpose**: `expanded_conv_8/project` shard with layer-19 bridge.
- **Important symbols/config**: `expanded_conv_8/project/*`, `layer_19_1_Conv2d_5_1x1_64/Conv2D_Fold`.
- **Dependencies**: Projection conv + shared later feature consumer.
- **Integration role**: Final projected output in this file range before add-only shard 031.
- **Risks**: Mis-scaling here propagates to both residual and deeper feature heads.
- **Study notes**: Treat as checkpoint tensor for block-8 validation.

### `031.tflite`
- **Purpose**: Tiny residual-add shard (`expanded_conv_8/add`).
- **Important symbols/config**: `expanded_conv_8/add`, plus refs to `expanded_conv_7/add` and `expanded_conv_8/project/add_fold`.
- **Dependencies**: Quantized ADD + postprocess op presence.
- **Integration role**: Residual merge closing this segment (000–031) of staged MobileNetV2 execution.
- **Risks**: Quant add compatibility and ordering errors are primary failure modes.
- **Study notes**: Use as a fast smoke test for residual correctness before running larger shards.

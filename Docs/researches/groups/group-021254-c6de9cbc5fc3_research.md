## `007.tflite`
- **Purpose:** Branch-1 compute shard for InceptionV1 `Mixed_3b`, carrying the `Conv2d_0a_1x1 -> Conv2d_0b_3x3` path with embedded constants.
- **Important symbols/config:** `TFL3`, `MLIR Converted.`, `main`; tensor/op names include `.../Branch_1/Conv2d_0a_1x1/...`, `.../Branch_1/Conv2d_0b_3x3/...`, `Conv2D_Fold`, `BatchNorm_Fold/bias`, `weights_quant/FakeQuantWithMinMaxVars`.
- **Dependencies:** TensorFlow Lite FlatBuffer runtime/schema; quantized Conv2D + fused bias/BN expectations.
- **Integration role:** Supplies Branch-1 outputs consumed later by `Mixed_3b/concat` (seen in later shards).
- **Risks:** Large opaque weight blob is hard to review; folded-BN + quant scales can silently drift if regenerated.
- **Study notes:** Decode with `flatc`/Netron to verify op order, per-tensor scales, and exact input/output tensor ids.

## `008.tflite`
- **Purpose:** Branch-2 entry shard for `Mixed_3b`, centered on `Conv2d_0a_1x1`, with `MaxPool_3a_3x3` present as feeder context.
- **Important symbols/config:** `.../Mixed_3b/Branch_2/Conv2d_0a_1x1/...`, `.../MaxPool_3a_3x3/MaxPool`, `Conv2D_Fold`, `BatchNorm_Fold/bias`, fake-quant naming.
- **Dependencies:** TFLite MaxPool + Conv2D kernels and consistent quant metadata transfer from pooled activation to conv input.
- **Integration role:** Produces Branch-2 intermediate needed before Branch-2 `0b_3x3` stage.
- **Risks:** Pool padding/stride semantics are backend-sensitive; branch feeder mismatch can corrupt downstream concat.
- **Study notes:** Confirm MaxPool output shape/scale equals Conv input shape/scale expectation.

## `009.tflite`
- **Purpose:** Branch-2 continuation shard for `Mixed_3b`, including `Conv2d_0b_3x3` and references to prior `0a_1x1`.
- **Important symbols/config:** `.../Branch_2/Conv2d_0b_3x3/...`, `.../Branch_2/Conv2d_0a_1x1/...`, `Relu`, `Conv2D_Fold`, `BatchNorm_Fold/bias`, `weights_quant/FakeQuantWithMinMaxVars`.
- **Dependencies:** Quantized conv chaining (`1x1 -> 3x3`) with stable activation quantization boundaries.
- **Integration role:** Emits final Branch-2 activation that is later concatenated in `Mixed_3b`.
- **Risks:** Scale/zero-point mismatch between the two branch conv stages can pass structural checks but fail numerically.
- **Study notes:** Inspect tensor quant params at the handoff between `0a_1x1` output and `0b_3x3` input.

## `010.tflite`
- **Purpose:** Pooling-only branch context shard: `Mixed_3b/Branch_3/MaxPool_0a_3x3` plus upstream `MaxPool_3a_3x3`.
- **Important symbols/config:** `.../Branch_3/MaxPool_0a_3x3/MaxPool`, `.../MaxPool_3a_3x3/MaxPool`, `main`, `MLIR Converted.`.
- **Dependencies:** TFLite MaxPool kernel correctness (padding/stride/layout handling).
- **Integration role:** Provides Branch-3 pooled feature map used by the following Branch-3 `1x1` conv shard.
- **Risks:** Limited op diversity (pool only) can hide broader backend issues; shape edge-cases matter.
- **Study notes:** Validate output dimensions and padding mode against Inception `Mixed_3b` branch-3 spec.

## `011.tflite`
- **Purpose:** Branch-3 compute shard for `Mixed_3b`: pooled input followed by `Conv2d_0b_1x1`.
- **Important symbols/config:** `.../Branch_3/Conv2d_0b_1x1/...`, `.../Branch_3/MaxPool_0a_3x3/MaxPool`, `Conv2D_Fold`, `BatchNorm_Fold/bias`, fake-quant naming.
- **Dependencies:** Correct pool-to-conv quantized handoff; fused conv+bias behavior.
- **Integration role:** Produces final Branch-3 output for `Mixed_3b/concat`.
- **Risks:** Branch-3 path is sensitive to both pooling semantics and conv quant parameters; either can skew concat inputs.
- **Study notes:** Check that Branch-3 output tensor shape/channels align with concat input contract.

## `012.tflite`
- **Purpose:** Merge shard for `Mixed_3b` that performs `concat` across branch outputs.
- **Important symbols/config:** `InceptionV1/InceptionV1/Mixed_3b/concat`; references Branch-0 `Conv2d_0a_1x1`, Branch-1 `Conv2d_0b_3x3`, Branch-2 `Conv2d_0b_3x3`, Branch-3 `Conv2d_0b_1x1`.
- **Dependencies:** TFLite CONCAT kernel; exact branch ordering/axis consistency.
- **Integration role:** Terminates `Mixed_3b` and emits the block output consumed by next module (`Mixed_3c` in following shards).
- **Risks:** Wrong concat axis or branch order is catastrophic but subtle in binary review.
- **Study notes:** Decode concat op options explicitly (axis, input tensor order) and compare against Inception branch ordering.

## `013.tflite`
- **Purpose:** Next-block entry shard: `Mixed_3c/Branch_0/Conv2d_0a_1x1` operating on `Mixed_3b/concat`.
- **Important symbols/config:** `.../Mixed_3c/Branch_0/Conv2d_0a_1x1/...`, `.../Mixed_3b/concat`, `Conv2D_Fold`, `BatchNorm_Fold/bias`, `weights_quant/FakeQuantWithMinMaxVars`.
- **Dependencies:** Prior concat output tensor compatibility (shape + quantization) with Branch-0 conv input.
- **Integration role:** Starts `Mixed_3c` computation graph after `Mixed_3b` merge.
- **Risks:** Cross-shard interface risk: if `Mixed_3b/concat` metadata changes, this shard can desync.
- **Study notes:** Verify input tensor signature against `012.tflite` output and compare quant scales.

## `014.tflite`
- **Purpose:** Parallel `Mixed_3c` branch shard for `Branch_1/Conv2d_0a_1x1`, also fed from `Mixed_3b/concat`.
- **Important symbols/config:** `.../Mixed_3c/Branch_1/Conv2d_0a_1x1/...`, `.../Mixed_3b/concat`, folded conv/bias + fake-quant naming.
- **Dependencies:** Same upstream concat contract as `013`, plus backend support for this branch’s quantized weights.
- **Integration role:** Supplies Branch-1 activation for later `Mixed_3c` branch expansion/merge stages.
- **Risks:** Binary-only weight payload (large int8-like constants) is difficult to sanity-check; branch divergence bugs may appear only at later concat.
- **Study notes:** Compare Branch-0 (`013`) vs Branch-1 (`014`) input/output tensor specs to ensure intended parallelism and compatible downstream merge behavior.

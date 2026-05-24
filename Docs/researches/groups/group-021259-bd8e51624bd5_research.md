### `032.tflite`
- **Purpose:** Large InceptionV1 shard for `Mixed_4c/Branch_1`, centered on `Conv2d_0a_1x1` and `Conv2d_0b_3x3` path execution with folded post-processing.
- **Important symbols/config:** `TFL3`, `MLIR Converted.`, `main`; op/tensor names include `Conv2D_Fold`, `BatchNorm_Fold/bias`, `add_fold`, `Relu`, and `weights_quant/FakeQuantWithMinMaxVars`.
- **Dependencies:** Consumes/produces tensors named in Inception graph namespace (`InceptionV1/...`), depends on TFLite FlatBuffer runtime plus kernels for Conv2D, Add, ReLU, and quant/folded constants.
- **Integration role:** Implements Branch_1 compute segment in the `Mixed_4c` block; naming also references later block nodes (e.g., `Mixed_4e/...`), indicating cross-shard tensor continuity in this test model split.
- **Risks:** Strong coupling to exact tensor names/order; folded BN + quant fake-quant constants can drift if regenerated with different tooling; large binary size makes silent corruption harder to detect manually.
- **Study notes:** Decode with TFLite schema (`flatc`) to confirm exact tensor shapes, op order, and quant params; validate checksum and expected input/output tensor names against neighboring shards.

### `033.tflite`
- **Purpose:** Smaller shard for `Mixed_4c/Branch_2/Conv2d_0a_1x1` (the 1x1 reduction stage before Branch_2’s 3x3 conv).
- **Important symbols/config:** `MLIR Converted.`, `main`; includes `BatchNorm_Fold/bias` and `weights_quant/FakeQuantWithMinMaxVars`; explicitly references input-like node `Mixed_4b/concat`.
- **Dependencies:** Requires upstream feature map from `Mixed_4b/concat`; relies on Conv2D + folded bias/activation behavior consistent with other shards.
- **Integration role:** Acts as entry step of Branch_2 for `Mixed_4c`, likely feeding the 3x3 stage in a following shard.
- **Risks:** If `Mixed_4b/concat` tensor layout/scale mismatches expected quantization metadata, downstream Branch_2 results degrade quickly.
- **Study notes:** Check whether output tensor name aligns with the consumer in `034.tflite`; verify quant min/max and zero-point consistency across shards.

### `034.tflite`
- **Purpose:** Branch_2 conv-heavy shard focused on `Mixed_4c/Branch_2/Conv2d_0b_3x3`, with embedded metadata also referencing `Conv2d_0a_1x1`.
- **Important symbols/config:** `MLIR Converted.`, `Conv2D_Fold`, `BatchNorm_Fold/bias`, `weights_quant/FakeQuantWithMinMaxVars`; includes linkage names to `Mixed_4e/Branch_3/Conv2d_0b_1x1/Conv2D_Fold`.
- **Dependencies:** Depends on Branch_2 intermediate tensors (likely from prior reduction conv) and matching folded/quantized constants.
- **Integration role:** Provides the 3x3 branch transform for `Mixed_4c` and appears to expose outputs consumed by later graph sections.
- **Risks:** Mixed references to both current and later nodes increase sensitivity to graph-splitting assumptions; duplicated symbol families (`0a` and `0b`) can mask wiring mistakes.
- **Study notes:** Inspect subgraph op list to confirm whether both `0a` and `0b` ops are executable here or one is only a referenced tensor name.

### `035.tflite`
- **Purpose:** Minimal shard for `Mixed_4c/Branch_3/MaxPool_0a_3x3/MaxPool`.
- **Important symbols/config:** Very small FlatBuffer (`TFL3`, `MLIR Converted.`, `main`), only key model symbols are `Mixed_4b/concat` and the Branch_3 maxpool op.
- **Dependencies:** Directly depends on `Mixed_4b/concat` tensor as pool input; needs MaxPool kernel only (plus basic graph plumbing).
- **Integration role:** Supplies the pooling branch contribution for `Mixed_4c` in the Inception multi-branch block.
- **Risks:** Small shard is easy to overlook in pipeline orchestration, but wrong stride/padding assumptions here will shift branch alignment at concat.
- **Study notes:** Confirm pool attributes (kernel/stride/padding) via schema decode; verify output tensor naming aligns with the concat stage that merges all `Mixed_4c` branches.

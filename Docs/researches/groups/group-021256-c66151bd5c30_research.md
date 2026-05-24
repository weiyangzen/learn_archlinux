## `017.tflite`
- **Purpose:** Weight-bearing InceptionV1 shard centered on `Mixed_3c/Branch_2` conv stages; appears to validate folded/quantized Conv2D behavior in Teflon tests.
- **Important symbols/config:** `TFL3`, `MLIR Converted.`, `main`, and op-path strings for `Conv2d_0a_1x1` and `Conv2d_0b_3x3` with `Relu`, `add_fold`, `Conv2D_Fold`, `BatchNorm_Fold/bias`, `weights_quant/FakeQuantWithMinMaxVars`.
- **Dependencies:** Consumes prior feature maps from earlier Inception branches (names reference `Mixed_3c` and upstream fused tensors); depends on TFLite runtime support for folded quantized conv.
- **Integration role:** Likely one atomic regression asset for Conv+BN-fold+ReLU path correctness and parameter loading in Mesa Gallium `teflon` backend tests.
- **Risks:** Opaque binary-only review; easy to miss tensor-shape or quant-scale mismatches; model drift if regenerated with different MLIR/TFLite converter versions.
- **Study notes:** Open in Netron / `flatc --raw-binary` to extract exact tensor shapes, quant params, and operator ordering.

## `018.tflite`
- **Purpose:** Small graph focused on pooling transition around `Mixed_3c/Branch_3/MaxPool_0a_3x3`.
- **Important symbols/config:** `TFL3`, `MLIR Converted.`, `main`, `Mixed_3b/concat`, `MaxPool_0a_3x3/MaxPool`.
- **Dependencies:** Input likely the branch concat output from `Mixed_3b`; requires MaxPool kernel/stride/padding support in backend.
- **Integration role:** Minimal sanity test for pooled branch dataflow between concat and later inception blocks.
- **Risks:** Small files can still hide layout assumptions (NHWC, padding semantics); pooling edge handling is a common backend divergence point.
- **Study notes:** Confirm inferred pool params via FlatBuffer schema decode, since raw dump does not show human-readable options directly.

## `019.tflite`
- **Purpose:** Branch-3 conv shard for `Mixed_3c`, plus associated maxpool path metadata.
- **Important symbols/config:** `Conv2d_0b_1x1` + `Relu` + `add_fold` + `Conv2D_Fold` + `BatchNorm_Fold/bias` + `weights_quant/FakeQuantWithMinMaxVars`; also `MaxPool_0a_3x3/MaxPool` and `Mixed_3b/concat`.
- **Dependencies:** Depends on concat output and branch routing conventions from earlier Inception block; backend must support quantized/fused 1x1 conv and pool ops.
- **Integration role:** Complements other branch files by isolating branch-3 execution characteristics.
- **Risks:** Mixed presence of conv and pool naming can obscure true execution order without full operator table decode.
- **Study notes:** Build a per-file op list (opcode index -> tensor ids) to verify branch wiring assumptions.

## `020.tflite`
- **Purpose:** Multi-branch assembly around `Mixed_3c/concat`, likely stitching outputs from branches 0/1/2/3.
- **Important symbols/config:** Path strings for branch-specific convs:  
  `Branch_0/Conv2d_0a_1x1`, `Branch_1/Conv2d_0b_3x3`, `Branch_2/Conv2d_0b_3x3`, `Branch_3/Conv2d_0b_1x1`, plus shared folded/quantized tags.
- **Dependencies:** Requires compatible outputs from preceding per-branch models and stable concat-axis semantics.
- **Integration role:** Acts as an integration checkpoint validating branch fan-in (concat) rather than a single isolated op.
- **Risks:** Concat axis/layout mismatches are high-risk in backend ports; branch channel-count consistency is critical.
- **Study notes:** Verify tensor channel sizes and concat axis explicitly; this file is the most likely place to catch branch shape regressions.

## `021.tflite`
- **Purpose:** Transition model from `Mixed_3c/concat` into `MaxPool_4a_3x3`.
- **Important symbols/config:** `main`, `Mixed_3c/concat`, `MaxPool_4a_3x3/MaxPool`, `MLIR Converted.`.
- **Dependencies:** Directly depends on concat output tensor formatting; backend must preserve stride/padding behavior for downsampling.
- **Integration role:** Bridge asset between Mixed_3c and Mixed_4x stage tests.
- **Risks:** Off-by-one padding/stride handling can silently alter spatial dimensions for all downstream branches.
- **Study notes:** Track expected output spatial dims after pool to ensure compatibility with `Mixed_4b` branch test files.

## `022.tflite`
- **Purpose:** Weight-heavy `Mixed_4b/Branch_0/Conv2d_0a_1x1` shard with folded BN and quant metadata, plus pooled input reference.
- **Important symbols/config:** `Conv2d_0a_1x1/Relu`, `add_fold`, `Conv2D_Fold`, `BatchNorm_Fold/bias`, `weights_quant/FakeQuantWithMinMaxVars`, and `MaxPool_4a_3x3/MaxPool`.
- **Dependencies:** Appears to consume pooled activation from `MaxPool_4a_3x3`; depends on quantized conv kernel correctness and folded bias handling.
- **Integration role:** Branch-0 coverage for Mixed_4b in the staged Inception test corpus.
- **Risks:** Very large constant blob increases risk of accidental corruption; converter-version changes can alter packed quant values without obvious textual diffs.
- **Study notes:** Hash and freeze this artifact in CI; compare tensor-level outputs rather than relying on binary diff readability.

## `023.tflite`
- **Purpose:** `Mixed_4b/Branch_1/Conv2d_0a_1x1` counterpart to `022`, again with folded/quantized conv metadata.
- **Important symbols/config:** `Branch_1/Conv2d_0a_1x1` with `Relu`, `add_fold`, `Conv2D_Fold`, `BatchNorm_Fold/bias`, `weights_quant/FakeQuantWithMinMaxVars`; includes `MaxPool_4a_3x3/MaxPool` reference.
- **Dependencies:** Shares the same stage input assumptions as branch-0 file but validates a distinct branch path/parameter set.
- **Integration role:** Branch-1 validation asset for Mixed_4b; likely combined later with other branch outputs for concat-stage tests.
- **Risks:** Similar to `022`: opaque weight payload, potential branch-specific quant-scale mismatch, and hard-to-review binary updates.
- **Study notes:** Compare branch-0 vs branch-1 decoded metadata (tensor shapes, scales, zero-points, op options) to catch branch skew early.

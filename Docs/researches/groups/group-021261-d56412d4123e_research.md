### `046.tflite`
- **Purpose:** InceptionV1 `Mixed_4e/Branch_0` slice; appears to implement `Conv2d_0a_1x1` (+ folded BN/bias, ReLU) from `Mixed_4d/concat` input.
- **Important symbols/config:** `TFL3`, `MLIR Converted.`, `Conv2D_Fold`, `BatchNorm_Fold/bias`, `weights_quant/FakeQuantWithMinMaxVars`, `Mixed_4d/concat`.
- **Dependencies:** TFLite FlatBuffer runtime/schema; Conv2D + activation support in Mesa Teflon delegate.
- **Integration role:** Produces Branch_0 output consumed later by `Mixed_4e/concat` (assembled in later shard files).
- **Risks:** Large opaque binary constants (likely quantized weights) are hard to audit/diff; shape/quant mismatch would only surface at runtime.
- **Study notes:** Confirm tensor shapes/scales with `flatc`/Netron and map producer-consumer edge to `053.tflite`.

### `047.tflite`
- **Purpose:** InceptionV1 `Mixed_4e/Branch_1` `Conv2d_0a_1x1` folded conv block (BN+bias+ReLU).
- **Important symbols/config:** `Branch_1/.../Conv2d_0a_1x1`, `Conv2D_Fold`, `BatchNorm_Fold/bias`, `weights_quant/FakeQuantWithMinMaxVars`, `Mixed_4d/concat`.
- **Dependencies:** Same TFLite + delegate Conv2D path as `046`.
- **Integration role:** Branch_1 reduction/projection stage feeding subsequent branch path and final concat.
- **Risks:** Same binary-audit risk; correctness depends on preserved quantization metadata.
- **Study notes:** Compare metadata structure with `046` to verify consistent branch partitioning pattern.

### `049.tflite`
- **Purpose:** InceptionV1 `Mixed_4e/Branch_2` `Conv2d_0a_1x1` folded conv block.
- **Important symbols/config:** `Branch_2/.../Conv2d_0a_1x1`, `Conv2D_Fold`, `BatchNorm_Fold/bias`, `weights_quant/FakeQuantWithMinMaxVars`; includes a notable name reference to `Mixed_5b/.../Conv2d_0a_1x1/Conv2D_Fold`.
- **Dependencies:** TFLite Conv2D + quantized constants.
- **Integration role:** Branch_2 projection before the branch’s 3x3 conv stage (`050`).
- **Risks:** Cross-block naming (`Mixed_5b` token) may confuse tooling that assumes strict layer-local naming.
- **Study notes:** Validate whether the `Mixed_5b` string is only a preserved source-name artifact or an actual graph edge.

### `050.tflite`
- **Purpose:** InceptionV1 `Mixed_4e/Branch_2` 3x3 conv stage (`Conv2d_0b_3x3`) with folded BN/bias/ReLU, plus linkage to prior `Conv2d_0a_1x1`.
- **Important symbols/config:** `Branch_2/Conv2d_0b_3x3/...`, `Conv2D_Fold`, `BatchNorm_Fold/bias`, `weights_quant/FakeQuantWithMinMaxVars`, and retained `Branch_2/Conv2d_0a_1x1` symbol.
- **Dependencies:** TFLite Conv2D kernels (likely quantized path), folded constant tensors.
- **Integration role:** Main compute-heavy op for Branch_2, later consumed by `Mixed_4e/concat` in `053`.
- **Risks:** More than one op/tensor group in one shard increases coupling; harder isolate failures to a single sub-op.
- **Study notes:** Extract operator list to confirm op ordering (`0a_1x1` producer then `0b_3x3` consumer).

### `051.tflite`
- **Purpose:** Minimal shard for `Mixed_4e/Branch_3/MaxPool_0a_3x3/MaxPool`.
- **Important symbols/config:** `MaxPool_0a_3x3/MaxPool`, `Mixed_4d/concat`, `MLIR Converted.`; very small model footprint.
- **Dependencies:** TFLite MaxPool op support in delegate/runtime.
- **Integration role:** Branch_3 pooling pre-stage before 1x1 conv refinement (`052`).
- **Risks:** Pooling parameter mismatches (stride/padding) are easy to miss in binary-only review.
- **Study notes:** Decode pooling options (kernel/stride/padding) from FlatBuffer for exact behavior checks.

### `052.tflite`
- **Purpose:** InceptionV1 `Mixed_4e/Branch_3` refinement conv (`Conv2d_0b_1x1`) with folded BN/bias/ReLU; also references branch maxpool stage.
- **Important symbols/config:** `Branch_3/Conv2d_0b_1x1/...`, `BatchNorm_Fold/bias`, `weights_quant/FakeQuantWithMinMaxVars`, `MaxPool_0a_3x3/MaxPool`, `Mixed_4d/concat`.
- **Dependencies:** MaxPool + Conv2D support; quantized/folded constant handling.
- **Integration role:** Produces Branch_3 output tensor that joins other branches at `Mixed_4e/concat`.
- **Risks:** Mixed pooling/conv subgraph in one binary can obscure which stage fails during delegate lowering.
- **Study notes:** Inspect tensor connectivity to ensure maxpool output is the conv input (expected Inception branch pattern).

### `053.tflite`
- **Purpose:** Aggregation shard for `InceptionV1/InceptionV1/Mixed_4e/concat`.
- **Important symbols/config:** Explicit `Mixed_4e/concat` plus upstream branch op-name references:
  - Branch_0 `Conv2d_0a_1x1`
  - Branch_1 `Conv2d_0b_3x3`
  - Branch_2 `Conv2d_0b_3x3`
  - Branch_3 `Conv2d_0b_1x1`
- **Dependencies:** TFLite Concatenation op; correct tensor order/axis from all branch producers.
- **Integration role:** Recombines all four branch outputs into the full `Mixed_4e` block output.
- **Risks:** Concatenation axis/order bugs can silently degrade results while keeping shapes valid.
- **Study notes:** Verify concat axis and input ordering against canonical InceptionV1 `Mixed_4e` branch order; this file is the key integrity checkpoint for shard reassembly.

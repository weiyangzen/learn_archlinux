## FILE: `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/inception/000.tflite`

- **Purpose**: First InceptionV1 test segment; appears to hold the initial `Conv2d_1a_7x7` block plus embedded parameters/weights.
- **Important symbols/config**:
  - FlatBuffer header: `TFL3`
  - Metadata string: `MLIR Converted.`
  - Subgraph name: `main`
  - Tensor/op strings include:
    - `InceptionV1/.../Conv2d_1a_7x7/Relu`
    - `.../Conv2d_1a_7x7/Conv2D_Fold`
    - `.../Conv2d_1a_7x7/BatchNorm_Fold/bias`
    - `.../weights_quant/FakeQuantWithMinMaxVars`
    - `input`
- **Dependencies**: TensorFlow Lite runtime + FlatBuffer schema compatibility; model expects quantized/folded conv semantics.
- **Integration role**: Produces the early feature map consumed by later shards (`001.tflite` pool stage).
- **Risks**:
  - Binary-only reviewability; difficult to diff semantically.
  - Converter/version drift (`MLIR Converted`) can alter numerics.
  - Folded BN + quantization may hide calibration issues.
- **Study notes**: This file is a “weight-heavy” stage and likely the primary numerical baseline anchor for the shard chain.

---

## FILE: `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/inception/001.tflite`

- **Purpose**: Lightweight max-pool stage after `Conv2d_1a_7x7`.
- **Important symbols/config**:
  - `InceptionV1/.../MaxPool_2a_3x3/MaxPool`
  - Input producer symbol references the prior conv/relu tensor names from file 000.
  - `TFL3`, `MLIR Converted.`, `main`
- **Dependencies**: Depends on upstream tensor layout/quantization from `000.tflite`.
- **Integration role**: Transition op between initial conv and later conv block (`002.tflite`).
- **Risks**:
  - Shape/stride/padding mismatch across shard boundaries.
  - Quantized activation range mismatch if upstream metadata changes.
- **Study notes**: This shard looks intentionally minimal for isolating pooling behavior in backend tests.

---

## FILE: `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/inception/002.tflite`

- **Purpose**: `Conv2d_2b_1x1` block with parameters, consuming `MaxPool_2a_3x3`.
- **Important symbols/config**:
  - `InceptionV1/.../Conv2d_2b_1x1/Relu`
  - `.../Conv2d_2b_1x1/Conv2D_Fold`
  - `.../Conv2d_2b_1x1/BatchNorm_Fold/bias`
  - `.../Conv2d_2b_1x1/weights_quant/FakeQuantWithMinMaxVars`
  - Input symbol: `.../MaxPool_2a_3x3/MaxPool`
- **Dependencies**: Requires consistent pooled tensor format from `001.tflite`.
- **Integration role**: First post-pool projection conv in this pipeline.
- **Risks**:
  - Per-channel quant/folded bias sensitivity.
  - Silent behavior change if converter reorders/fuses ops differently.
- **Study notes**: Another weight-bearing shard; likely important for precision/perf checks in teflon target.

---

## FILE: `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/inception/003.tflite`

- **Purpose**: `Conv2d_2c_3x3` block with large parameter payload.
- **Important symbols/config**:
  - `InceptionV1/.../Conv2d_2c_3x3/Relu`
  - `.../Conv2d_2c_3x3/Conv2D_Fold`
  - `.../Conv2d_2c_3x3/BatchNorm_Fold/bias`
  - `.../Conv2d_2c_3x3/weights_quant/FakeQuantWithMinMaxVars`
  - Upstream input symbol from `Conv2d_2b_1x1`
- **Dependencies**: Consumes `002.tflite` output tensor contract.
- **Integration role**: Expands receptive field before next pooling (`004.tflite`).
- **Risks**:
  - 3x3 stage can amplify backend kernel differences.
  - Very large binary makes manual regression triage hard.
- **Study notes**: Good candidate for kernel correctness/perf profiling due to conv complexity.

---

## FILE: `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/inception/004.tflite`

- **Purpose**: `MaxPool_3a_3x3` stage after `Conv2d_2c_3x3`.
- **Important symbols/config**:
  - `InceptionV1/.../MaxPool_3a_3x3/MaxPool`
  - Input symbols reference `Conv2d_2c_3x3` outputs
  - `TFL3`, `MLIR Converted.`, `main`
- **Dependencies**: Relies on `003.tflite` output shape/range.
- **Integration role**: Feeds Inception `Mixed_3b` branch entry shards.
- **Risks**:
  - Boundary errors (padding/stride) can desync downstream branch tensors.
- **Study notes**: Small, op-focused shard; useful for isolating pool semantics.

---

## FILE: `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/inception/005.tflite`

- **Purpose**: Inception `Mixed_3b/Branch_0/Conv2d_0a_1x1` block with embedded weights.
- **Important symbols/config**:
  - `InceptionV1/.../Mixed_3b/Branch_0/Conv2d_0a_1x1/Relu`
  - `.../Conv2D_Fold`
  - `.../BatchNorm_Fold/bias`
  - `.../weights_quant/FakeQuantWithMinMaxVars`
  - Input symbol: `.../MaxPool_3a_3x3/MaxPool`
- **Dependencies**: Takes pooled tensor from `004.tflite`; expected to run in parallel with other branch shards.
- **Integration role**: One branch path of first Inception module split.
- **Risks**:
  - Branch fan-out consistency (same source tensor, same quant domain) is critical.
  - Large embedded constants complicate binary diff-based reviews.
- **Study notes**: The text-like payload still indicates binary tensor storage; treat as model data, not source literals.

---

## FILE: `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/inception/006.tflite`

- **Purpose**: Inception `Mixed_3b/Branch_1/Conv2d_0a_1x1` block with its own parameters.
- **Important symbols/config**:
  - `InceptionV1/.../Mixed_3b/Branch_1/Conv2d_0a_1x1/Relu`
  - `.../Conv2D_Fold`
  - `.../BatchNorm_Fold/bias`
  - `.../weights_quant/FakeQuantWithMinMaxVars`
  - Input symbol: `.../MaxPool_3a_3x3/MaxPool`
- **Dependencies**: Same upstream dependency as 005; represents sibling branch contract.
- **Integration role**: Parallel branch compute in `Mixed_3b`; later expected to be concatenated with other branch outputs (outside this item’s files).
- **Risks**:
  - Branch-specific quant scales may diverge and break merge assumptions if regenerated inconsistently.
  - Backend operator coverage gaps for this branch can cause partial-module failures.
- **Study notes**: Together with 005, this confirms test design is per-branch shard decomposition, not monolithic Inception execution.

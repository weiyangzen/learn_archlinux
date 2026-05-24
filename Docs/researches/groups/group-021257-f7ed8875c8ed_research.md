### `024.tflite` — Mixed_4b Branch 1 Conv stack (`1x1 -> 3x3`)
- **Purpose:** Encodes the Branch 1 convolution path around `Mixed_4b`, centered on `Conv2d_0b_3x3` with folded BN and ReLU naming.
- **Important symbols/config:**
  - `.../Mixed_4b/Branch_1/Conv2d_0b_3x3/...`
  - `.../BatchNorm_Fold/bias`
  - `.../Conv2D_Fold`
  - `.../weights_quant/FakeQuantWithMinMaxVars`
  - Also references upstream `Conv2d_0a_1x1/...`, indicating handoff from prior branch stage.
- **Dependencies:** Input activation is the Branch 1 `0a_1x1` output; depends on embedded folded weights/bias constants.
- **Integration role:** Produces Branch 1 feature map for `Mixed_4b` merge (later consumed by concat stage).
- **Risks:** Very large opaque weight payload; difficult to diff semantically. Folded/quantized constants make numerical regressions hard to spot from raw bytes.
- **Study notes:** Decode with FlatBuffers/Netron to confirm tensor shapes and quant params; verify producer/consumer tensor IDs against concat model.

### `025.tflite` — Mixed_4b Branch 2 entry conv (`MaxPool_4a -> 1x1`)
- **Purpose:** Branch 2 first step: `Conv2d_0a_1x1` driven by `MaxPool_4a_3x3`.
- **Important symbols/config:**
  - `.../Mixed_4b/Branch_2/Conv2d_0a_1x1/...`
  - `.../BatchNorm_Fold/bias`
  - `.../Conv2D_Fold;.../weights_quant/FakeQuantWithMinMaxVars`
  - `.../MaxPool_4a_3x3/MaxPool` input reference.
- **Dependencies:** Requires pooled trunk activation from `MaxPool_4a_3x3`; uses folded BN + quantized conv weights.
- **Integration role:** Supplies Branch 2 intermediate activation for the following `0b_3x3` model.
- **Risks:** Cross-file stage split means tensor contract mismatch (shape/scale/zero-point) can break downstream branch op even if this file runs.
- **Study notes:** Validate output tensor metadata matches `026.tflite` input expectations.

### `026.tflite` — Mixed_4b Branch 2 second conv (`1x1 -> 3x3`)
- **Purpose:** Branch 2 `Conv2d_0b_3x3` stage with folded BN/weights and ReLU naming.
- **Important symbols/config:**
  - `.../Mixed_4b/Branch_2/Conv2d_0b_3x3/...`
  - `.../BatchNorm_Fold/bias`
  - `.../Conv2D_Fold;.../weights_quant/FakeQuantWithMinMaxVars`
  - Includes upstream `Conv2d_0a_1x1` references.
- **Dependencies:** Consumes Branch 2 `0a_1x1` output (from `025`); depends on embedded quantized constants.
- **Integration role:** Produces Branch 2 final map used by `Mixed_4b/concat` (`029`).
- **Risks:** Name strings include cross-block artifact (`Mixed_5c/.../Conv2D_Fold`) in fused label path; could confuse tooling that assumes strict block naming.
- **Study notes:** Treat tensor IDs and operator graph as source of truth, not only string names.

### `027.tflite` — Mixed_4b Branch 3 pool op
- **Purpose:** Minimal pooling-only model for `Mixed_4b/Branch_3/MaxPool_0a_3x3`.
- **Important symbols/config:**
  - `.../Mixed_4b/Branch_3/MaxPool_0a_3x3/MaxPool`
  - Input anchor `.../MaxPool_4a_3x3/MaxPool`
- **Dependencies:** Consumes pooled trunk activation from earlier network stage.
- **Integration role:** Feeds Branch 3 conv stage (`028`).
- **Risks:** Tiny file hides assumptions (kernel/stride/padding) that are not readable from raw bytes alone.
- **Study notes:** Decode op options explicitly to confirm spatial behavior expected by downstream `1x1` conv.

### `028.tflite` — Mixed_4b Branch 3 conv after pool (`MaxPool -> 1x1`)
- **Purpose:** Branch 3 `Conv2d_0b_1x1` with folded BN and quantized weights, following branch-local maxpool.
- **Important symbols/config:**
  - `.../Mixed_4b/Branch_3/Conv2d_0b_1x1/...`
  - `.../BatchNorm_Fold/bias`
  - `.../Conv2D_Fold;.../weights_quant/FakeQuantWithMinMaxVars`
  - Input `.../Mixed_4b/Branch_3/MaxPool_0a_3x3/MaxPool`
- **Dependencies:** Consumes pooled activation from `027`; uses large embedded weight blob.
- **Integration role:** Generates Branch 3 output tensor for `Mixed_4b/concat` (`029`).
- **Risks:** Large binary constants plus stage split raise risk of silent quantization drift between pool output and conv input interpretation.
- **Study notes:** Check quant scale/zero-point continuity from `027` output to this model’s input tensor.

### `029.tflite` — Mixed_4b concat merger
- **Purpose:** Aggregates `Mixed_4b` branch outputs into `InceptionV1/InceptionV1/Mixed_4b/concat`.
- **Important symbols/config:**
  - Output op name: `.../Mixed_4b/concat`
  - Inputs reference branch endpoints:
    - Branch 3 `Conv2d_0b_1x1`
    - Branch 2 `Conv2d_0b_3x3`
    - Branch 1 `Conv2d_0b_3x3`
    - Branch 0 `Conv2d_0a_1x1`
- **Dependencies:** Depends on four producer models/tensors (three in this batch plus Branch 0 from earlier file set).
- **Integration role:** Module boundary checkpoint for full `Mixed_4b` block output.
- **Risks:** Input ordering is critical; wrong tensor order or mismatched channel dims changes semantics without obvious runtime failure.
- **Study notes:** Verify concat axis and input index order via FlatBuffer decode before using as a correctness oracle.

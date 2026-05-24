## `058.tflite` (Mixed_4f Branch_2 conv fragment)

- **Purpose**: Serialized TFLite subgraph (`TFL3`, `main`) representing an InceptionV1 fragment centered on `Mixed_4f/Branch_2`, especially `Conv2d_0b_3x3` and related folded BN/bias paths.
- **Important symbols/config**:
  - `MLIR Converted.` marker indicates TF/MLIR-to-TFLite pipeline output.
  - Named tensors/ops include:
    - `.../Mixed_4f/Branch_2/Conv2d_0a_1x1/...`
    - `.../Mixed_4f/Branch_2/Conv2d_0b_3x3/...`
    - `.../BatchNorm_Fold/bias`
    - `.../weights_quant/FakeQuantWithMinMaxVars`
  - Presence of large opaque buffers strongly suggests embedded trained parameters/constants.
- **Dependencies**:
  - TFLite FlatBuffer runtime/schema compatibility.
  - Builtin op support for Conv2D (+ fused/add-folded paths), ReLU, and quantized weight handling.
- **Integration role**:
  - Likely a targeted operator test asset for Mesa Gallium `teflon` backend, validating conv path lowering/execution for Inception branch internals.
- **Risks**:
  - Binary-only artifact is hard to review/diff; silent model drift is possible.
  - Tight coupling to exact op naming/fusion conventions (`*_Fold`, `FakeQuant*`) may break with converter changes.
- **Study notes**:
  - Useful as a “heavy” conv+weights fixture.
  - Pair with surrounding fragments (`059`–`062`) to reconstruct local graph flow around `Mixed_4f`.

## `059.tflite` (Mixed_4f Branch_3 maxpool micro-model)

- **Purpose**: Very small TFLite model for `Mixed_4f/Branch_3/MaxPool_0a_3x3/MaxPool`.
- **Important symbols/config**:
  - Input-like symbol: `InceptionV1/.../Mixed_4e/concat`.
  - Output-like symbol: `InceptionV1/.../Mixed_4f/Branch_3/MaxPool_0a_3x3/MaxPool`.
  - `MLIR Converted.`, `main` subgraph, minimal tensor/op tables.
- **Dependencies**:
  - TFLite MaxPool builtin op behavior (kernel/stride/padding encoded in binary metadata, not human-readable here).
- **Integration role**:
  - Isolated pooling fixture to validate backend correctness independent of conv branches.
- **Risks**:
  - Sparse metadata in dump view; pool parameters must be decoded via FlatBuffer tooling for exact audit.
- **Study notes**:
  - Good baseline for backend smoke tests and debugging pool-only regressions.

## `060.tflite` (Mixed_4f Branch_3 conv + pool input path)

- **Purpose**: Inception fragment combining `Branch_3` `Conv2d_0b_1x1` weights/bias with `Branch_3` maxpool path reference.
- **Important symbols/config**:
  - Conv symbols:
    - `.../Mixed_4f/Branch_3/Conv2d_0b_1x1/Relu`
    - `.../Conv2D_Fold`
    - `.../BatchNorm_Fold/bias`
    - `.../weights_quant/FakeQuantWithMinMaxVars`
  - Pool symbol also present: `.../Mixed_4f/Branch_3/MaxPool_0a_3x3/MaxPool`.
  - Large constant buffers indicate parameterized conv test coverage.
- **Dependencies**:
  - TFLite Conv2D/ReLU/quantized-weights support plus MaxPool.
- **Integration role**:
  - Exercises Branch_3 execution path that mixes pooling-origin features and 1x1 conv refinement.
- **Risks**:
  - Opaque binary constants limit manual validation.
  - Converter/backend assumptions around folded ops can cause mismatch if toolchain changes.
- **Study notes**:
  - Complements `059` by adding learned conv stage to the same branch family.

## `061.tflite` (Mixed_4f multi-branch merge)

- **Purpose**: Multi-input fragment for `InceptionV1/.../Mixed_4f/concat` aggregating branch outputs.
- **Important symbols/config**:
  - Explicit branch outputs referenced:
    - `Branch_0/Conv2d_0a_1x1/...`
    - `Branch_1/Conv2d_0b_3x3/...`
    - `Branch_2/Conv2d_0b_3x3/...`
    - `Branch_3/Conv2d_0b_1x1/...`
  - Central merge node: `.../Mixed_4f/concat`.
  - Each branch shows folded conv/bias-style naming.
- **Dependencies**:
  - TFLite Concat op + preceding branch tensor shape/channel compatibility.
- **Integration role**:
  - Critical topology check for Inception block assembly on backend (branch fan-in correctness).
- **Risks**:
  - Concat dimension/order mismatches are common backend failure points.
  - Any per-branch quantization inconsistency can surface at merge.
- **Study notes**:
  - High-value integration fixture: validates not just ops, but cross-branch tensor agreement.

## `062.tflite` (post-Mixed_4f downsample pool)

- **Purpose**: Small model for `InceptionV1/InceptionV1/MaxPool_5a_2x2/MaxPool` fed by `Mixed_4f/concat`.
- **Important symbols/config**:
  - Upstream tensor: `.../Mixed_4f/concat`.
  - Target op/tensor: `.../MaxPool_5a_2x2/MaxPool`.
  - Minimal graph footprint (`main`, `MLIR Converted.`).
- **Dependencies**:
  - TFLite MaxPool builtin with correct 2x2-style downsampling semantics.
- **Integration role**:
  - Represents stage transition after `Mixed_4f` aggregation, validating spatial reduction path.
- **Risks**:
  - Pool parameter misinterpretation (stride/padding) can shift downstream feature-map geometry.
- **Study notes**:
  - Natural follow-up check after `061`: concat output shape must align with this pool input expectations.

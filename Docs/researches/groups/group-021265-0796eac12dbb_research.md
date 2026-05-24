## `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/inception/064.tflite`
- **Purpose:** InceptionV1 test shard focused on `Mixed_5b/Branch_1/Conv2d_0a_1x1` (quantized/folded conv + relu path).
- **Important symbols/configuration:** `TFL3` header, `MLIR Converted`, op/name strings include `Conv2D_Fold`, `BatchNorm_Fold/bias`, `weights_quant/FakeQuantWithMinMaxVars`, `Relu`, and upstream `MaxPool_5a_2x2/MaxPool`.
- **Dependencies:** TensorFlow Lite FlatBuffer runtime/schema; quantized tensor interpretation (likely int8/uint8 buffers) and folded BN semantics.
- **Integration role:** Acts as a per-layer regression artifact in Mesa Teflon tests (operator import, delegate partitioning, and numeric execution checks for 1x1 conv branch inputs from maxpool).
- **Risks:** Binary-only and heavily packed; difficult to diff semantically. Folded/quantized parameters can hide conversion drift. No explicit human-readable shape metadata in the snippet.
- **Study notes:** Best next step is decoding with `flatc` + TFLite schema to recover tensor shapes/scales/zero-points and exact op options.

## `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/inception/066.tflite`
- **Purpose:** Parallel InceptionV1 shard for `Mixed_5b/Branch_2/Conv2d_0a_1x1`.
- **Important symbols/configuration:** Same conversion markers (`TFL3`, `MLIR Converted`), same folded/quantized symbol pattern (`Conv2D_Fold`, `BatchNorm_Fold/bias`, `FakeQuantWithMinMaxVars`, `Relu`), plus `MaxPool_5a_2x2/MaxPool`.
- **Dependencies:** TFLite interpreter/delegate stack and quantized conv kernels.
- **Integration role:** Complements `064.tflite` by validating another branch’s 1x1 conv path under identical test infrastructure.
- **Risks:** Similar opacity and conversion-coupling risks as 064; branch-specific weight blobs mean failures may look “random” without decoded tensors.
- **Study notes:** Compare decoded op/tensor metadata against 064 to isolate branch-specific vs framework-level behavior.

## `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/inception/067.tflite`
- **Purpose:** Larger branch-2 shard centered on `Mixed_5b/Branch_2/Conv2d_0a_3x3`, and also carrying `Mixed_5b/Branch_2/Conv2d_0a_1x1` symbols.
- **Important symbols/configuration:** Contains `Conv2d_0a_3x3` folded/quantized names, `BatchNorm_Fold/bias`, `FakeQuantWithMinMaxVars`, plus an unusual embedded name: `Mixed_5c/Branch_3/Conv2d_0b_1x1/Conv2D_Fold`.
- **Dependencies:** Same TFLite/FlatBuffer + quantized op support, with likely higher tensor/weight footprint than 064/066.
- **Integration role:** Expands coverage from 1x1-only branch ops to 3x3 conv path behavior, likely stressing different kernel paths/layout handling.
- **Risks:** Cross-block naming artifact (`Mixed_5c/...` inside a Mixed_5b-focused shard) may indicate converter name carry-over; can confuse debugging if test logic keys on names.
- **Study notes:** Validate actual subgraph wiring after FlatBuffer decode; do not assume semantic boundaries from filename alone.

## `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/inception/068.tflite`
- **Purpose:** Minimal InceptionV1 pool-path shard for `Mixed_5b/Branch_3/MaxPool_0a_3x3/MaxPool`.
- **Important symbols/configuration:** Very small file; includes `TFL3`, `MLIR Converted`, `main`, and two visible pool symbols: `MaxPool_5a_2x2/MaxPool` and `Mixed_5b/Branch_3/MaxPool_0a_3x3/MaxPool`.
- **Dependencies:** TFLite maxpool op implementation and delegate support for pooling.
- **Integration role:** Lightweight functional check for pure-pooling branch progression (useful to isolate non-conv operator handling).
- **Risks:** Sparse metadata and tiny graph can mask integration assumptions (e.g., tensor layout/stride rules) unless decoded.
- **Study notes:** Good control case when triaging conv-related failures in neighboring shards (064/066/067).

Sources used for repository-context confirmation:  
- https://docs.mesa3d.org/teflon.html  
- https://sources.debian.org/src/mesa/25.0.7-2/src/gallium/targets/teflon/  


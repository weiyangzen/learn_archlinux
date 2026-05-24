### FILE: `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/inception/072.tflite`
**Purpose**
- TFLite micro-model shard for InceptionV1 `Mixed_5c/Branch_1`, specifically `Conv2d_0a_1x1` path.
- Used as one entry in teflon model-regression runs (auto-discovered by `test_teflon` from `TEFLON_TEST_DATA/models`).

**Important symbols / config**
- Header/magic: `TFL3`.
- Converter marker: `MLIR Converted.`
- Embedded op/tensor names show folded quantized conv:
  - `.../Mixed_5c/Branch_1/Conv2d_0a_1x1/Relu`
  - `.../Conv2D_Fold`
  - `.../BatchNorm_Fold/bias`
  - `.../weights_quant/FakeQuantWithMinMaxVars`
  - input provenance string references `Mixed_5b/concat`.

**Dependencies**
- TensorFlow Lite C API runtime in test harness.
- Teflon delegate path (`TEFLON_TEST_DELEGATE`) for NPU-side execution.
- TFLite schema compatibility expected around `v2.15.0` in this tree.

**Integration role**
- Acts as a focused branch-level correctness target, likely intended to isolate delegate behavior on quantized 1x1 conv + fused/folded params.
- Compared CPU vs delegate outputs under `test_model_file(...)` flow in teflon tests.

**Risks**
- Schema/runtime drift risk if model generation/conversion version differs from runtime parser assumptions.
- Quantized folded params (`FakeQuant`, folded BN) can expose small numeric divergence between CPU and delegate.
- Binary artifact is opaque; debugging requires name/string inspection or flatbuffer decode tooling.

**Study notes**
- File size: ~161,888 bytes (largest of this set), indicating heavier embedded constants.
- Naming pattern strongly implies this is one stage in a decomposed Inception branch test corpus.

---

### FILE: `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/inception/074.tflite`
**Purpose**
- InceptionV1 branch shard for `Mixed_5c/Branch_2/Conv2d_0a_1x1`.
- Another targeted quantized conv testcase in model-suite traversal.

**Important symbols / config**
- `TFL3`, `MLIR Converted.`
- Embedded names:
  - `.../Mixed_5c/Branch_2/Conv2d_0a_1x1/Relu`
  - `.../Conv2D_Fold`
  - `.../BatchNorm_Fold/bias`
  - `.../weights_quant/FakeQuantWithMinMaxVars`
  - references `Mixed_5b/concat`.

**Dependencies**
- Same teflon test stack: gtest harness, TFLite C API, optional delegate dynamic load.
- Discovered/instantiated via recursive scan in `test_teflon.cpp`.

**Integration role**
- Validates branch-2 1x1 folded conv path independently from larger graph execution.
- Helps narrow regressions to op/branch granularity.

**Risks**
- Delegate-vs-CPU quantized tolerance sensitivity.
- Artifact-only tests may miss cross-op scheduling issues present in full-network execution.

**Study notes**
- File size: ~41,504 bytes (smaller footprint than `072`), consistent with smaller tensor payloads.

---

### FILE: `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/inception/075.tflite`
**Purpose**
- Composite shard centered on `Mixed_5c/Branch_2/Conv2d_0b_3x3` (with links to branch-2 preceding 1x1 and mention of branch-3 conv fold in embedded strings).
- Likely a deeper/next-step branch-2 segment versus `074`.

**Important symbols / config**
- `TFL3`, `MLIR Converted.`
- Embedded names include:
  - `.../Branch_2/Conv2d_0b_3x3/Relu`
  - `.../Branch_2/Conv2d_0b_3x3/Conv2D_Fold`
  - `.../Branch_2/Conv2d_0b_3x3/BatchNorm_Fold/bias`
  - `.../Branch_2/Conv2d_0b_3x3/weights_quant/FakeQuantWithMinMaxVars`
  - also contains `.../Branch_2/Conv2d_0a_1x1/...` strings.

**Dependencies**
- Same runtime/delegate stack as other shards.
- Quantized tensors and folded ops imply dependence on correct handling of fused/folded metadata.

**Integration role**
- Extends coverage from 1x1 projection (`074`) to subsequent 3x3 compute-heavy block.
- Useful for surfacing delegate kernel issues (stride/padding/accumulation) in branch-2 path.

**Risks**
- More complex than pure 1x1 shard; increased chance of backend mismatch in quantized accumulation.
- Embedded name set suggests multi-op context; failures may be harder to localize than single-op shard.

**Study notes**
- File size: ~57,488 bytes.
- Contains both `Conv2d_0b_3x3` and `Conv2d_0a_1x1` naming, indicating packed local subgraph context.

---

### FILE: `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/inception/076.tflite`
**Purpose**
- Minimal shard for `Mixed_5c/Branch_3/MaxPool_0a_3x3/MaxPool`.
- Likely a control/simple path test for non-convolution branch behavior.

**Important symbols / config**
- `TFL3`, `MLIR Converted.`
- Key names:
  - `.../Mixed_5c/Branch_3/MaxPool_0a_3x3/MaxPool`
  - `.../Mixed_5b/concat`
- Very small flatbuffer with little/no large weight payload (consistent with maxpool op).

**Dependencies**
- Same harness/runtime/delegate path.
- No conv-weight tensors expected for the primary op, reducing parameter complexity.

**Integration role**
- Provides branch-3 pooling-path validation so `Mixed_5c` coverage is not conv-only.
- Good baseline for delegate correctness on spatial reduction ops.

**Risks**
- Because it is tiny/simple, it may not stress memory tiling or wider graph integration behavior.
- Pooling edge-case semantics (padding/stride interpretation) remain a potential mismatch source.

**Study notes**
- File size: ~712 bytes (orders of magnitude smaller than other files), consistent with a very small single-op-ish model.
- Useful sentinel test: quick to run, easy to cache, good first failure signal in CI.

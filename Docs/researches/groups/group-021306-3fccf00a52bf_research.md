## FILE: `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/movenetlightning/064.tflite`

**Purpose**
- TFLite FlatBuffer (`TFL3`) test artifact for a MoveNet Lightning intermediate block around `block_15_project` and `block_15_depthwise`.
- Encodes operator wiring plus a very large constant payload (likely weights/bias/activation tables) for target/runtime validation.

**Important symbols / configuration seen**
- Signature-ish entry: `serving_default`
- Converted marker: `MLIR Converted.`
- Layer/node names embedded in the binary:
  - `.../block_15_project_BN/FusedBatchNormV3;.../block_15_project/Conv2D1`
  - `.../block_15_project_BN/FusedBatchNormV3;.../block_15_project/Conv2D`
  - `.../block_15_depthwise_relu/Relu6;.../block_15_depthwise_BN/FusedBatchNormV3;.../block_15_depthwise/depthwise;.../block_16_depthwise/depthwise`
- Structure indicates a self-contained subgraph slice with many buffers/tensors and a dominant binary data section.

**Dependencies**
- TensorFlow Lite FlatBuffer schema/runtime compatibility (`TFL3` format).
- Neighboring model slices in the same test set (upstream/downstream block files) via tensor-name continuity.
- Mesa Gallium `teflon` test harness loader/executor that consumes `.tflite` binaries.

**Integration role**
- Acts as a heavy compute segment in the model test pipeline, covering fused conv/batchnorm/depthwise/relu path behavior.
- Provides realistic tensor payload size and operator naming patterns for backend correctness/perf checks.

**Risks**
- Binary opacity: easy to ship malformed data without obvious textual diff signal.
- Tight coupling to exact tensor names/op ordering; renames in regenerated models can silently break test assumptions.
- Potential runtime mismatch if TFLite schema/op semantics differ across toolchain versions.

**Study notes**
- Best next step: decode with TFLite schema tools (`flatc` + `schema.fbs`) or Netron to recover operator/tensor tables.
- Track this file as “weights-dominant block payload”; avoid manual hex edits unless re-exported from source model.

---

## FILE: `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/movenetlightning/065.tflite`

**Purpose**
- Small TFLite FlatBuffer slice for residual merge at `block_15_add/add`.

**Important symbols / configuration seen**
- `TFL3` header, `MLIR Converted.`, `serving_default`, `main`
- Core node names:
  - Output op: `.../block_15_add/add`
  - Inputs referenced:  
    - `.../block_15_project_BN/FusedBatchNormV3;.../block_15_project/Conv2D1`
    - `.../block_14_add/add`
- File is much smaller than `064.tflite`, suggesting mostly graph wiring + light constants.

**Dependencies**
- Depends directly on outputs produced by previous block files (`block_14_add` and `block_15_project` path).
- Requires standard TFLite Add op support in the teflon backend/runtime.

**Integration role**
- Residual connection checkpoint: verifies elementwise add path and tensor compatibility between two branches.
- Likely used to isolate/additionally validate branch-merge correctness separate from heavy conv payload files.

**Risks**
- Shape/quantization mismatch risk between the two add inputs is the key failure mode.
- Because it is compact, a single metadata/tensor-index drift can invalidate the whole test.

**Study notes**
- Useful file for debugging branch-merge issues: small enough to inspect fully with FlatBuffer tooling.
- Cross-check tensor indices and quantization params against `064.tflite` and preceding `block_14_add` artifact when failures appear.

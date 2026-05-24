### `038.tflite`
**Purpose**
- Large TFLite FlatBuffer test model (`TFL3`, `MLIR Converted`, `main`) for EfficientDet path coverage in Teflon tests.

**Important symbols/config**
- Layer strings show block-10/11 ops, including:
  - `efficientnet-lite0/blocks_10/conv2d_1/Conv2D`
  - `.../tpu_batch_normalization_2/FusedBatchNormV3`
  - `.../depthwise_conv2d/depthwise`
  - `.../Relu6_1`
- Includes custom op: `TFLite_Detection_PostProcess`.

**Dependencies**
- TFLite FlatBuffer runtime/parsing.
- Support for Conv2D, DepthwiseConv2D, fused BN patterns, ReLU6, Add, and custom detection postprocess.

**Integration role**
- Binary fixture under Mesa Gallium Teflon model tests; likely validates backend/operator handling on a realistic EfficientDet segment with postprocess.

**Risks**
- Opaque binary: hard to diff/review.
- Custom op support mismatch can break execution.
- Potential model/toolchain drift (`MLIR Converted`) vs runtime expectations.

**Study notes**
- Open with Netron or `flatc`/TFLite schema tools to inspect operator/tensor maps and quantization metadata.

---

### `039.tflite`
**Purpose**
- Small TFLite fixture focused on EfficientNet block residual/add path.

**Important symbols/config**
- Visible ops include:
  - `efficientnet-lite0/blocks_10/Add`
  - `efficientnet-lite0/blocks_9/Add`
  - `.../blocks_10/tpu_batch_normalization_2/FusedBatchNormV3`
  - `.../blocks_10/conv2d_1/Conv2D1`
- Also embeds `TFLite_Detection_PostProcess`.

**Dependencies**
- TFLite parser + Add/Conv/BN/custom-postprocess operator support.

**Integration role**
- Likely a narrow regression/coverage model for residual merge behavior and op wiring in Teflon target tests.

**Risks**
- Very compact model may miss broader graph interactions.
- Postprocess custom op still introduces runtime dependency complexity.

**Study notes**
- Good candidate for “minimal repro” when debugging Add path or operator registration issues.

---

### `040.tflite`
**Purpose**
- Large EfficientDet/EfficientNet block-11 focused fixture with substantial embedded parameters.

**Important symbols/config**
- Key strings:
  - `efficientnet-lite0/blocks_11/conv2d/Conv2D`
  - `.../blocks_11/tpu_batch_normalization/FusedBatchNormV3`
  - `.../blocks_11/tpu_batch_normalization_1/FusedBatchNormV3`
  - `.../blocks_11/depthwise_conv2d/depthwise`
  - `.../blocks_11/Relu6`
  - upstream reference `.../blocks_10/Add`
- Includes `TFLite_Detection_PostProcess`.

**Dependencies**
- Same TFLite + custom postprocess stack; additionally stresses depthwise/pointwise block behavior.

**Integration role**
- Broader operator-stress fixture for Teflon backend correctness/perf paths around depthwise+BN+relu blocks.

**Risks**
- Large tensor blobs increase repository bloat and make provenance/version tracking difficult.
- Runtime incompatibility if custom op parameters or tensor types differ from supported delegate path.

**Study notes**
- Compare op ordering and tensor shapes against neighboring fixtures (`041`) to understand block-11 variants.

---

### `041.tflite`
**Purpose**
- Another large block-11-centric EfficientDet fixture; appears to emphasize `Relu6_1` + BN/depthwise chain variant.

**Important symbols/config**
- Notable strings:
  - `efficientnet-lite0/blocks_11/Relu6_1`
  - `.../blocks_11/tpu_batch_normalization_1/FusedBatchNormV3`
  - `.../blocks_11/depthwise_conv2d/depthwise`
  - also includes full block-11 references (`Relu6`, `.../conv2d/Conv2D`)
- Contains `TFLite_Detection_PostProcess`.
- Marked `MLIR Converted`, subgraph `main`.

**Dependencies**
- TFLite runtime, depthwise/conv/relu/add support, custom postprocess operator implementation.

**Integration role**
- Complementary regression asset for alternate block wiring/activation path in Teflon tests.

**Risks**
- Multiple near-duplicate large fixtures can drift independently and obscure intended test deltas.
- Binary-only review makes accidental corruption hard to spot.

**Study notes**
- Extract and diff FlatBuffer op/tensor metadata between `040` and `041` to document exact intentional variation (likely activation/branch differences).

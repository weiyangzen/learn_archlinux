## FILE: `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/movenetthunder/049.tflite`

- **Purpose**
  - TensorFlow Lite model blob (`TFL3` magic) used as a test asset for MoveNet Thunder inside Mesa Gallium `teflon` target tests.
  - Appears to encode an internal backbone stage around MobileNetV2/FPN feature extraction.

- **Important symbols/configuration observed**
  - Signature / entrypoint strings: `serving_default`, `main`.
  - Conversion marker: `MLIR Converted.`
  - Prominent op-path strings:
    - `block_11_project_BN/FusedBatchNormV3`
    - `block_12_project/Conv2D`
    - `block_11_project/Conv2D`
    - `block_11_depthwise_relu/Relu6`
    - `block_11_depthwise_BN/FusedBatchNormV3`
    - `block_13_depthwise_BN/FusedBatchNormV3`
    - `block_13_depthwise/depthwise`
    - `block_11_depthwise/depthwise`
  - Large embedded constant regions (weights/biases) are present but opaque in raw dump.

- **Dependencies**
  - Requires a TFLite-capable loader/interpreter in the test stack.
  - Semantically depends on neighboring graph stages (other `movenetthunder/*.tflite` files) for full pipeline execution.

- **Integration role**
  - Functions as a fixed regression input for teflon backend validation (operator correctness, tensor plumbing, and graph execution stability on realistic pose-estimation layers).

- **Risks**
  - Binary artifact is not human-reviewable; subtle corruption is hard to detect in code review.
  - Op naming includes `FusedBatchNormV3`/`Relu6`/depthwise paths; backend operator support or lowering mismatches can cause runtime failures.
  - Any tooling/runtime mismatch across TFLite schema versions can break parsing.

- **Study notes**
  - For precise tensor shapes/dtypes/op codes, inspect with TFLite schema tooling (`flatc`, Netron, or model analyzer) rather than raw hex/text dump.
  - Track this file with checksum-based integrity checks in CI because semantic diffing is impractical.

---

## FILE: `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/movenetthunder/050.tflite`

- **Purpose**
  - Another TFLite (`TFL3`) test model shard for the same MoveNet Thunder suite, focused on a residual/add fusion point.

- **Important symbols/configuration observed**
  - Signature / entrypoint strings: `serving_default`, `main`.
  - Conversion marker: `MLIR Converted.`
  - Key op-path strings:
    - `block_11_add/add`
    - `block_11_project_BN/FusedBatchNormV3`
    - `block_12_project/Conv2D`
    - `block_11_project/Conv2D`
    - `block_10_project_BN/FusedBatchNormV3`
    - `block_10_project/Conv2D`
  - Indicates two upstream projected branches merged via add, consistent with residual connection structure.

- **Dependencies**
  - Same TFLite runtime dependency profile as `049.tflite`.
  - Logical dependency on preceding block outputs (block 10/11 project outputs) represented in this isolated test artifact.

- **Integration role**
  - Likely validates backend handling of elementwise add on projected feature maps (a common failure point for layout/shape alignment in optimized pipelines).

- **Risks**
  - Residual add is sensitive to exact tensor shape/channel agreement; backend layout bugs surface here quickly.
  - Binary-only asset has low observability in reviews and high accidental-regression risk if replaced without metadata checks.
  - Version/compatibility risk remains for parser/runtime as with other `.tflite` blobs.

- **Study notes**
  - Confirm this node’s input/output tensor metadata (shape, type, quant params) with model-introspection tools before changing related backend kernels.
  - Keep pairwise relationship with neighboring shard files documented, since filename alone (`050`) carries little semantic meaning.

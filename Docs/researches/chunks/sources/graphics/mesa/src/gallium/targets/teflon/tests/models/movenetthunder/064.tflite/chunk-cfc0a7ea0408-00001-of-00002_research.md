## CHUNK Notes — `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/movenetthunder/064.tflite` (bytes `0-262144`)

### Purpose
- This chunk is the beginning of a TensorFlow Lite FlatBuffer model (`TFL3` magic), likely a MoveNet Thunder test asset used by Gallium/teflon test coverage.
- The chunk includes FlatBuffer metadata plus a large amount of raw constant tensor data (weights/biases).

### Important symbols / configuration seen in-chunk
- FlatBuffer/TFLite signature markers:
  - `TFL3`
  - `serving_default`
- Embedded TensorFlow-origin node names indicate model provenance and graph structure, e.g.:
  - `center_net_mobile_net_v2fpn_feature_extractor/.../block_15_project_BN/FusedBatchNormV3`
  - `.../block_15_project/Conv2D1`
  - `.../block_15_depthwise_relu/Relu6`
  - `.../block_15_depthwise/depthwise`
  - `.../block_16_depthwise/depthwise`
- The visible prefix strongly suggests MobileNetV2-FPN/CenterNet-style backbone components within MoveNet Thunder.

### Dependencies implied
- Requires a TFLite-compatible runtime/parser (schema generation `TFL3` era).
- Requires kernel/operator support for at least:
  - `Conv2D`
  - `DepthwiseConv2D`
  - `Relu6`
  - (names referencing `FusedBatchNormV3`; in TFLite this is commonly folded into conv parameters during conversion).

### Integration role
- Acts as a deterministic binary fixture for teflon model tests.
- Provides real-world NN graph complexity (depthwise + pointwise conv blocks) for backend correctness/perf validation.

### Risks / maintenance concerns
- Binary fixture is opaque in review; hard to diff semantically.
- Large embedded constants increase repo size and checkout/test I/O cost.
- Provenance/licensing/version drift risk unless source model and conversion settings are documented elsewhere.
- Backend test fragility if runtime op support changes or quantization/type assumptions differ.

### Study notes (next pass)
- Parse full file (both chunks) with TFLite tooling to extract:
  - input/output tensor specs,
  - tensor dtypes/quant params,
  - operator list and counts,
  - model metadata/signature defs.
- Verify whether `064.tflite` naming maps to an input resolution/variant convention used by this test suite.


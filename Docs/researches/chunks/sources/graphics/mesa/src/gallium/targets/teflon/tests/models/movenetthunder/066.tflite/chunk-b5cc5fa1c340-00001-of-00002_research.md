## CHUNK Notes: `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/movenetthunder/066.tflite` (bytes `0-262144`)

### Purpose
This chunk is the beginning of a TensorFlow Lite model artifact used as a test asset (`movenetthunder`). It is binary FlatBuffer content, not source code.

### Important symbols / config seen
- `TFL3` magic appears at the start: confirms a TFLite FlatBuffer model container.
- Signature-like name: `serving_default`.
- Graph node/tensor names include:
  - `center_net_mobile_net_v2fpn_feature_extractor/.../block_16_expand_relu/Relu6`
  - `.../block_16_depthwise/depthwise`
  - `.../block_15_add/add`
- These names indicate a MobileNetV2/FPN-style backbone path and fused Conv/Depthwise/Add/ReLU6-style computation naming from the original TF graph.

### Dependencies
- Requires TensorFlow Lite FlatBuffer runtime/parser compatibility.
- Runtime execution depends on TFLite built-in kernels or delegated backend support for conv/depthwise/add-style operators represented by this graph.

### Integration role in repo
- Located under `gallium/targets/teflon/tests/models`, so it is likely a fixed regression/correctness input for teflon target tests (backend validation with known model binaries).

### Risks / caveats
- Binary asset is opaque in diffs; accidental corruption is hard to review manually.
- Version-compat risk if test runtime expects different TFLite schema/features.
- Large embedded parameter buffers make repo size and duplication management important.
- This is only chunk 1/2; full topology, IO tensor specs, and full op list cannot be confirmed from this partial view.

### Study notes
- For deeper analysis, decode with FlatBuffer/TFLite tooling (`flatc`, Netron, or TFLite model analyzer) to extract:
  - subgraph IO shapes/types,
  - quantization params,
  - full operator list and tensor mapping.
- Treat long readable names as useful breadcrumbs for graph stage mapping, even when runtime ops may be fused.

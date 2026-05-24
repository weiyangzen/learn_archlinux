## `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/movenetthunder/053.tflite`
- **Purpose:** Binary TensorFlow Lite (`TFL3`) test model artifact for a MoveNet Thunder subgraph around MobileNetV2-FPN block 12/13 depthwise+project path.
- **Important symbols/configuration:** `serving_default` signature, `main` subgraph, `MLIR Converted.` metadata, and op/tensor names including `block_12_project_BN/FusedBatchNormV3`, `block_12_project/Conv2D(1)`, `block_12_depthwise_relu/Relu6`, `block_12_depthwise_BN/FusedBatchNormV3`, `block_13_depthwise_BN/FusedBatchNormV3`, `block_13_depthwise/depthwise`, `block_12_depthwise/depthwise`.
- **Dependencies:** Requires TFLite FlatBuffer parsing plus kernel support for Conv2D/DepthwiseConv2D/Relu6/fused BN-related graph forms in the Teflon test/runtime stack.
- **Integration role:** Serves as a realistic layer-fragment fixture in Mesa Teflon tests, stressing operator coverage and graph translation for mid-network MoveNet Thunder blocks.
- **Risks:** Opaque binary diffability, schema/version drift risk, and backend fragility if op naming/fusion assumptions change; difficult to review correctness without decoding shapes/types/quant params.
- **Study notes:** Decode with the repo’s TFLite schema to extract exact tensors, dtypes, quantization, and operator codes; verify whether BN is represented as folded constants or explicit runtime ops.

## `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/movenetthunder/054.tflite`
- **Purpose:** TFLite (`TFL3`) test artifact centered on `block_12_add/add` residual merge behavior in MoveNet Thunder.
- **Important symbols/configuration:** `serving_default`, `main`, `MLIR Converted.`, and named tensors/ops: `block_12_add/add`, `block_11_add/add`, and `block_12_project_BN/FusedBatchNormV3;.../block_12_project/Conv2D1`.
- **Dependencies:** TFLite runtime + Add operator support, with compatible upstream tensor production from prior block outputs.
- **Integration role:** Likely validates residual connection integration (skip path + projected path) after block 12 projection, complementing neighboring numbered fixtures.
- **Risks:** Silent shape/scale mismatch risks at Add boundaries, plus binary-asset maintenance issues (hard auditing/regression tracing).
- **Study notes:** Confirm input/output tensor shapes and quantization scales for the Add op; this file is small enough to fully decode and map one-to-one with a single residual stage.

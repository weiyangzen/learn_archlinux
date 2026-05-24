### `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/mobiledet/069.tflite`
- **Purpose:** TFLite test fixture for a MobileDetEdgeTPU segment around `IBN_9`/`IBN_10`, plus detection postprocess wiring.
- **Important symbols/config:** `TFL3` header, `TOCO Converted.`, `FeatureExtractor/MobileDetEdgeTPU/IBN_10/Conv/Relu6`, `.../Conv2D_Fold_bias`, `.../weights_quant/FakeQuantWithMinMaxVars`, `.../IBN_9/add`, `TFLite_Detection_PostProcess`.
- **Dependencies:** TensorFlow Lite FlatBuffer schema/runtime, quantized conv/add support, and the custom op implementation for `TFLite_Detection_PostProcess`.
- **Integration role:** One numbered MobileDet shard asset used by Gallium Teflon tests to validate delegate handling of quantized Conv+Relu6(+Add) patterns and postprocess path compatibility.
- **Risks:** Opaque binary payload; legacy TOCO conversion metadata; custom postprocess op can fail or fall back if not registered; quantization params must match backend expectations.
- **Study notes:** Decode with FlatBuffers schema to extract exact tensor scales/zero-points and operator ordering; compare directly with `070.tflite` to track block progression.

### `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/mobiledet/070.tflite`
- **Purpose:** MobileDetEdgeTPU fixture focused on separable/depthwise conv behavior in `IBN_10`.
- **Important symbols/config:** `TFL3`, `TOCO Converted.`, `.../IBN_10/SeparableConv2d/Relu6`, `.../depthwise_Fold_bias`, `.../weights_quant/FakeQuantWithMinMaxVars`, also `.../IBN_10/Conv/Relu6`, plus `TFLite_Detection_PostProcess`.
- **Dependencies:** TFLite support for depthwise/separable quantized ops, fused ReLU6 behavior, and custom detection postprocess op.
- **Integration role:** Regression coverage for depthwise-heavy MobileDet blocks, ensuring Teflon’s lowering/execution handles separable-conv quantization paths.
- **Risks:** Depthwise kernels are often backend-sensitive (layout/stride/channel grouping); fused activation or folded bias handling can diverge from CPU reference.
- **Study notes:** Inspect decoded op list for exact depthwise stride/dilation/channel-multiplier and confirm whether both separable and regular conv branches are present in one subgraph.

### `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/mobiledet/072.tflite`
- **Purpose:** Fixture for later-stage backbone/head transition (`C5_1`) with folded residual/add path.
- **Important symbols/config:** `TFL3`, `TOCO Converted.`, `.../C5_1_Conv2d_2_1x1_256/Relu6`, `.../Conv2D_Fold_bias`, `.../weights_quant/FakeQuantWithMinMaxVars`, `.../IBN_10/Conv_1/add_fold`, and `TFLite_Detection_PostProcess`.
- **Dependencies:** Quantized 1x1 conv path + folded add semantics, TFLite runtime/custom postprocess op.
- **Integration role:** Validates Teflon behavior on C5-stage feature extraction and folded residual arithmetic before detection postprocessing.
- **Risks:** Folded add/bias can hide numerically sensitive transformations; backend precision or scale propagation bugs may surface here.
- **Study notes:** Map `add_fold` tensors to upstream conv outputs after flatbuffer decode; verify this shard’s tensor quantization chain against adjacent C5 shards.

### `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/mobiledet/073.tflite`
- **Purpose:** Fixture centered on `C5_2` depthwise downsampling (`3x3 s2 512 depthwise`) and handoff from `C5_1`.
- **Important symbols/config:** `TFL3`, `TOCO Converted.`, `.../C5_2_Conv2d_2_3x3_s2_512_depthwise/Relu6`, `.../depthwise_Fold_bias`, `.../weights_quant/FakeQuantWithMinMaxVars`, `.../C5_1_Conv2d_2_1x1_256/Relu6`, `TFLite_Detection_PostProcess`.
- **Dependencies:** Quantized depthwise conv (stride-2) support, fused ReLU6, plus custom detection postprocess.
- **Integration role:** Covers a structurally important downsampling depthwise block likely to stress tiling/layout in NPU delegate backends.
- **Risks:** Stride-2 depthwise conv is a common mismatch point for padding/layout semantics; small model shards can still fail due to op-parameter edge cases.
- **Study notes:** Prioritize checking stride/padding metadata and input-output shape transitions when decoding; compare outputs with CPU interpreter for this specific shard.

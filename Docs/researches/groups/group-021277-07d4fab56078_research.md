## FILE: `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/mobiledet/046.tflite`

- **Purpose**: Quantized MobileDet subgraph test artifact for an `IBN_4/Conv` stage plus downstream add/postprocess path.
- **Important symbols/config**: `TFL3`, `TOCO Converted.`, `FeatureExtractor/MobileDetEdgeTPU/IBN_4/Conv/Relu6`, `.../Conv2D_Fold_bias`, `.../weights_quant/FakeQuantWithMinMaxVars`, `FeatureExtractor/.../IBN_3/add`, `TFLite_Detection_PostProcess`.
- **Dependencies**: TFLite FlatBuffer loader, quantized op kernels (Conv/Relu/add), and custom `TFLite_Detection_PostProcess` support.
- **Integration role**: One model shard under `models/mobiledet`; picked up by recursive `.tflite` discovery in `test_teflon.cpp` (`get_model_files`, lines 585-606) and executed as `Models.Op/mobiledet_046` style testcase naming.
- **Risks**: Binary-only artifact (hard to diff/review), converter is legacy TOCO path, and custom postprocess op is a common portability/failure point.
- **Study notes**: Size is `77,968` bytes; appears to be a heavier conv-weight-bearing shard.

## FILE: `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/mobiledet/047.tflite`

- **Purpose**: MobileDet subgraph centered on `IBN_4/SeparableConv2d` + an adjacent `IBN_4/Conv/Relu6` node.
- **Important symbols/config**: `.../IBN_4/SeparableConv2d/Relu6`, `.../depthwise_Fold_bias`, `.../weights_quant/FakeQuantWithMinMaxVars`, `.../IBN_4/Conv/Relu6`, `TFLite_Detection_PostProcess`.
- **Dependencies**: Depthwise/separable quantized kernels and detection postprocess custom op path.
- **Integration role**: Enumerated/executed by the same model harness (`TEST_P(Models, Op)`, lines 574-583 in `test_teflon.cpp`).
- **Risks**: Separable/depthwise quantized kernels are often backend-sensitive; postprocess custom op remains compatibility risk.
- **Study notes**: Size is `11,184` bytes; likely a compact operator-focused slice.

## FILE: `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/mobiledet/048.tflite`

- **Purpose**: MobileDet subgraph for `IBN_4/Conv_1` folded add/bias/weights-quant path plus separable conv activation node.
- **Important symbols/config**: `.../IBN_4/Conv_1/add_fold`, `.../Conv2D_Fold_bias`, `.../weights_quant/FakeQuantWithMinMaxVars`, `.../IBN_4/SeparableConv2d/Relu6`, `TFLite_Detection_PostProcess`.
- **Dependencies**: Quantized Conv(+fused/folded add) handling and custom detection postprocess.
- **Integration role**: Normal model-shard testcase under the teflon model sweep.
- **Risks**: Folded graph patterns (`add_fold`) can expose backend fusion/decomposition mismatches.
- **Study notes**: Size is `75,296` bytes; similar scale to weight-bearing conv shards.

## FILE: `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/mobiledet/049.tflite`

- **Purpose**: Very small MobileDet add-stage artifact (likely a glue/checkpoint shard) with postprocess presence.
- **Important symbols/config**: `.../IBN_4/add`, `.../IBN_3/add`, `.../IBN_4/Conv_1/add_fold`, `TFLite_Detection_PostProcess`.
- **Dependencies**: Quantized elementwise add path and detection postprocess custom op.
- **Integration role**: Included in automatic model enumeration; explicitly appears in Rocket RK3588 skip list as `Models.Op/mobiledet_049` (`rocket-rk3588-skips.txt`, line 61).
- **Risks**: Platform-specific instability already indicated by CI skip; may hide real regressions on that platform.
- **Study notes**: Size is `888` bytes; dramatically smaller than neighboring shards, useful as a minimal/focused regression input.

## FILE: `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/mobiledet/050.tflite`

- **Purpose**: Next-stage MobileDet conv shard for `IBN_5/Conv`, linking from prior stage add (`IBN_4/add`).
- **Important symbols/config**: `.../IBN_5/Conv/Relu6`, `.../Conv2D_Fold_bias`, `.../weights_quant/FakeQuantWithMinMaxVars`, `.../IBN_4/add`, `TFLite_Detection_PostProcess`.
- **Dependencies**: Quantized Conv/Relu/add kernels and postprocess custom op.
- **Integration role**: Standard teflon model testcase discovered from filesystem and run through `test_model_file(...)`.
- **Risks**: Same binary-asset and custom-op portability risks; stage-to-stage tensor scale consistency can be fragile in quantized flows.
- **Study notes**: Size is `77,968` bytes; matches `046`, suggesting similar subgraph complexity footprint.

## FILE: `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/mobiledet/051.tflite`

- **Purpose**: `IBN_5/SeparableConv2d`-focused MobileDet shard, analogous to `047` but at next backbone stage.
- **Important symbols/config**: `.../IBN_5/SeparableConv2d/Relu6`, `.../depthwise_Fold_bias`, `.../weights_quant/FakeQuantWithMinMaxVars`, `.../IBN_5/Conv/Relu6`, `TFLite_Detection_PostProcess`.
- **Dependencies**: Depthwise/separable quantized kernels and postprocess custom op implementation.
- **Integration role**: Loaded via the generic models test enumeration/execution path in `test_teflon.cpp`.
- **Risks**: Depthwise quantized edge cases and backend-specific behavior remain primary failure vectors.
- **Study notes**: Size is `11,184` bytes; matches `047`, reinforcing the staged pair pattern (`IBN_4` vs `IBN_5`).

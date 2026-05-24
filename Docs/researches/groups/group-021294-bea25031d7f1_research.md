## `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/mobilenetv2/051.tflite`
- **Purpose:** Binary TensorFlow Lite (`TFL3`) test artifact; visible node names indicate a MobileNetV2 subgraph around `expanded_conv_14` depthwise/expand path.
- **Important symbols/config:** `TOCO Converted.` marker; tensors/ops named `MobilenetV2/expanded_conv_14/depthwise/Relu6`, `.../depthwise/depthwise_Fold_bias`, `.../depthwise/weights_quant/FakeQuantWithMinMaxVars`, and `.../expand/Relu6`.
- **Dependencies:** Requires TFLite flatbuffer loading plus kernel support for at least depthwise conv + bias + `Relu6`; quantization-aware tensors are present (`FakeQuantWithMinMaxVars` naming).
- **Integration role:** Serves as a fixture in Mesa Gallium `teflon` tests to validate operator/layer handling for a specific MobileNetV2 segment.
- **Risks:** Opaque binary with no inline comments; fragile to backend differences in quantization math/activation clamping; difficult to diff-review in git.
- **Study notes:** Use `strings`, Netron, or flatbuffer schema tools to extract exact tensor shapes/types and op ordering before changing tests.

## `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/mobilenetv2/052.tflite`
- **Purpose:** Larger `TFL3` MobileNetV2 test artifact that appears to cover `expanded_conv_14` project/depthwise path with folded residual/add-related tensors.
- **Important symbols/config:** `MobilenetV2/expanded_conv_14/project/add_fold`, `.../project/Conv2D_Fold_bias`, `.../project/weights_quant/FakeQuantWithMinMaxVars`, and `.../depthwise/Relu6`; `TOCO Converted.` present.
- **Dependencies:** TFLite interpreter + kernels for `Conv2D`, `Add`, bias application, and `Relu6`; quantization-aware weights/bias naming suggests sensitivity to int8/scale handling.
- **Integration role:** Likely a deeper regression fixture than `051`, exercising project-conv and residual-fold behavior in the teflon inference path.
- **Risks:** Very large embedded weight payload increases repo size and review difficulty; backend numeric drift can cause test brittleness if tolerances are tight.
- **Study notes:** Compare extracted op graph vs `051`/`053` to map progression across the same block (`expanded_conv_14`) and isolate which op each file is meant to validate.

## `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/mobilenetv2/053.tflite`
- **Purpose:** Small `TFL3` model fragment centered on add/fold connections between adjacent MobileNetV2 blocks.
- **Important symbols/config:** `MobilenetV2/expanded_conv_14/add`, `MobilenetV2/expanded_conv_13/project/add_fold`, `MobilenetV2/expanded_conv_14/project/add_fold`; `TOCO Converted.` present.
- **Dependencies:** Minimal TFLite support for `Add`-path execution and tensor compatibility across folded project outputs.
- **Integration role:** Lightweight fixture likely used to validate residual/add wiring semantics independent of full convolution-heavy payloads.
- **Risks:** Because it is compact and partial, it may not expose convolution/quantization edge cases that appear in `051`/`052`; naming alone does not guarantee full-path coverage.
- **Study notes:** Treat as a focused connectivity/regression sample; verify exact input/output tensors from flatbuffer metadata before using it for broader correctness claims.

### [055.tflite](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/targets/teflon/tests/models/ssdmobilenetv2/055.tflite)
- **Purpose:** Binary TFLite (`TFL3`) test model artifact for SSD MobileNetV2 in Mesa teflon tests; appears to exercise a depthwise block plus detection postprocess path.
- **Important symbols/config:** `MLIR Converted.`, subgraph `main`, `TFLite_Detection_PostProcess`, and layer strings around `FeatureExtractor/MobilenetV2/expanded_conv_14/depthwise/*`, `expanded_conv_16/depthwise/*`, `BatchNorm_Fold/bias`, `FakeQuantWithMinMaxVars`.
- **Dependencies:** TFLite FlatBuffer runtime/parser, support for quantized folded conv/depthwise ops, and custom/builtin detection postprocess op handling.
- **Integration role:** Model fixture under `targets/teflon/tests/models/ssdmobilenetv2`; likely loaded by regression/inference tests to validate teflon backend graph import/execution.
- **Risks:** Opaque binary asset (hard to diff/review), schema/runtime compatibility drift (especially postprocess/custom op), and possible silent corruption if edited as text.
- **Study notes:** Use `flatc --raw-binary`/Netron/`tflite_model_analyzer` to enumerate exact tensors, op versions, quant scales, and I/O signatures before changing tests.

### [056.tflite](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/targets/teflon/tests/models/ssdmobilenetv2/056.tflite)
- **Purpose:** Another SSD MobileNetV2 TFLite fixture variant with very large embedded constant data; likely targets project/depthwise folded paths and postprocess integration.
- **Important symbols/config:** `MLIR Converted.`, `main`, `TFLite_Detection_PostProcess`, `expanded_conv_14/project/*`, `expanded_conv_14/depthwise/*`, `BatchNorm_Fold/bias`/`bias1`, `weights_quant/FakeQuantWithMinMaxVars`.
- **Dependencies:** Same core TFLite dependencies as `055`, plus robust handling of large quantized constant buffers.
- **Integration role:** Corpus-like test input to catch parser/backend regressions on heavier real-model parameter payloads.
- **Risks:** Large binary increases repo/test I/O cost; easy to break by accidental normalization tools; unclear provenance without external metadata.
- **Study notes:** Compare op/tensor metadata against `055` and `057` to determine whether this is a full-weight variant or a targeted subgraph mutation.

### [057.tflite](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/targets/teflon/tests/models/ssdmobilenetv2/057.tflite)
- **Purpose:** Small/minimal TFLite fixture (much smaller payload) likely for focused regression around residual/project `add` folding behavior.
- **Important symbols/config:** `MLIR Converted.`, `main`, `FeatureExtractor/MobilenetV2/expanded_conv_14/add`, `expanded_conv_13/project/add_fold`, `expanded_conv_14/project/add_fold`, plus `TFLite_Detection_PostProcess`.
- **Dependencies:** TFLite parser/op resolver with support for add/folded-conv pattern and detection postprocess operator.
- **Integration role:** Fast, targeted model in the same SSDMobileNetV2 suite, likely complementary to heavier fixtures.
- **Risks:** Minimal model may miss interactions covered by larger variants; naming indicates folded graph assumptions that can drift with converter changes.
- **Study notes:** Treat as a targeted reproducer candidate; validate exact op sequence and shapes to map which backend pass this fixture is intended to guard.

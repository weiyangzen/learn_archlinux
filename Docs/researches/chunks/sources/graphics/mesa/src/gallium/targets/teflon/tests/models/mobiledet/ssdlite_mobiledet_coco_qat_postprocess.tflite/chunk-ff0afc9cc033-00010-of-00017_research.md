### CHUNK Research Notes — `ssdlite_mobiledet_coco_qat_postprocess.tflite` (bytes `2359296-2621440`)

**Purpose (from visible evidence)**
- This chunk is part of a TensorFlow Lite FlatBuffer model containing mostly packed tensor data (high-entropy/binary blocks), plus a readable metadata/string region for tensor names.
- It appears to belong to late feature-extractor layers of MobileDet (`IBN_9`, `IBN_10`) in an SSD-Lite COCO QAT model.

**Important symbols / configuration surfaced in this chunk**
- Readable tensor/parameter names include:
  - `FeatureExtractor/MobileDetEdgeTPU/IBN_9/SeparableConv2d/weights_quant/FakeQuantWithMinMaxVars`
  - `.../IBN_9/SeparableConv2d/depthwise_Fold_bias`
  - `.../IBN_9/Conv_1/Conv2D_Fold_bias`
  - `.../IBN_10/Conv/weights_quant/FakeQuantWithMinMaxVars`
  - `.../IBN_10/Conv/Conv2D_Fold_bias`
  - `.../IBN_10/SeparableConv2d/weights_quant/FakeQuantWithMinMaxVars`
  - `.../IBN_10/SeparableConv2d/depthwise_Fold_bias`
  - `.../IBN_10/Conv_1/weights_quant/FakeQuantWithMinMaxVars`
- `FakeQuantWithMinMaxVars` labels strongly indicate QAT-exported quantization parameters are embedded.
- `*_Fold_bias` names indicate batchnorm/scale folding into conv/depthwise biases during export/optimization.

**Dependencies**
- TFLite FlatBuffer format and TensorFlow Lite runtime tooling for interpretation.
- Model consumers in this repo likely treat this as a test artifact (not source code logic).

**Integration role in repository**
- Located under model fixtures for teflon tests: [ssdlite_mobiledet_coco_qat_postprocess.tflite](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/targets/teflon/tests/models/mobiledet/ssdlite_mobiledet_coco_qat_postprocess.tflite).
- This chunk contributes trained constants for later MobileDet backbone blocks used during inference validation.

**Risks / caveats**
- Binary-only chunk: semantics of exact tensor shapes/dtypes/scales are not directly visible here.
- Any accidental byte change can silently corrupt model integrity or test behavior.
- Naming suggests quantization-sensitive paths; backend numeric differences may affect accuracy/tolerance in tests.

**Study notes**
- Best next inspection steps: dump full tensor metadata (names, shapes, dtypes, quant scales/zero-points) with TFLite FlatBuffer tools or Netron.
- Focus validation on `IBN_9`/`IBN_10` conv+separable/depthwise params to confirm expected quantized weight/bias typing (e.g., int8 weights + int32 bias).

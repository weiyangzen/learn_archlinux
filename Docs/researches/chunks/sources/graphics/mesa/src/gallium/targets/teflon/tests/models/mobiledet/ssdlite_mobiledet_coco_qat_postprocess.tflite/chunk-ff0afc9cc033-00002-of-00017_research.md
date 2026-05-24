## Chunk Notes: `ssdlite_mobiledet_coco_qat_postprocess.tflite` (bytes `262144-524288`)

**Purpose**
- This chunk is a mid-file FlatBuffer slice of a quantized TFLite SSD-Lite MobileDet COCO model, mostly containing packed tensor data (weights/biases) plus readable tensor/operator names.
- It appears to cover multi-head detection blocks (`BoxPredictor_0`..`BoxPredictor_5`) and feature extractor conv blocks.

**Important symbols / configuration seen**
- Quantized parameter tensors with QAT naming:
- `.../weights_quant/FakeQuantWithMinMaxVars`
- `.../Conv2D_Fold_bias`, `.../depthwise_Fold_bias`
- Detection head tensors:
- `BoxPredictor_[0-5]/BoxEncodingPredictor_depthwise/Relu6`
- `BoxPredictor_[0-5]/ClassPredictor_depthwise/Relu6`
- `BoxPredictor_[0-5]/*/BiasAdd`
- `BoxPredictor_[0-5]/Reshape`, `Reshape_1`, and `Reshape/shape`
- Postprocess-support constants:
- `anchors` tensor is present (large repeated encoded table), plus `concat_1` and `Squeeze`.
- Backbone naming confirms MobileDet EdgeTPU-style extractor:
- `FeatureExtractor/MobileDetEdgeTPU/...` with `FusedConv_*`, `IBN_*`, `TuckerConv`, `C5_2_Conv2d_*`.

**Dependencies**
- Requires TensorFlow Lite FlatBuffer schema/runtime.
- Uses standard TFLite ops implied by names: `CONV_2D`, `DEPTHWISE_CONV_2D`, `RELU6`, `ADD` (`BiasAdd`), `RESHAPE`, `CONCATENATION`, `SQUEEZE`.
- Quantized inference path depends on correct scale/zero-point metadata embedded with these tensors.

**Integration role**
- In this repo path (`mesa/.../teflon/tests/models/...`), this file is a model fixture for teflon target testing (likely inference correctness / operator coverage / regression).
- This chunk specifically provides much of the detector-head parameter payload and anchor-related constants that drive box/class outputs.

**Risks**
- Binary blob is hard to review/diff; accidental corruption is easy and hard to detect by eye.
- Detection heads are shape-sensitive; any mismatch across `Reshape*`, `anchors`, and class/box channels can silently break postprocess output.
- Quantized accuracy is sensitive to `FakeQuantWithMinMaxVars`/folded bias values; recompression or conversion can cause regressions.
- Hardware/runtime op support gaps (especially depthwise + quantized fused conv patterns) are a likely failure point.

**Study notes**
- Run `flatc`/Netron/TFLite analyzer on full file to map exact subgraph op order and tensor shapes.
- Verify per-head output dimensions and anchor count alignment (`BoxPredictor_0..5`).
- Compare against a known-good COCO MobileDet postprocess output to catch quantization drift.

### Chunk Notes: `ssdlite_mobiledet_coco_qat_postprocess.tflite` (bytes `2097152-2359296`)

**Purpose**
- This chunk is a mid/late binary segment of a TFLite FlatBuffer model, dominated by packed tensor data (likely quantized convolution weights/biases).
- Readable symbols show it belongs to MobileDet feature-extractor blocks around `IBN_8` and `IBN_9`.

**Important Symbols / Config Seen**
- `FeatureExtractor/MobileDetEdgeTPU/IBN_8/Conv/weights_quant/FakeQuantWithMinMaxVars`
- `FeatureExtractor/MobileDetEdgeTPU/IBN_8/Conv/Conv2D_Fold_bias`
- `FeatureExtractor/MobileDetEdgeTPU/IBN_8/SeparableConv2d/weights_quant/FakeQuantWithMinMaxVars`
- `FeatureExtractor/MobileDetEdgeTPU/IBN_8/SeparableConv2d/depthwise_Fold_bias`
- `FeatureExtractor/MobileDetEdgeTPU/IBN_9/Conv/weights_quant/FakeQuantWithMinMaxVars`
- Presence of `FakeQuantWithMinMaxVars` + `Fold_bias` strongly indicates QAT-exported, BN-folded Conv/DepthwiseConv parameters.

**Dependencies**
- TensorFlow Lite FlatBuffer model format (`.tflite`).
- TFLite kernels for Conv2D / DepthwiseConv2D / separable-conv composition.
- Quantization-aware deployment path (per-tensor/per-channel scales and zero-points stored elsewhere in model tables).

**Integration Role**
- Supplies learned parameters for backbone layers feeding SSD-Lite detection heads and postprocess path.
- In this repository context (`mesa`/`gallium` `teflon` tests), this binary is test asset input for inference/backend validation rather than source logic.

**Risks**
- Binary corruption in this region would silently degrade accuracy or crash interpreter if offsets/tensor buffers break.
- Backend quantization mismatch (int8 path, scale handling, bias type assumptions) can cause large output drift.
- Model/runtime schema or op-version mismatch may fail at load/prepare time.

**Study Notes**
- Best next step is metadata-level inspection (Netron / `flatc` / TFLite model analyzer) to map these tensors to exact operator indices and quant params.
- Since this is a chunked binary view, shapes/scales/op codes are only partially observable here; avoid inferring exact tensor dimensions from this slice alone.

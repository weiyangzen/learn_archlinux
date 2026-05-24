### CHUNK Notes — `ssdlite_mobiledet_coco_qat_postprocess.tflite` (bytes `3145728–3407872`)

**Purpose observed**
- This chunk is a late-stage portion of a quantized TFLite SSD-Lite MobileDet model, dominated by detection-head and high-level feature-extractor tensors (binary weights + biases + quant metadata).

**Important symbols / configuration seen**
- Feature extractor tensors around `FeatureExtractor/MobileDetEdgeTPU/C5_*`, including:
  - `.../weights_quant/FakeQuantWithMinMaxVars`
  - `.../Conv2D_Fold_bias`
  - depthwise and pointwise variants (`3x3_s2_*_depthwise`, `1x1_*`).
- Multiple detection head branches:
  - `BoxPredictor_[0..5]/BoxEncodingPredictor[_depthwise]/...`
  - `BoxPredictor_[0..5]/ClassPredictor[_depthwise]/...`
  - `weights_quant/FakeQuantWithMinMaxVars`
  - `depthwise_Fold_bias` and `Conv2D_bias`.
- Strong evidence of QAT-exported quant nodes (`FakeQuantWithMinMaxVars`) and folded biases (`*_Fold_bias`).

**Dependencies / runtime implications**
- Requires TFLite kernels for quantized `Conv2D`/`DepthwiseConv2D` with per-tensor/per-channel quant handling.
- Tensor naming suggests a TensorFlow Object Detection style graph converted/fused into TFLite FlatBuffer.

**Integration role in full model**
- This region likely contains most multi-scale box/class prediction head parameters plus top-level C5 backbone blocks feeding those heads.
- It is central to final localization/classification quality and latency.

**Risks**
- Binary-only artifacts are opaque to code review; accidental regeneration can silently alter accuracy/latency.
- Quant range drift (`FakeQuant` min/max) or bias mismatch can cause major mAP drops, especially in small-object detection.
- Head-branch tensor misalignment risk (box vs class predictors across levels) is hard to detect without structural tooling.

**Study notes**
- Inspect with Netron or `flatc`/TFLite schema tools to map these tensors to operator indices.
- Compare tensor-level quant params and bias tensors across model revisions, not just file checksum.
- Validate with per-head output sanity checks (shape, scale/zero-point, and postprocess input order).

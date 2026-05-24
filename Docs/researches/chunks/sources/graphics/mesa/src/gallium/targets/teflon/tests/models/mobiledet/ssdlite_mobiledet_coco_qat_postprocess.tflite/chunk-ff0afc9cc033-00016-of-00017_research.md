## `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/mobiledet/ssdlite_mobiledet_coco_qat_postprocess.tflite` (chunk `3932160-4194304`)

### Purpose
This chunk is a binary FlatBuffer segment from a TensorFlow Lite SSD-lite MobileDet COCO model with postprocess. The visible symbols indicate it contains **detection head tensors** (box/class predictors), not high-level metadata or code.

### Important symbols / configuration observed
- `BoxPredictor_3/ClassPredictor/Conv2D_bias`
- `BoxPredictor_4/BoxEncodingPredictor/weights_quant/FakeQuantWithMinMaxVars`
- `BoxPredictor_4/BoxEncodingPredictor/Conv2D_bias`
- `BoxPredictor_4/ClassPredictor/weights_quant/FakeQuantWithMinMaxVars`
- Repeated `FakeQuantWithMinMaxVars` naming strongly indicates **QAT-origin quantization parameters** were preserved in tensor naming.
- The surrounding bytes look like raw tensor buffers (quantized weights/bias blobs), plus FlatBuffer table/string records.

### Dependencies
- TensorFlow Lite runtime / FlatBuffer model loader (schema-compatible).
- Quantized inference path support for Conv2D + per-tensor/per-channel quant params used by SSD predictor heads.
- Downstream postprocess/NMS stage expected by this model variant (`..._qat_postprocess.tflite`).

### Integration role
In Mesa Gallium `teflon` test assets, this model is likely a **fixture for end-to-end inference validation** (especially quantized object detection paths). This specific chunk contributes late-stage predictor parameters used to emit class logits and box encodings.

### Risks
- Binary asset fragility: any byte-level corruption breaks FlatBuffer offsets or tensor contents.
- Quantization coupling risk: wrong scale/zero-point handling in runtime can silently degrade detector output.
- Name-only inference risk: chunk view confirms tensor names but not full graph wiring or operator options.
- Version mismatch risk between model export format and runtime parser.

### Study notes
- For deeper confirmation, inspect full model with tooling (`flatc`/Netron/TFLite interpreter) to map:
  1. tensor indices for these predictor nodes,
  2. quant params (scale/zero-point),
  3. postprocess op wiring (NMS/custom op signature).
- Compare outputs against known-good COCO samples to validate quantized detection head behavior, since this chunk appears to hold critical head weights/biases.

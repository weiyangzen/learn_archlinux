## CHUNK Notes: `ssdlite_mobiledet_coco_qat_postprocess.tflite` (bytes `1048576-1310720`)

- **Purpose in this chunk**: This region is mostly binary tensor payload plus FlatBuffer string tables for **quantized convolution parameters** (weights/biases) in the MobileDet feature extractor portion of the model.
- **Important symbols observed**: Repeated tensor names such as  
  `FeatureExtractor/MobileDetEdgeTPU/.../weights_quant/FakeQuantWithMinMaxVars` and  
  `.../Conv2D_Fold_bias`, including blocks like `IBN_9`, `TuckerConv`, `FusedConv`, `FusedConv_1` ... `FusedConv_5`.
- **Configuration signals**: `FakeQuantWithMinMaxVars` strongly indicates a **QAT-exported** model (fake-quant nodes folded into deployable quantized tensors). `Conv2D_Fold_bias` suggests bias/batchnorm folding during export.
- **Dependencies implied**: TFLite FlatBuffer format and quantized Conv2D execution path (likely int8/packed weights). This artifact is runtime-loaded by the test model path under Mesa teflon tests.
- **Integration role**: Supplies backbone/neck parameter data used by the test fixture `tests/models/mobiledet/...postprocess.tflite`; without this region, inference consistency for those conv blocks would fail.
- **Risks / review concerns**: Binary-only region is not human-reviewable; small accidental byte edits can silently corrupt the model. Version/runtime quantization compatibility (interpreter/delegate expectations) is a key risk when updating this asset.
- **Study notes**: For deeper analysis, inspect full FlatBuffer with Netron or TFLite schema tools (`flatc`) to extract exact tensor shapes, scales/zero-points, and op wiring; this chunk alone does not safely expose complete quant metadata.

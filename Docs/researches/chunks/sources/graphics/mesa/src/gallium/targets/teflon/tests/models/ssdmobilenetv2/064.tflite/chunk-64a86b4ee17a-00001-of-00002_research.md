## CHUNK Research Notes: `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/ssdmobilenetv2/064.tflite` (bytes `0-262144` of `310240`)
- **Purpose:** TensorFlow Lite FlatBuffer model artifact used as a teflon Gallium test input for an SSD MobileNetV2 detection pipeline.
- **Confirmed structure/signatures:** Starts with FlatBuffer/TFLite magic `TFL3`; chunk contains an embedded `MLIR Converted.` marker and a subgraph name `main`, consistent with converted TFLite models.
- **Important symbols/configuration observed:**  
  `FeatureExtractor/MobilenetV2/expanded_conv_16/...`, `depthwise/Relu6`, `Conv2D_Fold`, `BatchNorm_Fold/bias`, `weights_quant/FakeQuantWithMinMaxVars`, and `TFLite_Detection_PostProcess`.
- **Dependencies implied by content:** Requires a TFLite interpreter/runtime that supports standard MobileNetV2 ops plus the custom SSD postprocess op (`TFLite_Detection_PostProcess`), typically provided via TFLite custom op registration.
- **Integration role in repo:** Serves as a fixed binary test model under `gallium/targets/teflon/tests/models/...`, likely consumed by automated inference/compatibility tests for teflon backend behavior.
- **Risks/limitations in this chunked view:**  
  Binary weights dominate the chunk (high-entropy data), so most human-readable metadata is sparse; full operator list, tensor shapes, and quantization scales/zero-points are not fully verifiable from this partial view alone.
- **Study notes:**  
  Use FlatBuffer/TFLite tooling (`flatc` + schema, `tflite_model_analyzer`, Netron) on the full file to confirm exact op graph, quantization params, and postprocess options; this chunk already strongly indicates a quantized SSD MobileNetV2 with fused/folded conv-bn paths.

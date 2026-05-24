## CHUNK: `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/mobiledet/071.tflite` (bytes `0-262144`)

### Purpose
- Binary TensorFlow Lite model artifact used as a test input under Mesa Gallium `teflon` target tests.
- Header shows FlatBuffer/TFLite signature `TFL3`, confirming it is a serialized `.tflite` model.

### Important symbols / configuration observed
- `TFL3` (file identifier).
- `TOCO Converted.` (legacy TFLite conversion pipeline marker).
- Graph-related strings:
  - `FeatureExtractor/MobileDetEdgeTPU/IBN_10/Conv_1/add_fold`
  - `FeatureExtractor/MobileDetEdgeTPU/IBN_10/Conv_1/Conv2D_Fold_bias`
  - `FeatureExtractor/MobileDetEdgeTPU/IBN_10/Conv_1/weights_quant/FakeQuantWithMinMaxVars`
  - `FeatureExtractor/MobileDetEdgeTPU/IBN_10/SeparableConv2d/Relu6`
  - `TFLite_Detection_PostProcess`
- Inference from names: MobileDet-style detector backbone + TFLite detection postprocess stage; quantization-related nodes are present.

### Dependencies
- Requires TensorFlow Lite FlatBuffer loader/runtime semantics.
- Presence of `TFLite_Detection_PostProcess` implies dependency on the TFLite custom detection postprocess op (or equivalent resolver support).

### Integration role
- Serves as a fixed regression model for teflon test coverage, likely exercising conv/separable-conv + quantized path + detection postprocess behavior.
- Because it is a static binary under `tests/models/mobiledet`, it is intended as stable test data rather than source logic.

### Risks / caveats
- This is a partial-byte analysis (first 262,144 of 371,360 bytes), so full tensor/operator inventory is incomplete.
- Most of the chunk is non-text weight/buffer data; semantic inspection is limited without FlatBuffer schema decoding.
- If runtime lacks the custom postprocess op, model execution will fail even if core ops are supported.
- Quantization behavior (scales/zero-points/types) is not directly recoverable from plain-string inspection.

### Study notes
- For deeper research, parse with FlatBuffer/TFLite tooling to extract:
  - operator codes and builtin/custom op usage,
  - tensor shapes/types/quant params,
  - subgraph IOs and metadata.
- Confirm in the second chunk whether additional model metadata, labels, or op names appear beyond this range.

## CHUNK Notes — `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/mobilenetv1/026.tflite` (bytes `524288-786432`)

- **Purpose:** This chunk is part of a TensorFlow Lite model artifact used by Mesa Gallium `teflon` target tests (MobileNetV1 test model data).
- **Observed format facts:** File starts with `TFL3` FlatBuffer header and total size is `1,053,776` bytes; this chunk is `262,144` bytes (mid-file slice), so it is a partial binary payload, not a complete logical section.
- **Important symbols/configuration (recoverable strings):**
  - `MobilenetV1/MobilenetV1/Conv2d_13_pointwise/Relu6`
  - `.../Conv2D_Fold_bias`
  - `.../weights_quant/FakeQuantWithMinMaxVars`
  - `.../Conv2d_13_depthwise/Relu6`
- **What this implies:** The model likely contains quantized MobileNetV1 depthwise + pointwise conv blocks with folded bias and ReLU6 activations.
- **Dependencies:** Requires TFLite FlatBuffer reader/runtime in the test path (and likely teflon-side import/translation tooling) to interpret tensors/operators; this chunk alone has no standalone executable semantics.
- **Integration role:** Serves as model input fixture data for inference/translation validation in the `teflon` test suite; this byte range is likely weight/intermediate table storage tied to later-stage MobileNetV1 conv layers.
- **Risks/limitations:**
  - Chunk-only view cannot safely recover tensor shapes, quant scales/zero-points, or full op ordering.
  - High binary fragility: any byte change can silently alter model behavior.
  - Symbol leakage risk is low but present (layer naming conventions are embedded in model bytes).
- **Study notes:**
  - For actionable reverse-mapping, parse full file with a TFLite inspector (`flatc` schema tools / Netron / TensorFlow Lite Python API) and map offsets to tensors/operators.
  - Compare this fixture against adjacent model variants in the same test directory to detect quantization/layout differences relevant to `teflon` backend behavior.

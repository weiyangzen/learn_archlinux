## `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/mobilenetv1/022.tflite` (chunk `0-262144` of `265296` bytes)

- **Purpose**
  - Binary TensorFlow Lite model artifact used as test data in Teflon/Gallium test coverage for MobileNetV1.
  - This chunk is a **partial view** of the file (missing the final ~3 KB), so only structural/embedded-string observations are reliable.

- **Important symbols / configuration observed**
  - FlatBuffer/TFLite identifier at header: `TFL3`.
  - Embedded conversion marker: `TOCO Converted.`
  - Embedded op/tensor names include:
    - `MobilenetV1/.../Conv2d_11_pointwise/Relu6`
    - `MobilenetV1/.../Conv2d_11_pointwise/Conv2D_Fold_bias`
    - `MobilenetV1/.../weights_quant/FakeQuantWithMinMaxVars`
    - `MobilenetV1/.../Conv2d_11_depthwise/Relu6`
  - These names indicate a quantized MobileNetV1 graph segment with depthwise + pointwise conv patterns and folded quantization metadata.

- **Dependencies**
  - Consumed by TFLite runtime/delegate test infrastructure under `targets/teflon`.
  - Repository test code resolves model paths from `TEFLON_TEST_DATA/models/...` and loads `.tflite` via `TfLiteModelCreate`/interpreter APIs.
  - Schema/tooling in the same area references TFLite FlatBuffer schema (`tflite-schema-v2.15.0.fbs`).

- **Integration role**
  - `mobilenetv1/022.tflite` is one numbered sample in a per-op/per-case corpus (`000..030` plus full model file) under `tests/models/mobilenetv1`.
  - Likely used for deterministic regression checks of delegate execution on a specific subgraph/case rather than as standalone source code.

- **Risks / caveats**
  - Binary is not human-reviewable in detail without FlatBuffer decode; chunk alone does not expose full graph, IO tensor specs, or operator list.
  - Partial chunk means tail metadata/tensors may be truncated from this analysis.
  - Model provenance is older TOCO-era conversion; compatibility drift can occur if runtime/schema handling changes.

- **Study notes**
  - For deeper analysis, decode with FlatBuffers (`tflite::GetModel` / `flatc --json` against repo schema) and inspect:
    - subgraphs/operators,
    - tensor quant params (scale/zero-point),
    - input/output tensor names/shapes.
  - Cross-check against sibling `mobilenetv1/*.tflite` files to understand what case index `022` isolates.

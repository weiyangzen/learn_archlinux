### CHUNK `chunk-e95b43ff8261-00007-of-00014`  
File: `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/mobilenetv2/mobilenet_v2_tflite_1_0_224_quantized_v1.tflite` (bytes `1572864-1835008`)

- **Purpose**: This is part of a bundled TensorFlow Lite model artifact used by Mesa `teflon` tests. From the filename, it is a **MobileNetV2**, width **1.0**, input **224x224**, **quantized**, version `v1`.
- **Important symbols/configuration visible in this chunk**: None in clear text. This region is opaque binary data (likely mostly packed model parameters/weights). No readable schema fields or op names are visible here.
- **Dependencies**: Requires a TFLite/FlatBuffer-compatible loader in the test harness; this file is not source code and is consumed by runtime/model-loading test code.
- **Integration role**: Acts as a fixed test model fixture for GPU/driver/backend validation in `gallium/targets/teflon/tests`.
- **Risks**:
  - Binary blob is not human-reviewable in diffs.
  - Corruption is hard to spot without checksum or model validation tooling.
  - Repo size and clone cost increase.
  - Provenance/licensing and version drift must be tracked outside the blob content.
- **Study notes**:
  - This chunk alone cannot reveal graph structure or quantization scales.
  - To inspect meaningfully, parse from file start with TFLite tooling (`flatc`, Netron, TensorFlow Lite model analyzer) and record tensor/op metadata plus a checksum for integrity tracking.

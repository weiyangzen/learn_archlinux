## FILE: `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/efficientdet/044.tflite`

- **Purpose**
  - Binary TensorFlow Lite model artifact (`TFL3`) used as part of Mesa Gallium `teflon` model tests, specifically under the `efficientdet` corpus.
  - Likely exercises object-detection-style execution paths because it includes `TFLite_Detection_PostProcess`.

- **Important symbols / configuration seen in-file**
  - `TFL3`
  - `MLIR Converted.`
  - `main` (subgraph name)
  - `TFLite_Detection_PostProcess` (custom detection postprocess op)
  - Layer/name fragments:
    - `efficientnet-lite0/blocks_12/Relu6`
    - `.../tpu_batch_normalization.../FusedBatchNormV3`
    - `.../depthwise_conv2d/depthwise`
    - `.../conv2d/Conv2D`
  - File size: `62928` bytes
  - SHA-256: `d6e9026be0f681b72602c1d94d967a456bebe14e589f2bc8ef3782174f627740`

- **Dependencies**
  - Runtime support for core TFLite ops implied by embedded op names (Conv2D, depthwise, Relu6, batchnorm-related fused ops).
  - Runtime support for custom op `TFLite_Detection_PostProcess` is required.
  - Test harness depends on `TEFLON_TEST_DATA` env var and filesystem model discovery in:
    - [test_teflon.cpp:580](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/targets/teflon/test_teflon.cpp:580)
    - [test_teflon.cpp:586](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/targets/teflon/test_teflon.cpp:586)

- **Integration role**
  - Loaded dynamically by the `Models` parameterized test suite (`models/<group>/<id>.tflite`) and executed via `test_model_file(...)`.
  - This file contributes coverage for `efficientdet/044` in repository-wide model conformance/regression tests.

- **Risks**
  - Binary-only artifact: semantic review is limited without FlatBuffer schema-level decode (tensor shapes, quant params, exact op graph not human-readable here).
  - Detection postprocess behavior can be backend-sensitive; unsupported/custom-op mismatch is a common failure mode.
  - Numeric tolerance issues may appear across backends due to fused/depthwise-heavy blocks and postprocess thresholds.

- **Study notes**
  - To deepen analysis, parse with FlatBuffer/TFLite tooling (`flatc` or TFLite Python interpreter) to extract:
    - full operator list/order,
    - tensor dtypes/shapes/quantization,
    - custom options for `TFLite_Detection_PostProcess` (NMS/score thresholds, max detections, scales).
  - Compare sibling files (`048.tflite`, `052.tflite`) with same size to identify intentional variant dimensions (likely op wiring/options differences).

### `104.tflite`
- **Purpose:** Largest slice in this group (73,600 bytes); appears to capture real SSD MobileNetV2 feature/classification tensors immediately upstream of detection postprocess.
- **Important symbols/config:** `TFL3`, `MLIR Converted.`, `main`, `TFLite_Detection_PostProcess`, `FeatureExtractor/MobilenetV2/layer_19_2_Conv2d_5_3x3_s2_128/...`, `BoxPredictor_5/ClassPredictor/{Conv2D,BiasAdd,...FakeQuantWithMinMaxVars}`.
- **Dependencies:** TFLite flatbuffer runtime + custom detection op (`TFLite_Detection_PostProcess`); quantized tensor conventions from TF Object Detection graphs.
- **Integration role:** Acts like a near-end detector subgraph fixture with nontrivial buffers (likely to stress real tensor contents rather than only graph topology).
- **Risks:** Binary-only review limits semantic certainty; custom op availability is mandatory; opaque quant buffers can hide subtle incompatibilities.
- **Study notes:** Hash `c3696287...a62a`; `file(1)` mis-identifies format, but embedded `TFL3`/op strings confirm TFLite flatbuffer content.

### `105.tflite`
- **Purpose:** Small focused fixture (992 bytes) around BoxPredictor reshape/class score path.
- **Important symbols/config:** `BoxPredictor_5/Reshape_1;...FakeQuantWithMinMaxVars`, `BoxPredictor_0/Reshape_1/shape`, `BoxPredictor_5/ClassPredictor/{Conv2D,BiasAdd,biases1}`, `TFLite_Detection_PostProcess`.
- **Dependencies:** Same TFLite + detection postprocess custom op; relies on reshape shape constant tensor wiring.
- **Integration role:** Likely validates one predictor-head score tensor shaping and handoff into postprocess interfaces.
- **Risks:** Minimal model can pass while full-model edge behavior still fails; shape-constant assumptions may be brittle.
- **Study notes:** Hash `2f8f8e87...cc90`.

### `106.tflite`
- **Purpose:** Tiny fixture (824 bytes) focused on duplicate/suffixed quantized predictor reshape tensors.
- **Important symbols/config:** `BoxPredictor_5/Reshape_1;...FakeQuantWithMinMaxVars` and `...FakeQuantWithMinMaxVars1`, plus `TFLite_Detection_PostProcess`.
- **Dependencies:** TFLite parser/runtime handling for similarly named tensors and postprocess custom op.
- **Integration role:** Likely checks graph handling when near-identical predictor tensors coexist.
- **Risks:** Naming-collision/suffix handling bugs; very narrow coverage.
- **Study notes:** Hash `51170ca3...c22f`.

### `107.tflite`
- **Purpose:** Mid-size aggregation fixture (1,712 bytes) spanning all SSD class heads.
- **Important symbols/config:** `concat_1`, `BoxPredictor_0..5/Reshape_1;...FakeQuantWithMinMaxVars(1)`, `TFLite_Detection_PostProcess`.
- **Dependencies:** Concat + multi-head score tensor compatibility with postprocess custom op.
- **Integration role:** Represents multi-scale class-score merge stage before detection decode/NMS.
- **Risks:** Head ordering/layout mismatches across predictors; concat axis assumptions.
- **Study notes:** Hash `a5cca23b...c6e1`.

### `108.tflite`
- **Purpose:** Minimal conversion/merge fixture (664 bytes) for score preprocessing.
- **Important symbols/config:** `convert_scores`, `concat_1`, `TFLite_Detection_PostProcess`.
- **Dependencies:** Score-conversion op path expected by postprocess and TFLite execution backends.
- **Integration role:** Tests score conversion + concat feed into detection postprocess.
- **Risks:** Converter-specific op lowering differences can break backend parity.
- **Study notes:** Hash `2b3da253...5f1b`.

### `109.tflite`
- **Purpose:** Minimal dual-conversion fixture (656 bytes) with two conversion nodes.
- **Important symbols/config:** `convert_scores`, `convert_scores1`, `TFLite_Detection_PostProcess`.
- **Dependencies:** Handling multiple score-conversion tensors before postprocess.
- **Integration role:** Likely variant of 108 to validate multi-branch score conversion wiring.
- **Risks:** Branch selection/order bugs; reduced topology means limited confidence on full detector behavior.
- **Study notes:** Hash `907d81fb...173e`.

### Cross-file integration context
- These fixtures are auto-discovered by `test_teflon.cpp` under `TEFLON_TEST_DATA/models` (recursive `.tflite` scan) and executed as individual model tests (`test_model_file` CPU vs NPU comparison path).
- Group trend suggests progressive decomposition of SSD MobileNetV2 post-classification pipeline into focused regression slices around reshape/concat/convert/postprocess behavior.

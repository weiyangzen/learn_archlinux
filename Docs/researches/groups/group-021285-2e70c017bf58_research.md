### `102.tflite`
- **Purpose:** TFLite test fixture for MobileDet SSD head logic centered on `BoxPredictor_1/ClassPredictor`.
- **Important symbols/config:** `TFL3`, `TOCO Converted`, `BoxPredictor_1/ClassPredictor/BiasAdd`, `.../Conv2D_bias`, `.../weights_quant/FakeQuantWithMinMaxVars`, `..._depthwise/Relu6`, `TFLite_Detection_PostProcess`.
- **Dependencies:** TFLite FlatBuffer schema/runtime, quantized conv/depthwise/relu-style ops, and detection postprocess custom op support.
- **Integration role:** Asset used by Gallium `teflon` tests to exercise model loading + inference path for a class-prediction branch with postprocess.
- **Risks:** Binary-only artifact (hard to diff/review), legacy TOCO conversion metadata, and tight coupling to exact op names/order in test harness.
- **Study notes:** Treat as a “full weight-bearing” fixture for predictor-1 class path; compare with lighter reshape-focused files to understand test granularity.

### `103.tflite`
- **Purpose:** Reduced MobileDet fixture for `BoxPredictor_1` class branch with explicit reshape stage.
- **Important symbols/config:** `BoxPredictor_1/Reshape_1`, `BoxPredictor_1/Reshape_1/shape`, `BoxPredictor_1/ClassPredictor/BiasAdd`, `TFLite_Detection_PostProcess`.
- **Dependencies:** TFLite reshape + biasadd + postprocess path (fewer embedded tensors than `102.tflite`).
- **Integration role:** Likely a narrower regression test for tensor-shape plumbing before/into detection postprocess.
- **Risks:** Shape constants are opaque in raw bytes; silent mismatch risk if harness assumes fixed tensor layout.
- **Study notes:** Use alongside `102.tflite` to separate “weights/op correctness” issues from “reshape/layout” issues.

### `104.tflite`
- **Purpose:** Heavier MobileDet fixture targeting `BoxPredictor_2/BoxEncodingPredictor` (box regression branch).
- **Important symbols/config:** `.../BoxEncodingPredictor/BiasAdd`, `.../Conv2D_bias`, `.../weights_quant/FakeQuantWithMinMaxVars`, `..._depthwise/Relu6`, `TFLite_Detection_PostProcess`.
- **Dependencies:** Quantized conv/depthwise stack plus postprocess; larger embedded parameter payload.
- **Integration role:** Exercises predictor-2 box-encoding computation through to detection postprocess in teflon tests.
- **Risks:** Large opaque constant blobs increase brittleness and repo weight; debugging requires FlatBuffer tooling rather than text inspection.
- **Study notes:** Good candidate for extracting op/tensor metadata via `flatc`/Netron during deeper reverse mapping.

### `105.tflite`
- **Purpose:** Reduced companion for predictor-2 box-encoding path with explicit reshape op.
- **Important symbols/config:** `BoxPredictor_2/Reshape`, `BoxPredictor_2/Reshape/shape`, `BoxPredictor_2/BoxEncodingPredictor/BiasAdd`, `TFLite_Detection_PostProcess`.
- **Dependencies:** Same runtime family as `104.tflite`, but narrower op/tensor surface.
- **Integration role:** Focused validation of reshape/output formatting for predictor-2 regression output.
- **Risks:** If tests only use reduced fixtures, quantized weight-path regressions may be missed.
- **Study notes:** Pair with `104.tflite` for A/B isolation: reshape/layout bugs vs compute/weight bugs.

### `107.tflite`
- **Purpose:** Reduced fixture for `BoxPredictor_2` **class** branch (reshape + class biasadd path).
- **Important symbols/config:** `BoxPredictor_2/Reshape_1`, `.../Reshape_1/shape`, `BoxPredictor_2/ClassPredictor/BiasAdd`, `TFLite_Detection_PostProcess`.
- **Dependencies:** TFLite reshape/class logits/postprocess support.
- **Integration role:** Complements predictor-2 box-encoding tests by covering class-head tensor formatting.
- **Risks:** Similar naming to other fixtures can cause accidental mis-assignment in test manifests.
- **Study notes:** Useful for verifying class/box branch separation in teflon backend handling.

### `108.tflite`
- **Purpose:** Heavier fixture for `BoxPredictor_3/BoxEncodingPredictor` with embedded quantized params.
- **Important symbols/config:** `.../BiasAdd`, `.../Conv2D_bias`, `.../weights_quant/FakeQuantWithMinMaxVars`, `..._depthwise/Relu6`, `TFLite_Detection_PostProcess`; very large binary constant region.
- **Dependencies:** Same quantized TFLite op chain + detection postprocess; strong dependence on exact quantization metadata.
- **Integration role:** Extends coverage to predictor-3 regression branch, likely to catch index/anchor-head specific regressions.
- **Risks:** Large blob + minimal textual structure makes corruption/version drift hard to detect without tooling/checksums.
- **Study notes:** Compare tensor/op signatures against `104.tflite` to see what changes across predictor heads.

### `109.tflite`
- **Purpose:** Reduced companion for predictor-3 box-encoding reshape/output path.
- **Important symbols/config:** `BoxPredictor_3/Reshape`, `BoxPredictor_3/Reshape/shape`, `BoxPredictor_3/BoxEncodingPredictor/BiasAdd`, `TFLite_Detection_PostProcess`.
- **Dependencies:** TFLite reshape/biasadd/postprocess execution path.
- **Integration role:** Lightweight regression target for predictor-3 tensor layout and postprocess interfacing.
- **Risks:** Limited internal compute coverage compared with `108.tflite`.
- **Study notes:** Final piece in a recurring pattern: heavy “compute+weights” fixture plus lighter “reshape/layout” fixture per predictor head.

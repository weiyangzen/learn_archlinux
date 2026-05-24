### `032.tflite`
- **Purpose:** Appears to exercise SSD MobileNetV2 around `expanded_conv_9/expand` plus surrounding fused tensors, with postprocess still present.
- **Important symbols/configuration:** `TFL3`, `MLIR Converted.`, `main`, `FeatureExtractor/MobilenetV2/expanded_conv_9/expand/*`, `expanded_conv_10/depthwise/depthwise_Fold`, `expanded_conv_8/add`, `weights_quant/FakeQuantWithMinMaxVars`, `TFLite_Detection_PostProcess`.
- **Dependencies:** TensorFlow Lite FlatBuffer runtime, quantized/folded Conv2D path, custom detection postprocess op support.
- **Integration role:** Likely a backend fixture validating folded expand-conv handling and compatibility with retained detector tail op.
- **Risks:** Binary-only artifact (hard diff/review), custom op availability mismatch, quantization sensitivity if backend int8 handling differs.
- **Study notes:** Inspect with Netron/`flatc`; confirm operator list and tensor shapes around `expanded_conv_9/expand`.

### `033.tflite`
- **Purpose:** Similar slice but centered on `expanded_conv_9/depthwise` (plus expand linkage), likely depthwise path coverage.
- **Important symbols/configuration:** `expanded_conv_9/depthwise/Relu6`, `depthwise_Fold`, `BatchNorm_Fold/bias`, `weights_quant/FakeQuantWithMinMaxVars`, `expanded_conv_9/expand/*`, `TFLite_Detection_PostProcess`.
- **Dependencies:** TFLite depthwise-conv kernels, folded BN constants, custom postprocess op.
- **Integration role:** Depthwise quantized execution regression fixture for teflon target.
- **Risks:** Depthwise channel-multiplier/layout bugs can hide until runtime; folded constants make source-level reasoning difficult.
- **Study notes:** Compare numerically with `032` to isolate expand-vs-depthwise backend behavior.

### `034.tflite`
- **Purpose:** Appears to move to `expanded_conv_9/project` stage, including residual/add-fold linkage.
- **Important symbols/configuration:** `expanded_conv_9/project/add_fold`, `project/Conv2D_Fold`, `BatchNorm_Fold/bias`, `layer_19_1_Conv2d_5_1x1_64/Conv2D_Fold`, plus `expanded_conv_9/depthwise/*`.
- **Dependencies:** Quantized 1x1 projection conv support, folded bias/constants, detector postprocess op.
- **Integration role:** Projection/residual-fusion test point in block-9 pipeline.
- **Risks:** Projection tensors often drive skip-connection correctness; wrong zero-point/scale handling can silently degrade mAP.
- **Study notes:** Verify residual path tensor identity and quant params through `project/add_fold`.

### `035.tflite`
- **Purpose:** Very compact model, likely a minimal residual/add-focused fixture around `expanded_conv_8/add` and `expanded_conv_9/add/project`.
- **Important symbols/configuration:** `expanded_conv_9/add`, `expanded_conv_8/add`, `expanded_conv_9/project/add_fold`, `TFLite_Detection_PostProcess`.
- **Dependencies:** TFLite ADD + projection folding, custom postprocess op.
- **Integration role:** Lightweight sanity fixture for add/projection path without large weight payload.
- **Risks:** Small fixture may not expose shape/broadcast corner cases present in full graph.
- **Study notes:** Good candidate for fast CI smoke tests; enumerate exact op sequence with `flatc`.

### `036.tflite`
- **Purpose:** Transition to block 10, centered on `expanded_conv_10/expand`, with prior block add linkage.
- **Important symbols/configuration:** `expanded_conv_10/expand/*`, `expanded_conv_10/depthwise/depthwise_Fold`, `expanded_conv_9/add`, `weights_quant/FakeQuantWithMinMaxVars`, `TFLite_Detection_PostProcess`.
- **Dependencies:** Quantized expand Conv2D path, folded BN/bias constants, custom postprocess.
- **Integration role:** Regression fixture for block-10 expand stage on teflon backend.
- **Risks:** Cross-block dependency (`expanded_conv_9/add` input) can mask whether failure is local or upstream.
- **Study notes:** Track tensor provenance from `expanded_conv_9/add` into block-10 expand output.

### `037.tflite`
- **Purpose:** Block-10 depthwise-focused counterpart, still carrying expand and detector tail.
- **Important symbols/configuration:** `expanded_conv_10/depthwise/*`, `depthwise/weights_quant/FakeQuantWithMinMaxVars`, `expanded_conv_10/expand/*`, `TFLite_Detection_PostProcess`.
- **Dependencies:** Depthwise int8 kernel correctness, folded quant params, custom postprocess.
- **Integration role:** Validates depthwise execution and fusion in block 10.
- **Risks:** Depthwise precision and per-channel quant handling are common backend mismatch points.
- **Study notes:** Pair with `036` and `038` to isolate expand/depthwise/project regressions within same block.

### `038.tflite`
- **Purpose:** Block-10 projection-focused artifact, with explicit cross-reference to later projection node.
- **Important symbols/configuration:** `expanded_conv_10/project/add_fold`, `expanded_conv_10/project/Conv2D_Fold`, `expanded_conv_10/project/BatchNorm_Fold/bias1`, reference to `expanded_conv_12/project/Conv2D_Fold`, plus `expanded_conv_10/depthwise/*`.
- **Dependencies:** Quantized projection conv, folded constants, custom postprocess op.
- **Integration role:** Tests projection/add fusion and inter-block wiring behavior after block-10 depthwise.
- **Risks:** Cross-block symbol reference (`expanded_conv_12/project/...`) suggests graph slicing/folding complexity; easy place for incorrect tensor remap.
- **Study notes:** Confirm subgraph inputs/outputs and whether reference to block 12 is true dependency vs name artifact.

### `039.tflite`
- **Purpose:** Moves to block 11 expand stage while keeping block-10 project linkage.
- **Important symbols/configuration:** `expanded_conv_11/expand/*`, references to `expanded_conv_13/depthwise/depthwise_Fold`, and `expanded_conv_10/project/add_fold`.
- **Dependencies:** Expand Conv2D int8 path, folded BN/bias, custom `TFLite_Detection_PostProcess`.
- **Integration role:** Regression point for deeper-stage expand behavior and non-local folded dependencies.
- **Risks:** Non-local references (to block 13 depthwise) increase chance of confusion in test intent and debugging.
- **Study notes:** Map actual tensor indices instead of relying on names; names may reflect original graph before pruning/folding.

### `040.tflite`
- **Purpose:** Block-11 depthwise-focused counterpart, with expand path included.
- **Important symbols/configuration:** `expanded_conv_11/depthwise/*`, `depthwise/weights_quant/FakeQuantWithMinMaxVars`, `expanded_conv_11/expand/*`, references to `expanded_conv_13/depthwise/depthwise_Fold`, `MLIR Converted.`, `TFLite_Detection_PostProcess`.
- **Dependencies:** TFLite depthwise + expand kernels, quantized folded constants, custom postprocess op implementation.
- **Integration role:** Likely final fixture in this sequence validating block-11 depthwise/expand execution and fusion on teflon.
- **Risks:** Large opaque binaries + custom op make failures hard to localize; requires tooling to inspect operator/tensor maps.
- **Study notes:** For backend bring-up, run this with verbose tensor dumps and compare against `039` to localize depthwise-only divergence.

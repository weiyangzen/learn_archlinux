### FILE: `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/mobiledet/059.tflite`
- **Purpose:** Mid-sized MobileDet shard focused on `IBN_7` conv/separable-conv path, used as a standalone `.tflite` test input.
- **Important symbols/config:** `TOCO Converted.`, `FeatureExtractor/MobileDetEdgeTPU/IBN_7/Conv_1/add_fold`, `.../Conv2D_Fold_bias`, `.../weights_quant/FakeQuantWithMinMaxVars`, `.../SeparableConv2d/Relu6`, `TFLite_Detection_PostProcess`.
- **Dependencies:** TFLite FlatBuffer runtime plus support for custom `TFLite_Detection_PostProcess` op; quantized-weight handling is implied by `FakeQuantWithMinMaxVars`.
- **Integration role:** Loaded by `test_teflon` model sweep (`TEFLON_TEST_DATA/models/...`) and compared CPU vs NPU outputs.
- **Risks:** Binary-only artifact (116,864 bytes) with no text metadata for tensor shapes/types; conversion is legacy TOCO; custom postprocess op support must be present.
- **Study notes:** Good candidate for validating fused conv bias/add_fold + ReLU6 behavior around IBN_7.

### FILE: `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/mobiledet/060.tflite`
- **Purpose:** Very small shard (896 bytes) that appears to isolate add/folded-add connections across `IBN_6`/`IBN_7`.
- **Important symbols/config:** `.../IBN_7/add`, `.../IBN_6/Conv_1/add_fold`, `.../IBN_7/Conv_1/add_fold`, `TFLite_Detection_PostProcess`, `TOCO Converted.`.
- **Dependencies:** Same TFLite + postprocess custom op stack as other shards.
- **Integration role:** Lightweight regression case in the repository-wide model corpus; likely intended to stress add-node correctness with minimal graph baggage.
- **Risks:** Tiny graph can overfit one execution path and miss broader kernel interactions; still blocked on custom postprocess availability.
- **Study notes:** Useful as a fast sanity test before running heavier shards.

### FILE: `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/mobiledet/061.tflite`
- **Purpose:** Larger shard (60,688 bytes) covering `IBN_8/Conv` quantized conv + activation and a link back to `IBN_7/add`.
- **Important symbols/config:** `.../IBN_8/Conv/Relu6`, `.../Conv2D_Fold_bias`, `.../weights_quant/FakeQuantWithMinMaxVars`, `.../IBN_7/add`, `TFLite_Detection_PostProcess`.
- **Dependencies:** Quantized conv execution path plus custom detection postprocess op.
- **Integration role:** Bridges stage transition (`IBN_7` -> `IBN_8`) in test coverage; part of automatic model discovery in `test_teflon.cpp`.
- **Risks:** FlatBuffer-only visibility limits confidence on tensor scales/zero-points without schema-level decode.
- **Study notes:** Good file for checking conv+ReLU6 numeric drift vs CPU in later feature-extractor blocks.

### FILE: `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/mobiledet/062.tflite`
- **Purpose:** Medium shard (15,120 bytes) focused on `IBN_8/SeparableConv2d` depthwise path plus adjacent `IBN_8/Conv/Relu6`.
- **Important symbols/config:** `.../SeparableConv2d/Relu6`, `.../SeparableConv2d/depthwise_Fold_bias`, `.../weights_quant/FakeQuantWithMinMaxVars`, `.../IBN_8/Conv/Relu6`, `TFLite_Detection_PostProcess`.
- **Dependencies:** Depthwise/separable conv kernel support under quantized settings; custom postprocess op.
- **Integration role:** Covers depthwise-specific behavior that differs from plain Conv2D shards.
- **Risks:** Strings output includes many accidental printable byte runs from weight blobs; naive text scanning can mislead symbol interpretation.
- **Study notes:** Prioritize for validating depthwise quantization and fused bias correctness.

### FILE: `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/mobiledet/063.tflite`
- **Purpose:** Large shard (59,264 bytes) centered on `IBN_8/Conv_1` folded conv and subsequent separable-conv activation.
- **Important symbols/config:** `.../IBN_8/Conv_1/add_fold`, `.../Conv_1/Conv2D_Fold_bias`, `.../Conv_1/weights_quant/FakeQuantWithMinMaxVars`, `.../IBN_8/SeparableConv2d/Relu6`, `TFLite_Detection_PostProcess`.
- **Dependencies:** Quantized Conv2D + fold/fusion support, ReLU6, custom postprocess op.
- **Integration role:** Companion to 059/061 around the next MobileDet block index (`IBN_8`), expanding fused-op coverage.
- **Risks:** Legacy TOCO export and opaque binary format make reproducibility/debugging harder if converter/runtime semantics diverge.
- **Study notes:** Valuable for checking folded `Conv_1` path before/after separable-conv transition.

### FILE: `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/mobiledet/064.tflite`
- **Purpose:** Tiny shard (888 bytes) likely targeting add-edge behavior around `IBN_8`/`IBN_7` with one folded conv add.
- **Important symbols/config:** `.../IBN_8/add`, `.../IBN_7/add`, `.../IBN_8/Conv_1/add_fold`, `TFLite_Detection_PostProcess`, `TOCO Converted.`.
- **Dependencies:** TFLite interpreter/runtime and custom postprocess op registration.
- **Integration role:** Small boundary/regression case in the numbered shard suite; fast to execute in CPU-vs-NPU comparison loops.
- **Risks:** Minimal operator diversity; can pass while broader kernels still regress.
- **Study notes:** Pair with 060 as quick checks for residual/add correctness across adjacent IBN stages.

**Cross-file integration context (repo-grounded):**
- These files live in a numbered MobileDet shard set (`000..123`) alongside full `ssdlite_mobiledet_coco_qat_postprocess.tflite`.
- `test_teflon.cpp` recursively loads `.tflite` under `TEFLON_TEST_DATA/models`, runs CPU and NPU, and asserts output closeness; these shards are part of that automated corpus.

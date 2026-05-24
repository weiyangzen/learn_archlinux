## FILE: `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/mobiledet/074.tflite`

- **Purpose**
  - Binary FlatBuffer TFLite shard (`TFL3` header) used as one op-level test artifact in Mesa Teflon MobileDet model coverage.
  - Contains quantized MobileDet EdgeTPU feature-extractor ops plus `TFLite_Detection_PostProcess`, indicating detector-style graph testing.

- **Important symbols / configuration**
  - `TOCO Converted.` (legacy TF Lite converter pipeline marker).
  - `FeatureExtractor/MobileDetEdgeTPU/C5_2_Conv2d_2_3x3_s2_512/Relu6`
  - `.../Conv2D_Fold_bias`
  - `.../weights_quant/FakeQuantWithMinMaxVars`
  - `.../C5_2_Conv2d_2_3x3_s2_512_depthwise/Relu6`
  - Size/hash: `134352` bytes, SHA256 `dc06188c2f7c79d11f532f8a2d05a9a7ffb4121869e49a9f78d186dc05c28f45`.

- **Dependencies**
  - TFLite runtime + FlatBuffer parser support.
  - Quantized conv/depthwise+ReLU6 execution path.
  - Custom/extended op support for `TFLite_Detection_PostProcess` (common SSD postprocess op).

- **Integration role**
  - Resides in a large numbered `mobiledet/*.tflite` corpus under Teflon tests, likely consumed by model-op CI batches rather than standalone app logic.
  - Indirectly aligned with Gallium CI model-op status naming (`Models.Op/mobiledet_*` and full postprocess variant seen in Rocket CI fail list).

- **Risks**
  - Binary-only artifact: no diff-friendly review, silent corruption risk if replaced.
  - Converter provenance is old (`TOCO`), so behavior can differ from modern converter outputs.
  - Postprocess op support can be backend-fragile (custom op params, quant scales, NMS edge cases).

- **Study notes**
  - Treat as a fixture, not source code.
  - Validate with hash pinning and runtime execution, not textual inspection.
  - For regressions, compare against sibling shards and full `ssdlite_mobiledet_coco_qat_postprocess.tflite`.

---

## FILE: `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/mobiledet/075.tflite`

- **Purpose**
  - Another MobileDet op-shard fixture, focused on nearby C5 stage ops and postprocess coverage.

- **Important symbols / configuration**
  - `FeatureExtractor/MobileDetEdgeTPU/C5_1_Conv2d_3_1x1_128/Relu6`
  - `.../Conv2D_Fold_bias`
  - `.../weights_quant/FakeQuantWithMinMaxVars`
  - Also includes `C5_2_Conv2d_2_3x3_s2_512/Relu6`
  - `TFLite_Detection_PostProcess`, `TOCO Converted.`
  - Size/hash: `67264` bytes, SHA256 `c950f7598dcd8fde11b56f13be4a980303936494ae57235ce54d00aa942ca0ed`.

- **Dependencies**
  - Same TFLite quantized inference stack as `074`.
  - Uses folded bias + fake-quant metadata; depends on correct int8/int16 quant handling.

- **Integration role**
  - Numbered shard inside the same MobileDet corpus; likely targets slightly different op/node slices for per-op validation breadth.
  - Fits CI naming strategy around `Models.Op/mobiledet_*`.

- **Risks**
  - Mid-sized binary fixture can drift from expected op slice if regenerated with different tooling.
  - Mixed inclusion of C5_1 and C5_2 nodes may make failures look non-local (one failing kernel can affect multiple expected paths).

- **Study notes**
  - Cross-check against `074` and `076/077` to map C5 progression across shard IDs.
  - Keep hash inventory for deterministic CI triage.

---

## FILE: `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/mobiledet/076.tflite`

- **Purpose**
  - Very small MobileDet shard centered on **depthwise** C5_2 3x3_s2_256 path plus postprocess linkage.

- **Important symbols / configuration**
  - `FeatureExtractor/MobileDetEdgeTPU/C5_2_Conv2d_3_3x3_s2_256_depthwise/Relu6`
  - `.../depthwise_Fold_bias`
  - `.../weights_quant/FakeQuantWithMinMaxVars`
  - Includes `C5_1_Conv2d_3_1x1_128/Relu6`, `TFLite_Detection_PostProcess`, `TOCO Converted.`
  - Size/hash: `2912` bytes, SHA256 `eec9c7e8c479ed7fa58df09956a944a82527976373104b657133a67ede4e2da0`.

- **Dependencies**
  - Strongly tied to depthwise-conv kernel correctness under quantization.
  - Postprocess op presence suggests test harness may keep detector output contract even for tiny op slices.

- **Integration role**
  - Likely a targeted micro-fixture to isolate depthwise behavior (size is far smaller than other shards).
  - Useful for minimal reproduction of backend issues in C5 depthwise stage.

- **Risks**
  - Tiny fixtures can overfit a narrow path; passing here does not imply full-model stability.
  - If harness assumptions change (tensor naming/order), small handcrafted shards can break first.

- **Study notes**
  - High-value for bisecting depthwise regressions quickly.
  - Pair with `077` (non-depthwise sibling naming) to distinguish depthwise vs standard conv failures.

---

## FILE: `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/mobiledet/077.tflite`

- **Purpose**
  - MobileDet shard focused on C5_2 3x3_s2_256 standard conv path, with related depthwise relu and postprocess.

- **Important symbols / configuration**
  - `FeatureExtractor/MobileDetEdgeTPU/C5_2_Conv2d_3_3x3_s2_256/Relu6`
  - `.../Conv2D_Fold_bias`
  - `.../weights_quant/FakeQuantWithMinMaxVars`
  - `.../C5_2_Conv2d_3_3x3_s2_256_depthwise/Relu6`
  - `TFLite_Detection_PostProcess`, `TOCO Converted.`
  - Size/hash: `35024` bytes, SHA256 `605a2af634a48d5bcf6216526aafd5b92b44f100c87f650998dca5629a886347`.

- **Dependencies**
  - Quantized Conv2D + depthwise execution support.
  - Relies on backend support for Relu6 saturation behavior in quantized domain.

- **Integration role**
  - Complements `076` by covering the non-depthwise C5_2 conv node family.
  - Part of numbered MobileDet fixture matrix used for broad operator coverage in Gallium/Teflon testing workflows.

- **Risks**
  - Binary fixture updates can change embedded op parameters without visible review context.
  - Presence of both conv and depthwise-related symbols can blur root-cause attribution unless logs map exact node.

- **Study notes**
  - Use together with `076` for A/B failure diagnosis on C5_2 3x3_s2_256 paths.
  - Keep CI mapping between model shard ID and failing node names for faster triage.

---

**Cross-file context (observed, not inferred beyond evidence):**
- All four have `TFL3` + `TOCO Converted.` + `TFLite_Detection_PostProcess`.
- All are in `teflon/tests/models/mobiledet/` with many numbered shards and a full model file `ssdlite_mobiledet_coco_qat_postprocess.tflite`.
- Gallium CI includes `Models.Op/mobiledet_*` entries and explicitly `Models.Op/mobiledet_ssdlite_mobiledet_coco_qat_postprocess` in Rocket fail tracking (`drivers/rocket/ci/rocket-rk3588-fails.txt`).

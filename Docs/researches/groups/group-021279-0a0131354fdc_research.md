## FILE: `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/mobiledet/056.tflite`

- **Purpose**: Binary TFLite test artifact for the Teflon MobileDet suite; appears to exercise an `IBN_6` conv/separable-conv region plus detection postprocess.
- **Important symbols/config**:
  - `TOCO Converted.`
  - `FeatureExtractor/MobileDetEdgeTPU/IBN_6/Conv_1/add_fold`
  - `.../Conv2D_Fold_bias`
  - `.../weights_quant/FakeQuantWithMinMaxVars`
  - `.../SeparableConv2d/Relu6`
  - `TFLite_Detection_PostProcess`
- **Dependencies**:
  - TFLite FlatBuffer model loader/runtime.
  - `TFLite_Detection_PostProcess` op support.
  - Quantized conv path (`FakeQuant...`, folded bias naming suggests quantized inference flow).
- **Integration role**:
  - Lives in `tests/models/mobiledet/` alongside `000..123.tflite` and full `ssdlite_mobiledet_coco_qat_postprocess.tflite`.
  - Fits Mesa CI naming pattern `Models.Op/mobiledet_*`; likely one shard/case in op-level model validation.
- **Risks**:
  - Opaque binary; hard to review by diff.
  - Behavior sensitive to postprocess implementation/order (matches existing CI commentary in repo).
  - Legacy converter marker (`TOCO`) implies older conversion pipeline assumptions.
- **Study notes**:
  - File size: **93,824 bytes**.
  - Exact graph topology/IO cannot be confirmed from string-level inspection alone.

---

## FILE: `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/mobiledet/057.tflite`

- **Purpose**: Another MobileDet test artifact, centered on `IBN_7/Conv` path, while still carrying an `IBN_6/Conv_1/add_fold` symbol and postprocess op.
- **Important symbols/config**:
  - `TOCO Converted.`
  - `FeatureExtractor/MobileDetEdgeTPU/IBN_7/Conv/Relu6`
  - `.../Conv2D_Fold_bias`
  - `.../weights_quant/FakeQuantWithMinMaxVars`
  - `FeatureExtractor/MobileDetEdgeTPU/IBN_6/Conv_1/add_fold`
  - `TFLite_Detection_PostProcess`
- **Dependencies**:
  - Same as above: TFLite runtime + postprocess op + quantized conv support.
- **Integration role**:
  - Sequentially adjacent to `056` and `058`; likely part of stage-by-stage shard set for MobileDet operator/delegate coverage.
- **Risks**:
  - Mixed-stage symbol presence (`IBN_7` + one `IBN_6` symbol) may indicate fused or boundary-crossing test case; can complicate failure triage.
- **Study notes**:
  - File size: **120,208 bytes**.
  - No in-repo generation script found in this pass, so shard construction method is not directly documented here.

---

## FILE: `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/mobiledet/058.tflite`

- **Purpose**: Small MobileDet shard focused on `IBN_7/SeparableConv2d` depthwise path and related activation, with postprocess symbol present.
- **Important symbols/config**:
  - `TOCO Converted.`
  - `FeatureExtractor/MobileDetEdgeTPU/IBN_7/SeparableConv2d/Relu6`
  - `.../depthwise_Fold_bias`
  - `.../weights_quant/FakeQuantWithMinMaxVars`
  - `FeatureExtractor/MobileDetEdgeTPU/IBN_7/Conv/Relu6`
  - `TFLite_Detection_PostProcess`
- **Dependencies**:
  - TFLite runtime, depthwise-conv quant path, and postprocess op support.
- **Integration role**:
  - Likely a targeted depthwise/activation subcase in the same `mobiledet_###` CI matrix used by Teflon delegate testing.
- **Risks**:
  - Very small shard may not capture broader graph interactions; good for isolation, weaker for end-to-end behavior.
  - Postprocess inclusion can still introduce platform ordering differences.
- **Study notes**:
  - File size: **13,680 bytes** (much smaller than `056/057`, consistent with a narrower test slice).
  - Full operator list/tensor bindings need FlatBuffer schema decoding (`schema.fbs` + dump tool) for definitive mapping.

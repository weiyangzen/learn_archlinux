### CHUNK: `ssdlite_mobiledet_coco_qat_postprocess.tflite` (bytes `1835008-2097152`)

**Purpose (from this chunk)**
- This is a mid-file binary slice of a TensorFlow Lite FlatBuffer model.
- The visible strings indicate backbone feature-extractor layers for MobileDet/SSDLite, mostly quantized conv/depthwise-conv parameters and folded biases.

**Important symbols/configuration seen**
- Repeated tensor/op names such as:
  - `FeatureExtractor/MobileDetEdgeTPU/IBN_3/SeparableConv2d/depthwise_Fold_bias`
  - `.../IBN_4/Conv/Conv2D_Fold_bias`
  - `.../IBN_4/Conv_1/weights_quant/FakeQuantWithMinMaxVars`
  - `.../IBN_5/Conv/weights_quant/FakeQuantWithMinMaxVars`
  - `.../IBN_6/SeparableConv2d/depthwise_Fold_bias`
  - `.../IBN_7/Conv/Conv2D_Fold_bias`
- `FakeQuantWithMinMaxVars` markers strongly suggest QAT-exported tensors.
- `*_Fold_bias` / `Conv2D_Fold_bias` names suggest batchnorm/bias folding into inference weights.

**Dependencies**
- Requires TensorFlow Lite runtime (and likely delegates if targeting EdgeTPU-like deployment).
- Depends on tooling that can parse FlatBuffers (`flatc`, Netron, TFLite schema-aware readers) for inspection.

**Integration role**
- This chunk appears to be parameter-heavy backbone blocks (IBN_3..IBN_7), not human-authored logic.
- In repo context (`teflon/tests/models/...`), this is likely a fixed test/inference artifact used by Gallium/teflon test paths.

**Risks**
- Binary artifact is opaque in code review and hard to diff semantically.
- Quantized-model compatibility risk across runtime/delegate versions.
- Silent regression risk if replaced without checksum/metadata validation.
- Large embedded model increases repo size and CI artifact churn.

**Study notes**
- Treat as immutable test data unless a model refresh is intentional.
- For deeper research, extract full model metadata/op graph outside this chunk (tensor shapes, quant scales/zero-points, op versioning, postprocess op binding).
- Add/verify provenance docs near this file: source training/export commit, expected runtime version, and golden-output checks.

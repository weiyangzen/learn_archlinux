# Research: sources/graphics/mesa/src/gallium/targets/teflon/tests/models/mobiledet/ssdlite_mobiledet_coco_qat_postprocess.tflite

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/mobiledet/ssdlite_mobiledet_coco_qat_postprocess.tflite`
Chunk count: 17

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/graphics/mesa/src/gallium/targets/teflon/tests/models/mobiledet/ssdlite_mobiledet_coco_qat_postprocess.tflite/chunk-ff0afc9cc033-00001-of-00017_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/graphics/mesa/src/gallium/targets/teflon/tests/models/mobiledet/ssdlite_mobiledet_coco_qat_postprocess.tflite/chunk-ff0afc9cc033-00002-of-00017_research.md` |
| 3 | 524288-786432 | `Docs/researches/chunks/sources/graphics/mesa/src/gallium/targets/teflon/tests/models/mobiledet/ssdlite_mobiledet_coco_qat_postprocess.tflite/chunk-ff0afc9cc033-00003-of-00017_research.md` |
| 4 | 786432-1048576 | `Docs/researches/chunks/sources/graphics/mesa/src/gallium/targets/teflon/tests/models/mobiledet/ssdlite_mobiledet_coco_qat_postprocess.tflite/chunk-ff0afc9cc033-00004-of-00017_research.md` |
| 5 | 1048576-1310720 | `Docs/researches/chunks/sources/graphics/mesa/src/gallium/targets/teflon/tests/models/mobiledet/ssdlite_mobiledet_coco_qat_postprocess.tflite/chunk-ff0afc9cc033-00005-of-00017_research.md` |
| 6 | 1310720-1572864 | `Docs/researches/chunks/sources/graphics/mesa/src/gallium/targets/teflon/tests/models/mobiledet/ssdlite_mobiledet_coco_qat_postprocess.tflite/chunk-ff0afc9cc033-00006-of-00017_research.md` |
| 7 | 1572864-1835008 | `Docs/researches/chunks/sources/graphics/mesa/src/gallium/targets/teflon/tests/models/mobiledet/ssdlite_mobiledet_coco_qat_postprocess.tflite/chunk-ff0afc9cc033-00007-of-00017_research.md` |
| 8 | 1835008-2097152 | `Docs/researches/chunks/sources/graphics/mesa/src/gallium/targets/teflon/tests/models/mobiledet/ssdlite_mobiledet_coco_qat_postprocess.tflite/chunk-ff0afc9cc033-00008-of-00017_research.md` |
| 9 | 2097152-2359296 | `Docs/researches/chunks/sources/graphics/mesa/src/gallium/targets/teflon/tests/models/mobiledet/ssdlite_mobiledet_coco_qat_postprocess.tflite/chunk-ff0afc9cc033-00009-of-00017_research.md` |
| 10 | 2359296-2621440 | `Docs/researches/chunks/sources/graphics/mesa/src/gallium/targets/teflon/tests/models/mobiledet/ssdlite_mobiledet_coco_qat_postprocess.tflite/chunk-ff0afc9cc033-00010-of-00017_research.md` |
| 11 | 2621440-2883584 | `Docs/researches/chunks/sources/graphics/mesa/src/gallium/targets/teflon/tests/models/mobiledet/ssdlite_mobiledet_coco_qat_postprocess.tflite/chunk-ff0afc9cc033-00011-of-00017_research.md` |
| 12 | 2883584-3145728 | `Docs/researches/chunks/sources/graphics/mesa/src/gallium/targets/teflon/tests/models/mobiledet/ssdlite_mobiledet_coco_qat_postprocess.tflite/chunk-ff0afc9cc033-00012-of-00017_research.md` |
| 13 | 3145728-3407872 | `Docs/researches/chunks/sources/graphics/mesa/src/gallium/targets/teflon/tests/models/mobiledet/ssdlite_mobiledet_coco_qat_postprocess.tflite/chunk-ff0afc9cc033-00013-of-00017_research.md` |
| 14 | 3407872-3670016 | `Docs/researches/chunks/sources/graphics/mesa/src/gallium/targets/teflon/tests/models/mobiledet/ssdlite_mobiledet_coco_qat_postprocess.tflite/chunk-ff0afc9cc033-00014-of-00017_research.md` |
| 15 | 3670016-3932160 | `Docs/researches/chunks/sources/graphics/mesa/src/gallium/targets/teflon/tests/models/mobiledet/ssdlite_mobiledet_coco_qat_postprocess.tflite/chunk-ff0afc9cc033-00015-of-00017_research.md` |
| 16 | 3932160-4194304 | `Docs/researches/chunks/sources/graphics/mesa/src/gallium/targets/teflon/tests/models/mobiledet/ssdlite_mobiledet_coco_qat_postprocess.tflite/chunk-ff0afc9cc033-00016-of-00017_research.md` |
| 17 | 4194304-4281768 | `Docs/researches/chunks/sources/graphics/mesa/src/gallium/targets/teflon/tests/models/mobiledet/ssdlite_mobiledet_coco_qat_postprocess.tflite/chunk-ff0afc9cc033-00017-of-00017_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-ff0afc9cc033-00001-of-00017`

## CHUNK Notes — `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/mobiledet/ssdlite_mobiledet_coco_qat_postprocess.tflite` (bytes `0–262144`)

### Purpose
This is a TensorFlow Lite FlatBuffer model (`TFL3`) for **SSDLite MobileDet (COCO) with QAT and built-in postprocess**. It appears to be a test/inference artifact, likely for validating the Gallium `teflon` path against a realistic object-detection graph.

### Important symbols / configuration seen
- Format/version markers:
  - `TFL3`
  - `TOCO Converted.`
  - `min_runtime_version`
  - `1.5.0` (embedded as runtime/version string)
- Input-like tensor name:
  - `normalized_input_image_tensor`
- Detection pipeline markers:
  - `BoxPredictor_*`
  - `ClassPredictor_*`
  - `BoxEncodingPredictor_*`
  - `Reshape`, `concat`, `convert_scores`
  - `TFLite_Detection_PostProcess:1`
- Backbone/head blocks:
  - `FeatureExtractor/MobileDetEdgeTPU/*`
  - many `Conv/Relu6`, `SeparableConv2d/Relu6`, `FusedConv_*`, `IBN_*`, `C5_*`
- Quantization/QAT artifacts:
  - many `weights_quant/FakeQuantWithMinMaxVars`
  - many `Conv2D_Fold_bias` / `add_fold` tensors (folded BN/bias patterns)

### Dependencies inferred
- TensorFlow Lite FlatBuffer loader/interpreter.
- Support for quantized ops and fused conv patterns.
- Support for `TFLite_Detection_PostProcess` (custom/builtin registration path depends on runtime flavor).

### Integration role
In this repo location (`.../teflon/tests/models/...`), this file is very likely a **golden test model** used to exercise:
- quantized CNN execution,
- SSD box/class heads,
- and end-to-end detection postprocessing in the teflon test harness.

### Risks / caveats
- Binary blob: hard to diff/review semantically in normal code review.
- Runtime compatibility risk if op registrations or `min_runtime_version` expectations differ from target runtime.
- Postprocess op support is a common portability failure point.
- QAT/quantized tensors are sensitive to backend quantization behavior; small numeric drift can break test thresholds.
- Large checked-in model increases repo size and can slow CI checkout/artifact handling.

### Study notes
- Use Netron or `flatc`/TFLite schema tooling for full graph/operator/tensor maps.
- Since this is only chunk `1/17`, full dependency/op certainty needs later chunks (operator codes/subgraphs may be outside this slice).
- For test maintenance, document expected input shape/type and expected detection output contract near the test harness to avoid reverse-engineering from the binary each time.

### Chunk 2: `chunk-ff0afc9cc033-00002-of-00017`

## Chunk Notes: `ssdlite_mobiledet_coco_qat_postprocess.tflite` (bytes `262144-524288`)

**Purpose**
- This chunk is a mid-file FlatBuffer slice of a quantized TFLite SSD-Lite MobileDet COCO model, mostly containing packed tensor data (weights/biases) plus readable tensor/operator names.
- It appears to cover multi-head detection blocks (`BoxPredictor_0`..`BoxPredictor_5`) and feature extractor conv blocks.

**Important symbols / configuration seen**
- Quantized parameter tensors with QAT naming:
- `.../weights_quant/FakeQuantWithMinMaxVars`
- `.../Conv2D_Fold_bias`, `.../depthwise_Fold_bias`
- Detection head tensors:
- `BoxPredictor_[0-5]/BoxEncodingPredictor_depthwise/Relu6`
- `BoxPredictor_[0-5]/ClassPredictor_depthwise/Relu6`
- `BoxPredictor_[0-5]/*/BiasAdd`
- `BoxPredictor_[0-5]/Reshape`, `Reshape_1`, and `Reshape/shape`
- Postprocess-support constants:
- `anchors` tensor is present (large repeated encoded table), plus `concat_1` and `Squeeze`.
- Backbone naming confirms MobileDet EdgeTPU-style extractor:
- `FeatureExtractor/MobileDetEdgeTPU/...` with `FusedConv_*`, `IBN_*`, `TuckerConv`, `C5_2_Conv2d_*`.

**Dependencies**
- Requires TensorFlow Lite FlatBuffer schema/runtime.
- Uses standard TFLite ops implied by names: `CONV_2D`, `DEPTHWISE_CONV_2D`, `RELU6`, `ADD` (`BiasAdd`), `RESHAPE`, `CONCATENATION`, `SQUEEZE`.
- Quantized inference path depends on correct scale/zero-point metadata embedded with these tensors.

**Integration role**
- In this repo path (`mesa/.../teflon/tests/models/...`), this file is a model fixture for teflon target testing (likely inference correctness / operator coverage / regression).
- This chunk specifically provides much of the detector-head parameter payload and anchor-related constants that drive box/class outputs.

**Risks**
- Binary blob is hard to review/diff; accidental corruption is easy and hard to detect by eye.
- Detection heads are shape-sensitive; any mismatch across `Reshape*`, `anchors`, and class/box channels can silently break postprocess output.
- Quantized accuracy is sensitive to `FakeQuantWithMinMaxVars`/folded bias values; recompression or conversion can cause regressions.
- Hardware/runtime op support gaps (especially depthwise + quantized fused conv patterns) are a likely failure point.

**Study notes**
- Run `flatc`/Netron/TFLite analyzer on full file to map exact subgraph op order and tensor shapes.
- Verify per-head output dimensions and anchor count alignment (`BoxPredictor_0..5`).
- Compare against a known-good COCO MobileDet postprocess output to catch quantization drift.

### Chunk 3: `chunk-ff0afc9cc033-00003-of-00017`

### Chunk Research Notes — `ssdlite_mobiledet_coco_qat_postprocess.tflite` (bytes `524288-786432`)

**Purpose (from this chunk only)**
- This window is a mid-file segment of a **quantized TFLite model** asset, mostly packed tensor data plus embedded tensor/op names.
- It appears to be the SSDLite MobileDet COCO model with built-in postprocessing metadata.

**Important symbols / configuration seen**
- Layer/tensor name strings observed:
  - `FeatureExtractor/MobileDetEdgeTPU/FusedConv_*/*/weights_quant/FakeQuantWithMinMaxVars`
  - `.../Conv2D_Fold_bias`
  - `.../SeparableConv2d/.../weights_quant/FakeQuantWithMinMaxVars`
  - `.../depthwise_Fold_bias`
- Postprocess op strings observed:
  - `TFLite_Detection_PostProcess`
  - `TFLite_Detection_PostProcess:2`
  - `TFLite_Detection_PostProcess:3`
- The repeated `FakeQuantWithMinMaxVars` names indicate QAT-exported quantization tensors (int8-style flow with stored scales/zero-points elsewhere in the FlatBuffer).

**Dependencies implied**
- TFLite runtime + FlatBuffer model loader.
- Op support for Conv2D/DepthwiseConv2D and the custom/builtin detection postprocess op (`TFLite_Detection_PostProcess`) at inference time.
- Likely consumed by Mesa/Gallium `teflon` test harness as static model input.

**Integration role in repo**
- Acts as a **binary test model fixture** for graphics/compute inference testing, not source logic.
- Used to validate model execution/postprocess path under the target backend.

**Risks / maintenance concerns**
- Binary blob is hard to diff/review; corruption is hard to detect by eye.
- Runtime failure risk if postprocess op is not registered or quantization assumptions mismatch backend.
- Large binary fixtures can bloat repo/test artifacts.

**Study notes**
- Treat this as a FlatBuffer model; inspect with `netron`, `flatc`, or TFLite schema tools for full graph details.
- `strings` output is useful to map tensor names to known architecture blocks (FusedConv/IBN/C5_*).
- For future debugging, pair this with per-op dump tooling in the teflon test runner to confirm quantized tensor handling and postprocess outputs.

### Chunk 4: `chunk-ff0afc9cc033-00004-of-00017`

## Chunk `chunk-ff0afc9cc033-00004-of-00017` Notes  
**Source:** `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/mobiledet/ssdlite_mobiledet_coco_qat_postprocess.tflite`  
**Byte range:** `786432-1048576` (partial view)

### Purpose
This chunk appears to be mostly **serialized tensor data** from a quantized TFLite model (`ssdlite_mobiledet_coco_qat_postprocess`), not readable source logic. It likely stores model constants (weights) for MobileDet/SSD-Lite inference tests.

### Important symbols / configuration observed
Readable tensor names in this range include:
- `FeatureExtractor/MobileDetEdgeTPU/IBN_5/Conv_1/weights_quant/FakeQuantWithMinMaxVars`
- `FeatureExtractor/MobileDetEdgeTPU/IBN_6/Conv_1/weights_quant/FakeQuantWithMinMaxVars`
- `FeatureExtractor/MobileDetEdgeTPU/IBN_8/Conv_1/weights_quant/FakeQuantWithMinMaxVars`

Implications (inference from names):
- Backbone: `MobileDetEdgeTPU` feature extractor.
- Quantization-aware training artifacts: `FakeQuantWithMinMaxVars`.
- Layer scope: `IBN_* / Conv_1` blocks suggest intermediate convolution stages.

### Dependencies
- Requires a **TFLite FlatBuffer runtime/parser** to interpret fully.
- Semantics depend on adjacent chunks (operator table, tensor metadata, buffers, signatures), not visible in this slice alone.
- In repo context, this binary is a dependency of Mesa Gallium Teflon test execution rather than compilable code.

### Integration role
This file is likely a **golden model artifact** used by Teflon/Mesa tests to validate inference path correctness/performance on quantized object detection workloads (COCO + SSD-Lite MobileDet).

### Risks
- Binary artifact is opaque to normal code review; silent corruption is hard to detect without checksum/inference tests.
- QAT/quantized tensors are backend-sensitive (dtype/scale/zero-point assumptions); backend changes can cause subtle accuracy drift.
- Large embedded model blobs can increase repo weight and CI I/O cost.

### Study notes
- For deeper analysis, inspect with FlatBuffer/TFLite tooling (`flatc`, Netron, or TFLite Python interpreter) to map:
  - tensor index → buffer offset,
  - quantization params (scale/zero_point),
  - operator ordering for `IBN_5/6/8`.
- Cross-check this chunk against model-level metadata in earlier/later chunks before drawing architecture-level conclusions.

### Chunk 5: `chunk-ff0afc9cc033-00005-of-00017`

## CHUNK Notes: `ssdlite_mobiledet_coco_qat_postprocess.tflite` (bytes `1048576-1310720`)

- **Purpose in this chunk**: This region is mostly binary tensor payload plus FlatBuffer string tables for **quantized convolution parameters** (weights/biases) in the MobileDet feature extractor portion of the model.
- **Important symbols observed**: Repeated tensor names such as  
  `FeatureExtractor/MobileDetEdgeTPU/.../weights_quant/FakeQuantWithMinMaxVars` and  
  `.../Conv2D_Fold_bias`, including blocks like `IBN_9`, `TuckerConv`, `FusedConv`, `FusedConv_1` ... `FusedConv_5`.
- **Configuration signals**: `FakeQuantWithMinMaxVars` strongly indicates a **QAT-exported** model (fake-quant nodes folded into deployable quantized tensors). `Conv2D_Fold_bias` suggests bias/batchnorm folding during export.
- **Dependencies implied**: TFLite FlatBuffer format and quantized Conv2D execution path (likely int8/packed weights). This artifact is runtime-loaded by the test model path under Mesa teflon tests.
- **Integration role**: Supplies backbone/neck parameter data used by the test fixture `tests/models/mobiledet/...postprocess.tflite`; without this region, inference consistency for those conv blocks would fail.
- **Risks / review concerns**: Binary-only region is not human-reviewable; small accidental byte edits can silently corrupt the model. Version/runtime quantization compatibility (interpreter/delegate expectations) is a key risk when updating this asset.
- **Study notes**: For deeper analysis, inspect full FlatBuffer with Netron or TFLite schema tools (`flatc`) to extract exact tensor shapes, scales/zero-points, and op wiring; this chunk alone does not safely expose complete quant metadata.

### Chunk 6: `chunk-ff0afc9cc033-00006-of-00017`

## Chunk Notes: `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/mobiledet/ssdlite_mobiledet_coco_qat_postprocess.tflite` (bytes `1310720-1572864`)

- **Purpose (from observable metadata):** This chunk is part of a quantized TFLite SSD-Lite MobileDet COCO model, likely used as a test asset in Mesa Gallium Teflon target tests. It contains serialized tensor data and layer metadata, not source code.
- **What is visible here:** Mostly binary tensor payloads plus FlatBuffer string metadata for tensor/layer names.
- **Important symbols seen in this chunk:**
  - `FeatureExtractor/MobileDetEdgeTPU/...`
  - `FusedConv_5`, `FusedConv_6`, `FusedConv_7`, `FusedConv_8`
  - `IBN`, `IBN_1`, `IBN_7`
  - `SeparableConv2d`
  - `weights_quant/FakeQuantWithMinMaxVars`
  - `Conv2D_Fold_bias`, `depthwise_Fold_bias`
  - `BoxPredictor_5/ClassPredictor/Conv2D_bias`
- **Configuration clues:** Repeated `FakeQuantWithMinMaxVars` and folded bias names strongly indicate **QAT/fake-quantized graph export** with folded conv/depthwise/bias tensors.
- **Dependencies/integration role:** This file depends on a TFLite runtime/interpreter in the test stack; integration appears to validate model loading/inference behavior for the Teflon path using a realistic detector graph.
- **Risks in this area:**
  - Binary corruption or truncation is hard to notice in review.
  - Quantization scale/zero-point mismatches can cause silent accuracy drift.
  - Model updates create large opaque diffs with low reviewability.
  - Backend/operator coverage issues (conv/depthwise/quant ops) may only surface at runtime.
- **Study notes / next steps:**
  - Use `strings` for quick symbol extraction and `xxd` for structural spot checks.
  - Open with Netron or `flatc`/TFLite schema tools to inspect full subgraph/tensor metadata.
  - Keep this artifact checksum-pinned in tests to detect accidental binary changes.

### Chunk 7: `chunk-ff0afc9cc033-00007-of-00017`

## CHUNK Research Notes: `chunk-ff0afc9cc033-00007-of-00017`
Source file: `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/mobiledet/ssdlite_mobiledet_coco_qat_postprocess.tflite`  
Byte range: `1572864-1835008` (partial binary region)

- **Purpose**
  - This chunk is a raw segment of a serialized TensorFlow Lite FlatBuffer model, not human-authored source.
  - Content is dominated by dense binary payloads consistent with quantized tensor buffers (weights/bias/packed params).

- **Important symbols / configuration hints visible in this chunk**
  - Tensor/op-scope names embedded in the FlatBuffer include:
    - `FeatureExtractor/MobileDetEdgeTPU/FusedConv_8/Conv_1/Conv2D_Fold_bias`
    - `FeatureExtractor/MobileDetEdgeTPU/FusedConv_9/Conv/Conv2D_Fold_bias`
    - `FeatureExtractor/MobileDetEdgeTPU/FusedConv_9/Conv_1/Conv2D_Fold_bias`
    - `FeatureExtractor/MobileDetEdgeTPU/IBN_2/Conv/weights_quant/FakeQuantWithMinMaxVars`
    - `FeatureExtractor/MobileDetEdgeTPU/IBN_2/Conv/Conv2D_Fold_bias`
    - `FeatureExtractor/MobileDetEdgeTPU/IBN_2/SeparableConv2d/weights_quant/FakeQuantWithMinMaxVars`
    - `FeatureExtractor/MobileDetEdgeTPU/IBN_2/SeparableConv2d/depthwise_Fold_bias`
    - `FeatureExtractor/MobileDetEdgeTPU/IBN_2/Conv_1/Conv2D_Fold_bias`
    - `FeatureExtractor/MobileDetEdgeTPU/IBN_3/Conv/weights_quant/FakeQuantWithMinMaxVars`
  - Naming indicates **QAT lineage** (`FakeQuantWithMinMaxVars`) and **batchnorm folding** (`Fold_bias`) preserved in tensor names.

- **Dependencies**
  - Requires a TensorFlow Lite-compatible runtime/loader that understands the TFLite FlatBuffer schema.
  - Inference path likely depends on kernels for `Conv2D` and `DepthwiseConv2D` (and fused execution paths), inferred from scope names.
  - COCO postprocess expectations are external to this chunk; this region mainly contributes model constants.

- **Integration role**
  - Acts as immutable model data used by Gallium/Teflon test assets.
  - Supplies feature-extractor block parameters for MobileDet EdgeTPU backbone sections (not application logic).

- **Risks**
  - Binary-only diffs are opaque; small byte edits can silently corrupt offsets/metadata and make the model unloadable.
  - Chunk-level inspection cannot validate graph topology, tensor shapes, or output semantics.
  - Scope names suggest training provenance, but runtime op set cannot be confirmed from this chunk alone.

- **Study notes**
  - Treat this as artifact analysis, not code review.
  - For deeper verification, inspect the full model with a FlatBuffer/TFLite inspector (`flatc`, Netron, or `tflite_model_analyzer`) to recover tensor shapes, op list, quant scales/zero-points, and IO contracts.

### Chunk 8: `chunk-ff0afc9cc033-00008-of-00017`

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

### Chunk 9: `chunk-ff0afc9cc033-00009-of-00017`

### Chunk Notes: `ssdlite_mobiledet_coco_qat_postprocess.tflite` (bytes `2097152-2359296`)

**Purpose**
- This chunk is a mid/late binary segment of a TFLite FlatBuffer model, dominated by packed tensor data (likely quantized convolution weights/biases).
- Readable symbols show it belongs to MobileDet feature-extractor blocks around `IBN_8` and `IBN_9`.

**Important Symbols / Config Seen**
- `FeatureExtractor/MobileDetEdgeTPU/IBN_8/Conv/weights_quant/FakeQuantWithMinMaxVars`
- `FeatureExtractor/MobileDetEdgeTPU/IBN_8/Conv/Conv2D_Fold_bias`
- `FeatureExtractor/MobileDetEdgeTPU/IBN_8/SeparableConv2d/weights_quant/FakeQuantWithMinMaxVars`
- `FeatureExtractor/MobileDetEdgeTPU/IBN_8/SeparableConv2d/depthwise_Fold_bias`
- `FeatureExtractor/MobileDetEdgeTPU/IBN_9/Conv/weights_quant/FakeQuantWithMinMaxVars`
- Presence of `FakeQuantWithMinMaxVars` + `Fold_bias` strongly indicates QAT-exported, BN-folded Conv/DepthwiseConv parameters.

**Dependencies**
- TensorFlow Lite FlatBuffer model format (`.tflite`).
- TFLite kernels for Conv2D / DepthwiseConv2D / separable-conv composition.
- Quantization-aware deployment path (per-tensor/per-channel scales and zero-points stored elsewhere in model tables).

**Integration Role**
- Supplies learned parameters for backbone layers feeding SSD-Lite detection heads and postprocess path.
- In this repository context (`mesa`/`gallium` `teflon` tests), this binary is test asset input for inference/backend validation rather than source logic.

**Risks**
- Binary corruption in this region would silently degrade accuracy or crash interpreter if offsets/tensor buffers break.
- Backend quantization mismatch (int8 path, scale handling, bias type assumptions) can cause large output drift.
- Model/runtime schema or op-version mismatch may fail at load/prepare time.

**Study Notes**
- Best next step is metadata-level inspection (Netron / `flatc` / TFLite model analyzer) to map these tensors to exact operator indices and quant params.
- Since this is a chunked binary view, shapes/scales/op codes are only partially observable here; avoid inferring exact tensor dimensions from this slice alone.

### Chunk 10: `chunk-ff0afc9cc033-00010-of-00017`

### CHUNK Research Notes — `ssdlite_mobiledet_coco_qat_postprocess.tflite` (bytes `2359296-2621440`)

**Purpose (from visible evidence)**
- This chunk is part of a TensorFlow Lite FlatBuffer model containing mostly packed tensor data (high-entropy/binary blocks), plus a readable metadata/string region for tensor names.
- It appears to belong to late feature-extractor layers of MobileDet (`IBN_9`, `IBN_10`) in an SSD-Lite COCO QAT model.

**Important symbols / configuration surfaced in this chunk**
- Readable tensor/parameter names include:
  - `FeatureExtractor/MobileDetEdgeTPU/IBN_9/SeparableConv2d/weights_quant/FakeQuantWithMinMaxVars`
  - `.../IBN_9/SeparableConv2d/depthwise_Fold_bias`
  - `.../IBN_9/Conv_1/Conv2D_Fold_bias`
  - `.../IBN_10/Conv/weights_quant/FakeQuantWithMinMaxVars`
  - `.../IBN_10/Conv/Conv2D_Fold_bias`
  - `.../IBN_10/SeparableConv2d/weights_quant/FakeQuantWithMinMaxVars`
  - `.../IBN_10/SeparableConv2d/depthwise_Fold_bias`
  - `.../IBN_10/Conv_1/weights_quant/FakeQuantWithMinMaxVars`
- `FakeQuantWithMinMaxVars` labels strongly indicate QAT-exported quantization parameters are embedded.
- `*_Fold_bias` names indicate batchnorm/scale folding into conv/depthwise biases during export/optimization.

**Dependencies**
- TFLite FlatBuffer format and TensorFlow Lite runtime tooling for interpretation.
- Model consumers in this repo likely treat this as a test artifact (not source code logic).

**Integration role in repository**
- Located under model fixtures for teflon tests: [ssdlite_mobiledet_coco_qat_postprocess.tflite](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/targets/teflon/tests/models/mobiledet/ssdlite_mobiledet_coco_qat_postprocess.tflite).
- This chunk contributes trained constants for later MobileDet backbone blocks used during inference validation.

**Risks / caveats**
- Binary-only chunk: semantics of exact tensor shapes/dtypes/scales are not directly visible here.
- Any accidental byte change can silently corrupt model integrity or test behavior.
- Naming suggests quantization-sensitive paths; backend numeric differences may affect accuracy/tolerance in tests.

**Study notes**
- Best next inspection steps: dump full tensor metadata (names, shapes, dtypes, quant scales/zero-points) with TFLite FlatBuffer tools or Netron.
- Focus validation on `IBN_9`/`IBN_10` conv+separable/depthwise params to confirm expected quantized weight/bias typing (e.g., int8 weights + int32 bias).

### Chunk 11: `chunk-ff0afc9cc033-00011-of-00017`

## CHUNK: `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/mobiledet/ssdlite_mobiledet_coco_qat_postprocess.tflite` (bytes `2621440-2883584`)

### Purpose
This chunk is a mid-file slice of a `.tflite` FlatBuffer model artifact used under Mesa Gallium `teflon` tests. The byte pattern is high-entropy binary data, consistent with packed tensor weights/parameters rather than readable graph metadata.

### Important symbols / configuration
From this chunk alone, no reliable symbol names, operator tables, tensor names, or quantization scales are human-readable.
From the filename (inference only), likely model intent is:
- `ssdlite_mobiledet` object detection architecture
- `coco` label space
- `qat` quantization-aware-trained model
- `postprocess` variant likely including built-in detection postprocessing path

### Dependencies
Observed dependency class:
- TensorFlow Lite FlatBuffer model consumer

Likely runtime dependencies (filename-driven inference, not chunk-verified):
- TFLite interpreter
- Detection postprocess op support (possibly custom/builtin postprocess path)

### Integration role
This file appears to be a test fixture/model asset for GPU/driver/backend validation in `gallium/targets/teflon/tests`, likely used to verify inference correctness/stability for object detection models on that target stack.

### Risks
- Opaque binary: hard to review diffs and provenance in normal code review.
- Model/runtime coupling risk: quantization/postprocess expectations may break if op support changes.
- Reproducibility risk: without external manifest/checksum/provenance, difficult to verify origin and integrity.
- Repo weight: large binary assets increase storage and sync cost.

### Study notes
- Treat this chunk as tensor payload, not semantic graph definition.
- For actionable inspection, parse full model with a TFLite FlatBuffer/schema tool to extract:
  - operator list and versions
  - tensor dtypes/scales/zero-points
  - postprocess op wiring
  - input/output signature and expected shapes
- Pair binary analysis with the corresponding test harness to map which assertions depend on this model.

### Chunk 12: `chunk-ff0afc9cc033-00012-of-00017`

## CHUNK Notes: `ssdlite_mobiledet_coco_qat_postprocess.tflite` (bytes `2883584-3145728`)

- **Purpose (in this chunk):** Serialized model parameter region of a TFLite FlatBuffer, not source code. The content is mostly packed numeric tensors (appears quantized) plus tensor/operator metadata strings.
- **What is visible:** Mostly high-entropy binary bytes with embedded tensor names tied to late MobileDet feature-extractor blocks.
- **Important symbols / identifiers observed:**
  - `FeatureExtractor/MobileDetEdgeTPU/IBN_10/Conv_1/Conv2D_Fold_bias`
  - `FeatureExtractor/MobileDetEdgeTPU/C5_1_Conv2d_2_1x1_256/weights_quant/FakeQuantWithMinMaxVars`
  - `FeatureExtractor/MobileDetEdgeTPU/C5_2_Conv2d_2_3x3_s2_512_depthwise/depthwise_Fold_bias`
  - `FeatureExtractor/MobileDetEdgeTPU/C5_2_Conv2d_2_3x3_s2_512/weights_quant/FakeQuantWithMinMaxVars`
- **Configuration signals inferred from names:**
  - `FakeQuantWithMinMaxVars` suggests QAT-exported quantization parameters/weights.
  - `*_Fold_bias` suggests bias tensors after BN/scale folding.
  - `depthwise` and `3x3_s2_512` indicate depthwise stride-2 downsampling in C5-stage backbone.
- **Dependencies implied:**
  - TensorFlow Lite FlatBuffer schema/runtime for loading.
  - Quantized op support (likely int8 weights + folded/int32 bias paths).
- **Integration role in repo:** Model artifact used by Gallium/teflon test pipeline (input asset for inference/validation), not compiled logic.
- **Risks / maintenance concerns:**
  - Opaque binary is not human-reviewable; regressions are hard to diff semantically.
  - Quantization metadata/tensor ordering is brittle across converter/runtime version changes.
  - Asset corruption or schema mismatch would fail at model load or runtime op preparation.
- **Study notes:**
  - Use Netron or `flatc`/TFLite tooling to map these tensor names to full subgraph edges.
  - Verify per-tensor scales/zero-points and bias dtypes for the listed C5/depthwise blocks.
  - Track model provenance/version hash externally since chunk-level text dumps are not reliable for review.

### Chunk 13: `chunk-ff0afc9cc033-00013-of-00017`

### CHUNK Notes — `ssdlite_mobiledet_coco_qat_postprocess.tflite` (bytes `3145728–3407872`)

**Purpose observed**
- This chunk is a late-stage portion of a quantized TFLite SSD-Lite MobileDet model, dominated by detection-head and high-level feature-extractor tensors (binary weights + biases + quant metadata).

**Important symbols / configuration seen**
- Feature extractor tensors around `FeatureExtractor/MobileDetEdgeTPU/C5_*`, including:
  - `.../weights_quant/FakeQuantWithMinMaxVars`
  - `.../Conv2D_Fold_bias`
  - depthwise and pointwise variants (`3x3_s2_*_depthwise`, `1x1_*`).
- Multiple detection head branches:
  - `BoxPredictor_[0..5]/BoxEncodingPredictor[_depthwise]/...`
  - `BoxPredictor_[0..5]/ClassPredictor[_depthwise]/...`
  - `weights_quant/FakeQuantWithMinMaxVars`
  - `depthwise_Fold_bias` and `Conv2D_bias`.
- Strong evidence of QAT-exported quant nodes (`FakeQuantWithMinMaxVars`) and folded biases (`*_Fold_bias`).

**Dependencies / runtime implications**
- Requires TFLite kernels for quantized `Conv2D`/`DepthwiseConv2D` with per-tensor/per-channel quant handling.
- Tensor naming suggests a TensorFlow Object Detection style graph converted/fused into TFLite FlatBuffer.

**Integration role in full model**
- This region likely contains most multi-scale box/class prediction head parameters plus top-level C5 backbone blocks feeding those heads.
- It is central to final localization/classification quality and latency.

**Risks**
- Binary-only artifacts are opaque to code review; accidental regeneration can silently alter accuracy/latency.
- Quant range drift (`FakeQuant` min/max) or bias mismatch can cause major mAP drops, especially in small-object detection.
- Head-branch tensor misalignment risk (box vs class predictors across levels) is hard to detect without structural tooling.

**Study notes**
- Inspect with Netron or `flatc`/TFLite schema tools to map these tensors to operator indices.
- Compare tensor-level quant params and bias tensors across model revisions, not just file checksum.
- Validate with per-head output sanity checks (shape, scale/zero-point, and postprocess input order).

### Chunk 14: `chunk-ff0afc9cc033-00014-of-00017`

## CHUNK: `ssdlite_mobiledet_coco_qat_postprocess.tflite` (bytes `3407872-3670016`)

- **Purpose (observed):** This slice is a **late-file parameter region** of a TFLite SSD-MobileDet model, not executable source. It contains serialized tensor metadata + tensor payload bytes for detection head layers.
- **Key symbols in this chunk:**
  - `BoxPredictor_1/ClassPredictor/Conv2D_bias` (offset ~`3603076`)
  - `BoxPredictor_2/BoxEncodingPredictor/weights_quant/FakeQuantWithMinMaxVars` (offset ~`3605388`)
  - Nearby in-window symbols (same chunk range): `BoxPredictor_2/BoxEncodingPredictor/Conv2D_bias`, `BoxPredictor_2/ClassPredictor/weights_quant/FakeQuantWithMinMaxVars`
- **Important configuration hints:**
  - Presence of `FakeQuantWithMinMaxVars` confirms **QAT-derived quantization metadata** is embedded.
  - Immediately after one FakeQuant block, little-endian floats decode to approximately:
    - `0.0021077849`
    - `0.29088148`
    - `-0.24449588`
  - These are likely quantization parameters/statistics tied to that tensor record (inference from placement, not schema-decoded).
- **Dependencies / runtime expectations:**
  - Depends on a TFLite runtime that can consume quantized Conv/DepthwiseConv parameter tensors.
  - Model-level dependency on SSD head semantics (`BoxEncodingPredictor`, `ClassPredictor`) is visible from tensor names.
- **Integration role in repo:**
  - Acts as a **frozen test model asset** under Gallium/Teflon test data; this chunk specifically contributes predictor head weights/biases used during inference validation.
- **Risks:**
  - Any byte-level corruption here can silently alter detections (box regression/class scores) while file still looks structurally valid.
  - Re-exporting/converting quantized models can rename/reorder tensors and break test expectations that rely on stable artifact contents.
  - Partial binary diffs are hard to review; small metadata changes (quant params) can cause large accuracy shifts.
- **Study notes:**
  - For this file type, use `strings -a -t d` + `xxd` to map symbol names to byte offsets before deeper FlatBuffer decoding.
  - If deeper attribution is needed, decode full FlatBuffer schema (`Model->SubGraph->Tensor/Buffer`) to map these offsets to exact tensor indices and consuming ops.

### Chunk 15: `chunk-ff0afc9cc033-00015-of-00017`

## CHUNK Notes: [`sources/graphics/mesa/src/gallium/targets/teflon/tests/models/mobiledet/ssdlite_mobiledet_coco_qat_postprocess.tflite`](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/targets/teflon/tests/models/mobiledet/ssdlite_mobiledet_coco_qat_postprocess.tflite)

- **Purpose (from this chunk):** This region is primarily serialized model-parameter data (dense binary), with embedded TensorFlow Lite tensor/op names for SSDLite MobileDet COCO postprocessing heads.
- **Important symbols seen:**
  - `BoxPredictor_2/ClassPredictor/Conv2D_bias`
  - `BoxPredictor_3/BoxEncodingPredictor/weights_quant/FakeQuantWithMinMaxVars`
  - `BoxPredictor_3/BoxEncodingPredictor/Conv2D_bias`
  - `BoxPredictor_3/ClassPredictor/weights_quant/FakeQuantWithMinMaxVars`
- **Configuration signals:** Presence of `weights_quant/FakeQuantWithMinMaxVars` strongly indicates QAT/exported quantization parameters; large int8-like byte blocks likely quantized convolution weights, with separate Conv2D bias tensors.
- **Dependencies:** Interpreted by TFLite FlatBuffer runtime/schema; practical inspection depends on TFLite tooling (e.g., Netron, `flatc`, `tensorflow/lite` Python APIs).
- **Integration role:** Supplies detection-head parameters for multiple `BoxPredictor_*` branches used in teflon Gallium test model inference paths (classification + box encoding outputs).
- **Risks:**
  - Binary-asset fragility: any byte change can silently invalidate weights or metadata.
  - Hard to diff/review in text workflows; regressions are difficult to localize.
  - Quantization scale/range mismatch risk if runtime/kernel expectations differ from export.
- **Study notes:** For deeper source research, decode full FlatBuffer tensors/op graph and map these `BoxPredictor_*` tensors to output tensor indices to verify postprocess contract (box/class tensor ordering, quant scales, dequant paths).

### Chunk 16: `chunk-ff0afc9cc033-00016-of-00017`

## `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/mobiledet/ssdlite_mobiledet_coco_qat_postprocess.tflite` (chunk `3932160-4194304`)

### Purpose
This chunk is a binary FlatBuffer segment from a TensorFlow Lite SSD-lite MobileDet COCO model with postprocess. The visible symbols indicate it contains **detection head tensors** (box/class predictors), not high-level metadata or code.

### Important symbols / configuration observed
- `BoxPredictor_3/ClassPredictor/Conv2D_bias`
- `BoxPredictor_4/BoxEncodingPredictor/weights_quant/FakeQuantWithMinMaxVars`
- `BoxPredictor_4/BoxEncodingPredictor/Conv2D_bias`
- `BoxPredictor_4/ClassPredictor/weights_quant/FakeQuantWithMinMaxVars`
- Repeated `FakeQuantWithMinMaxVars` naming strongly indicates **QAT-origin quantization parameters** were preserved in tensor naming.
- The surrounding bytes look like raw tensor buffers (quantized weights/bias blobs), plus FlatBuffer table/string records.

### Dependencies
- TensorFlow Lite runtime / FlatBuffer model loader (schema-compatible).
- Quantized inference path support for Conv2D + per-tensor/per-channel quant params used by SSD predictor heads.
- Downstream postprocess/NMS stage expected by this model variant (`..._qat_postprocess.tflite`).

### Integration role
In Mesa Gallium `teflon` test assets, this model is likely a **fixture for end-to-end inference validation** (especially quantized object detection paths). This specific chunk contributes late-stage predictor parameters used to emit class logits and box encodings.

### Risks
- Binary asset fragility: any byte-level corruption breaks FlatBuffer offsets or tensor contents.
- Quantization coupling risk: wrong scale/zero-point handling in runtime can silently degrade detector output.
- Name-only inference risk: chunk view confirms tensor names but not full graph wiring or operator options.
- Version mismatch risk between model export format and runtime parser.

### Study notes
- For deeper confirmation, inspect full model with tooling (`flatc`/Netron/TFLite interpreter) to map:
  1. tensor indices for these predictor nodes,
  2. quant params (scale/zero-point),
  3. postprocess op wiring (NMS/custom op signature).
- Compare outputs against known-good COCO samples to validate quantized detection head behavior, since this chunk appears to hold critical head weights/biases.

### Chunk 17: `chunk-ff0afc9cc033-00017-of-00017`

## CHUNK Notes: `ssdlite_mobiledet_coco_qat_postprocess.tflite` (offset `4194304-4281768`)

### Purpose (from visible chunk)
This tail chunk appears to contain:
- Quantized tensor payloads (large high-entropy bytes, likely weight/bias buffers).
- FlatBuffer metadata for SSD-Lite MobileDet heads (`BoxPredictor_*` tensors).
- Configuration for TensorFlow Lite custom postprocess op: `TFLite_Detection_PostProcess`.

### Important symbols / configuration observed
- Detection head tensors:
  - `BoxPredictor_4/ClassPredictor/Conv2D_bias`
  - `BoxPredictor_5/BoxEncodingPredictor/Conv2D_bias`
  - `BoxPredictor_5/BoxEncodingPredictor/weights_quant/FakeQuantWithMinMaxVars`
  - `BoxPredictor_5/ClassPredictor/weights_quant/FakeQuantWithMinMaxVars`
  - `Squeeze_shape`
- Postprocess op + parameters:
  - `TFLite_Detection_PostProcess`
  - `nms_iou_threshold`
  - `nms_score_threshold`
  - `max_detections`
  - `detections_per_class`
  - `max_classes_per_detection`
  - `num_classes`
  - `use_regular_nms`
  - `_output_quantized`
  - `_support_output_type_float_in_quantized_op`
  - `x_scale`, `y_scale`, `w_scale`, `h_scale`
- This indicates an SSD-style decode + NMS pipeline embedded in the model graph (not external postprocessing only).

### Dependencies / runtime expectations
- Requires TFLite runtime support for custom op `TFLite_Detection_PostProcess`.
- Uses quantized weights/activations (QAT artifacts like `FakeQuantWithMinMaxVars` names retained).
- Consumer must interpret detection outputs according to postprocess op contract (boxes/classes/scores/count tensors).

### Integration role in Mesa/Gallium teflon tests
- This model is likely a regression/perf test asset for inference backends in `gallium/targets/teflon/tests/models`.
- Presence of built-in postprocess means backend validation can include end-to-end detection outputs, not just raw logits/box encodings.

### Risks / caveats
- Custom op support mismatch is a primary failure mode (model may load but fail invoke).
- Quantization scale mismatches (`x/y/w/h_scale`) can silently degrade box quality.
- This is a partial binary chunk; tensor order/shapes and full subgraph topology are not fully visible here.
- Very large embedded buffers increase repository/storage/test footprint.

### Study notes
- For deeper analysis, parse full `.tflite` with `flatc`/Netron/TFLite schema tools to extract:
  - Exact tensor shapes for `BoxPredictor_4/5`.
  - Postprocess numeric parameter values.
  - Output tensor signatures and types.
- Compare decoded metadata against expected COCO class count and NMS policy to confirm test correctness.

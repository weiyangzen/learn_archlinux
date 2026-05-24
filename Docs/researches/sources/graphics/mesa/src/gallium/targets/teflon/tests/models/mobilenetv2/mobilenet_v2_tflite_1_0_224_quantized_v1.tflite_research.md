# Research: sources/graphics/mesa/src/gallium/targets/teflon/tests/models/mobilenetv2/mobilenet_v2_tflite_1_0_224_quantized_v1.tflite

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/mobilenetv2/mobilenet_v2_tflite_1_0_224_quantized_v1.tflite`
Chunk count: 14

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/graphics/mesa/src/gallium/targets/teflon/tests/models/mobilenetv2/mobilenet_v2_tflite_1_0_224_quantized_v1.tflite/chunk-e95b43ff8261-00001-of-00014_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/graphics/mesa/src/gallium/targets/teflon/tests/models/mobilenetv2/mobilenet_v2_tflite_1_0_224_quantized_v1.tflite/chunk-e95b43ff8261-00002-of-00014_research.md` |
| 3 | 524288-786432 | `Docs/researches/chunks/sources/graphics/mesa/src/gallium/targets/teflon/tests/models/mobilenetv2/mobilenet_v2_tflite_1_0_224_quantized_v1.tflite/chunk-e95b43ff8261-00003-of-00014_research.md` |
| 4 | 786432-1048576 | `Docs/researches/chunks/sources/graphics/mesa/src/gallium/targets/teflon/tests/models/mobilenetv2/mobilenet_v2_tflite_1_0_224_quantized_v1.tflite/chunk-e95b43ff8261-00004-of-00014_research.md` |
| 5 | 1048576-1310720 | `Docs/researches/chunks/sources/graphics/mesa/src/gallium/targets/teflon/tests/models/mobilenetv2/mobilenet_v2_tflite_1_0_224_quantized_v1.tflite/chunk-e95b43ff8261-00005-of-00014_research.md` |
| 6 | 1310720-1572864 | `Docs/researches/chunks/sources/graphics/mesa/src/gallium/targets/teflon/tests/models/mobilenetv2/mobilenet_v2_tflite_1_0_224_quantized_v1.tflite/chunk-e95b43ff8261-00006-of-00014_research.md` |
| 7 | 1572864-1835008 | `Docs/researches/chunks/sources/graphics/mesa/src/gallium/targets/teflon/tests/models/mobilenetv2/mobilenet_v2_tflite_1_0_224_quantized_v1.tflite/chunk-e95b43ff8261-00007-of-00014_research.md` |
| 8 | 1835008-2097152 | `Docs/researches/chunks/sources/graphics/mesa/src/gallium/targets/teflon/tests/models/mobilenetv2/mobilenet_v2_tflite_1_0_224_quantized_v1.tflite/chunk-e95b43ff8261-00008-of-00014_research.md` |
| 9 | 2097152-2359296 | `Docs/researches/chunks/sources/graphics/mesa/src/gallium/targets/teflon/tests/models/mobilenetv2/mobilenet_v2_tflite_1_0_224_quantized_v1.tflite/chunk-e95b43ff8261-00009-of-00014_research.md` |
| 10 | 2359296-2621440 | `Docs/researches/chunks/sources/graphics/mesa/src/gallium/targets/teflon/tests/models/mobilenetv2/mobilenet_v2_tflite_1_0_224_quantized_v1.tflite/chunk-e95b43ff8261-00010-of-00014_research.md` |
| 11 | 2621440-2883584 | `Docs/researches/chunks/sources/graphics/mesa/src/gallium/targets/teflon/tests/models/mobilenetv2/mobilenet_v2_tflite_1_0_224_quantized_v1.tflite/chunk-e95b43ff8261-00011-of-00014_research.md` |
| 12 | 2883584-3145728 | `Docs/researches/chunks/sources/graphics/mesa/src/gallium/targets/teflon/tests/models/mobilenetv2/mobilenet_v2_tflite_1_0_224_quantized_v1.tflite/chunk-e95b43ff8261-00012-of-00014_research.md` |
| 13 | 3145728-3407872 | `Docs/researches/chunks/sources/graphics/mesa/src/gallium/targets/teflon/tests/models/mobilenetv2/mobilenet_v2_tflite_1_0_224_quantized_v1.tflite/chunk-e95b43ff8261-00013-of-00014_research.md` |
| 14 | 3407872-3577760 | `Docs/researches/chunks/sources/graphics/mesa/src/gallium/targets/teflon/tests/models/mobilenetv2/mobilenet_v2_tflite_1_0_224_quantized_v1.tflite/chunk-e95b43ff8261-00014-of-00014_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-e95b43ff8261-00001-of-00014`

## `mobilenet_v2_tflite_1_0_224_quantized_v1.tflite` (chunk `0-262144` of `14`)
- **Purpose**
  - Binary TensorFlow Lite model artifact for MobileNetV2 (`1.0_224`, quantized), stored under Mesa Gallium `teflon` test models.
  - This chunk is the file header + early FlatBuffer tables + part of the embedded data buffers.

- **Important symbols / configuration visible in chunk**
  - `TFL3` magic appears at the start: confirms TensorFlow Lite FlatBuffer format.
  - `"TOCO Converted."` string indicates conversion via the legacy TOCO pipeline.
  - Filename and directory imply key model config: MobileNetV2 width `1.0`, input resolution `224`, quantized variant.
  - Initial bytes include many little-endian offsets/length-like values, consistent with FlatBuffer table/vector layout.

- **Dependencies**
  - Consumed by a TFLite-compatible runtime/loader in the test stack (likely via teflon test harness).
  - Depends on FlatBuffer parsing logic and quantized op/kernel support in the execution backend.

- **Integration role**
  - Acts as a fixed test fixture/model payload in `targets/teflon/tests/models/...`.
  - Used to validate model ingestion/execution behavior (not source code, but test input data).

- **Risks / caveats**
  - Binary blob is large and non-diff-friendly; accidental edits are hard to review.
  - Partial-chunk reading cannot verify full model integrity (shape metadata, operator set, checks across all buffers).
  - Quantized model behavior is sensitive to exact scales/zero-points; any byte-level corruption can silently break accuracy/tests.

- **Study notes**
  - Treat this as immutable test data; do not hand-edit.
  - For deeper inspection, decode full file with TFLite schema tools (e.g., FlatBuffer/TFLite model dump utilities or Netron).
  - Validate via checksum and by running teflon inference tests rather than interpreting raw bytes directly.

### Chunk 2: `chunk-e95b43ff8261-00002-of-00014`

## Chunk `chunk-e95b43ff8261-00002-of-00014`
**Source:** `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/mobilenetv2/mobilenet_v2_tflite_1_0_224_quantized_v1.tflite`  
**Range:** bytes `262144-524288` (middle of file)

- **Purpose (inferred from path/name):** Model payload data for a quantized TFLite MobileNetV2 (`1.0`, input `224x224`) used by Gallium/Teflon test assets.
- **What this chunk appears to contain:** High-entropy binary blob with long non-text sequences, consistent with packed tensor buffers (weights/activations tables), not source code.
- **Important symbols/configuration visible in this slice:**  
  - No readable FlatBuffer schema fields, op names, or tensor metadata in this chunk (expected for a mid-file partial view).  
  - A few little-endian-looking integer fragments and heavy byte repetition regions suggest internal block/table boundaries and quantized numeric storage.
- **Dependencies:** Consumer code must use a TensorFlow Lite/FlatBuffer-compatible loader in the Mesa test pipeline; this asset is data-only and depends on external runtime/parser logic.
- **Integration role:** Likely loaded by Teflon test binaries to validate inference correctness/performance on driver/back-end paths using a fixed, known quantized model.
- **Risks:**  
  - Any byte-level corruption in this region can silently alter model outputs or make the file unparsable.  
  - Because metadata is not visible here, this chunk alone cannot verify tensor shapes, quantization scales/zero points, or op graph integrity.
- **Study notes / next checks:**  
  - Inspect chunk `0` (file start) for FlatBuffer header/root table and human-readable metadata.  
  - Run a TFLite model inspector (`flatc`/TFLite Python interpreter) on the full file to extract operator list, tensor quant params, and input/output specs.  
  - Add hash/integrity checks in tests to detect accidental asset drift.

### Chunk 3: `chunk-e95b43ff8261-00003-of-00014`

### CHUNK Note — `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/mobilenetv2/mobilenet_v2_tflite_1_0_224_quantized_v1.tflite` (bytes `524288-786432`)

- **Purpose**
  - This file is a bundled TensorFlow Lite model artifact (MobileNetV2, 1.0 width, 224 input, quantized variant) used as a test model under Gallium `teflon` target tests.

- **What this chunk contains**
  - This byte range is mostly high-entropy binary data with no stable human-readable structure in the excerpt.
  - Given the offset (mid-file) and distribution, it is most likely tensor buffer payloads (quantized weights/activations constants) rather than high-level model metadata.

- **Important symbols/configuration visible here**
  - No reliable FlatBuffer field names, op names, or tensor names are visible in this chunk alone.
  - The only strong configuration signal is from the filename itself: `mobilenet_v2_tflite_1_0_224_quantized_v1`.

- **Dependencies**
  - Requires a TFLite-compatible parser/runtime in the teflon test pipeline.
  - Indirect dependency on whatever Mesa test harness loads model assets from `tests/models/...`.

- **Integration role**
  - Serves as a fixed model input for inference correctness/performance/regression testing.
  - Acts as a deterministic binary fixture shared across runs/platforms.

- **Risks**
  - **Binary opacity:** hard to review in diffs; silent corruption is possible.
  - **Version compatibility:** model schema/runtime mismatch can break loading.
  - **Repo weight:** large binary assets increase clone/storage cost.
  - **Provenance/licensing:** must track origin and redistribution terms.
  - **Reproducibility:** if replaced without checksum/version notes, test baselines can drift.

- **Study notes**
  - Validate with `sha256sum` and keep checksum recorded in test docs.
  - Parse whole file (not this chunk) with a TFLite FlatBuffer inspector (`flatc`, Netron, or TFLite model analyzer) to extract:
    - schema version
    - operator list
    - input/output tensor specs
    - quantization scales/zero-points
  - If failures occur, compare model load logs and checksum first before debugging renderer/runtime code.

### Chunk 4: `chunk-e95b43ff8261-00004-of-00014`

## CHUNK: `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/mobilenetv2/mobilenet_v2_tflite_1_0_224_quantized_v1.tflite` (bytes `786432-1048576`)

### Purpose
This chunk is part of a bundled TensorFlow Lite model artifact (`MobileNetV2 1.0 224 quantized`) used as a test fixture in Mesa Gallium `teflon` target tests.

### What is visible in this chunk
- Data is overwhelmingly non-text binary with high entropy, consistent with tensor buffer payloads (weights/quantized params) rather than schema metadata.
- No stable human-readable symbol table, operator names, or tensor names are reliably extractable from this slice alone.
- The chunk appears to include packed numeric payloads and some opaque encoded regions; exact structure is not recoverable from raw bytes without FlatBuffer parsing.

### Important symbols/configuration (from this chunk only)
- No trustworthy explicit symbols/config values are readable in this segment.
- Filename itself implies key config:
  - architecture: `mobilenet_v2`
  - input profile: `1_0_224`
  - precision mode: `quantized`
  - format: `.tflite` (FlatBuffer container)

### Dependencies
- Runtime dependency on TensorFlow Lite-compatible interpreter/loader in the `teflon` test path.
- Tooling dependency for inspection: FlatBuffers/TFLite parsers (`flatc`, Netron, `tflite` schema-aware tools).

### Integration role
- Acts as immutable model input to graphics/ML inference tests in Mesa Gallium.
- Likely used to validate kernel correctness/perf across CPU/GPU/backend paths using a known quantized network.

### Risks
- Binary corruption risk is high-impact and hard to spot in review; even one-byte drift can break model loading or silently alter outputs.
- Large binary fixture increases repo size and can slow clone/diff workflows.
- Version skew risk: runtime/operator support may diverge from the model’s expected ops/quantization behavior.

### Study notes
- Treat this file as opaque test data; avoid manual editing.
- For deeper analysis, inspect full file with schema-aware tools and extract:
  - operator list/subgraph layout
  - tensor quantization scales/zero-points
  - input/output tensor specs
- Add checksum-based integrity checks in CI for this artifact to catch accidental corruption.

### Chunk 5: `chunk-e95b43ff8261-00005-of-00014`

## CHUNK `chunk-e95b43ff8261-00005-of-00014`  
Source: [mobilenet_v2_tflite_1_0_224_quantized_v1.tflite](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/targets/teflon/tests/models/mobilenetv2/mobilenet_v2_tflite_1_0_224_quantized_v1.tflite)

- **Purpose (chunk-level):** This byte window (`1048576..1310720`) is predominantly opaque tensor payload, not human-readable graph metadata. In a quantized MobileNetV2 `.tflite`, this region is most likely packed model parameters (quantized weights/bias-related data) used at inference time.
- **What is observable in this chunk:**  
  - Very high-entropy / binary-like content with many short accidental printable runs (`strings` finds fragments like `tytv`, `rYqrwr`, `wtut~`, etc.), which is typical for quantized numeric arrays rather than structured text.  
  - No stable operator names, tensor names, or schema field names appear in this chunk itself.
- **Important symbols/configuration (file-level context, not chunk-local):**  
  - File header contains `TFL3` (TensorFlow Lite FlatBuffer signature).  
  - File also contains `TOCO Converted.` and many MobileNetV2 node names (e.g., `MobilenetV2/expanded_conv_*`, `Relu6`, `weights_quant/FakeQuantWithMinMaxVars`, `output`), confirming this is a quantized converted model artifact.
- **Dependencies:**  
  - Requires a TensorFlow Lite-compatible loader/interpreter (or Mesa teflon test harness that embeds/loads TFLite).  
  - Depends on FlatBuffer/TFLite schema compatibility at runtime; binary data here must align with tensor metadata elsewhere in the file.
- **Integration role in repository:**  
  - Test fixture model under Mesa Gallium teflon target tests, likely used to exercise operator execution, quantized path correctness, and/or backend conformance.
- **Risks:**  
  - Binary corruption from line-ending filters, partial copy, or patch tooling can silently invalidate inference.  
  - Large binary in VCS can cause diff/review blind spots and storage churn.  
  - Version/schema drift between model producer and runtime may fail at load or produce wrong outputs.
- **Study notes:**  
  - Treat this chunk as immutable payload; analysis should be done with model-level tools (`Netron`, TFLite model analyzer, FlatBuffer parser), not manual byte inspection.  
  - For reproducibility, keep checksum/version metadata (e.g., SHA256) and golden inference outputs in tests.

### Chunk 6: `chunk-e95b43ff8261-00006-of-00014`

### CHUNK: `mobilenet_v2_tflite_1_0_224_quantized_v1.tflite` (bytes 1,310,720–1,572,864)

- **Purpose**: This chunk is part of a bundled TensorFlow Lite MobileNetV2 quantized model artifact used as test input data under Mesa Gallium `teflon` target tests.
- **What this chunk appears to contain**: Non-text binary payload (likely FlatBuffer sections plus large quantized tensor buffers). The visible bytes are mostly high-entropy data consistent with packed weights/parameters, not source code.
- **Important symbols/configuration visible here**: None reliably extractable from this slice alone. No stable ASCII identifiers/config keys are discernible in the provided bytes.
- **Dependencies**: Consumed by test/runtime code that can load `.tflite` FlatBuffer models (TensorFlow Lite-compatible loader/interpreter path in the teflon test stack).
- **Integration role**: Serves as deterministic model fixture data for inference/correctness/perf validation of the graphics/ML execution path; this file is an input artifact, not executable logic.
- **Risks**:
  - Binary corruption is hard to detect by inspection; failures appear only at model-load/inference time.
  - Large checked-in binaries increase repo size and can slow clone/diff workflows.
  - Potential licensing/provenance risk if model origin/redistribution terms are undocumented.
  - Version drift risk if test expectations assume specific quantization params/model schema.
- **Study notes**:
  - Use `strings`, `xxd`, `flatc --raw-binary`, or Netron/TFLite tooling to inspect schema-level metadata.
  - Validate file integrity with checksums and a small “can-load + one inference” smoke test.
  - Correlate this artifact with adjacent test code to identify expected input shape, quantization scales/zero-points, and golden outputs.

### Chunk 7: `chunk-e95b43ff8261-00007-of-00014`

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

### Chunk 8: `chunk-e95b43ff8261-00008-of-00014`

### CHUNK `chunk-e95b43ff8261-00008-of-00014`  
**File:** `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/mobilenetv2/mobilenet_v2_tflite_1_0_224_quantized_v1.tflite`  
**Byte range:** `1835008-2097152`

- **Purpose (from path + filename):** This is the tail portion of a bundled TFLite MobileNetV2 quantized model used as a test asset in Gallium `teflon` target tests.
- **What this chunk contains:** The bytes are dense/binary and not human-readable source. In this offset range (near file end), this is most likely serialized tensor buffer payload (quantized weights/activations-related constants), not high-level graph metadata.
- **Important symbols/configuration visible here:** None directly readable in this chunk. No clear FlatBuffer table names, op names, or metadata strings are exposed in this slice.
- **Dependencies:** Interpreted through TensorFlow Lite FlatBuffer format and loaded by Mesa/Gallium teflon test code. Effective dependencies are TFLite model loader/runtime support and test harness code that feeds/validates inference.
- **Integration role:** Acts as immutable fixture data for model-execution tests (correctness/perf/regression), not executable logic. Changes here can silently alter expected outputs.
- **Risks:**
  - Binary blob is opaque in code review; accidental corruption is hard to detect visually.
  - End-of-file chunk edits can break FlatBuffer integrity or tensor alignment.
  - Model/version drift can invalidate golden outputs or performance baselines.
- **Study notes:**
  - Treat as data artifact; inspect with TFLite tooling (`flatc`, Netron, TFLite Python interpreter) rather than text diff.
  - For meaningful review, pair with checksum, model metadata, and test expectations in surrounding harness files.
  - If validating this specific chunk, prefer byte-level hash/comparison to a known-good model.

### Chunk 9: `chunk-e95b43ff8261-00009-of-00014`

## CHUNK Notes — `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/mobilenetv2/mobilenet_v2_tflite_1_0_224_quantized_v1.tflite` (bytes `2097152–2359296`)

- **Purpose (inferred from filename/path):** This is part of a TensorFlow Lite MobileNetV2 quantized model test asset used under Gallium `teflon` tests in Mesa.
- **What this chunk contains:** Opaque high-entropy binary data only; no readable source-level logic. This region is consistent with serialized tensor/weight buffers, not metadata/config text.
- **Important symbols/configuration:**  
  - No function names, constants, or schema fields are directly recoverable from this slice alone.  
  - Filename suggests `MobileNetV2`, input size `224`, width multiplier `1.0`, and quantized variant (`quantized_v1`), but that is filename-derived, not decoded from this chunk.
- **Dependencies:** Requires a TensorFlow Lite/FlatBuffer-compatible loader/runtime in the test pipeline; Mesa test harness likely treats this file as data input, not executable code.
- **Integration role:** Serves as a fixed model artifact for inference/validation/perf/correctness tests of the `teflon` target path.
- **Risks:**  
  - Binary corruption in this range can silently alter model outputs.  
  - Large binary assets increase repo/storage and diff-review burden.  
  - Provenance/licensing/version drift risk if not pinned and checksummed.
- **Study notes / next steps:**  
  - For actionable internals, inspect FlatBuffer metadata (model header/subgraphs/operators/tensor quant params) from the full file, not this raw chunk.  
  - Add/verify checksum-based integrity checks and document expected input/output tensor specs in surrounding test docs.

### Chunk 10: `chunk-e95b43ff8261-00010-of-00014`

## Chunk `chunk-e95b43ff8261-00010-of-00014`  
**Source file:** `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/mobilenetv2/mobilenet_v2_tflite_1_0_224_quantized_v1.tflite`  
**Byte range:** `2359296-2621440` (partial binary view)

- **Purpose:** This chunk is part of a bundled TensorFlow Lite model fixture used by Mesa Gallium `teflon` tests. Based on path/name, it is a quantized MobileNetV2 (`1.0`, `224` input variant).
- **Important symbols/configuration visible here:** No stable code symbols are present in this slice; it is mostly high-entropy binary payload. The filename itself is the primary configuration signal (`mobilenet_v2_tflite_1_0_224_quantized_v1`).
- **Dependencies:** Requires a TFLite-compatible loader/interpreter in the test stack; the full model file must remain byte-valid for FlatBuffer parsing and tensor constant loading.
- **Integration role:** Acts as immutable test data, likely loaded by inference-path tests to validate graph execution/output behavior against expected results.
- **Risks:**  
  - Binary-only content is not human-reviewable in diffs.  
  - Any byte corruption in this region can invalidate model parsing or silently alter inference behavior.  
  - Provenance/licensing and reproducibility are critical for vendored ML artifacts.  
  - Runtime/schema version mismatch risk if test runtime changes.
- **Study notes:**  
  - Analyze full file structure with TFLite/FlatBuffer tooling (e.g., schema dump / Netron) rather than raw bytes.  
  - Add/track checksums for integrity in CI.  
  - Keep metadata documenting source model, conversion command, and expected runtime version.

### Chunk 11: `chunk-e95b43ff8261-00011-of-00014`

## `mobilenet_v2_tflite_1_0_224_quantized_v1.tflite` (chunk `2621440-2883584`)

- **Purpose (inferred from path/name):** Binary test model artifact for Teflon/Gallium tests, specifically TensorFlow Lite MobileNetV2 (`1.0`, `224`, `quantized`, `v1`).
- **What this chunk appears to contain:** Predominantly opaque binary payload with high-entropy bytes, consistent with embedded tensor buffers (likely quantized weights/bias data and related packed parameters) rather than code or readable metadata.
- **Important symbols/configuration visible in this chunk:** No reliable code symbols or plain-text config keys are extractable from the raw bytes. Model-level config is only inferable from filename.
- **Dependencies:** Requires a TFLite FlatBuffer consumer (runtime/parser) in the Mesa Teflon test path; this file is data-only and depends on test harness logic elsewhere to load/execute/validate.
- **Integration role:** Acts as a fixed model fixture for inference/compatibility testing in `gallium/targets/teflon/tests`, likely as a reproducible reference model.
- **Risks:** Binary blobs are hard to review in diffs, easy to corrupt unnoticed, and difficult to inspect manually at chunk level; checksum/inference-based validation is needed after updates.
- **Study notes:** For actionable inspection, parse the full `.tflite` with FlatBuffer tooling (`schema.fbs` + model inspector) to enumerate operators, tensor shapes, quant scales/zero-points, and confirm this region maps to expected buffer indices.

### Chunk 12: `chunk-e95b43ff8261-00012-of-00014`

## CHUNK: `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/mobilenetv2/mobilenet_v2_tflite_1_0_224_quantized_v1.tflite` (bytes `2883584-3145728`)

### Purpose
This chunk is binary model payload from a TensorFlow Lite `.tflite` file. From the path/filename, it is a **MobileNetV2 1.0, 224x224, quantized** test model used by Gallium `teflon` target tests.

### Important symbols / configuration (observable or inferable)
- No readable source symbols/functions in this chunk (not source code; serialized FlatBuffer + tensor data).
- Filename encodes key model config:
  - `mobilenet_v2`
  - width multiplier `1_0`
  - input size `224`
  - `quantized`
- Byte patterns are high-entropy and repetitive, consistent with **packed quantized weights/activations** plus FlatBuffer table data.
- Tail region includes little-endian-like integer blocks, likely FlatBuffer offsets/lengths/metadata structures.

### Dependencies
- Runtime dependency on **TensorFlow Lite interpreter/schema compatibility** used by tests.
- Dependency on Mesa `teflon` test harness logic that loads `.tflite` binaries from this path.
- Possible hardware/backend dependence for quantized op support (int8/uint8 kernels).

### Integration role
- Serves as a fixture artifact for model-loading/inference validation in `teflon` tests.
- Enables regression checks for quantized CNN execution path (operator coverage, tensor layout, output correctness/perf).

### Risks
- Binary artifact is opaque in review; corruption is hard to detect by eye.
- Version/schema mismatch risk between model producer and test/runtime parser.
- Large binary in-repo can increase checkout/diff/storage cost.
- Silent behavioral drift if model file replaced without checksum/golden-output updates.

### Study notes
- Use tooling, not manual inspection:
  - `flatc --raw-binary` / TFLite model analyzers
  - `tensorflow/lite/tools/visualize.py`
  - Netron for graph/operator inspection
- For future research, capture:
  - operator list
  - tensor dtypes/scales/zero-points
  - expected input/output shapes
  - model hash + golden inference outputs for test reproducibility.

### Chunk 13: `chunk-e95b43ff8261-00013-of-00014`

## Chunk `chunk-e95b43ff8261-00013-of-00014` (`mobilenet_v2_tflite_1_0_224_quantized_v1.tflite`)
- **Purpose:** This 256 KiB slice (bytes `3,145,728–3,407,872`) is part of a serialized TensorFlow Lite model asset, likely dominated by packed quantized tensor data rather than human-readable metadata.
- **Important symbols/configuration observed:** The chunk is almost entirely high-entropy binary with frequent near-limit byte values, consistent with int8/uint8 quantized weights. A small structured-looking region (`00` runs and little-endian-looking integers) appears near the end of the slice, likely FlatBuffer table/vector bookkeeping.
- **Dependencies:** Consumed by a TFLite-compatible loader/runtime in the Mesa Gallium `teflon` test pipeline. Exact operator set is not directly visible in this slice; MobileNetV2 naming implies conv/depthwise/requantized inference kernels, but that is inferred from filename, not proven by chunk contents.
- **Integration role:** Acts as a fixed test model artifact for graphics/ML target validation; runtime code depends on binary integrity and expected tensor layout encoded in the full `.tflite`.
- **Risks:**  
  - Partial-view analysis: this chunk alone cannot confirm tensors, ops, or quantization scales/zero-points.  
  - Asset corruption risk: single-byte changes can invalidate FlatBuffer offsets or silently alter inference outputs.  
  - Version/schema mismatch risk if loader expects different TFLite schema/operator versions.
- **Study notes:**  
  - Use full-file FlatBuffer/TFLite inspection tools (`flatc`, `tflite_model_analyzer`) to extract operator/tensor metadata.  
  - Verify checksum and model size in CI to catch accidental binary drift.  
  - Keep this artifact immutable unless test baselines are intentionally regenerated.

### Chunk 14: `chunk-e95b43ff8261-00014-of-00014`

### CHUNK `chunk-e95b43ff8261-00014-of-00014`  
Source: `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/mobilenetv2/mobilenet_v2_tflite_1_0_224_quantized_v1.tflite` (tail chunk)

**Purpose (from this chunk)**
- This is the end portion of a TensorFlow Lite FlatBuffer model file, mostly binary tensor/weight data followed by readable metadata/string tables.
- It appears to be a quantized MobileNetV2 test model artifact used by the `teflon` test target.

**Important symbols/configuration observed**
- Repeated tensor/op naming patterns:
  - `MobilenetV2/expanded_conv_*/*/weights_quant/FakeQuantWithMinMaxVars`
  - `MobilenetV2/expanded_conv_*/.../Relu6`
  - `.../project/add_fold`
  - `.../Conv2D_Fold_bias`
  - `.../depthwise/depthwise_Fold_bias`
- Final/head layers visible:
  - `MobilenetV2/Logits/AvgPool`
  - `MobilenetV2/Logits/Conv2d_1c_1x1/...`
- Interface-like names appear:
  - `input`
  - `output`
- Layout strongly suggests folded/fused quantized graph artifacts (bias folding + fake-quant ranges baked into tensors).

**Dependencies**
- Requires a TFLite-compatible consumer/parser (FlatBuffer-based model loading).
- In repo context, likely consumed by Gallium `teflon` test infrastructure as a static test fixture.

**Integration role**
- Acts as a deterministic model asset for backend/runtime validation (operator correctness, quantized path behavior, or regression testing).
- This tail chunk specifically contributes model metadata (tensor/op names and parameter blocks), not just raw weights.

**Risks**
- Binary asset: difficult code review/diffing; accidental corruption is hard to detect by eye.
- Tight coupling to expected tensor names/order in tests can make updates brittle.
- Quantized/folded graphs may vary by export tool version, causing non-obvious test breakage.

**Study notes**
- For deeper inspection, decode with TFLite schema tools (`flatc` + `schema.fbs`) or visualize in Netron.
- Use `strings`/`tflite_model_analyzer` to confirm tensor names, shapes, quantization params, and IO signatures.
- Since this is only the last chunk, architecture-level conclusions should be validated against full-file parse.

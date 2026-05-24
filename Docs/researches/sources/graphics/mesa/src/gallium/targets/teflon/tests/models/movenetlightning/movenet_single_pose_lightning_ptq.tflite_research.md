# Research: sources/graphics/mesa/src/gallium/targets/teflon/tests/models/movenetlightning/movenet_single_pose_lightning_ptq.tflite

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/movenetlightning/movenet_single_pose_lightning_ptq.tflite`
Chunk count: 12

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/graphics/mesa/src/gallium/targets/teflon/tests/models/movenetlightning/movenet_single_pose_lightning_ptq.tflite/chunk-792aba711a1a-00001-of-00012_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/graphics/mesa/src/gallium/targets/teflon/tests/models/movenetlightning/movenet_single_pose_lightning_ptq.tflite/chunk-792aba711a1a-00002-of-00012_research.md` |
| 3 | 524288-786432 | `Docs/researches/chunks/sources/graphics/mesa/src/gallium/targets/teflon/tests/models/movenetlightning/movenet_single_pose_lightning_ptq.tflite/chunk-792aba711a1a-00003-of-00012_research.md` |
| 4 | 786432-1048576 | `Docs/researches/chunks/sources/graphics/mesa/src/gallium/targets/teflon/tests/models/movenetlightning/movenet_single_pose_lightning_ptq.tflite/chunk-792aba711a1a-00004-of-00012_research.md` |
| 5 | 1048576-1310720 | `Docs/researches/chunks/sources/graphics/mesa/src/gallium/targets/teflon/tests/models/movenetlightning/movenet_single_pose_lightning_ptq.tflite/chunk-792aba711a1a-00005-of-00012_research.md` |
| 6 | 1310720-1572864 | `Docs/researches/chunks/sources/graphics/mesa/src/gallium/targets/teflon/tests/models/movenetlightning/movenet_single_pose_lightning_ptq.tflite/chunk-792aba711a1a-00006-of-00012_research.md` |
| 7 | 1572864-1835008 | `Docs/researches/chunks/sources/graphics/mesa/src/gallium/targets/teflon/tests/models/movenetlightning/movenet_single_pose_lightning_ptq.tflite/chunk-792aba711a1a-00007-of-00012_research.md` |
| 8 | 1835008-2097152 | `Docs/researches/chunks/sources/graphics/mesa/src/gallium/targets/teflon/tests/models/movenetlightning/movenet_single_pose_lightning_ptq.tflite/chunk-792aba711a1a-00008-of-00012_research.md` |
| 9 | 2097152-2359296 | `Docs/researches/chunks/sources/graphics/mesa/src/gallium/targets/teflon/tests/models/movenetlightning/movenet_single_pose_lightning_ptq.tflite/chunk-792aba711a1a-00009-of-00012_research.md` |
| 10 | 2359296-2621440 | `Docs/researches/chunks/sources/graphics/mesa/src/gallium/targets/teflon/tests/models/movenetlightning/movenet_single_pose_lightning_ptq.tflite/chunk-792aba711a1a-00010-of-00012_research.md` |
| 11 | 2621440-2883584 | `Docs/researches/chunks/sources/graphics/mesa/src/gallium/targets/teflon/tests/models/movenetlightning/movenet_single_pose_lightning_ptq.tflite/chunk-792aba711a1a-00011-of-00012_research.md` |
| 12 | 2883584-2894840 | `Docs/researches/chunks/sources/graphics/mesa/src/gallium/targets/teflon/tests/models/movenetlightning/movenet_single_pose_lightning_ptq.tflite/chunk-792aba711a1a-00012-of-00012_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-792aba711a1a-00001-of-00012`

### CHUNK: `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/movenetlightning/movenet_single_pose_lightning_ptq.tflite` (bytes `0-262144`)

- **Purpose**
  - Binary TensorFlow Lite FlatBuffer model asset (`TFL3` magic) used as a test model in Mesa Gallium `teflon` target tests.
  - From filename, this is a **MoveNet Lightning** **post-training quantized (PTQ)** single-pose model (task inference from name).

- **Important symbols / configuration observed**
  - Signature-related strings: `serving_default`.
  - Tensor/interface names: `input`, `output_0`.
  - Metadata key: `min_runtime_version`.
  - Version-like string present: `2.2.0` (likely runtime compatibility metadata).
  - Large repeated byte patterns and lookup-like tables strongly indicate quantized tensors/weights (INT8/UINT8 style payloads).

- **Dependencies**
  - Requires TensorFlow Lite runtime/interpreter capable of this model’s ops and quantization scheme.
  - Requires runtime meeting/exceeding model-declared `min_runtime_version` metadata.

- **Integration role in repo**
  - Acts as a deterministic, real-world NN workload for `teflon` backend validation/regression/perf tests under Mesa Gallium.
  - Likely paired with test harness code that loads `.tflite` and validates inference behavior.

- **Risks / constraints**
  - **Large opaque binary**: hard to diff/review; accidental corruption is easy and hard to detect manually.
  - **Runtime mismatch risk**: failures if deployed with older/incompatible TFLite runtime or missing quantized kernels.
  - **Model-asset licensing/provenance** should be tracked separately since chunk itself has no readable license metadata.

- **Study notes (next verification steps)**
  - Parse full FlatBuffer (e.g., with `flatc`/TFLite tools) to extract:
    - op list, tensor shapes/dtypes, quantization scales/zero-points,
    - exact signature I/O schema,
    - confirmed `min_runtime_version` value.
  - Check surrounding test code to see expected outputs/tolerances and backend-specific assumptions.

### Chunk 2: `chunk-792aba711a1a-00002-of-00012`

## CHUNK: `movenet_single_pose_lightning_ptq.tflite` (bytes `262144-524288`)

- **Purpose (inferred from path/name)**: Middle segment of a TensorFlow Lite **MoveNet SinglePose Lightning PTQ** model used as a test asset under Mesa Gallium `teflon` target tests.
- **What this chunk contains**: Predominantly non-text binary data (high-entropy bytes), consistent with packed model buffers (likely tensor weights/quantized parameters and/or intermediate FlatBuffer sections). No stable human-readable symbols are visible in this slice.
- **Important symbols/config in this chunk**: None directly extractable from the provided bytes; no clear strings, op names, tensor names, or metadata fields can be reliably identified here.
- **Dependencies**:
  - TFLite FlatBuffer model format tooling/runtime for parsing (`tensorflow/lite` ecosystem).
  - Mesa `gallium/targets/teflon/tests` harness that loads this model as fixture input.
- **Integration role**: Acts as immutable model payload for inference/validation tests; this chunk is part of the full `.tflite` binary required at runtime by those tests.
- **Risks**:
  - Binary corruption is hard to review/diff in source control.
  - Version drift (model replaced without metadata) can silently change test behavior/perf.
  - Large binary assets can increase repo size and CI checkout cost.
- **Study notes**:
  - Analyze the **full file** with `flatc`/TFLite model analyzer/Netron rather than raw bytes.
  - Record and track checksum (e.g., SHA-256) plus model metadata externally.
  - If test determinism matters, pin expected input/output tensors and quantization scales from parsed metadata, not from raw chunk inspection.

### Chunk 3: `chunk-792aba711a1a-00003-of-00012`

## CHUNK `chunk-792aba711a1a-00003-of-00012`  
**File:** `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/movenetlightning/movenet_single_pose_lightning_ptq.tflite`  
**Byte range:** `524288-786432` (partial binary view)

### Purpose
This chunk is part of a bundled TensorFlow Lite model artifact (`MoveNet SinglePose Lightning`, PTQ variant) used as a **test model input** for the Gallium `teflon` target tests.

### Important symbols/configuration visible in this chunk
- No readable source symbols/functions are present (binary FlatBuffer payload).
- Data pattern is dominated by dense signed-byte-like values, consistent with **quantized tensor buffers** (PTQ weights/params).
- Small runs of structured low-entropy bytes and integer-like sequences suggest internal FlatBuffer tables/offset blocks, but this chunk alone does not expose clear schema fields or operator names.

### Dependencies
- Requires a TFLite-capable loader/interpreter in the surrounding test stack.
- Implicitly tied to TensorFlow Lite FlatBuffer schema compatibility (model serialization version expected by the test runtime).

### Integration role
- Acts as a **golden test asset** in Mesa/Gallium teflon tests.
- Likely loaded by model/inference validation code to verify correctness/perf/regression behavior of ML execution paths.

### Risks
- Binary assets are hard to diff/review; corruption is difficult to spot from text diffs.
- PTQ models are sensitive to quantization assumptions (scale/zero-point handling); runtime mismatch can cause silent accuracy regressions.
- Partial chunk inspection cannot validate full model metadata (input/output tensor specs, operator set, schema version).

### Study notes
- For meaningful inspection, parse full `.tflite` with TFLite schema tools (`flatc` + schema) or Netron.
- Validate:
  1. model schema/version,
  2. tensor dtypes/quantization parameters,
  3. operator list and delegate compatibility in teflon test runtime.

### Chunk 4: `chunk-792aba711a1a-00004-of-00012`

## CHUNK: `movenet_single_pose_lightning_ptq.tflite` (bytes `786432-1048576`)

- **Purpose (from this chunk):** This 256 KiB slice is model payload data inside a TFLite FlatBuffer, not human-readable source. The byte pattern is consistent with quantized tensor buffers (likely weights/activations tables) for the MoveNet Lightning PTQ test model.
- **Important symbols/configuration visible here:** No reliable symbolic names, op names, tensor names, or explicit config fields are visible in this range. `strings -n 8` on this chunk produced no stable textual identifiers.
- **Data characteristics observed:**
  - Chunk starts at `0x000C0000` with bytes like `2d f5 76 00 e0 ea...`.
  - Boundary at `0x00100000` continues dense non-text numeric data.
  - All 256 byte values appear; high density around low-magnitude / extreme byte values (e.g., `0x00`, `0xFF`, small integers), which is typical for int8/PTQ artifacts.
- **Dependencies:** Runtime handling depends on TFLite model loading and quantized kernel support in the Gallium/Teflon test path (interpreter/delegate support for quantized ops).
- **Integration role:** This file is a fixed test artifact under Mesa’s Teflon model tests, used to validate inference/graph execution behavior against a known pose model.
- **Risks:**
  - Binary-only chunk is hard to review; corruption/regression is not obvious in code review.
  - Any byte-level change can alter model behavior significantly.
  - If backend quantized op coverage changes, this model may fail or silently fall back in tests.
- **Study notes:**
  - For meaningful semantics, inspect the full `.tflite` with FlatBuffer/TFLite tooling (`flatc`, Netron, `tflite_model_analyzer`), not chunk text dumps.
  - Track artifact integrity with checksum/version pinning in CI.
  - Correlate this model with test expectations (input shape/output tensor checks) in the surrounding Teflon test harness.

### Chunk 5: `chunk-792aba711a1a-00005-of-00012`

### CHUNK Notes — `movenet_single_pose_lightning_ptq.tflite` (`bytes 1048576–1310720`)

- **Purpose (inferred from filename + binary form):** This chunk is part of a TensorFlow Lite flatbuffer for a **post-training-quantized (PTQ) MoveNet SinglePose Lightning** model, likely containing packed tensor data (weights/params), not source logic.
- **Important symbols/configuration visible in chunk:** None recoverable from this slice. The data is almost entirely non-text binary; no readable operator names, tensor names, signatures, or metadata strings appear in this region.
- **Dependencies:** Interpretable only through the TFLite runtime/flatbuffer schema. Practical dependencies are `tensorflow-lite` (or equivalent runtime) plus whatever test harness in `gallium/targets/teflon/tests/models/...` loads this asset.
- **Integration role:** Serves as a static model artifact used by teflon/gallium tests for ML inference validation/perf/regression, not executable code itself.
- **Risks / caveats:**
  - Chunk-level inspection cannot verify model semantics, input/output tensors, quantization scales/zero-points, or op compatibility.
  - Binary corruption in this region would likely surface only at model load/inference time.
  - Architecture/ABI drift in runtimes can break loading despite file presence.
- **Study notes / next steps:**
  - To extract meaningful structure, inspect the **flatbuffer header + metadata sections** (earlier/later chunks) or run a parser (`flatc`, Netron, `tf.lite.Interpreter` introspection).
  - For research quality, pair this chunk with manifest-level context: model loader code, expected IO shapes, and test assertions.

### Chunk 6: `chunk-792aba711a1a-00006-of-00012`

### `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/movenetlightning/movenet_single_pose_lightning_ptq.tflite` (CHUNK `1310720-1572864`)

**Purpose**
- This chunk is part of a TensorFlow Lite model artifact used by Mesa Gallium `teflon` tests.
- From the filename, it is a MoveNet SinglePose Lightning **post-training-quantized (PTQ)** model.

**What is visible in this chunk**
- Data is overwhelmingly binary/high-entropy with many small signed-looking values, consistent with packed quantized tensor buffers (likely INT8/UINT8 weights/activations).
- A short structured region appears in the latter portion (many small integers/offset-like values), consistent with FlatBuffer tables (operator/tensor metadata), but not human-readable at this granularity.
- No reliable symbol names or clear textual operator labels are extractable directly from this slice.

**Dependencies / format coupling**
- Depends on TensorFlow Lite FlatBuffer schema and runtime interpretation.
- In this repo path, it is a test fixture dependency for Gallium `teflon` model/inference tests.

**Integration role**
- Serves as static model input for GPU/driver inference validation, likely checking correctness/perf/regression for the teflon path using a known network.

**Risks**
- Binary fixture is opaque in code review; accidental corruption is hard to notice without checksum/inference tests.
- PTQ models are sensitive to runtime quantization handling; backend differences can produce silent accuracy drift.
- Large blob in source tree increases repo weight and can complicate diffs/versioning.

**Study notes / next steps**
- Use `flatc` (TFLite schema) or Netron to inspect exact tensors/operators from the full file.
- Run `strings`/`xxd` only for quick metadata hints; real analysis requires FlatBuffer decoding.
- For reproducible research notes, record model hash and basic decoded metadata (input/output tensor specs, op counts) from the full artifact, not from a partial chunk.

### Chunk 7: `chunk-792aba711a1a-00007-of-00012`

### CHUNK Notes — `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/movenetlightning/movenet_single_pose_lightning_ptq.tflite` (bytes `1572864-1835008`)

- **Purpose (observed + filename inference):**
  - This chunk is a mid-file slice of a `.tflite` FlatBuffer model artifact, not source code.
  - From the filename, it is likely a **MoveNet SinglePose Lightning PTQ** test model used as fixture data in Mesa Gallium `teflon` tests.

- **Important symbols/configuration visible in this chunk:**
  - No stable human-readable symbols, op names, tensor names, or test config keys are recoverable from this byte range.
  - Content is predominantly binary/quantized payload (expected for weight/tensor buffers), with only incidental byte sequences that are not reliable metadata.

- **Dependencies:**
  - Requires a TensorFlow Lite-compatible consumer (runtime/parser) in the test stack.
  - Depends on surrounding test harness code in `gallium/targets/teflon/tests/...` to load and execute this model.

- **Integration role:**
  - Acts as a static model asset for inference/compatibility/performance validation in teflon target tests.
  - Not meant for direct editing; loaded by tests as opaque binary input.

- **Risks:**
  - **Low diffability:** binary changes are hard to review and can hide accidental corruption.
  - **Fragility:** partial/corrupt bytes can fail model loading at runtime with little context.
  - **Version drift:** model/runtime op-set mismatches may break tests non-obviously.
  - **Repo weight:** large binary fixtures increase clone/storage and CI artifact costs.

- **Study notes / next inspection steps:**
  - Inspect file header and metadata (outside this chunk) with `xxd`, `strings`, or TFLite model analyzers to extract op list, tensor shapes, quantization params.
  - Track integrity via checksum (`sha256`) in research notes to detect accidental modification.
  - If deeper analysis is needed, decode full FlatBuffer with TFLite schema tooling rather than chunk-level byte reading.

### Chunk 8: `chunk-792aba711a1a-00008-of-00012`

## CHUNK Notes — `movenet_single_pose_lightning_ptq.tflite` (bytes `1835008-2097152`)

- **Purpose**
  - This chunk is a late-file segment of a TensorFlow Lite model binary, likely dominated by packed tensor data rather than graph/schema headers.
  - From filename only: it belongs to a **post-training quantized (PTQ)** MoveNet SinglePose Lightning model artifact.

- **Important symbols / configuration visible in this chunk**
  - No stable human-readable identifiers are present in this slice; content is mostly high-entropy/non-UTF byte data.
  - Byte patterns (many small-magnitude values and dense binary blocks) are consistent with quantized parameter buffers (commonly `int8`/`uint8`) and possibly lookup/scaling-related tables.
  - Because this is a partial interior chunk, FlatBuffer object boundaries, tensor names, op lists, and exact quantization scales/zero-points are not directly recoverable here.

- **Dependencies**
  - Runtime dependency is the TFLite interpreter path used by Mesa/Gallium teflon tests to load `.tflite` binaries.
  - Operationally depends on kernels supporting the model’s quantized ops (exact ops not extractable from this chunk alone).

- **Integration role**
  - Serves as a test model payload under `.../teflon/tests/models/...`, likely used to validate inference execution paths (including quantized model handling) in the teflon target test suite.
  - This chunk specifically contributes model weights/constants needed at inference time.

- **Risks**
  - **Opaque binary drift risk:** small accidental byte changes can silently corrupt inference behavior.
  - **Compatibility risk:** PTQ model requires matching op/kernel support and quantization behavior across backends.
  - **Reviewability risk:** chunk is not code-review friendly; correctness relies on checksum/provenance rather than manual inspection.

- **Study notes**
  - Treat this file as a **versioned binary artifact**, not source-editable content.
  - For deeper research, inspect full-model FlatBuffer metadata (ops, tensors, quant params) using TFLite tooling rather than chunk bytes.
  - In repository governance, prefer hash pinning and reproducible model-fetch/build provenance for this artifact.

### Chunk 9: `chunk-792aba711a1a-00009-of-00012`

### CHUNK Notes — `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/movenetlightning/movenet_single_pose_lightning_ptq.tflite` (bytes `2097152-2359296`)

- **Purpose**
  - This chunk is part of a TensorFlow Lite model artifact used as a **test fixture** (not executable source code).
  - From filename alone, it is the MoveNet SinglePose Lightning model in **PTQ** form (`post-training quantized`).

- **Important symbols / configuration visible in this chunk**
  - No high-level function/class symbols are present; content is raw model binary data.
  - Byte patterns are consistent with serialized tensor buffers and quantized parameters (many high-entropy and saturated byte ranges).
  - The chunk itself does not expose reliable operator names, tensor names, or explicit input/output signatures in readable form.

- **Dependencies**
  - Depends on a **TFLite interpreter/runtime** in the test harness to deserialize and execute.
  - Also depends on test code that loads this exact path and validates inference behavior.

- **Integration role**
  - Acts as a fixed model payload for Gallium/Teflon inference-related tests.
  - Likely used to verify correctness/stability/performance of model execution paths against a known quantized network.

- **Risks / maintenance concerns**
  - Binary asset is opaque in review; regressions can slip in if replaced without checksum/version tracking.
  - Quantized model behavior can be sensitive to runtime/kernel changes; expected outputs may drift if backend math changes.
  - Large binary blobs increase repo weight and can slow clone/diff workflows.

- **Study notes**
  - For meaningful inspection, parse full file as a TFLite FlatBuffer (e.g., `flatc`/Netron/TFLite Python tools), not raw byte chunks.
  - Useful follow-ups: extract model metadata (input shape/type, output tensors, op list, quantization scales/zero-points) and store alongside tests for traceability.

### Chunk 10: `chunk-792aba711a1a-00010-of-00012`

## CHUNK: `movenet_single_pose_lightning_ptq.tflite` (bytes `2359296-2621440`)

### Purpose (in this chunk)
This region is primarily late-file FlatBuffer content for a quantized MoveNet Lightning TFLite model: large packed weight/bias tensors plus operator/tensor metadata strings for the final backbone stages and pose heads.

### Important symbols / configuration observed
- Model/tool marker: `MLIR Converted.`
- Signature/output-style names: `StatefulPartitionedCall:0`, `StatefulPartitionedCall:01`
- Pose heads:
  - `kpt_heatmap_0/...`
  - `kpt_regress_0/...`
  - `kpt_offset_0/...`
- Backbone naming indicates MobileNetV2+FPN style extractor:
  - `center_net_mobile_net_v2fpn_feature_extractor/model_1/...`
  - blocks `block_10` through `block_16` and related `expand/depthwise/project` ops
- Repeated quantization/postprocess ops:
  - `tfl.quantize*`, `tfl.dequantize*`, `Cast_*`, `ArgMax*`, `GatherNd*`, `Reshape_*`, `Sigmoid*`, `truediv`, `sub`, `mul`, `add`
- Resize/FPN indicators:
  - `up_sampling2d*/resize/ResizeBilinear`
- Heavy numeric blobs are consistent with per-layer weights/biases (conv/depthwise kernels).

### Dependencies implied
- TensorFlow Lite FlatBuffer runtime
- Builtin TFLite kernels for:
  - `CONV_2D`, `DEPTHWISE_CONV_2D`, `ADD`, `RELU6`/`RELU`, `RESIZE_BILINEAR`, `SIGMOID`
  - tensor transforms/indexing (`RESHAPE`, `GATHER_ND`, `ARG_MAX`, `CAST`)
  - quantize/dequantize path support

### Integration role
In this repository context (`gallium/targets/teflon/tests/models`), this file is a test asset used to validate backend/operator correctness and quantized inference behavior, not editable source code.

### Risks / caveats
- Opaque binary: difficult to review semantically in diff form.
- Operator coverage risk for backend implementations (especially mixed quantize/dequantize + indexing ops).
- Accuracy/perf sensitivity if quantization params or tensor ordering are mishandled.
- Output interpretation risk due to many similarly named intermediate tensors.

### Study notes
- Use Netron or `flatc`/TFLite Model Analyzer to recover full graph, tensor shapes, and quant params.
- Build an op inventory from the whole file and compare against backend-supported kernels.
- Trace head outputs (`kpt_heatmap`, `kpt_regress`, `kpt_offset`) to confirm postprocess mapping (`ArgMax/GatherNd/Reshape/Sigmoid`) end-to-end.

### Chunk 11: `chunk-792aba711a1a-00011-of-00012`

## `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/movenetlightning/movenet_single_pose_lightning_ptq.tflite` (chunk `00011/00012`)

- **Purpose**
  - This chunk is a late portion of a TensorFlow Lite model asset used by Mesa Gallium `teflon` tests.
  - It appears to contain mostly serialized tensor data (weights/biases/params) plus operator/tensor name strings.

- **Important symbols / configuration seen**
  - Repeated graph path prefixes: `center_net_mobile_net_v2fpn_feature_extractor/model_1/...`
  - Layer families present in this chunk:
    - `block_{2..16}_expand/Conv2D`
    - `block_{2..16}_depthwise/depthwise`
    - `block_{2..16}_project/Conv2D`
    - matching `*_BN/FusedBatchNormV3` names
  - Head-related names also appear:
    - `kpt_regress_0/separable_conv2d_5/separable_conv2d`
    - `conv2d_1/Conv2D`, `conv2d_2/Conv2D`, `conv2d_3/Conv2D`
    - `conv2d_{1,2,3}/bias`
  - The filename indicates **PTQ** (`..._ptq.tflite`), but exact quantization dtypes/scales are not derivable from this chunk alone.

- **Dependencies**
  - Runtime dependency on a TFLite-compatible interpreter/delegate stack (in this repo context, likely exercised via `teflon` test harness).
  - Tooling dependency for inspection/debugging: FlatBuffer/TFLite parsers (e.g., Netron, `flatc`, TFLite Python API).

- **Integration role**
  - Acts as a fixed inference fixture/model artifact for backend validation (correctness/perf/regression) rather than source logic.
  - Operator/tensor naming suggests MobileNetV2-FPN backbone plus keypoint regression heads consistent with MoveNet single-pose architecture.

- **Risks**
  - Binary artifact is opaque to code review; easy to accidentally corrupt with text-mode tooling.
  - Large blob in-repo increases churn/noise for diffs and complicates provenance tracking.
  - If runtime/operator support changes, failures may surface as model-load or delegate-compile errors that are hard to localize from this file alone.

- **Study notes**
  - For full understanding, inspect model metadata/subgraphs from the complete file (not this chunk) to confirm:
    - tensor dtypes/quantization params,
    - input/output signatures,
    - op version requirements.
  - Keep integrity checks (hash/size) when updating this asset to catch silent corruption.

### Chunk 12: `chunk-792aba711a1a-00012-of-00012`

### Chunk `chunk-792aba711a1a-00012-of-00012` (tail of `movenet_single_pose_lightning_ptq.tflite`)

**Purpose**
- This chunk is the end-region of a TensorFlow Lite FlatBuffer model artifact for MoveNet SinglePose Lightning (PTQ/quantized).
- It mainly exposes embedded tensor/operator names and constant buffers (weights/scales/zero-points), not readable source logic.

**Important symbols/configuration seen**
- Backbone/feature blocks:
  - `.../block_1_project/Conv2D`
  - `.../block_1_depthwise/depthwise`
  - `.../block_1_expand/Conv2D`
  - `.../expanded_conv_project/Conv2D`
  - `.../expanded_conv_depthwise/depthwise`
  - `.../model/Conv1/Conv2D`
- Fused normalization nodes (serialized naming from TF graph):
  - `.../FusedBatchNormV3` variants (`block_1_*`, `expanded_conv_*`, `bn_Conv1`)
- Utility/postprocess-ish tensors/ops:
  - `Reshape_*`, `ExpandDims_*`, `ArgMax/dimension`, `floordiv/y`, `stack_2`
  - `up_sampling2d*/mul`
  - `sub_1/y`, `truediv_1`, `truediv_1/y`
- Signature/input marker:
  - `serving_default_input:0`

**Dependencies**
- Requires a TFLite-compatible runtime/interpreter and kernels for Conv2D, DepthwiseConv2D, elementwise ops, reshape/expanddims, argmax, etc.
- In repo context (`mesa/.../teflon/tests/models`), this is a test model dependency for graphics/ML-path validation rather than editable program code.

**Integration role**
- Acts as a fixed binary test fixture for inference execution/compatibility tests in the Gallium/Teflon target path.
- Naming indicates MobileNetV2-FPN style feature extractor integrated with keypoint regression heads.

**Risks**
- Manual edits are high-risk: FlatBuffer corruption or quantization metadata mismatch can silently break inference.
- Operator/runtime compatibility risk if backend lacks support for specific op versions or quantized kernels.
- Graph names include TF-era nodes (`FusedBatchNormV3`) that are usually folded; backend assumptions about folding may cause discrepancies.

**Study notes**
- To inspect safely, use tooling (`netron`, `flatc`, `tflite_model_analyzer`) instead of raw hex/binary chunks.
- For reproducibility checks, record model hash + TFLite schema/runtime version used by the test harness.
- If debugging backend failures, map failing op index back to these serialized node names to localize kernel issues quickly.

# Research: sources/graphics/mesa/src/gallium/targets/teflon/tests/models/micronetlarge/ad_large_int8.tflite

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/micronetlarge/ad_large_int8.tflite`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/graphics/mesa/src/gallium/targets/teflon/tests/models/micronetlarge/ad_large_int8.tflite/chunk-45376259b992-00001-of-00002_research.md` |
| 2 | 262144-442000 | `Docs/researches/chunks/sources/graphics/mesa/src/gallium/targets/teflon/tests/models/micronetlarge/ad_large_int8.tflite/chunk-45376259b992-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-45376259b992-00001-of-00002`

## Chunk Notes — `ad_large_int8.tflite` (bytes 0–262144)

- **Purpose (from path + header):** Binary TensorFlow Lite model asset used by Mesa Gallium `teflon` target tests (`.../tests/models/micronetlarge/ad_large_int8.tflite`), likely as a fixed inference fixture for regression/perf/compat checks.
- **Key symbols/config seen in this chunk:**  
  - FlatBuffer/TFLite magic present: `TFL3` (valid TFLite container marker).  
  - String field present: `min_runtime_version` with value `1.5.0`.  
  - Filename indicates **INT8 quantized** variant (`ad_large_int8`), and chunk body is mostly dense quantized parameter/buffer data.
- **Format/structure observations:**  
  - Starts with little-endian offset/table-looking bytes consistent with FlatBuffer layout.  
  - Large high-entropy blocks dominate this chunk, suggesting embedded tensor/weight buffers rather than readable graph metadata.  
  - As this is chunk `1/2`, full model graph/operator list is not reliably derivable from this partial raw view alone.
- **Dependencies:**  
  - Requires TensorFlow Lite runtime/parser compatible with `TFL3` and `min_runtime_version >= 1.5.0`.  
  - Requires runtime support for INT8 quantized ops used by the model (exact op set not extractable from this raw chunk alone).  
  - In-repo dependency is test harness code in Mesa `teflon` tests that loads this file by path.
- **Integration role:**  
  - Serves as a deterministic binary test input for the teflon model test suite; validates model loading/execution path against a “large” micronet INT8 case.
- **Risks / maintenance concerns:**  
  - Opaque binary is hard to review/diff; corruption or silent replacement is difficult to detect without checksum/analyzer tooling.  
  - Runtime-version or op-support mismatch can fail tests only at execution time.  
  - Large binary fixture increases repository/storage churn and slows some CI/git operations.
- **Study notes (next steps to fully characterize):**  
  - Parse with TFLite schema tools (`flatc` + `schema.fbs` or `tflite_model_analyzer`) to extract operator codes, tensor shapes, quant scales/zero-points, and subgraph IO.  
  - Record stable metadata (model hash, op histogram, input/output tensor specs) in adjacent docs to make future binary updates auditable.

### Chunk 2: `chunk-45376259b992-00002-of-00002`

## `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/micronetlarge/ad_large_int8.tflite` (chunk 2/2)

**Purpose**
- Binary TensorFlow Lite model artifact used as a test input/model asset under Mesa Gallium `teflon` test models.
- Filename suggests an INT8-quantized “large” MicroNet variant (`ad_large_int8`), but model task semantics are not visible from this chunk alone.

**Important symbols / configuration seen in chunk**
- Model format marker: `MLIR Converted.`
- Entry/signature-like strings: `main`, `input`
- Frequent op/name strings indicate graph composition:
  - `Conv2D`
  - `depthwise`
  - `FusedBatchNormV3`
  - `Relu6`
  - `AvgPool`
  - `Squeeze`
  - `Identity`
- Many TensorFlow export path names: `StatefulPartitionedCall/.../PartitionedCall_*`
- Internal placeholders/unnamed nodes: `unknown_6`, `unknown_51`, `unknown_55`
- Large contiguous high-entropy segments plus dense numeric tables are consistent with packed weights + quantization data + FlatBuffer metadata.

**Dependencies**
- Requires TensorFlow Lite FlatBuffer interpreter/schema compatibility.
- Runtime must support the op set implied above (especially quantized conv/depthwise + relu6 + pooling + squeeze).
- Test harness likely depends on this file being present at exact path and unchanged bytes.

**Integration role**
- Serves as a fixed test model for Gallium/teflon model-based validation (delegate/backend/operator correctness and possibly performance/regression checks).
- Positioned under `tests/models`, so likely consumed as immutable fixture rather than generated at build time.

**Risks / pitfalls**
- Opaque binary: code review cannot verify architecture intent, tensor shapes, or preprocessing assumptions directly.
- `unknown_*` nodes and TF-derived naming can complicate debugging failing kernels/mappings.
- INT8 quantization sensitivity: backend discrepancies in scale/zero-point handling can cause subtle output drift.
- Model/op compatibility risk if TFLite runtime/op resolver changes.
- Asset provenance/license/version are not visible in this chunk.

**Study notes (next inspection steps)**
- Use FlatBuffer/TFLite tooling (or Netron) on full file to extract:
  - tensor shapes/types, quantization scales/zero-points
  - exact op list/order and subgraph IO
  - metadata/signature defs
- Record model hash and expected outputs in tests to catch accidental file drift.
- Correlate `PartitionedCall_*` names with test logs to map runtime failures to graph regions quickly.

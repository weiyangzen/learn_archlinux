## CHUNK Research Notes — `sources/graphics/mesa/src/gallium/targets/teflon/tests/fully_connected.tflite` (bytes `4456448-4718592`)

### Purpose
This chunk is a mid-file slice of a large `.tflite` model artifact used under Mesa Gallium `teflon` tests.  
Given the content is almost entirely non-printable binary, this section is most likely part of serialized tensor buffer data (weights/activations constants), not graph/schema metadata.

### Important Symbols / Configuration Seen
From this chunk itself: no reliable operator names, tensor names, or options are readable.  
Tiny printable fragments exist but look random and are not trustworthy as symbols.

From whole-file string scan (contextual, not specific to this chunk):
- `serving_default`
- `PartitionedCall:01`
- `image_bchw_bgr`
- `MatMul`
- `flatten/Reshape;onnx_tf_prefix_pre_feat_Reshape`
- `MLIR Converted.`

These suggest a converted model with at least reshape + matmul/fully-connected style ops.

### Dependencies
- Runtime dependency: TensorFlow Lite FlatBuffer interpreter/parsers in test stack.
- Repo role dependency: consumed by Gallium `teflon` backend tests as model input data.
- Conversion provenance hints (`MLIR Converted.`) imply upstream TF/ONNX conversion tooling was used, but tooling config is not present in this chunk.

### Integration Role
- Acts as immutable test fixture data, not source logic.
- Validates backend execution paths (likely FC/MatMul path) against a fixed model.
- This specific chunk (34.69%–36.73% of file) likely contributes numeric parameters that influence deterministic test outputs/perf characteristics.

### Risks
- Opaque binary: hard to review diff quality manually; corruption is easy to miss.
- Large fixture (`12,848,288` bytes) increases repo weight and CI I/O cost.
- If conversion pipeline changes silently, numeric drift may break tests with little explainability from bytes alone.
- No human-readable provenance embedded in this chunk; traceability depends on external docs/scripts.

### Study Notes
- For deeper symbol-level analysis, inspect FlatBuffer structure with a TFLite parser (`flatc`/Netron/TFLite Python API) rather than raw bytes.
- Pair this artifact with the test harness code that loads it to identify expected outputs/tolerances.
- If maintaining this fixture, store/check model-generation script + checksum alongside the file to improve reproducibility.

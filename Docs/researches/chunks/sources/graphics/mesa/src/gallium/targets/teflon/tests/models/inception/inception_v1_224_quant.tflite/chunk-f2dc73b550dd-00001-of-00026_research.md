## Chunk Notes: `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/inception/inception_v1_224_quant.tflite` (bytes `0-262144`)

### Purpose
This chunk is the start of a **TensorFlow Lite model binary** (`TFL3` magic), likely a quantized Inception V1 image-classification model used as a test asset in Mesa Teflon test data.

### Important symbols / configuration seen in chunk
- File magic / container: `TFL3` (TFLite FlatBuffer format).
- Metadata markers: `TFLITE_METADATA`, `min_runtime_version`.
- Task metadata strings indicate image classification:
  - `ImageClassifier`
  - `"Identify the most prominent object in the image from a known set of categories."`
- I/O naming and semantics in metadata:
  - Input tensor name: `image` (`"Input image to be classified."`)
  - Output tensor name: `probability` (`"Probabilities of the labels respectively."`)
- Associated labels reference:
  - `imagenet_labels.txt`
  - `"Labels for categories that the model can recognize."`
- Version-like strings visible: `1.0.0`, `1.5.0` (exact field mapping requires decoding full FlatBuffer tables).

### Dependencies
- Requires a TFLite-compatible runtime/delegate loader that understands `TFL3` FlatBuffers.
- Uses TFLite metadata conventions (and likely expects/uses associated labels content referenced as `imagenet_labels.txt`).
- Runtime compatibility is gated by the embedded `min_runtime_version` metadata field.

### Integration role
- Located under `.../gallium/targets/teflon/tests/models/...`, so this is a **test model artifact** for Teflon/NPU delegate validation paths (model load, inference execution, classification output handling).

### Risks / caveats
- Binary-only artifact: hard to diff/review in source control.
- Large embedded weight data dominates this chunk; semantic review requires tooling, not text inspection.
- Potential runtime/version mismatch risk if `min_runtime_version` exceeds deployed runtime.
- Potential label-file mismatch risk if test harness label expectations diverge from model metadata.

### Study notes
- Next step for precise structure: decode with Mesa’s bundled TFLite schema (`tflite-schema-*.fbs`) via `flatc` to extract:
  - operator list,
  - tensor shapes/types,
  - quantization params,
  - exact metadata table mapping for visible version strings.
- Cross-check test harness behavior against `image`/`probability` tensor naming and label association expectations.

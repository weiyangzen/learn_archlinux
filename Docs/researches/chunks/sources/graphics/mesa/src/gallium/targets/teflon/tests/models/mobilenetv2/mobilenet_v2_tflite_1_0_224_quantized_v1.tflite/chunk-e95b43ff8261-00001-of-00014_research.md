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

## CHUNK Research Notes: `sources/graphics/mesa/src/gallium/targets/teflon/tests/fully_connected.tflite` (bytes `10223616-10485760`)

- **Purpose (inferred)**: This is a late-file slice of a TensorFlow Lite model fixture used by Mesa Gallium `teflon` tests for a **fully connected** path. The chunk appears to be model payload data, not source logic.
- **Observed symbols/configuration**: No readable identifiers, op names, or schema text appear in this slice. Byte stream is high-entropy/binary and consistent with FlatBuffer-embedded tensor buffers (weights/activations/biases), likely quantized and/or packed numeric arrays.
- **Dependencies**:
  - TFLite FlatBuffer schema and loader (`tflite::Model` parsing path).
  - Mesa `teflon` test harness that feeds this file into inference/validation.
  - Any backend kernels implementing `FULLY_CONNECTED` and related tensor ops.
- **Integration role**: Acts as a **test artifact** to validate backend correctness/perf on a realistic FC model. This chunk specifically is likely part of constant tensor data consumed at runtime.
- **Risks**:
  - Binary fixture corruption is hard to detect in review and can silently invalidate test intent.
  - Large binary blobs increase repo weight and diff opacity.
  - Without metadata slice (model header/op tables), this chunk alone cannot confirm tensor shapes, quant params, or op graph.
- **Study notes / next verification steps**:
  - Decode full file with TFLite schema tools (`flatc`/Python TFLite parser) to list operators, tensor shapes, dtypes, and quantization parameters.
  - Hash and size-pin fixture in CI to catch accidental mutation.
  - Keep provenance notes (how model was generated, toolchain version) near the test to preserve reproducibility.

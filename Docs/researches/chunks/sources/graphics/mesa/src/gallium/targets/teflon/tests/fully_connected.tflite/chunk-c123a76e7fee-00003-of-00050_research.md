### CHUNK: `sources/graphics/mesa/src/gallium/targets/teflon/tests/fully_connected.tflite` (bytes `524288-786432`)

- **Purpose (inferred from path/name):**
  - Binary TensorFlow Lite model fixture used by Mesa Gallium `teflon` target tests, specifically for a **fully connected** network path.

- **Observed symbols/configuration in this chunk:**
  - This chunk is raw binary/quantized payload bytes; no readable FlatBuffer schema fields, operator names, tensor names, or metadata strings are visible here.
  - No extractable constants/config keys can be reliably identified from this slice alone.

- **Dependencies and integration role:**
  - Consumed by TFLite/FlatBuffer model-loading code in the test stack (likely via file I/O in test harness).
  - Acts as a golden/fixture artifact for validating inference correctness or backend codegen/execution for fully connected ops in `teflon`.

- **Risks / maintenance concerns:**
  - Opaque binary fixture is hard to review and diff; regressions in model content are not human-auditable from text patches.
  - Partial-chunk inspection cannot confirm model schema version, tensor dtypes, quantization params, or expected outputs.
  - Potential brittleness if runtime/parser expectations change (e.g., TFLite schema/tooling updates).

- **Study notes / next inspection steps:**
  - Parse the full file (not chunk) with FlatBuffer/TFLite tooling (`flatc`, Netron, or TFLite Python interpreter) to extract:
    - operator list (`FULLY_CONNECTED` variants),
    - input/output tensor shapes/dtypes,
    - quantization scales/zero-points,
    - model metadata/schema version.
  - Cross-reference with nearby test code to map this fixture to specific assertions and backend execution paths.

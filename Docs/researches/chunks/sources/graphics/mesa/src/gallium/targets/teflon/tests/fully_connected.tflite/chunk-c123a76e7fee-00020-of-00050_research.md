### CHUNK Notes: `sources/graphics/mesa/src/gallium/targets/teflon/tests/fully_connected.tflite` (`chunk-c123a76e7fee-00020-of-00050`)

- **Purpose**
  - Binary TensorFlow Lite model asset used by Mesa Gallium `teflon` target tests (inferred from path/name).
  - Filename suggests this model exercises a **FullyConnected** operator path in backend validation.

- **What this chunk shows**
  - The chunk is high-entropy binary data with no stable human-readable symbols/config fields visible.
  - Given byte offset (~4.98MB–5.24MB), this is likely deep in model buffer payloads (weights/quantized tensors), not metadata tables.

- **Important symbols/configuration**
  - No explicit schema keys, op names, tensor names, or quantization params are readable in this chunk alone.
  - Any operator/config details must be extracted from the FlatBuffer structure, not from raw bytes.

- **Dependencies**
  - Requires a TensorFlow Lite-compatible loader/runtime in the test harness.
  - Depends on Mesa test code that locates this file and feeds it to the `teflon` execution path.
  - Indirect dependency on TFLite FlatBuffer schema version compatibility.

- **Integration role**
  - Acts as a test fixture/golden model input for backend correctness/regression tests.
  - Not source-compiled logic; behavior is driven by external binary contents.

- **Risks**
  - **Opaque diffs:** binary changes are hard to review and can silently alter test semantics.
  - **Corruption risk:** truncation/encoding/LFS mishandling can invalidate model loading.
  - **Version drift:** model produced by a newer/different TFLite toolchain may not match loader expectations.
  - **Reproducibility gap:** without documented provenance, regenerating/verifying exact bytes is difficult.

- **Study notes**
  - Inspect with FlatBuffer/TFLite tooling (`flatc`, Netron, or TFLite Python APIs) to recover:
    - operator list/subgraphs,
    - tensor shapes/types,
    - quantization params,
    - buffer index mapping.
  - For this chunk specifically, treat contents as raw parameter storage unless decoded through schema-aware tools.

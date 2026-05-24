### CHUNK: `sources/graphics/mesa/src/gallium/targets/teflon/tests/fully_connected.tflite` (bytes `11534336-11796480`)

- **Purpose (from observable data):** This chunk is opaque binary payload, not source text. Given the file name/path, it is most likely part of a TensorFlow Lite test model artifact used to exercise a **fully connected** operator path.
- **Important symbols/configuration:** No readable identifiers, op names, tensor names, or parameters are visible in this slice. It looks like interior model/tensor buffer data (likely serialized FlatBuffer sections, probably weight/bias blobs).
- **Dependencies:** Interpreted by tooling/runtime that understands `.tflite` FlatBuffer format (TFLite schema + parser/runtime) and the Mesa teflon test harness that loads this artifact.
- **Integration role:** Acts as test input data for Gallium/teflon target tests; this specific byte range appears to be data-heavy internals rather than harness logic.
- **Risks:**
  - Binary artifact is hard to review/diff; silent corruption is possible.
  - Large embedded model data increases repo weight and CI transfer costs.
  - Regenerating with different tool versions can cause large non-semantic binary churn.
- **Study notes / next steps:**
  - Use `strings`/`xxd` for quick sanity checks.
  - Use a TFLite/FlatBuffer inspector (`flatc`, Netron, or TensorFlow Lite model analyzer) to map offsets to tensors/buffers and confirm what this region stores.
  - Track artifact provenance (generation script, model version, checksum) to reduce drift and improve reproducibility.

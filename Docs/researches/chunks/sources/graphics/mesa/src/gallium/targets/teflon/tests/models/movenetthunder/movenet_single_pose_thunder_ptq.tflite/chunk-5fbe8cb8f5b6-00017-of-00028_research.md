## CHUNK Notes — `movenet_single_pose_thunder_ptq.tflite` (offset `4194304-4456448`)
- **Purpose (inferred from path/name):**
  - Binary TensorFlow Lite model asset used by Mesa Gallium `teflon` target tests.
  - Model variant appears to be **MoveNet SinglePose Thunder PTQ** (`single pose`, `thunder`, `ptq` in filename).

- **What this chunk contains (observable):**
  - Chunk size is exactly `262,144` bytes (256 KiB), inside a total file size of `7,126,768` bytes.
  - Data is high-entropy binary with very low readable text (`strings -n 8` returned none).
  - Contains some null bytes (`3552`), but mostly non-text payload.
  - This strongly suggests tensor/weight buffer content rather than schema metadata or operator names.

- **Important symbols/config in this chunk:**
  - No reliable human-readable symbols found in this slice.
  - No detectable flatbuffer tables/metadata fields can be identified from this partial binary view alone.

- **Dependencies / integration role:**
  - Depends on a TFLite-compatible loader/runtime in the Mesa `teflon` test path.
  - Serves as test input/model fixture for graphics/ML inference validation, likely exercising model execution correctness/perf on that backend.

- **Risks:**
  - Binary asset drift/replacement can silently change expected test behavior.
  - PTQ models are sensitive to backend quantization correctness; numeric mismatch risk across hardware/drivers.
  - Since this chunk has no inspectable labels, corruption here would be hard to diagnose without checksum or model validation tooling.

- **Study notes / next verification steps:**
  - For meaningful semantic inspection, parse full file with FlatBuffers/TFLite tooling (`tflite_model_analyzer`, Netron, or schema parser).
  - Record checksum and model metadata (input/output tensor shapes/types, opset) in test docs to make fixture changes auditable.
  - Keep this asset version-pinned in tests to avoid accidental behavioral changes.

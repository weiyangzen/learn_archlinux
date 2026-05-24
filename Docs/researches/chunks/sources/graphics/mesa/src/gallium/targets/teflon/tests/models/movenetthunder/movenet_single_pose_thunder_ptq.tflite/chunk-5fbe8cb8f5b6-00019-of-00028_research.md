### CHUNK: `movenet_single_pose_thunder_ptq.tflite` (bytes `4718592-4980736`)

- **Purpose**: This chunk is part of a TensorFlow Lite model asset used by Mesa Gallium `teflon` tests; from the filename, it is the **MoveNet SinglePose Thunder PTQ** variant.
- **What is visible here**: The data is almost entirely high-entropy binary (likely packed tensor/weight buffers). This slice does **not** expose readable FlatBuffer metadata (operator names, tensor names, IO shapes, etc.).
- **Important symbols/configuration**:
  - Inferred only from path/name: `single_pose`, `thunder`, `ptq` (post-training quantization).
  - No trustworthy per-layer or per-tensor config can be extracted from this chunk alone.
- **Dependencies**:
  - TensorFlow Lite FlatBuffer model format support in the test/runtime path.
  - The Mesa `teflon` test harness that loads this model from `tests/models/...`.
- **Integration role**:
  - Acts as a fixed test model input for inference/regression/perf validation of the `teflon` target path.
  - This specific middle slice is likely weight payload, not control metadata.
- **Risks**:
  - Binary corruption is hard to review in diffs and may fail only at runtime.
  - Large committed model blobs increase repo weight and CI artifact churn.
  - PTQ models can be numerically sensitive across backend/kernel changes.
- **Study notes**:
  - To get actionable structure, inspect the full file (not a byte slice) with FlatBuffer/TFLite tooling (`strings`, `flatc` with TFLite schema, or TFLite model analyzer).
  - Compute and track checksum/hash for integrity checks in CI.

### `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/movenetlightning/movenet_single_pose_lightning_ptq.tflite` (CHUNK `1310720-1572864`)

**Purpose**
- This chunk is part of a TensorFlow Lite model artifact used by Mesa Gallium `teflon` tests.
- From the filename, it is a MoveNet SinglePose Lightning **post-training-quantized (PTQ)** model.

**What is visible in this chunk**
- Data is overwhelmingly binary/high-entropy with many small signed-looking values, consistent with packed quantized tensor buffers (likely INT8/UINT8 weights/activations).
- A short structured region appears in the latter portion (many small integers/offset-like values), consistent with FlatBuffer tables (operator/tensor metadata), but not human-readable at this granularity.
- No reliable symbol names or clear textual operator labels are extractable directly from this slice.

**Dependencies / format coupling**
- Depends on TensorFlow Lite FlatBuffer schema and runtime interpretation.
- In this repo path, it is a test fixture dependency for Gallium `teflon` model/inference tests.

**Integration role**
- Serves as static model input for GPU/driver inference validation, likely checking correctness/perf/regression for the teflon path using a known network.

**Risks**
- Binary fixture is opaque in code review; accidental corruption is hard to notice without checksum/inference tests.
- PTQ models are sensitive to runtime quantization handling; backend differences can produce silent accuracy drift.
- Large blob in source tree increases repo weight and can complicate diffs/versioning.

**Study notes / next steps**
- Use `flatc` (TFLite schema) or Netron to inspect exact tensors/operators from the full file.
- Run `strings`/`xxd` only for quick metadata hints; real analysis requires FlatBuffer decoding.
- For reproducible research notes, record model hash and basic decoded metadata (input/output tensor specs, op counts) from the full artifact, not from a partial chunk.

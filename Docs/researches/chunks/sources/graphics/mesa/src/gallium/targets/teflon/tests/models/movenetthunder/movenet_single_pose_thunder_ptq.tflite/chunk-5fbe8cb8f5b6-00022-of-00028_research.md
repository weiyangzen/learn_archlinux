## CHUNK Research Notes: `movenet_single_pose_thunder_ptq.tflite` (bytes `5505024-5767168`)

### Purpose
This chunk appears to be a **raw model-data region** (most likely quantized tensor buffers such as weights/biases or packed constants), not schema/metadata tables.

### Important symbols/configuration
- No reliable operator names, tensor names, or FlatBuffer table markers were visible inside this window.
- `strings` on this chunk returns mostly short, random-looking fragments (`7HvBDv`, `2%1FK~;;`, etc.), which is consistent with binary tensor payloads.
- File-level strings (outside this chunk) still confirm model-level metadata exists: `serving_default`, `output_0`, `min_runtime_version`.

### Data characteristics observed
- Chunk size is `262,144` bytes (256 KiB), within a `7,126,768`-byte `.tflite` file.
- Start/end hexdumps show dense byte values with many near-zero signed-int8-like values, consistent with PTQ-style packed parameters.
- No clear textual boundary markers at chunk edges, suggesting this is mid-buffer, not a section transition.

### Dependencies
- Consumed by TFLite/FlatBuffer readers in the test stack (Mesa Gallium `teflon` target tests).
- Indirectly depends on runtime support for quantized ops and the model’s recorded `min_runtime_version`.

### Integration role
- Acts as immutable test asset data for MoveNet Thunder PTQ inference validation in the teflon test pipeline.
- Likely contributes to deterministic regression checks (accuracy/output shape/runtime behavior), not executable logic.

### Risks
- High corruption sensitivity: single-byte changes can silently alter inference outputs.
- Hard to diff/review manually; random-looking ASCII can be misleading.
- Version/runtime mismatches for quantized kernels may fail at load or produce drift.

### Study notes
- For structural analysis, decode with a TFLite FlatBuffer tool (`flatc`/Netron/Python TFLite parser) and map this offset range to concrete tensor indices.
- Keep this file handled as binary in VCS/review tooling; avoid text-oriented transforms.

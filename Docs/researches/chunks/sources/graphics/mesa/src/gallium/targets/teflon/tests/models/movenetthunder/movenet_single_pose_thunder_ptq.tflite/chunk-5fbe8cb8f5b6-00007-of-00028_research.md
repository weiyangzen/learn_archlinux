### CHUNK `chunk-5fbe8cb8f5b6-00007-of-00028`  
File: `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/movenetthunder/movenet_single_pose_thunder_ptq.tflite`  
Byte range: `1572864-1835008`

**Purpose**
- This chunk is a mid/late segment of a `.tflite` model binary.
- From path/name (`movenet_single_pose_thunder_ptq`), it is very likely part of a **post-training-quantized MoveNet Thunder single-pose model** used as a test asset (inference workload) for Mesa Gallium `teflon` tests.

**Important Symbols / Configuration Observed**
- No reliable human-readable op names or metadata are visible in this slice.
- The data is dominated by dense non-text bytes, consistent with **tensor buffer payloads** (likely quantized parameters/packed constants), not graph-structure text.
- This chunk alone does not expose schema version, operator list, tensor shapes, or quantization scales/zero-points directly.

**Dependencies**
- Requires a TensorFlow Lite-compatible runtime to interpret (e.g., TFLite interpreter/delegate path in the test stack).
- Integration depends on whatever `teflon` test harness loads this model artifact from `tests/models/...`.

**Integration Role**
- Acts as static model input for graphics/ML pipeline tests (likely delegate/execution validation rather than model-development source).
- Because this is under `tests/models`, it is probably a reproducible fixture used across CI/test runs.

**Risks**
- Opaque binary: hard to review changes by diff; accidental corruption is easy to miss.
- Large binary test assets can increase repo/CI I/O cost.
- Cross-backend determinism risk: quantized models can show small output variance across delegates/hardware.
- Provenance/licensing/version tracking is not visible in this chunk; should be validated externally.

**Study Notes**
- Treat this chunk as **data**, not logic.
- For meaningful inspection: run TFLite model analyzer / FlatBuffer schema tools / Netron on the full file.
- Capture and track file hash + model metadata (input/output tensors, op set, quantization params) in adjacent documentation to make future diffs auditable.

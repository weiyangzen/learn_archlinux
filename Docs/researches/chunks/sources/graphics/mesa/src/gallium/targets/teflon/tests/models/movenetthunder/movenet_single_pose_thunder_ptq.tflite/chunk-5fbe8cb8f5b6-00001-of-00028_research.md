## CHUNK Notes — `movenet_single_pose_thunder_ptq.tflite` (bytes `0-262144`)

**Purpose**
- Binary TensorFlow Lite model artifact for MoveNet SinglePose Thunder (post-training quantized), used as test input/model asset rather than editable source code.

**Important symbols / configuration visible in this chunk**
- FlatBuffer/TFLite magic header: `TFL3`.
- Signature-related strings: `serving_default`.
- Tensor names: `input`, `output_0`.
- Runtime metadata key: `min_runtime_version`.
- Visible version string: `2.2.0` (likely tied to runtime/converter compatibility metadata).
- Filename includes `ptq`, consistent with quantized model packaging.

**Dependencies**
- Requires TensorFlow Lite/FlatBuffer-compatible interpreter runtime.
- Requires runtime meeting the encoded minimum runtime metadata (`min_runtime_version` appears present).
- Consumed by surrounding test harness in Mesa/Gallium teflon test tree.

**Integration role**
- Acts as a fixed model fixture in `tests/models/...` for inference-path or backend validation.
- Not compiled from repo source during build; loaded as a prebuilt binary asset by test code.

**Risks**
- Opaque binary blob: hard to review for semantic changes without dedicated model-inspection tools.
- Corruption/truncation risk is high-impact and not human-detectable from raw bytes.
- Runtime/version mismatch risk if TFLite runtime is older than required metadata.
- Large binary diffs are noisy; accidental replacement is easy to miss in standard code review.

**Study notes**
- This chunk is dominated by quantized weights/constants and FlatBuffer tables; meaningful graph/operator details need tooling (`flatc`/Netron/TFLite schema parsers).
- For deeper analysis, extract:
  - operator list and op versions,
  - tensor shapes/types for `input`/`output_0`,
  - quantization params (scale/zero-point) per tensor.

## CHUNK: `movenet_single_pose_lightning_ptq.tflite` (bytes `786432-1048576`)

- **Purpose (from this chunk):** This 256 KiB slice is model payload data inside a TFLite FlatBuffer, not human-readable source. The byte pattern is consistent with quantized tensor buffers (likely weights/activations tables) for the MoveNet Lightning PTQ test model.
- **Important symbols/configuration visible here:** No reliable symbolic names, op names, tensor names, or explicit config fields are visible in this range. `strings -n 8` on this chunk produced no stable textual identifiers.
- **Data characteristics observed:**
  - Chunk starts at `0x000C0000` with bytes like `2d f5 76 00 e0 ea...`.
  - Boundary at `0x00100000` continues dense non-text numeric data.
  - All 256 byte values appear; high density around low-magnitude / extreme byte values (e.g., `0x00`, `0xFF`, small integers), which is typical for int8/PTQ artifacts.
- **Dependencies:** Runtime handling depends on TFLite model loading and quantized kernel support in the Gallium/Teflon test path (interpreter/delegate support for quantized ops).
- **Integration role:** This file is a fixed test artifact under Mesa’s Teflon model tests, used to validate inference/graph execution behavior against a known pose model.
- **Risks:**
  - Binary-only chunk is hard to review; corruption/regression is not obvious in code review.
  - Any byte-level change can alter model behavior significantly.
  - If backend quantized op coverage changes, this model may fail or silently fall back in tests.
- **Study notes:**
  - For meaningful semantics, inspect the full `.tflite` with FlatBuffer/TFLite tooling (`flatc`, Netron, `tflite_model_analyzer`), not chunk text dumps.
  - Track artifact integrity with checksum/version pinning in CI.
  - Correlate this model with test expectations (input shape/output tensor checks) in the surrounding Teflon test harness.

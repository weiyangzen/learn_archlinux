## `yolox_nano_full_integer_quant.tflite` (chunk `3ba72b801b2b-00027-of-00028`)

- **Purpose**
  - Binary model asset for YOLOX-Nano full-integer quantized inference in Mesa Gallium `teflon` tests (inferred from path/filename).

- **Important symbols/config observed in this chunk**
  - This slice is **pure binary payload** (no readable op names, tensor names, or FlatBuffer schema text).
  - Strongly repetitive structured values appear: long runs of `0x00` plus repeating small integer blocks (`0..0x19`) and byte values around `0x35..0x4B` (`'5'..'K'`).
  - Pattern looks like serialized dense tables/weights or index maps, not source-level symbols.

- **Dependencies**
  - Consumed by TensorFlow Lite-compatible loader/runtime in tests.
  - Coupled to whatever `teflon` test harness expects for model input/output shapes and quantization behavior.

- **Integration role**
  - Serves as a fixed test artifact for backend validation/regression (functional correctness and possibly performance/compatibility of integer quantized execution paths).

- **Risks**
  - Binary opacity: hard to review semantically in diffs.
  - Corruption risk: single-byte changes can break model parsing or silently degrade outputs.
  - Large static artifact increases repo/test footprint and can complicate reproducibility if model provenance is not documented elsewhere.

- **Study notes**
  - For actionable inspection, use FlatBuffer/TFLite tooling (`flatc`/Netron/TFLite metadata dump) on the full file to extract:
    - operator graph,
    - tensor quant scales/zero-points,
    - input/output signatures.
  - This chunk alone is insufficient to identify exact layer semantics; treat as payload-only evidence.

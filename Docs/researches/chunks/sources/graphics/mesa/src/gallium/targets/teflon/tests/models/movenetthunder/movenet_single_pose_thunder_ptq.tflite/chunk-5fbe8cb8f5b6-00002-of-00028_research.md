### CHUNK `chunk-5fbe8cb8f5b6-00002-of-00028`  
**File:** `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/movenetthunder/movenet_single_pose_thunder_ptq.tflite`  
**Byte range:** `262144-524288` (mid-file slice)

- **Purpose (inferred):** This chunk is part of a packaged TensorFlow Lite model artifact (`MoveNet Thunder`, post-training quantized). The content is binary and appears to be mostly tensor payload/serialized FlatBuffer sections rather than human-readable metadata.
- **Important symbols/configuration visible in chunk:** No reliable plain-text symbols, op names, tensor names, or quantization scales are readable in this slice. It is not safe to claim layer-level details from this segment alone.
- **Dependencies:** Consumed by TFLite-compatible runtime/test harnesses in Mesa Gallium `teflon` target tests; depends on FlatBuffer/TFLite model parsing and quantized kernel support in the execution path.
- **Integration role:** Serves as a fixed model fixture for inference/validation tests. In this repository location, it likely validates teflon path behavior with a real-world PTQ pose model.
- **Risks:**
  - Binary assets are opaque in code review and easy to corrupt silently.
  - Partial-byte edits are dangerous; integrity must be checked with model loading/inference tests.
  - PTQ model behavior can shift with backend/kernel changes even when file is unchanged.
  - Large binary fixtures can increase repo weight and clone/test overhead.
- **Study notes / next verification steps:**
  - Use `strings`, `flatc --raw-binary`, or Netron/TFLite analyzer on full file to extract actual ops/tensors/quant params.
  - Record checksum (e.g., SHA256) for fixture integrity tracking.
  - Confirm test harness expectations (input shape/type, output tensor mapping) from surrounding test code rather than this binary chunk.

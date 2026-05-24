## Chunk `chunk-e95b43ff8261-00002-of-00014`
**Source:** `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/mobilenetv2/mobilenet_v2_tflite_1_0_224_quantized_v1.tflite`  
**Range:** bytes `262144-524288` (middle of file)

- **Purpose (inferred from path/name):** Model payload data for a quantized TFLite MobileNetV2 (`1.0`, input `224x224`) used by Gallium/Teflon test assets.
- **What this chunk appears to contain:** High-entropy binary blob with long non-text sequences, consistent with packed tensor buffers (weights/activations tables), not source code.
- **Important symbols/configuration visible in this slice:**  
  - No readable FlatBuffer schema fields, op names, or tensor metadata in this chunk (expected for a mid-file partial view).  
  - A few little-endian-looking integer fragments and heavy byte repetition regions suggest internal block/table boundaries and quantized numeric storage.
- **Dependencies:** Consumer code must use a TensorFlow Lite/FlatBuffer-compatible loader in the Mesa test pipeline; this asset is data-only and depends on external runtime/parser logic.
- **Integration role:** Likely loaded by Teflon test binaries to validate inference correctness/performance on driver/back-end paths using a fixed, known quantized model.
- **Risks:**  
  - Any byte-level corruption in this region can silently alter model outputs or make the file unparsable.  
  - Because metadata is not visible here, this chunk alone cannot verify tensor shapes, quantization scales/zero points, or op graph integrity.
- **Study notes / next checks:**  
  - Inspect chunk `0` (file start) for FlatBuffer header/root table and human-readable metadata.  
  - Run a TFLite model inspector (`flatc`/TFLite Python interpreter) on the full file to extract operator list, tensor quant params, and input/output specs.  
  - Add hash/integrity checks in tests to detect accidental asset drift.

### CHUNK: `yolox_nano_full_integer_quant.tflite` (bytes `524288-786432`)

- **Purpose (from observed content):** This chunk is binary FlatBuffer payload, not source text. The byte pattern is consistent with packed model data (likely tensor buffers/quantized parameters) rather than metadata or code.
- **Important symbols/configuration visible here:** No stable ASCII symbols, op names, or readable config keys are present in this slice. From filename only, this model is a YOLOX-nano fully integer-quantized TFLite artifact.
- **Dependencies:** Interpreted through the TensorFlow Lite FlatBuffer schema and consumed by a TFLite-compatible runtime/interpreter (and likely by the `teflon` test harness under Mesa Gallium tests).
- **Integration role:** Serves as a test model asset in `targets/teflon/tests/models/yolox/`, likely used to validate inference correctness/perf/compatibility of the teflon path with int-quantized object detection models.
- **Risks in this chunk context:** Binary corruption is hard to review manually; any single-byte change can silently break graph parsing or degrade detections. Quantization-specific risk includes mismatched scales/zero-points against runtime kernels.
- **Study notes:**  
  - This chunk should be inspected with a FlatBuffer-aware tool (`flatc` + TFLite schema, Netron, or `tflite_model_analyzer`) rather than text diff.  
  - Map buffer/tensor offset tables from the model header to determine exactly which tensors live in this byte range.  
  - For regression checks, rely on model hash + inference golden outputs, not visual byte inspection.

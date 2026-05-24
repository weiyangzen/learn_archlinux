## CHUNK Research Note — `efficientdet_tflite_lite0_int8_v1.tflite` (bytes `2621440-2883584`)

**Purpose**
- This file is a TensorFlow Lite model asset used by Mesa Gallium `teflon` target tests for EfficientDet int8 inference.
- The inspected chunk is a mid-file 256 KiB slice and appears to be model payload data (likely tensor buffers), not human-readable graph metadata.

**Important symbols / configuration observed**
- File-level markers confirmed:
  - `TFL3` flatbuffer signature at byte offset `4`.
  - `min_runtime_version` at offset `96` with value `1.14.0`.
  - `tfl.dequantize` at offset `3754216`.
  - `tfl.quantize` at offset `3810076`.
  - `TFLite_Detection_PostProcess` at offset `4560964`.
- This chunk (`2621440-2883584`) is before the known quantize/dequantize and postprocess symbol offsets, reinforcing that this region is mostly raw numeric data.

**Dependencies**
- Requires TensorFlow Lite flatbuffer-compatible runtime/interpreter.
- Requires support for detection postprocess custom op (`TFLite_Detection_PostProcess`) in the execution path used by tests.
- Depends on quantization-capable execution because the model is int8-oriented and includes quantize/dequantize ops.

**Integration role**
- Acts as a static test fixture in `gallium/targets/teflon/tests/models/efficientdet/`.
- Used to validate that the teflon path can load and execute a realistic object-detection model, including quantized flow and detection postprocessing.

**Risks**
- Binary blob is opaque in code review; behavior changes are hard to audit without dedicated model tooling.
- Runtime compatibility risk if test environment TFLite support is older than required (`min_runtime_version=1.14.0`) or lacks the postprocess op.
- Large asset size (~4.56 MB) increases repo/storage/test artifact footprint.

**Study notes**
- To map this chunk to exact tensors/buffers, decode the flatbuffer with TFLite schema tools (`flatc`, Netron, or TFLite model analyzer) and correlate buffer indices to byte ranges.
- For regression tracking, keep checksum/hash and source provenance of the model in adjacent test docs/scripts.


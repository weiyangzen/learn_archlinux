## `026.tflite` (chunk `...00005-of-00005`) research notes

### Purpose
This tail chunk appears to be the end of a TensorFlow Lite FlatBuffer model (`TOCO Converted.` marker present), containing both packed tensor data and late-file metadata/table records for MobileNetV1 layers.

### Important symbols / configuration seen
- Model/layer identifiers:
  - `MobilenetV1/MobilenetV1/Conv2d_13_pointwise/Relu6`
  - `MobilenetV1/MobilenetV1/Conv2d_13_pointwise/Conv2D_Fold_bias`
  - `MobilenetV1/MobilenetV1/Conv2d_13_pointwise/weights_quant/FakeQuantWithMinMaxVars`
  - `MobilenetV1/MobilenetV1/Conv2d_13_depthwise/Relu6`
- Conversion signature:
  - `TOCO Converted.` (legacy TFLite conversion pipeline marker)
- Binary structure hints:
  - Repeating little-endian scalar blocks and table-like offsets consistent with FlatBuffer object metadata and quantized parameter blobs.

### Dependencies / format implications
- Depends on TensorFlow Lite runtime FlatBuffer schema compatibility.
- Indicates quantized model components (`weights_quant`, `FakeQuantWithMinMaxVars`), so inference correctness depends on matching quantization handling in the runtime/delegate path.
- Naming suggests fused or folded bias/activation paths (`Conv2D_Fold_bias`, `Relu6`) used by graph execution/planner.

### Integration role
- Likely one test asset in Mesa Gallium `teflon` model tests, used to validate NN inference path(s) against a known MobileNetV1 quantized artifact.
- This final chunk likely contains critical terminal metadata required for model loading (operator/tensor names, offsets, and possibly buffer descriptors), not just raw weights.

### Risks / caveats
- Chunk is partial and binary-heavy; full operator graph, tensor shapes, and quant scales/zero-points are not fully recoverable from this excerpt alone.
- Any parser/runtime mismatch with older TOCO-generated FlatBuffer layouts can cause load/runtime failures.
- Corruption risk is highest near file end for FlatBuffer tables; this chunk includes end-region metadata, so truncation here would be especially damaging.

### Study notes
- For precise analysis, run a FlatBuffer/TFLite inspector (`flatc` with TFLite schema or Netron) on the full file to extract:
  - subgraph operator list,
  - tensor shapes/types,
  - quantization scales/zero-points,
  - buffer index mapping for the listed `Conv2d_13_*` nodes.
- Compare these extracted fields with teflon test expectations to confirm which layer outputs are asserted in the test harness.

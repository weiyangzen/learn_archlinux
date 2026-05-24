**CHUNK Notes — `fully_connected.tflite` bytes `6291456–6553600`**
File: [fully_connected.tflite](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/targets/teflon/tests/fully_connected.tflite)

- **Purpose (chunk-level):** This region is binary numeric payload, not metadata/text. It is very likely model tensor data (quantized weights/activations) for the fully-connected test model.
- **Evidence from bytes:** Start/end of chunk (`0x600000` to `0x63FFFF`) are dense byte values with no readable structure; distribution spans all 0–255 and is heavy near extremes (`0/255`), which is consistent with signed int8-style quantized storage.
- **Important symbols/config (file-level, not this chunk):** File header is valid TFLite (`TFL3`). Extracted strings include `serving_default`, `PartitionedCall:01`, `image_bchw_bgr`, `flatten/Reshape;onnx_tf_prefix_pre_feat_Reshape`, `MLIR Converted.`, and `MatMul`.
- **Dependencies:** Requires TensorFlow Lite FlatBuffer consumers in the test stack; this binary is data-coupled to whatever loader/interpreter Mesa’s `teflon` tests use.
- **Integration role:** Path indicates it is a golden model asset for `gallium/targets/teflon/tests` (specifically fully-connected behavior). This chunk is part of the bulk tensor body that the test executes, not human-maintained logic.
- **Risks:** Opaque binary makes review/diffing hard; accidental replacement/corruption is difficult to detect by eye; any quantization/layout mismatch in loader code can silently invalidate test meaning.
- **Study notes:** To deepen analysis, decode full FlatBuffer graph/tensors (e.g., with TFLite schema tools) and map this offset range to specific tensor buffers, then cross-check against the `MatMul`/reshape pipeline names.

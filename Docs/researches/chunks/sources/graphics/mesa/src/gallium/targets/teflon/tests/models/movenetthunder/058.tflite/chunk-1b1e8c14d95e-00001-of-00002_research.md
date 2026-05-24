## `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/movenetthunder/058.tflite` (chunk `0-262144`)

### Purpose
- This chunk is the start of a TensorFlow Lite FlatBuffer model file (`TFL3` magic present), likely a MoveNet Thunder test asset used by Mesa’s `teflon` target tests.
- Most of the chunk is non-text binary data, consistent with embedded tensor weights/quantization buffers.

### Important Symbols / Configuration Seen
- FlatBuffer/TFLite indicators:
  - `TFL3`
  - `serving_default` (signature key)
- Observed graph/node names include MobileNet/CenterNet-style layers, e.g.:
  - `center_net_mobile_net_v2fpn_feature_extractor/.../block_14_expand_relu/Relu6`
  - `.../block_14_expand/Conv2D`
  - `.../block_16_depthwise/depthwise`
  - `.../FusedBatchNormV3`
- These strings strongly indicate a converted TF graph with Conv/DepthwiseConv/BN/ReLU6 patterns.

### Dependencies
- Requires a TFLite-compatible loader/runtime to interpret (FlatBuffer schema + TFLite op kernels).
- For this repository context, likely consumed by teflon test harness code that loads `.tflite` artifacts.

### Integration Role
- Acts as a binary fixture/model input for graphics/ML inference testing under `gallium/targets/teflon/tests`.
- Validates backend behavior on a real model topology (not synthetic unit tensors).

### Risks
- Binary asset opacity: hard to review changes without dedicated tooling.
- Potential compatibility issues if op versions/quantization params don’t match runtime support.
- Repo bloat and LFS/provenance concerns are possible for large model files.

### Study Notes
- This is only a partial binary view; operator tables, IO shapes, and full metadata are not reliably derivable from raw bytes alone.
- Next step: run TFLite/FlatBuffer inspection (`flatc`, `tflite_model_analyzer`, Netron) to extract:
  - input/output tensor specs,
  - op list + op versions,
  - quantization parameters,
  - signature defs and subgraph boundaries.

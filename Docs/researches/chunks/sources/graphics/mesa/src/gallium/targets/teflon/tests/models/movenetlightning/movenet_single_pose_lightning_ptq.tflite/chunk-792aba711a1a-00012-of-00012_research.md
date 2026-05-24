### Chunk `chunk-792aba711a1a-00012-of-00012` (tail of `movenet_single_pose_lightning_ptq.tflite`)

**Purpose**
- This chunk is the end-region of a TensorFlow Lite FlatBuffer model artifact for MoveNet SinglePose Lightning (PTQ/quantized).
- It mainly exposes embedded tensor/operator names and constant buffers (weights/scales/zero-points), not readable source logic.

**Important symbols/configuration seen**
- Backbone/feature blocks:
  - `.../block_1_project/Conv2D`
  - `.../block_1_depthwise/depthwise`
  - `.../block_1_expand/Conv2D`
  - `.../expanded_conv_project/Conv2D`
  - `.../expanded_conv_depthwise/depthwise`
  - `.../model/Conv1/Conv2D`
- Fused normalization nodes (serialized naming from TF graph):
  - `.../FusedBatchNormV3` variants (`block_1_*`, `expanded_conv_*`, `bn_Conv1`)
- Utility/postprocess-ish tensors/ops:
  - `Reshape_*`, `ExpandDims_*`, `ArgMax/dimension`, `floordiv/y`, `stack_2`
  - `up_sampling2d*/mul`
  - `sub_1/y`, `truediv_1`, `truediv_1/y`
- Signature/input marker:
  - `serving_default_input:0`

**Dependencies**
- Requires a TFLite-compatible runtime/interpreter and kernels for Conv2D, DepthwiseConv2D, elementwise ops, reshape/expanddims, argmax, etc.
- In repo context (`mesa/.../teflon/tests/models`), this is a test model dependency for graphics/ML-path validation rather than editable program code.

**Integration role**
- Acts as a fixed binary test fixture for inference execution/compatibility tests in the Gallium/Teflon target path.
- Naming indicates MobileNetV2-FPN style feature extractor integrated with keypoint regression heads.

**Risks**
- Manual edits are high-risk: FlatBuffer corruption or quantization metadata mismatch can silently break inference.
- Operator/runtime compatibility risk if backend lacks support for specific op versions or quantized kernels.
- Graph names include TF-era nodes (`FusedBatchNormV3`) that are usually folded; backend assumptions about folding may cause discrepancies.

**Study notes**
- To inspect safely, use tooling (`netron`, `flatc`, `tflite_model_analyzer`) instead of raw hex/binary chunks.
- For reproducibility checks, record model hash + TFLite schema/runtime version used by the test harness.
- If debugging backend failures, map failing op index back to these serialized node names to localize kernel issues quickly.

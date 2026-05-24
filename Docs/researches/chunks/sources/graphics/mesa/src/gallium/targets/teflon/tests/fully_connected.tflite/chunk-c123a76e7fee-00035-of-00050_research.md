## CHUNK Notes: `fully_connected.tflite` (binary slice `8912896-9175040`)

### Purpose
- This chunk is raw binary data from a TensorFlow Lite model file, not source code text.
- At repository level, `fully_connected.tflite` is a **template test model asset** used by TEFLON test code, then patched at runtime to generate parameterized fully-connected test models.

### Important symbols / configuration observed
- The chunk itself is mostly non-decodable bytes (expected for FlatBuffer/model weights).
- Extractable embedded strings from the file include:
  - `serving_default`
  - `PartitionedCall:01`
  - `image_bchw_bgr`
  - `MLIR Converted.`
  - `MatMul`
  - `flatten/Reshape;onnx_tf_prefix_pre_feat_Reshape`
- These indicate converted graph metadata/nodes, but this chunk does not expose schema fields in a human-readable way.

### Dependencies and consumers
- Loaded directly by:
  - [test_executor.cpp](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/targets/teflon/test_executor.cpp:347) via `read_model("fully_connected.tflite", model);`
- Then patched by:
  - [test_executor.cpp](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/targets/teflon/test_executor.cpp:277) `patch_fully_connected(...)`
  - Adjusts tensor shapes/types and rewrites bias/weight buffers before repacking.
- Used by test harness:
  - [test_teflon.cpp](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/targets/teflon/test_teflon.cpp:341) `test_fully_connected(...)`
  - Supports model cache behavior via runtime options and filesystem cache path.

### Integration role
- Acts as a baseline `.tflite` skeleton for fully-connected op tests.
- Runtime generation flow:
  1. Read template model.
  2. Patch FC op/tensors/buffers with requested `input_size`, `output_channels`, signedness.
  3. Repack to FlatBuffer and execute in TEFLON tests.

### Risks
- Binary asset is opaque in code review; corruption is hard to detect without runtime validation.
- Tight coupling to expected operator/tensor layout (`operation_index = 0`); upstream model-structure changes can silently break patch logic.
- Large asset (~12.8 MB) increases repo/test-data footprint.

### Study notes
- For deeper inspection, decode with TFLite schema tooling (e.g., `flatc --json` + schema in this tree) rather than reading byte chunks.
- Most meaningful behavior is in patch/generation code, not in this binary window.

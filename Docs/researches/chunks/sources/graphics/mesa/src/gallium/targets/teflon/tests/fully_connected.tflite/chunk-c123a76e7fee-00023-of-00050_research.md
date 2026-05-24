### `sources/graphics/mesa/src/gallium/targets/teflon/tests/fully_connected.tflite` (chunk `chunk-c123a76e7fee-00023-of-00050`)

**Purpose**
- Binary TensorFlow Lite model fixture used as a template for fully connected layer testing in Mesa Gallium’s `teflon` target.
- This chunk is raw FlatBuffer bytes (not source text), so analysis is constrained to metadata and call-site behavior.

**Important symbols / configuration visible from this chunk + file context**
- FlatBuffer/TFLite magic confirmed: `TFL3` header (`xxd` shows bytes `54 46 4c 33`).
- Embedded strings indicate conversion/provenance and graph naming:
  - `MLIR Converted.`
  - `MatMul`
  - `flatten/Reshape;onnx_tf_prefix_pre_feat_Reshape`
  - `serving_default`, `PartitionedCall:01`, `image_bchw_bgr`
- In integration code, this file is loaded by `read_model("fully_connected.tflite", model);` in `fully_connected_generate_model(...)`, then patched (tensor shapes/types, weights, bias).

**Dependencies**
- Runtime dependency on TFLite FlatBuffer schema compatibility and Mesa test loader.
- Tooling dependency for deeper inspection/regeneration: `flatc` + `tflite_schema.fbs` (seen in nearby test tooling).
- Execution path depends on test delegate loading (`TEFLON_TEST_DELEGATE`) once model is run through interpreter paths.

**Integration role**
- Acts as a stable base model artifact; `test_executor.cpp` mutates it via `patch_fully_connected(...)` to parameterize:
  - input size
  - output channels
  - signedness (`INT8`/`UINT8`)
  - regenerated random weight/bias buffers
- This makes the binary fixture central to FC model-generation tests without constructing FC graphs from scratch in C++.

**Risks**
- Opaque binary fixture: difficult to review diffs semantically in code review.
- Potential fragility if TFLite schema/operator-version expectations change; loader/patch offsets may break silently or late.
- Embedded naming hints (`onnx_tf_prefix...`, `image_bchw_bgr`) suggest the template may originate from a broader graph than minimal FC, increasing accidental complexity.
- Randomized patching of weights/bias can reduce reproducibility unless seeds/inputs are controlled elsewhere.

**Study notes**
- Treat as “data fixture,” not hand-maintained logic.
- For future research, use `flatc --json ... tflite_schema.fbs` to inspect operator codes/subgraphs/tensors and confirm minimality.
- Cross-reference:
  - `test_executor.cpp` FC generation path around lines 340–359.
  - `patch_fully_connected(...)` tensor/buffer mutation logic around lines 301–337.

## CHUNK Research Notes — `sources/graphics/mesa/src/gallium/targets/teflon/tests/fully_connected.tflite` (bytes `9961472-10223616`)

### Purpose
- Binary TensorFlow Lite model fixture used by Mesa Gallium `teflon` target tests for a fully-connected-style inference path.
- This chunk is a **partial binary slice**; it is not human-readable source and appears to be mostly tensor payload/flatbuffer data.

### Important Symbols / Configuration Observed
- File signature marker: `TFL3` (TFLite FlatBuffer container).
- Embedded model/signature strings found in file:
  - `serving_default`
  - `PartitionedCall:01`
  - `image_bchw_bgr`
  - `MatMul`
  - `flatten/Reshape;onnx_tf_prefix_pre_feat_Reshape`
  - `MLIR Converted.`
- Interpretation from visible strings only:
  - Model likely includes reshape + matmul path (common lowering for fully connected).
  - Input naming suggests BCHW layout with BGR channel ordering.

### Dependencies
- Depends on TensorFlow Lite FlatBuffer schema/runtime compatibility (`TFL3` container parsing).
- Depends on Mesa `gallium/targets/teflon/tests` test harness loading this exact binary fixture.
- Conversion provenance hints at ONNX→TF/TFLite pipeline (`onnx_tf_prefix...`, `MLIR Converted.`).

### Integration Role
- Acts as a fixed, versioned test artifact to validate teflon backend behavior on FC-like graph topology.
- Provides deterministic operator graph + baked weights for regression testing (not generated at runtime).

### Risks
- Opaque binary blob: hard to review/diff; silent fixture drift is possible.
- Converter/toolchain drift risk: regenerated model may change operator decomposition or numerics.
- Layout mismatch risk (`image_bchw_bgr`) if test assumptions differ from runtime preprocessing.
- Parser/runtime attack surface consideration: malformed `.tflite` fixtures can crash/backdoor test paths if not validated.

### Study Notes
- For deeper inspection, decode with TFLite schema tools (FlatBuffer introspection) rather than raw bytes.
- Verify operator list and tensor shapes explicitly (confirm whether `FULLY_CONNECTED` is present or lowered to `MatMul`).
- Check this chunk region for high-entropy tensor buffers vs. metadata offsets to map where weights reside.


## CHUNK Research Notes — `movenet_single_pose_thunder_ptq.tflite` (chunk `00027/00028`)

### What this chunk is
This is a late-file binary slice of a TFLite FlatBuffer model asset used in Mesa Gallium `teflon` tests.  
The chunk is dominated by serialized tensor data (weights/constants) plus embedded tensor/op names.

### Important observed symbols/configuration
Visible graph/tensor names strongly indicate the MoveNet Thunder backbone path:
- `center_net_mobile_net_v2fpn_feature_extractor/...`
- Repeated block families: `block_13` down through `block_4`
- Op/tensor labels include:
  - `Conv2D`
  - `depthwise/depthwise`
  - `FusedBatchNormV3`
  - `BiasAdd`
- Example linkage-like strings in this chunk:
  - `block_11_project_BN/FusedBatchNormV3; .../block_12_project/Conv2D; .../block_11_project/Conv2D`
  - `block_11_depthwise_BN/FusedBatchNormV3; .../block_11_depthwise/depthwise; .../block_13_depthwise/depthwise`
- Extra head tensors visible:
  - `conv2d_1/Conv2D`, `conv2d_1/BiasAdd`, `conv2d_2/Conv2D`, `conv2d_2/BiasAdd`

### Dependencies and integration role
- Depends on TFLite FlatBuffer format and TFLite op semantics.
- Serves as a fixed test model artifact for `mesa/src/gallium/targets/teflon/tests/models/...`.
- Likely loaded by teflon test harness to validate inference/operator support across Conv2D + depthwise + BN-heavy paths.

### Risks / cautions
- Binary-only artifact: any text-mode edit or newline conversion will corrupt the model.
- This is a partial chunk; full tensor metadata/quantization params are not reliably derivable from this slice alone.
- Runtime compatibility risk if backend lacks exact support for represented fused/quantized variants.

### Study notes
- For actionable reverse-engineering, inspect full file via Netron or FlatBuffer tooling (`flatc` + TFLite schema).
- Use `strings`/structured dump to map tensor names to operator indices and buffer IDs.
- Treat as immutable test fixture unless regenerating the model end-to-end from source/export pipeline.

### CHUNK `chunk-5fbe8cb8f5b6-00026-of-00028`  
**Source:** `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/movenetthunder/movenet_single_pose_thunder_ptq.tflite`  
**Byte range:** `6553600-6815744`

- **Purpose (in this partial view):** This chunk is binary tensor/metadata payload from a TFLite model asset (`MoveNet SinglePose Thunder PTQ`) used under Mesa Gallium `teflon` test models.
- **Important symbols seen in cleartext:**  
  - `center_net_mobile_net_v2fpn_feature_extractor/model_1/model/block_15_depthwise_BN/FusedBatchNormV3`  
  - `.../block_15_depthwise/depthwise`  
  - `.../block_15_expand_BN/FusedBatchNormV3`  
  - `.../block_15_expand/Conv2D`  
  - `.../block_14_project_BN/FusedBatchNormV3`  
  - `.../block_14_project/Conv2D`  
  - `.../block_14_depthwise_BN/FusedBatchNormV3`  
  - `.../block_14_depthwise/depthwise`  
  - `.../block_14_expand_BN/FusedBatchNormV3`  
  - `.../block_14_expand/Conv2D`  
  - `.../block_13_project_BN/FusedBatchNormV3`, `.../block_13_depthwise_BN/FusedBatchNormV3`, `.../block_13_expand_BN/FusedBatchNormV3`  
  - `.../block_12_project_BN/FusedBatchNormV3`, `.../block_12_depthwise_BN/FusedBatchNormV3`, `.../block_12_expand_BN/FusedBatchNormV3`
- **Configuration/structure signals:** Naming strongly matches MobileNetV2-style inverted residual blocks (`expand -> depthwise -> project`) in the CenterNet/MobileNetV2-FPN feature extractor path; many raw numeric blobs are likely constant tensor buffers for these layers.
- **Dependencies:** Requires TFLite FlatBuffer runtime/schema interpretation; this model is a test dependency for graphics/compute inference validation in Mesa’s `teflon` target.
- **Integration role:** Serves as a fixed inference fixture in repository tests (not source code logic), likely used to validate backend correctness/perf on a realistic pose-estimation network.
- **Risks / caveats from this chunk:**
  - Binary-only chunk is not human-reviewable; diff/debug is opaque.
  - Exact tensor dtypes/scales/zero-points cannot be confirmed from this slice alone.
  - Asset corruption or schema/runtime mismatch would be hard to diagnose without FlatBuffer tooling.
- **Study notes (next useful inspection):**
  - Open with Netron or `flatc` + TFLite schema to confirm operator graph, tensor dtypes, and quantization params.
  - Cross-check whether PTQ tensors are int8/per-channel quantized despite retained TF-origin names like `FusedBatchNormV3`.
  - Map these block names to operator indices to understand backend coverage for depthwise and pointwise conv paths.

## CHUNK: `movenet_single_pose_lightning_ptq.tflite` (bytes `2359296-2621440`)

### Purpose (in this chunk)
This region is primarily late-file FlatBuffer content for a quantized MoveNet Lightning TFLite model: large packed weight/bias tensors plus operator/tensor metadata strings for the final backbone stages and pose heads.

### Important symbols / configuration observed
- Model/tool marker: `MLIR Converted.`
- Signature/output-style names: `StatefulPartitionedCall:0`, `StatefulPartitionedCall:01`
- Pose heads:
  - `kpt_heatmap_0/...`
  - `kpt_regress_0/...`
  - `kpt_offset_0/...`
- Backbone naming indicates MobileNetV2+FPN style extractor:
  - `center_net_mobile_net_v2fpn_feature_extractor/model_1/...`
  - blocks `block_10` through `block_16` and related `expand/depthwise/project` ops
- Repeated quantization/postprocess ops:
  - `tfl.quantize*`, `tfl.dequantize*`, `Cast_*`, `ArgMax*`, `GatherNd*`, `Reshape_*`, `Sigmoid*`, `truediv`, `sub`, `mul`, `add`
- Resize/FPN indicators:
  - `up_sampling2d*/resize/ResizeBilinear`
- Heavy numeric blobs are consistent with per-layer weights/biases (conv/depthwise kernels).

### Dependencies implied
- TensorFlow Lite FlatBuffer runtime
- Builtin TFLite kernels for:
  - `CONV_2D`, `DEPTHWISE_CONV_2D`, `ADD`, `RELU6`/`RELU`, `RESIZE_BILINEAR`, `SIGMOID`
  - tensor transforms/indexing (`RESHAPE`, `GATHER_ND`, `ARG_MAX`, `CAST`)
  - quantize/dequantize path support

### Integration role
In this repository context (`gallium/targets/teflon/tests/models`), this file is a test asset used to validate backend/operator correctness and quantized inference behavior, not editable source code.

### Risks / caveats
- Opaque binary: difficult to review semantically in diff form.
- Operator coverage risk for backend implementations (especially mixed quantize/dequantize + indexing ops).
- Accuracy/perf sensitivity if quantization params or tensor ordering are mishandled.
- Output interpretation risk due to many similarly named intermediate tensors.

### Study notes
- Use Netron or `flatc`/TFLite Model Analyzer to recover full graph, tensor shapes, and quant params.
- Build an op inventory from the whole file and compare against backend-supported kernels.
- Trace head outputs (`kpt_heatmap`, `kpt_regress`, `kpt_offset`) to confirm postprocess mapping (`ArgMax/GatherNd/Reshape/Sigmoid`) end-to-end.

## Chunk Notes: `movenet_single_pose_thunder_ptq.tflite` (bytes `6291456-6553600`)

### Purpose
This chunk is from a **binary TensorFlow Lite FlatBuffer model asset** used in tests. It appears to be the tail/late-middle region containing:
- serialized weights/quantized constants
- operator/tensor metadata strings
- FlatBuffer tables for graph nodes and subgraph wiring

### Important symbols/configuration observed
- Model markers: `MLIR Converted`, `main`, `StatefulPartitionedCall:0`
- Quantization flow nodes: `tfl.quantize*`, `tfl.dequantize*`, `Cast_*`
- Post-processing-ish ops visible in graph names:
  - `ArgMax`, `GatherNd`, `Reshape_*`, `ExpandDims_*`, `Sigmoid*`, `truediv_*`, `sub_*`, `add_*`, `mul_*`
- Backbone/head naming suggests MoveNet-style multi-head structure:
  - `center_net_mobile_net_v2fpn_feature_extractor/...`
  - `kpt_heatmap_0/...`
  - `kpt_offset_0/...`
  - `kpt_regress_0/...`
  - `center_0/...`
- Many fused/folded training ops encoded as inference nodes:
  - `.../FusedBatchNormV3`
  - `Relu6`, depthwise/pointwise conv naming (`separable_conv2d`, `depthwise`)

### Dependencies
- Requires **TFLite interpreter/runtime** able to parse FlatBuffer + execute the listed built-in ops.
- Backend must support mixed quantized/float transitions (due to explicit quantize/dequantize/cast nodes).
- Tooling useful for inspection: FlatBuffer/TFLite schema readers (e.g., Netron, `flatc`, TFLite model analyzer).

### Integration role in repo
- This file is a **test fixture model** under Mesa Gallium `teflon` tests.
- Likely used to validate operator coverage, quantized inference correctness, and graph execution stability in that target/backend.

### Risks
- Binary asset is opaque in code review; semantic changes are hard to diff.
- Runtime compatibility risk if backend lacks one of the required ops/subgraph patterns (notably `GatherNd`, resize, mixed quantization paths).
- PTQ models can be sensitive to backend quantization behavior (scale/zero-point handling).
- Embedded postprocessing in graph means subtle output regressions if op numerics differ.

### Study notes
- Since this is a partial chunk, verify full model IO/signature from the file start/footer before drawing final graph conclusions.
- Build an operator inventory from the full model and compare against teflon backend supported ops.
- Extract tensor quant params and head outputs (`center`, `heatmap`, `offset`, `regress`) to map expected test assertions.

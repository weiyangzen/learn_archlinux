### `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/movenetthunder/000.tflite`
- **Purpose:** Minimal input adapter; appears to cast `serving_default_input:0` into internal type.
- **Important symbols/config:** `serving_default`, `main`, op string `Cast`, `MLIR Converted`.
- **Dependencies:** TFLite builtin `CAST`.
- **Integration role:** Likely first pre-processing shard before quantized feature-extractor shards.
- **Risks / study notes:** Type mismatch is the main failure mode; confirm input/output dtypes with Netron or `flatc`.

### `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/movenetthunder/001.tflite`
- **Purpose:** Input quantization handoff; includes quantize + cast path.
- **Important symbols/config:** `tfl.quantize`, `Cast`, `serving_default_input:0`.
- **Dependencies:** TFLite quantize and cast kernels.
- **Integration role:** Bridges float-style input into integerized pipeline.
- **Risks / study notes:** Quant scale/zero-point drift can break downstream accuracy; extract quant params explicitly.

### `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/movenetthunder/002.tflite`
- **Purpose:** Early normalization math shard.
- **Important symbols/config:** `sub`, `Reshape`, `tfl.quantize`.
- **Dependencies:** Arithmetic + reshape + quantization kernels.
- **Integration role:** Appears to prepare layout/range before feature blocks.
- **Risks / study notes:** Reshape assumptions are fragile; verify tensor rank/order from full schema view.

### `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/movenetthunder/003.tflite`
- **Purpose:** Additional normalization/offset stage.
- **Important symbols/config:** `sub`, tensor names containing `truediv_1/...`.
- **Dependencies:** Subtract/divide-related fused arithmetic.
- **Integration role:** Continues preprocessing chain before conv backbone segments.
- **Risks / study notes:** Divide-constant handling can differ by backend; validate numeric parity.

### `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/movenetthunder/004.tflite`
- **Purpose:** Final prep shard before heavy backbone blocks.
- **Important symbols/config:** `sub_1`, `truediv_1;truediv_1/y1`.
- **Dependencies:** Arithmetic kernel support with constant tensors.
- **Integration role:** Produces normalized tensor consumed by first large conv shard.
- **Risks / study notes:** Constant folding differences can alter outputs; check dequantized reference outputs.

### `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/movenetthunder/005.tflite`
- **Purpose:** First large backbone fragment with embedded weights.
- **Important symbols/config:** fused names around `Conv1`, `bn_Conv1`, `expanded_conv_depthwise`, `block_5_project/Conv2D`; `sub_1` input mention.
- **Dependencies:** Quantized conv/depthwise/bn-fused kernels; large constant buffers.
- **Integration role:** Entry into MobileNetV2-FPN feature extraction path.
- **Risks / study notes:** Weight blob integrity and quant params are critical; this file is binary-diff unfriendly.

### `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/movenetthunder/006.tflite`
- **Purpose:** Expanded depthwise feature block.
- **Important symbols/config:** `expanded_conv_depthwise_relu/Relu6`, `expanded_conv_depthwise_BN`, `block_5_project/Conv2D`.
- **Dependencies:** Depthwise conv + fused BN/ReLU6 quantized ops.
- **Integration role:** Continues early backbone stage after `005`.
- **Risks / study notes:** Backend depthwise implementation quality will dominate correctness/perf here.

### `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/movenetthunder/007.tflite`
- **Purpose:** Expanded projection block with separable/depthwise path.
- **Important symbols/config:** `expanded_conv_project_BN`, `separable_conv2d_1/.../depthwise`, `expanded_conv_project/Conv2D1`.
- **Dependencies:** Projection conv + depthwise kernels with quantization.
- **Integration role:** Transition from expanded depthwise to projected channel space.
- **Risks / study notes:** Naming shows fused TF graph lineage; map tensors carefully during debugging.

### `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/movenetthunder/008.tflite`
- **Purpose:** `block_1_expand` stage shard.
- **Important symbols/config:** `block_1_expand_relu/Relu6`, `block_1_expand_BN`, `block_1_depthwise_BN`, `block_1_expand/Conv2D`.
- **Dependencies:** Expand conv + BN/ReLU6 + quantized constants.
- **Integration role:** Starts block-1 sequence in this sharded model.
- **Risks / study notes:** Block boundaries are split across files; track producer/consumer tensor names.

### `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/movenetthunder/009.tflite`
- **Purpose:** `block_1_depthwise` stage shard.
- **Important symbols/config:** `block_1_depthwise_relu/Relu6`, `block_1_depthwise_BN`, `block_1_depthwise/depthwise`.
- **Dependencies:** Depthwise conv path with quantized params.
- **Integration role:** Middle of block-1 after expand (`008`) and before project (`010`).
- **Risks / study notes:** Depthwise stride/padding details must be read from schema, not visible in raw string dump.

### `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/movenetthunder/010.tflite`
- **Purpose:** `block_1_project`/handoff shard.
- **Important symbols/config:** `block_1_project_BN`, `block_1_project/Conv2D1`, `block_2_project/Conv2D`.
- **Dependencies:** Projection conv and fused BN.
- **Integration role:** Ends block-1 and wires toward block-2 path.
- **Risks / study notes:** Cross-block naming (`block_2_project` mention) indicates fused or aliased outputs; inspect graph edges directly.

### `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/movenetthunder/011.tflite`
- **Purpose:** `block_2_expand` stage.
- **Important symbols/config:** `block_2_expand_relu/Relu6`, `block_2_expand_BN`, `block_2_expand/Conv2D`.
- **Dependencies:** Quantized expand conv stack.
- **Integration role:** Starts block-2 processing.
- **Risks / study notes:** Large weight/activation tensors increase backend memory pressure.

### `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/movenetthunder/012.tflite`
- **Purpose:** `block_2_depthwise` stage.
- **Important symbols/config:** `block_2_depthwise_relu/Relu6`, `block_2_depthwise_BN`, `block_2_depthwise/depthwise`.
- **Dependencies:** Quantized depthwise kernels and constants.
- **Integration role:** Middle of block-2, fed by `011`, consumed by `013`.
- **Risks / study notes:** Check per-channel quantization support in teflon target.

### `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/movenetthunder/013.tflite`
- **Purpose:** `block_2_project` stage.
- **Important symbols/config:** `block_2_project_BN`, `block_2_project/Conv2D1`.
- **Dependencies:** Projection conv + BN fused execution.
- **Integration role:** Produces projected tensor used by residual add shard (`014`).
- **Risks / study notes:** Output channel count and skip-path compatibility should be verified.

### `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/movenetthunder/014.tflite`
- **Purpose:** Residual merge for block-2.
- **Important symbols/config:** explicit `block_2_add/add`, inputs referencing block-1 and block-2 project outputs.
- **Dependencies:** TFLite builtin `ADD`.
- **Integration role:** First clear skip-connection join in this sequence.
- **Risks / study notes:** Shape/scale alignment across both add inputs is a common backend bug source.

### `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/movenetthunder/015.tflite`
- **Purpose:** Head/branch conv shard (likely keypoint regression branch precursor).
- **Important symbols/config:** `conv2d_3/BiasAdd`, `kpt_regress_0/.../depthwise`, `conv2d_3/Conv2D`, source input `block_2_add/add`.
- **Dependencies:** Conv + bias-add + depthwise path.
- **Integration role:** Diverges from pure backbone naming; likely branch toward prediction head.
- **Risks / study notes:** Branch fan-out complicates execution ordering and output validation.

### `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/movenetthunder/016.tflite`
- **Purpose:** `block_3_expand` stage.
- **Important symbols/config:** `block_3_expand_relu/Relu6`, `block_3_expand_BN`, `block_3_expand/Conv2D`, input `block_2_add/add`.
- **Dependencies:** Quantized expand conv stack.
- **Integration role:** Continues main backbone after block-2 residual.
- **Risks / study notes:** Verify branch interaction with `015` if both consume same upstream tensor.

### `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/movenetthunder/017.tflite`
- **Purpose:** `block_3_depthwise` stage.
- **Important symbols/config:** `block_3_depthwise_relu/Relu6`, `block_3_depthwise_BN`, `block_3_depthwise/depthwise`.
- **Dependencies:** Depthwise conv with quantized parameters.
- **Integration role:** Middle of block-3 sequence.
- **Risks / study notes:** Numeric sensitivity is high in depthwise+BN fusions; keep golden outputs.

### `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/movenetthunder/018.tflite`
- **Purpose:** `block_3_project` stage and handoff.
- **Important symbols/config:** `block_3_project_BN`, `block_3_project/Conv2D1`, `block_5_project/Conv2D` mention.
- **Dependencies:** Projection conv path.
- **Integration role:** Ends block-3 and connects toward next expansion (`019`).
- **Risks / study notes:** Mixed naming (`block_5_project`) suggests graph rewiring/fusion artifacts; inspect actual tensor indices.

### `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/movenetthunder/019.tflite`
- **Purpose:** `block_4_expand` stage.
- **Important symbols/config:** `block_4_expand_relu/Relu6`, `block_4_expand_BN`, `block_4_expand/Conv2D`.
- **Dependencies:** Expand conv + BN/ReLU6 quantized ops.
- **Integration role:** Starts block-4 path off block-3 projection output.
- **Risks / study notes:** File is large; memory and load-time overhead should be profiled on teflon.

### `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/movenetthunder/020.tflite`
- **Purpose:** `block_4_depthwise` stage.
- **Important symbols/config:** `block_4_depthwise_relu/Relu6`, `block_4_depthwise_BN`, `block_4_depthwise/depthwise`.
- **Dependencies:** Depthwise conv and quantized constants.
- **Integration role:** Middle of block-4, feeding project shard (`021`).
- **Risks / study notes:** Per-channel quant/dequant correctness is key for backend parity.

### `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/movenetthunder/021.tflite`
- **Purpose:** `block_4_project` stage.
- **Important symbols/config:** `block_4_project_BN`, `block_4_project/Conv2D1`, plus `block_5_project/Conv2D` naming.
- **Dependencies:** Projection conv kernels.
- **Integration role:** Produces projected tensor for residual add (`022`) and onward.
- **Risks / study notes:** Check whether `block_5_project` token is output alias vs fused metadata.

### `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/movenetthunder/022.tflite`
- **Purpose:** Residual merge for block-4.
- **Important symbols/config:** explicit `block_4_add/add`; combines block-4 project path with block-3 project skip.
- **Dependencies:** TFLite builtin `ADD`.
- **Integration role:** Second clear skip-connection join; major topology checkpoint.
- **Risks / study notes:** Quantized add requires matching scales or requantization; validate backend handling.

### `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/movenetthunder/023.tflite`
- **Purpose:** `block_5_expand` stage starting from block-4 residual.
- **Important symbols/config:** `block_5_expand_relu/Relu6`, `block_5_expand_BN`, `block_5_expand/Conv2D`, input `block_4_add/add`.
- **Dependencies:** Expand conv stack with large quantized weight buffers.
- **Integration role:** Continues backbone deeper into later blocks; likely followed by additional shards not shown here.
- **Risks / study notes:** This is another heavy shard; useful checkpoint for perf/accuracy regression triage.



### `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/yolox/105.tflite`
- **Purpose:** Quantized YOLOX subgraph block implementing a conv/add/relu stage (`relu_58 -> relu_60` path).
- **Important symbols/config:** `TFL3`, `serving_default`, `MLIR Converted.`, tensor labels include `tf.nn.convolution_63`, `tf.math.add_77`, `tf.nn.relu_60`, pseudo-consts `tfl.pseudo_qconst34/35`.
- **Dependencies:** Input label references `model_6/...relu_58...convolution_61...Const_70`; output label references `...relu_60...convolution_63...Const_52`.
- **Integration role:** Mid-pipeline feature transform in the YOLOX test model shard sequence.
- **Risks / study notes:** Binary-only review is fragile; confirm op options, tensor shapes, and quant scales by FlatBuffer decode (`flatc`/Netron) before changing adjacent shards.

### `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/yolox/106.tflite`
- **Purpose:** Next quantized conv/add/relu block (`relu_60 -> relu_61`).
- **Important symbols/config:** `serving_default`, `MLIR Converted.`, labels `convolution_64`, `add_78`, `relu_61`, pseudo-consts `tfl.pseudo_qconst32/33`.
- **Dependencies:** Consumes tensor named from prior `...relu_60...Const_52`; emits `...relu_61...Const_42`.
- **Integration role:** Continuation of sequential backbone/head feature refinement.
- **Risks / study notes:** File is weight-heavy and opaque in text diff; verify that quant const IDs align with neighboring shards.

### `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/yolox/107.tflite`
- **Purpose:** Quantized conv/add/relu stage producing `relu_65` from `relu_61`.
- **Important symbols/config:** `TFL3`, `serving_default`, labels `convolution_68`, `add_82`, `relu_65`, pseudo-consts `tfl.pseudo_qconst30/31`.
- **Dependencies:** Input label matches upstream `...relu_61...Const_42`; output is `...relu_65...Const_30`.
- **Integration role:** Bridge into later non-ReLU branch outputs used by concat path.
- **Risks / study notes:** Large constant blobs; test with exact upstream shard outputs to catch silent scale/zero-point drift.

### `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/yolox/108.tflite`
- **Purpose:** Quantized conv/add block producing `add_85` (no trailing ReLU in output name).
- **Important symbols/config:** `serving_default`, `MLIR Converted.`, output label `tf.math.add_85/Add; tf.nn.convolution_71`.
- **Dependencies:** Consumes `...relu_65...convolution_68...Const_30`; emits `...add_85...convolution_71...Const_12`.
- **Integration role:** One of multiple branch tensors later merged in concat.
- **Risks / study notes:** Likely pre-concat branch; confirm activation behavior (linear vs fused relu) via schema decode.

### `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/yolox/109.tflite`
- **Purpose:** Parallel/adjacent quantized conv/add/relu stage (`relu_60 -> relu_62`).
- **Important symbols/config:** Labels `convolution_65`, `add_79`, `relu_62`, pseudo-consts `tfl.pseudo_qconst26/27`.
- **Dependencies:** Input references `...relu_60...Const_52`; output is `...relu_62...Const_41`.
- **Integration role:** Alternate branch progression toward `relu_66` path.
- **Risks / study notes:** Naming indicates branch fan-out from same upstream tensor as file 106; ensure both branches stay shape-compatible where reused.

### `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/yolox/110.tflite`
- **Purpose:** Quantized conv/add/relu stage (`relu_62 -> relu_66`).
- **Important symbols/config:** Labels `convolution_69`, `add_83`, `relu_66`, pseudo-consts `tfl.pseudo_qconst24/25`.
- **Dependencies:** Consumes `...relu_62...Const_41`; emits `...relu_66...Const_29`.
- **Integration role:** Upstream feeder for two sibling add branches (files 111 and 112).
- **Risks / study notes:** Any quantization mismatch propagates into two downstream branches; regression impact is amplified.

### `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/yolox/111.tflite`
- **Purpose:** Small quantized branch producing `add_86`.
- **Important symbols/config:** Output label `tf.math.add_86/Add; tf.nn.convolution_72; Const_14`, pseudo-consts `tfl.pseudo_qconst22/23`, `MLIR Converted.`.
- **Dependencies:** Input label references `...relu_66...convolution_69...Const_29`.
- **Integration role:** One input leg of later concat aggregation.
- **Risks / study notes:** Very compact artifact; subtle metadata corruption is easy to miss without schema-level validation.

### `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/yolox/112.tflite`
- **Purpose:** Small quantized branch producing `add_87`.
- **Important symbols/config:** Output label `tf.math.add_87/Add; tf.nn.convolution_73; Const_13`, pseudo-consts `tfl.pseudo_qconst20/21`.
- **Dependencies:** Also consumes `...relu_66...convolution_69...Const_29`.
- **Integration role:** Second input leg for concat, sibling to file 111.
- **Risks / study notes:** Shares source activation with file 111; keep branch ordering and tensor naming stable for concat consumer.

### `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/yolox/113.tflite`
- **Purpose:** Concatenation subgraph (`tf.concat_13`) combining three branch tensors.
- **Important symbols/config:** Signature `serving_default`; node names include `tf.concat_13/concat` and three input labels: `add_85`, `add_87`, `add_86`.
- **Dependencies:** Consumes outputs corresponding to files 108, 112, and 111 (by tensor name match).
- **Integration role:** Structural merge point before layout transform.
- **Risks / study notes:** Concat axis/order is critical and not obvious in raw dump; verify axis and input ordering using decoded JSON schema.

### `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/yolox/114.tflite`
- **Purpose:** Transpose subgraph (`tf.compat.v1.transpose_8`) applied to concat output.
- **Important symbols/config:** Inputs include `model_6/tf.concat_13/concat` and `arith.constant3` (likely permutation tensor), `serving_default`.
- **Dependencies:** Consumes concat tensor from file 113.
- **Integration role:** Layout/order adjustment step after feature concatenation.
- **Risks / study notes:** Wrong permutation silently changes semantic channel/spatial interpretation; confirm `arith.constant3` values explicitly via decode.

### `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/yolox/115.tflite`
- **Purpose:** Earlier-stage quantized conv/add/relu block (`relu_47 -> relu_49`).
- **Important symbols/config:** Labels `convolution_49`, `add_63`, `relu_49`, pseudo-consts `tfl.pseudo_qconst18/19`.
- **Dependencies:** Input label `...relu_47...convolution_47...Const_83`; output `...relu_49...Const_51`.
- **Integration role:** Separate earlier segment of YOLOX shard chain (pre-116/117 progression).
- **Risks / study notes:** Large packed weights in binary; hard to audit changes without deterministic regeneration workflow.

### `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/yolox/116.tflite`
- **Purpose:** Quantized conv/add/relu stage (`relu_49 -> relu_50`).
- **Important symbols/config:** Labels `convolution_50`, `add_64`, `relu_50`, pseudo-consts `tfl.pseudo_qconst16/17`.
- **Dependencies:** Consumes output-style tensor from file 115 (`...relu_49...Const_51`).
- **Integration role:** Intermediate step feeding later `relu_54` block.
- **Risks / study notes:** Cross-file tensor-name coupling suggests strict shard sequencing; renaming/regeneration mismatches can break integration tests.

### `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/yolox/117.tflite`
- **Purpose:** Quantized conv/add/relu stage (`relu_50 -> relu_54`).
- **Important symbols/config:** Labels `convolution_54`, `add_68`, `relu_54`, pseudo-consts `tfl.pseudo_qconst14/15`, `MLIR Converted.`.
- **Dependencies:** Input label references file-116 output naming (`...relu_50...convolution_50...Const_40`).
- **Integration role:** Downstream continuation of the earlier branch chain, likely feeding subsequent shards not shown here.
- **Risks / study notes:** Extensive constant payload plus opaque binary format; recommend validating this shard with neighbor shards in sequence, not standalone only.

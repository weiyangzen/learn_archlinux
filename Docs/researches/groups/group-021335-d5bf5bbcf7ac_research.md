## `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/yolox/034.tflite`
- **Purpose:** Quantized conv/add/relu stage centered on `relu_24` (with upstream `relu_23` reference), likely part of YOLOX backbone/neck block execution.
- **Important symbols/config:** `serving_default`, `main`, `MLIR Converted.`, tensors named `model_6/tf.nn.relu_24...Const_132` and `model_6/tf.nn.relu_23...Const_134`, plus `tfl.pseudo_qconst124/125`.
- **Dependencies:** Consumes prior stage output (`relu_23` path) and embedded pseudo quant constants (weights/bias/scales).
- **Integration role:** One of the heavy compute shards used by teflon Gallium model tests; likely validates conv kernel + quantized path correctness.
- **Risks:** Large opaque binary payload, no explicit shape metadata in text dump, fragile to regeneration/version drift.
- **Study notes:** Open in Netron / decode via TFLite schema to confirm op type, tensor shapes, and quant params.

## `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/yolox/035.tflite`
- **Purpose:** Add-only fusion node(s), exposing `tf.math.add_36/Add` and `tf.math.add_32/Add`.
- **Important symbols/config:** `serving_default`, `MLIR Converted.`, references to `relu_24...Const_132`.
- **Dependencies:** Inputs appear to come from previous conv/relu branch (`034`) and another add branch.
- **Integration role:** Lightweight arithmetic subgraph used to stitch feature paths.
- **Risks:** Ambiguous operand ordering from raw dump; easy to misread branch semantics without tensor index map.
- **Study notes:** Resolve input tensor IDs from flatbuffer tables before reasoning about residual/skip direction.

## `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/yolox/036.tflite`
- **Purpose:** Quantized conv/add/relu stage for `relu_25` with explicit upstream `add_36`.
- **Important symbols/config:** `model_6/tf.nn.relu_25...Const_130`, `model_6/tf.math.add_36/Add`, `tfl.pseudo_qconst122/123`, `MLIR Converted.`.
- **Dependencies:** Depends on add output from `035`; internal pseudo constants likely hold quantized kernels.
- **Integration role:** Next backbone/neck block after the `add_36` merge.
- **Risks:** Large inline const blobs increase repo weight and make review diffs non-informative.
- **Study notes:** Confirm whether op is fused conv+bias+relu or split ops in interpreter plan.

## `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/yolox/037.tflite`
- **Purpose:** Quantized conv/add/relu stage for `relu_26`, consuming prior `relu_25` block.
- **Important symbols/config:** `model_6/tf.nn.relu_26...Const_127`, upstream `relu_25...Const_130`, `tfl.pseudo_qconst120/121`.
- **Dependencies:** Chained from `036` output path; uses embedded pseudo quant constants.
- **Integration role:** Extends sequential feature extraction branch used in teflon tests.
- **Risks:** No human-readable shape/stride/padding in this dump; semantic assumptions can be wrong.
- **Study notes:** Decode operator options to verify convolution hyperparameters.

## `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/yolox/038.tflite`
- **Purpose:** Add merge node with `tf.math.add_40/Add` and `tf.math.add_36/Add`.
- **Important symbols/config:** Includes `relu_26...Const_127` reference and standard `serving_default`/`main`.
- **Dependencies:** Pulls from newer branch (`relu_26`) and older add branch (`add_36`).
- **Integration role:** Bridge/fusion op feeding later concat/conv path.
- **Risks:** Add path alignment (scales/ranges in quantized mode) cannot be validated from names alone.
- **Study notes:** Check per-input quant scales/zero-points for potential saturation or requantization issues.

## `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/yolox/039.tflite`
- **Purpose:** Another large quantized conv/add/relu block (`relu_20`) with upstream `relu_18` reference.
- **Important symbols/config:** `model_6/tf.nn.relu_20...Const_126`, `model_6/tf.nn.relu_18...Const_142`, `tfl.pseudo_qconst118/119`.
- **Dependencies:** Separate earlier branch of the same network (lower index layers).
- **Integration role:** Likely parallel/skip-connected path later merged via concat (`040`).
- **Risks:** Branch provenance is non-obvious; wrong graph ordering assumptions can break reconstruction.
- **Study notes:** Build a layer-index map across files to track non-monotonic numbering.

## `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/yolox/040.tflite`
- **Purpose:** `tf.concat_2/concat` merge node.
- **Important symbols/config:** Inputs include `relu_20...Const_126` and `tf.math.add_40/Add`.
- **Dependencies:** Requires outputs from `039` and `038`.
- **Integration role:** Feature aggregation point before subsequent heavy conv (`041`).
- **Risks:** Concatenation axis is not visible in string dump; wrong axis assumption is high-risk.
- **Study notes:** Extract concat op options (axis tensor) from flatbuffer for correctness.

## `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/yolox/041.tflite`
- **Purpose:** Quantized conv/add/relu stage for `relu_27` over concatenated features.
- **Important symbols/config:** `model_6/tf.nn.relu_27...Const_124`, input `tf.concat_2/concat`, `tfl.pseudo_qconst116/117`.
- **Dependencies:** Directly depends on `040` concat output.
- **Integration role:** Post-concat refinement block in neck/head pipeline.
- **Risks:** Quantized concat->conv transitions can hide scale mismatch bugs.
- **Study notes:** Verify input/output quantization ranges across `040 -> 041`.

## `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/yolox/042.tflite`
- **Purpose:** Padding op shard `tf.compat.v1.pad_4/Pad`.
- **Important symbols/config:** `arith.constant` present (likely pad spec tensor), plus input `relu_27...Const_124`.
- **Dependencies:** Consumes `041` output and constant paddings.
- **Integration role:** Spatial alignment/prep before next conv/pool sequence.
- **Risks:** Padding mode/values not explicit in visible text; off-by-one spatial bugs possible.
- **Study notes:** Decode pad tensor contents and mode from op options.

## `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/yolox/044.tflite`
- **Purpose:** Large quantized conv/add/relu stage (`relu_29`) fed by `relu_28` branch.
- **Important symbols/config:** `model_6/tf.nn.relu_29...Const_119`, `model_6/tf.nn.relu_28...Const_121`, `tfl.pseudo_qconst112/113`.
- **Dependencies:** Continues chain after intermediate `relu_28` stage (not in this work item list).
- **Integration role:** Feeds pooling pyramid path (`045+`) and later concat (`051`).
- **Risks:** Biggest binary payloads; high chance of unnoticed corruption if transferred/text-converted.
- **Study notes:** Treat as critical anchor node for downstream SPP-like pooling fan-out.

## `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/yolox/045.tflite`
- **Purpose:** First max-pool stage `tf.compat.v1.nn.pool/max_pool`.
- **Important symbols/config:** Input from `relu_29...Const_119`; minimal two-node style graph.
- **Dependencies:** Requires `044` output.
- **Integration role:** Starts multi-stage pooling pyramid.
- **Risks:** Kernel/stride/padding hidden in binary; behavior can differ across runtimes if options differ.
- **Study notes:** Confirm exact pool params to identify SPP variant.

## `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/yolox/046.tflite`
- **Purpose:** Second pooling stage `tf.compat.v1.nn.pool_1/max_pool`.
- **Important symbols/config:** Takes prior `tf.compat.v1.nn.pool/max_pool` output.
- **Dependencies:** Serial dependency on `045`.
- **Integration role:** Deepens receptive field for pyramid aggregation.
- **Risks:** Repeated pooling may amplify quantization clipping.
- **Study notes:** Verify cumulative downsampling factor across pool chain.

## `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/yolox/047.tflite`
- **Purpose:** Third pooling stage `tf.compat.v1.nn.pool_2/max_pool`.
- **Important symbols/config:** Input is `pool_1/max_pool`.
- **Dependencies:** Serial dependency on `046`.
- **Integration role:** Continues staged pyramid branch.
- **Risks:** Ambiguous whether identical pool params are reused each stage.
- **Study notes:** Compare operator option blobs across `045-050` for exact equivalence.

## `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/yolox/048.tflite`
- **Purpose:** Fourth pooling stage `tf.compat.v1.nn.pool_3/max_pool`.
- **Important symbols/config:** Input is `pool_2/max_pool`.
- **Dependencies:** Serial dependency on `047`.
- **Integration role:** Produces another scale for later concat.
- **Risks:** Increasing latency for test runtime if executed as separate models.
- **Study notes:** Measure execution overhead if these shards are run individually in test harness.

## `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/yolox/049.tflite`
- **Purpose:** Fifth pooling stage `tf.compat.v1.nn.pool_4/max_pool`.
- **Important symbols/config:** Input is `pool_3/max_pool`.
- **Dependencies:** Serial dependency on `048`.
- **Integration role:** Near-final pooled feature used before deepest pool.
- **Risks:** If tensor shapes are not tracked, concat mismatches surface late.
- **Study notes:** Record output tensor dimensions at each pool stage.

## `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/yolox/050.tflite`
- **Purpose:** Sixth pooling stage `tf.compat.v1.nn.pool_5/max_pool`.
- **Important symbols/config:** Input is `pool_4/max_pool`.
- **Dependencies:** Serial dependency on `049`.
- **Integration role:** Final pooled branch input for multi-scale concat (`051`).
- **Risks:** Final pooled resolution may become very small; risk of degenerate tensors if params mismatch.
- **Study notes:** Validate that output shape is still concat-compatible with selected earlier pool outputs after any resize/align ops.

## `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/yolox/051.tflite`
- **Purpose:** `tf.concat_3/concat` multi-branch aggregation.
- **Important symbols/config:** Inputs include `pool_5/max_pool`, `pool_3/max_pool`, `pool_1/max_pool`, and `relu_29...Const_119`; `MLIR Converted.` metadata.
- **Dependencies:** Fan-in from `050`, `048`, `046`, and base feature from `044`.
- **Integration role:** Strongly suggests SPP/SPPF-style neck aggregation before later detection head ops.
- **Risks:** Concat axis and branch spatial compatibility are critical; hidden axis config is a common integration failure.
- **Study notes:** This is a key checkpoint file: decode tensor shapes + concat axis first when reconstructing full graph semantics.

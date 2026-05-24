### `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/yolox/059.tflite`
- **Purpose:** Quantized YOLOX conv+activation shard producing `...relu_36...` from an earlier feature map (`...relu_35...`).
- **Important symbols/config:** `serving_default`, tensor names with `tf.nn.convolution_36`, `Const_105/107`, `tfl.pseudo_qconst98/99`, `MLIR Converted`.
- **Dependencies / integration role:** Consumes prior branch output (`relu_35` path) and feeds later resize stage (`060`).
- **Risks / study notes:** Heavy embedded constant buffers; quantization metadata consistency is critical across shards.

### `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/yolox/060.tflite`
- **Purpose:** `ResizeNearestNeighbor` shard for the `relu_36` feature map.
- **Important symbols/config:** `model_6/tf.compat.v1.image.resize_nearest_neighbor/ResizeNearestNeighbor`, `arith.constant1`.
- **Dependencies / integration role:** Input is `relu_36` output from `059`; output is one concat input for `061`.
- **Risks / study notes:** Resize semantics (nearest-neighbor mode, size tensor encoding) can differ by backend if not handled identically.

### `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/yolox/061.tflite`
- **Purpose:** `concat_5` merge node.
- **Important symbols/config:** `model_6/tf.concat_5/concat`; other visible source tensor is `...relu_27...`.
- **Dependencies / integration role:** Merges resized high-level feature (`060`) with lateral feature (`relu_27`); fans out into later conv blocks (`062`, `065`).
- **Risks / study notes:** Concat axis and input shape alignment are primary failure points.

### `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/yolox/062.tflite`
- **Purpose:** Quantized conv+relu stage producing `relu_37` from `concat_5`.
- **Important symbols/config:** `tf.nn.convolution_37`, `Const_103`, `tfl.pseudo_qconst96/97`.
- **Dependencies / integration role:** Consumes `concat_5` (`061`), then feeds deeper branch (`063`).
- **Risks / study notes:** Verify quantized weight/bias pair mapping to the expected op index.

### `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/yolox/063.tflite`
- **Purpose:** Quantized conv+relu stage producing `relu_39`.
- **Important symbols/config:** `tf.nn.convolution_39`, `Const_101`, `tfl.pseudo_qconst94/95`.
- **Dependencies / integration role:** Consumes `relu_37` (`062`), feeds `064`.
- **Risks / study notes:** Numerical drift can accumulate across consecutive quantized conv shards.

### `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/yolox/064.tflite`
- **Purpose:** Quantized conv+relu stage producing `relu_40`.
- **Important symbols/config:** `tf.nn.convolution_40`, `Const_97`, `tfl.pseudo_qconst92/93`.
- **Dependencies / integration role:** Continues one branch from `063`; output is used by `concat_6` (`066`).
- **Risks / study notes:** Must stay shape-compatible with sibling branch (`065`) for concat.

### `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/yolox/065.tflite`
- **Purpose:** Parallel quantized conv+relu stage producing `relu_38` from `concat_5`.
- **Important symbols/config:** `tf.nn.convolution_38`, `Const_98`, `tfl.pseudo_qconst90/91`.
- **Dependencies / integration role:** Sibling path to `064`; paired with `relu_40` in `066`.
- **Risks / study notes:** Branch synchronization (spatial dims/channels) is essential before concat.

### `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/yolox/066.tflite`
- **Purpose:** `concat_6` merge node.
- **Important symbols/config:** `model_6/tf.concat_6/concat`, inputs include `relu_38` and `relu_40`.
- **Dependencies / integration role:** Recombines branches (`065` + `064`), then feeds `067`.
- **Risks / study notes:** Backend concat implementation must preserve quantization behavior across mixed branch histories.

### `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/yolox/067.tflite`
- **Purpose:** Quantized conv+relu stage producing `relu_41`.
- **Important symbols/config:** `tf.nn.convolution_41`, `Const_95`, `tfl.pseudo_qconst88/89`.
- **Dependencies / integration role:** Consumes `concat_6` (`066`) and feeds `068`.
- **Risks / study notes:** Check that pseudo-quant const tensors are bound in the expected order.

### `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/yolox/068.tflite`
- **Purpose:** Quantized conv+relu stage producing `relu_42`.
- **Important symbols/config:** `tf.nn.convolution_42`, `Const_93`, `tfl.pseudo_qconst86/87`.
- **Dependencies / integration role:** Continues from `067`; source for next upsample (`069`) and later concat path.
- **Risks / study notes:** This stage is a branch handoff point; regression here propagates to multiple downstream heads.

### `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/yolox/069.tflite`
- **Purpose:** Second nearest-neighbor upsample shard.
- **Important symbols/config:** `resize_nearest_neighbor_1/ResizeNearestNeighbor`, `arith.constant2`.
- **Dependencies / integration role:** Resizes `relu_42` (`068`) to feed `concat_7` (`070`).
- **Risks / study notes:** Size constant correctness is critical; wrong target size breaks concat.

### `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/yolox/070.tflite`
- **Purpose:** `concat_7` merge node.
- **Important symbols/config:** `model_6/tf.concat_7/concat`, visible lateral input `...relu_17...`.
- **Dependencies / integration role:** Merges lateral feature (`relu_17`) with upsampled map from `069`; fans into `071` and `074`.
- **Risks / study notes:** Another multi-scale fusion point; axis/shape validation should be prioritized.

### `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/yolox/071.tflite`
- **Purpose:** Quantized conv+relu stage producing `relu_43`.
- **Important symbols/config:** `tf.nn.convolution_43`, `Const_91`, `tfl.pseudo_qconst84/85`.
- **Dependencies / integration role:** Consumes `concat_7` (`070`), feeds deeper branch (`072`).
- **Risks / study notes:** Keep quantized activation range checks, since this begins a longer stacked branch.

### `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/yolox/072.tflite`
- **Purpose:** Quantized conv+relu stage producing `relu_45`.
- **Important symbols/config:** `tf.nn.convolution_45`, `Const_89`, `tfl.pseudo_qconst82/83`.
- **Dependencies / integration role:** Input from `071`; feeds `073`.
- **Risks / study notes:** Sequential conv shards increase sensitivity to per-op scale/zero-point mismatches.

### `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/yolox/073.tflite`
- **Purpose:** Quantized conv+relu stage producing `relu_46`.
- **Important symbols/config:** `tf.nn.convolution_46`, `Const_85`, `tfl.pseudo_qconst80/81`.
- **Dependencies / integration role:** Input from `072`; later merged in `075`.
- **Risks / study notes:** Validate channel count compatibility with parallel `relu_44` branch.

### `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/yolox/074.tflite`
- **Purpose:** Parallel quantized conv+relu stage producing `relu_44` from `concat_7`.
- **Important symbols/config:** `tf.nn.convolution_44`, `Const_86`, `tfl.pseudo_qconst78/79`.
- **Dependencies / integration role:** Sibling of `071->072->073` path; paired with `relu_46` in `075`.
- **Risks / study notes:** Branch asymmetry can hide shape/scale bugs until concat.

### `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/yolox/075.tflite`
- **Purpose:** `concat_8` merge node.
- **Important symbols/config:** `model_6/tf.concat_8/concat`, inputs include `relu_44` and `relu_46`.
- **Dependencies / integration role:** Recombines branches from `074` and `073`; feeds `076`.
- **Risks / study notes:** Concat correctness here directly affects the downstream pad+conv path.

### `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/yolox/076.tflite`
- **Purpose:** Quantized conv+relu stage producing `relu_47`.
- **Important symbols/config:** `tf.nn.convolution_47`, `Const_83`, `tfl.pseudo_qconst76/77`.
- **Dependencies / integration role:** Consumes `concat_8` (`075`), feeds pad op (`077`).
- **Risks / study notes:** Pre-pad feature integrity matters; inspect tensor quant metadata before and after this op.

### `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/yolox/077.tflite`
- **Purpose:** Explicit spatial padding shard (`Pad`).
- **Important symbols/config:** `model_6/tf.compat.v1.pad_5/Pad`, `arith.constant` (likely paddings tensor).
- **Dependencies / integration role:** Pads `relu_47` before next conv shard (`078`).
- **Risks / study notes:** Pad tensor interpretation/order (`NHWC` dimensions) is a common backend mismatch source.

### `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/yolox/078.tflite`
- **Purpose:** Quantized conv+relu stage producing `relu_48` from padded input.
- **Important symbols/config:** `tf.nn.convolution_48`, `Const_80`, `tfl.pseudo_qconst74/75`.
- **Dependencies / integration role:** Consumes `pad_5` (`077`), contributes to later merge in `079`.
- **Risks / study notes:** Padding + quantized conv boundary is high-risk for off-by-one spatial regressions.

### `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/yolox/079.tflite`
- **Purpose:** `concat_9` merge node.
- **Important symbols/config:** `model_6/tf.concat_9/concat`, inputs include `relu_42` and `relu_48`.
- **Dependencies / integration role:** Fuses earlier branch (`068`) with padded-conv branch (`078`); feeds `080`.
- **Risks / study notes:** Multi-branch fusion at different semantic depths; verify both shape and quant domain alignment.

### `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/yolox/080.tflite`
- **Purpose:** Quantized conv+relu stage producing `relu_52`.
- **Important symbols/config:** `tf.nn.convolution_52`, `Const_78`, `tfl.pseudo_qconst72/73`.
- **Dependencies / integration role:** Consumes `concat_9` (`079`), feeds `081`.
- **Risks / study notes:** Large weight blob plus quant constants; corruption or mismatch here can dominate final head accuracy.

### `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/yolox/081.tflite`
- **Purpose:** Quantized conv+relu stage producing `relu_56` (later-stage feature).
- **Important symbols/config:** `tf.nn.convolution_56`, `Const_76`, `tfl.pseudo_qconst70/71`.
- **Dependencies / integration role:** Consumes `relu_52` (`080`); likely one of the terminal detection-head prep stages in this segment.
- **Risks / study notes:** End-of-chain numeric stability check is useful here; compare with reference interpreter output for this op shard.

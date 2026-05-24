Inferred from visible FlatBuffer strings only (no full schema decode).

### `143.tflite`
- **Purpose:** Looks like a YOLOX intermediate test artifact focused on transpose-heavy wiring; signature name is `serving_default`.
- **Important symbols/config:** `model_6/tf.compat.v1.transpose_16/transpose2`, `model_6/tf.compat.v1.transpose_17/transpose`, `main`, `MLIR Converted.`, constants `arith.constant10` and `arith.constant11`.
- **Dependencies:** TFLite runtime + builtin transpose support; FlatBuffer `TFL3` model format.
- **Integration role:** Likely validates transpose path(s) in Mesa Gallium `teflon` model execution, including name-preserving tensor routing.
- **Risks:** Binary is mostly opaque here; exact shapes/dtypes/perm vectors are not visible, so transpose correctness depends on hidden metadata.
- **Study notes:** Decode with Netron or `flatc` to confirm op count, tensor ranks, and whether both transpose outputs are externally consumed.

### `144.tflite`
- **Purpose:** Tensor scatter update stage with transpose adjacency in YOLOX test graph.
- **Important symbols/config:** `model_6/tf.tensor_scatter_nd_update_2/TensorScatterUpdate2`, `.../TensorScatterUpdate1`, `model_6/tf.compat.v1.transpose_16/transpose2`, `serving_default`, `main`.
- **Dependencies:** Builtin `TENSOR_SCATTER_ND_UPDATE` and `TRANSPOSE` kernels in TFLite.
- **Integration role:** Exercises indexed write/update behavior plus layout conversion boundary near transpose.
- **Risks:** Scatter ops are sensitive to index/value shape alignment; this file is a likely failure hotspot for backend edge cases.
- **Study notes:** Verify index tensor shape and bounds, then check post-scatter transpose output consistency against reference runtime.

### `145.tflite`
- **Purpose:** Reshape + scatter-update micrograph.
- **Important symbols/config:** `model_6/tf.reshape_8/Reshape`, `model_6/tf.tensor_scatter_nd_update_2/TensorScatterUpdate2`, `arith.constant12`, `serving_default`.
- **Dependencies:** Builtin `RESHAPE` + `TENSOR_SCATTER_ND_UPDATE`.
- **Integration role:** Likely prepares tensor layout with reshape before scatter write in YOLOX decode/postprocess path.
- **Risks:** Reshape compatibility (same element count) is implicit in binary; mismatch would surface only at runtime.
- **Study notes:** Inspect the constant tensor used by reshape (`arith.constant12`) to confirm target dimensions.

### `147.tflite`
- **Purpose:** Scatter update with transpose and a pseudo-quantized constant.
- **Important symbols/config:** `model_6/tf.tensor_scatter_nd_update/TensorScatterUpdate`, `model_6/tf.compat.v1.transpose/transpose1`, `tfl.pseudo_qconst2`.
- **Dependencies:** Builtin scatter + transpose; quantized/constant handling path.
- **Integration role:** Tests mixed constant + dynamic update flow, likely probing quant/constant import correctness in backend.
- **Risks:** `tfl.pseudo_qconst2` suggests constant packing details that can regress across compilers/backends.
- **Study notes:** Check whether pseudo-qconst is consumed by scatter indices/updates or only used as an auxiliary tensor.

### `148.tflite`
- **Purpose:** Two-step scatter update chain plus transpose.
- **Important symbols/config:** `.../TensorScatterUpdate`, `.../TensorScatterUpdate1`, `model_6/tf.compat.v1.transpose/transpose`.
- **Dependencies:** Builtin scatter and transpose kernels.
- **Integration role:** Likely validates sequential in-place-style updates around a layout transform.
- **Risks:** Ordering between `TensorScatterUpdate` and `TensorScatterUpdate1` is critical; op reordering bugs would be hard to spot without exact graph decode.
- **Study notes:** Confirm producer/consumer links and whether transpose sits between or alongside the two scatter ops.

### `150.tflite`
- **Purpose:** Variant of scatter-update chain with transpose suffix (`transpose2` naming).
- **Important symbols/config:** `.../TensorScatterUpdate1`, `.../TensorScatterUpdate2`, `model_6/tf.compat.v1.transpose/transpose2`.
- **Dependencies:** Same builtin op family as 148.
- **Integration role:** Appears to be another YOLOX shard to cover naming/indexing variants in the same pattern.
- **Risks:** Similar to 148, plus risk of confusion between similarly named tensors during backend mapping.
- **Study notes:** Compare structurally against 148 to identify what changed (shape, op order, or tensor aliasing).

### `151.tflite`
- **Purpose:** Reshape + scatter-update variant (earlier reshape index than 145).
- **Important symbols/config:** `model_6/tf.reshape_2/Reshape`, `.../TensorScatterUpdate2`, `arith.constant15`.
- **Dependencies:** Builtin reshape and scatter update.
- **Integration role:** Likely another postprocess branch variant to ensure reshape/scatter handling across multiple tensor slices.
- **Risks:** Hidden reshape target dims and scatter index semantics remain unknown from raw bytes.
- **Study notes:** Decode and diff against 145 to isolate whether only tensor source changed or graph topology changed.

### `152.tflite`
- **Purpose:** Concatenation stage combining multiple reshape outputs.
- **Important symbols/config:** `model_6/tf.concat_16/concat`, `model_6/tf.reshape_8/Reshape`, `.../reshape_5/Reshape`, `.../reshape_2/Reshape`.
- **Dependencies:** Builtin `RESHAPE` + `CONCATENATION`.
- **Integration role:** Likely fuses multiple decoded branches into a single YOLOX output tensor.
- **Risks:** Concat axis and per-input shape compatibility are central and not visible in this dump; axis mismatch is a common backend bug source.
- **Study notes:** Inspect concat axis constant and each reshape target shape; verify all non-axis dimensions match exactly.

### `153.tflite`
- **Purpose:** Final-output wrapper stage exposing `PartitionedCall:0`, likely downstream of concat.
- **Important symbols/config:** `PartitionedCall:0`, `model_6/tf.concat_16/concat`, `arith.constant14`, `serving_default`.
- **Dependencies:** Builtin concat path and signature export machinery.
- **Integration role:** Appears to map internal concat result to final exported output name expected by tests.
- **Risks:** Output-name contracts can break test harnesses even when numerics are correct.
- **Study notes:** Verify signature outputs in full FlatBuffer (tensor index/name mapping) to ensure `PartitionedCall:0` points to concat result exactly.

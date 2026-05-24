### `012.tflite`
- **Purpose:** Early MobileNetV1 shard around `Conv2d_6_pointwise`; likely a heavy parameter stage (file is relatively large: `134,208` bytes).
- **Important symbols/config:** `.../Conv2d_6_pointwise/Conv2D_Fold_bias`, `.../weights_quant/FakeQuantWithMinMaxVars`, `.../Conv2d_6_pointwise/Relu6`, plus input edge `.../Conv2d_6_depthwise/Relu6`.
- **Dependencies:** Consumes prior shard output tensor name `Conv2d_6_depthwise/Relu6`; depends on TFLite quant metadata embedded by TOCO.
- **Integration role:** Acts as a bridge from depthwise to pointwise conv within staged model execution.
- **Risks:** Large binary constants are opaque in review; quant scale/zero-point drift would only surface at runtime.
- **Study notes:** Decode with `tflite-schema-v2.15.0.fbs` + `flatc --json` to inspect tensor shapes and operator options.

### `013.tflite`
- **Purpose:** Depthwise block for `Conv2d_7_depthwise`.
- **Important symbols/config:** `.../Conv2d_7_depthwise/depthwise_Fold_bias`, `.../weights_quant/FakeQuantWithMinMaxVars`, `.../Relu6`; carries upstream anchor `Conv2d_6_pointwise/Relu6`.
- **Dependencies:** Expects output from prior pointwise stage (`012`).
- **Integration role:** Starts next depthwise separable unit after `Conv2d_6_pointwise`.
- **Risks:** If shard ordering is wrong, tensor-name linking fails semantically even if file parses.
- **Study notes:** Size (`7,760` bytes) matches lightweight “single-op + constants” shard pattern.

### `015.tflite`
- **Purpose:** Depthwise block for `Conv2d_8_depthwise`.
- **Important symbols/config:** `depthwise_Fold_bias`, `weights_quant/FakeQuantWithMinMaxVars`, `Relu6`; upstream marker `Conv2d_7_pointwise/Relu6`.
- **Dependencies:** Requires previous pointwise output.
- **Integration role:** Continues alternating depthwise/pointwise MobileNetV1 pipeline.
- **Risks:** Quantized boundary mismatch can accumulate activation error across shards.
- **Study notes:** Same compact shard profile (`7,760` bytes).

### `017.tflite`
- **Purpose:** Depthwise block for `Conv2d_9_depthwise`.
- **Important symbols/config:** `depthwise_Fold_bias`, `weights_quant/FakeQuantWithMinMaxVars`, `Relu6`; upstream `Conv2d_8_pointwise/Relu6`.
- **Dependencies:** Prior shard activation feed-through by tensor name.
- **Integration role:** Mid-network depthwise stage in sequential test chain.
- **Risks:** Hard to detect accidental weight replacement without binary/schema tooling.
- **Study notes:** Consistent with other depthwise shards (`7,760` bytes).

### `019.tflite`
- **Purpose:** Depthwise block for `Conv2d_10_depthwise`.
- **Important symbols/config:** `depthwise_Fold_bias`, `weights_quant/FakeQuantWithMinMaxVars`, `Relu6`; upstream `Conv2d_9_pointwise/Relu6`.
- **Dependencies:** Consumes prior pointwise activation.
- **Integration role:** Advances backbone toward late MobileNet blocks.
- **Risks:** Operator version/schema mismatch (if converter/runtime diverge) can break delegate coverage.
- **Study notes:** Still compact (`7,760` bytes), indicating focused per-op artifacting.

### `021.tflite`
- **Purpose:** Depthwise block for `Conv2d_11_depthwise`.
- **Important symbols/config:** `depthwise_Fold_bias`, `weights_quant/FakeQuantWithMinMaxVars`, `Relu6`; upstream `Conv2d_10_pointwise/Relu6`.
- **Dependencies:** Previous pointwise stage.
- **Integration role:** Late backbone depthwise stage.
- **Risks:** Silent numeric regressions if quant params edited without synchronized upstream/downstream updates.
- **Study notes:** Same small shard size (`7,760` bytes).

### `023.tflite`
- **Purpose:** Depthwise block for `Conv2d_12_depthwise`.
- **Important symbols/config:** `depthwise_Fold_bias`, `weights_quant/FakeQuantWithMinMaxVars`, `Relu6`; upstream `Conv2d_11_pointwise/Relu6`.
- **Dependencies:** Requires prior shard output.
- **Integration role:** Penultimate depthwise stage before final backbone block.
- **Risks:** Chain sensitivity: one bad shard invalidates all following shard-level comparisons.
- **Study notes:** Another standard micro-shard (`7,760` bytes).

### `025.tflite`
- **Purpose:** Depthwise block for `Conv2d_13_depthwise` with upstream `Conv2d_12_pointwise/Relu6`.
- **Important symbols/config:** `.../Conv2d_13_depthwise/depthwise_Fold_bias`, `.../weights_quant/FakeQuantWithMinMaxVars`, `.../Relu6`.
- **Dependencies:** Prior pointwise stage output.
- **Integration role:** Final depthwise stage before logits transition.
- **Risks:** Larger than neighboring depthwise shards (`14,416` bytes), so verify expected tensor dimensions/constant buffers.
- **Study notes:** Good candidate to compare against `026.tflite`/`027.tflite` boundary when debugging tail-of-backbone issues.

### `027.tflite`
- **Purpose:** Transition from backbone to classifier head via `Logits/AvgPool_1a/AvgPool`; references `Conv2d_13_pointwise/Relu6`.
- **Important symbols/config:** `MobilenetV1/Logits/AvgPool_1a/AvgPool`, upstream `MobilenetV1/.../Conv2d_13_pointwise/Relu6`.
- **Dependencies:** Final pointwise backbone activation.
- **Integration role:** Spatial reduction before logits `1x1` conv and squeeze.
- **Risks:** Pool parameter interpretation (kernel/stride) is critical; mistakes propagate to all logits.
- **Study notes:** Very small control-style shard (`680` bytes), likely minimal ops with no large weight buffers.

### `029.tflite`
- **Purpose:** Logits post-processing step around `SpatialSqueeze`.
- **Important symbols/config:** `Logits/SpatialSqueeze`, `Logits/SpatialSqueeze_shape`, input marker `Logits/Conv2d_1c_1x1/BiasAdd`.
- **Dependencies:** Depends on logits conv output produced by prior shard (`028.tflite` in full sequence).
- **Integration role:** Removes singleton spatial dimensions before prediction reshape.
- **Risks:** Shape tensor mismatch can break final tensor rank expectations.
- **Study notes:** Tiny shape-transform shard (`768` bytes); inspect shape constants when debugging output layout.

### `030.tflite`
- **Purpose:** Final prediction tensor reshape.
- **Important symbols/config:** `Predictions/Reshape_1`, input marker `Logits/SpatialSqueeze`.
- **Dependencies:** Requires successful `SpatialSqueeze` output from `029.tflite`.
- **Integration role:** Last graph formatting step for classifier outputs.
- **Risks:** Even with numerically correct logits, wrong reshape semantics can produce misindexed classes.
- **Study notes:** Minimal terminal shard (`624` bytes), useful as an isolated shape/IO sanity test.

---

**Cross-file integration context (from repo):**
- These files are consumed by Teflon model tests via `TEFLON_TEST_DATA/models/...` discovery in `test_teflon.cpp` (`Models.Op` path mapping).
- Runtime/delegate parsing is tied to the local TFLite schema (`tflite-schema-v2.15.0.fbs`) and generated headers in `targets/teflon`.

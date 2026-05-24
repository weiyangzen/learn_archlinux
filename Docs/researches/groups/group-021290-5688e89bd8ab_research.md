### `000.tflite`
- **Purpose:** Initial MobileNetV2 stem micro-model (input -> first conv block).
- **Important symbols/config:** `input`, `MobilenetV2/Conv/Relu6`, `Conv2D_Fold_bias`, `weights_quant/FakeQuantWithMinMaxVars`, `TOCO Converted`, `TFL3`.
- **Dependencies & integration role:** Entry point shard; likely consumed by `001.tflite`.
- **Risks & study notes:** Legacy TOCO + quantized/folded params make it brittle for converter/version changes; inspect with Netron or `flatc` for exact tensor metadata.

### `001.tflite`
- **Purpose:** `expanded_conv/depthwise` stage shard.
- **Important symbols/config:** `expanded_conv/depthwise/Relu6`, `depthwise_Fold_bias`, `weights_quant/FakeQuantWithMinMaxVars`, plus upstream `Conv/Relu6`.
- **Dependencies & integration role:** Takes stem activation semantics from `000`; feeds project stage in `002`.
- **Risks & study notes:** Depthwise kernel semantics are backend-sensitive; verify channel multiplier/layout handling in teflon backend tests.

### `002.tflite`
- **Purpose:** `expanded_conv/project` + `add_fold` shard.
- **Important symbols/config:** `expanded_conv/project/add_fold`, `project/Conv2D_Fold_bias`, `project/weights_quant/FakeQuantWithMinMaxVars`, carries `expanded_conv/depthwise/Relu6`.
- **Dependencies & integration role:** Consumes depthwise output from `001`; output is the handoff into next expand shard (`003`).
- **Risks & study notes:** `add_fold` implies fused residual/add preprocessing; fusion mismatches can hide precision bugs.

### `003.tflite`
- **Purpose:** `expanded_conv_1/expand` shard.
- **Important symbols/config:** `expanded_conv_1/expand/Relu6`, `expand/Conv2D_Fold_bias`, `expand/weights_quant/FakeQuantWithMinMaxVars`; includes previous `expanded_conv/project/add_fold`.
- **Dependencies & integration role:** First block in next bottleneck sequence; feeds `004`.
- **Risks & study notes:** Expansion conv often drives MAC cost; useful for perf baselines per-op.

### `004.tflite`
- **Purpose:** `expanded_conv_1/depthwise` shard.
- **Important symbols/config:** `expanded_conv_1/depthwise/Relu6`, `depthwise_Fold_bias`, quant fake-quant node.
- **Dependencies & integration role:** Depends on `expanded_conv_1/expand` activation; feeds `005`.
- **Risks & study notes:** Check stride/padding assumptions (not obvious from raw dump); depthwise bugs often appear here first.

### `005.tflite`
- **Purpose:** `expanded_conv_1/project` + `add_fold`.
- **Important symbols/config:** `expanded_conv_1/project/add_fold`, `project/Conv2D_Fold_bias`, quant weights.
- **Dependencies & integration role:** Completes bottleneck-1; downstream input for `006`.
- **Risks & study notes:** Projection linearity + quant scaling strongly affects residual stability.

### `006.tflite`
- **Purpose:** `expanded_conv_2/expand` shard.
- **Important symbols/config:** `expanded_conv_2/expand/Relu6`, folded bias/quant weights; references `expanded_conv_1/project/add_fold`.
- **Dependencies & integration role:** Starts bottleneck-2 compute path; feeds `007`.
- **Risks & study notes:** Validate per-tensor/per-channel quant interpretation in backend.

### `007.tflite`
- **Purpose:** `expanded_conv_2/depthwise` shard.
- **Important symbols/config:** `expanded_conv_2/depthwise/Relu6`, `depthwise_Fold_bias`, fake-quant weights.
- **Dependencies & integration role:** Middle op of bottleneck-2; feeds `008`.
- **Risks & study notes:** Good shard for isolating depthwise correctness/perf regressions.

### `008.tflite`
- **Purpose:** `expanded_conv_2/project` + `add_fold`.
- **Important symbols/config:** `expanded_conv_2/project/add_fold`, project folded bias + quant weights.
- **Dependencies & integration role:** Completes main path before explicit residual add in `009`.
- **Risks & study notes:** If `add_fold` already fuses math, compare against `009` to avoid double-add interpretation errors.

### `009.tflite`
- **Purpose:** Explicit residual merge shard for bottleneck-2.
- **Important symbols/config:** `expanded_conv_2/add`, plus sources `expanded_conv_2/project/add_fold` and `expanded_conv_1/project/add_fold`.
- **Dependencies & integration role:** Residual join output consumed by `010`.
- **Risks & study notes:** Tensor shape/channel compatibility at add is critical; this is a high-value invariant check.

### `010.tflite`
- **Purpose:** `expanded_conv_3/expand` shard.
- **Important symbols/config:** `expanded_conv_3/expand/Relu6`, folded bias + quant weights; input symbol `expanded_conv_2/add`.
- **Dependencies & integration role:** Starts bottleneck-3 after residual merge; feeds `011`.
- **Risks & study notes:** Confirms graph continuity across add->expand transition.

### `011.tflite`
- **Purpose:** `expanded_conv_3/depthwise` shard.
- **Important symbols/config:** `expanded_conv_3/depthwise/Relu6`, depthwise folded bias, fake-quant weights.
- **Dependencies & integration role:** Middle of bottleneck-3; feeds `012`.
- **Risks & study notes:** Another depthwise checkpoint for backend kernel parity.

### `012.tflite`
- **Purpose:** `expanded_conv_3/project` + `add_fold`.
- **Important symbols/config:** `expanded_conv_3/project/add_fold`, project folded bias/quant weights.
- **Dependencies & integration role:** Output used by `013` (no explicit add shard immediately after).
- **Risks & study notes:** Suggests a non-residual transition or folded residual; verify against full network graph.

### `013.tflite`
- **Purpose:** `expanded_conv_4/expand` shard.
- **Important symbols/config:** `expanded_conv_4/expand/Relu6`, folded bias + quant weights; input from `expanded_conv_3/project/add_fold`.
- **Dependencies & integration role:** Starts bottleneck-4 path; feeds `014`.
- **Risks & study notes:** Good place to verify channel expansion scaling progression.

### `014.tflite`
- **Purpose:** `expanded_conv_4/depthwise` shard.
- **Important symbols/config:** `expanded_conv_4/depthwise/Relu6`, depthwise folded bias, quant weights.
- **Dependencies & integration role:** Mid bottleneck-4; feeds `015`.
- **Risks & study notes:** Depthwise op count is high across set; ensure deterministic test tolerances.

### `015.tflite`
- **Purpose:** `expanded_conv_4/project` + `add_fold`.
- **Important symbols/config:** `expanded_conv_4/project/add_fold`, project folded bias/quant.
- **Dependencies & integration role:** Main-path output for explicit add in `016`.
- **Risks & study notes:** Keep an eye on quant scale alignment before add.

### `016.tflite`
- **Purpose:** Residual add shard for bottleneck-4.
- **Important symbols/config:** `expanded_conv_4/add`, inputs include `expanded_conv_4/project/add_fold` and `expanded_conv_3/project/add_fold`.
- **Dependencies & integration role:** Residual-merged activation passed to `017`.
- **Risks & study notes:** Shape equality at add is a must-check in parser/runtime.

### `017.tflite`
- **Purpose:** `expanded_conv_5/expand` shard.
- **Important symbols/config:** `expanded_conv_5/expand/Relu6`, folded bias, quant weights; input `expanded_conv_4/add`.
- **Dependencies & integration role:** Starts bottleneck-5; feeds `018`.
- **Risks & study notes:** Add->expand transition validation point.

### `018.tflite`
- **Purpose:** `expanded_conv_5/depthwise` shard.
- **Important symbols/config:** `expanded_conv_5/depthwise/Relu6`, depthwise folded bias, fake-quant weights.
- **Dependencies & integration role:** Mid bottleneck-5; feeds `019`.
- **Risks & study notes:** Kernel correctness and border handling are likely failure modes.

### `019.tflite`
- **Purpose:** `expanded_conv_5/project` + `add_fold`.
- **Important symbols/config:** `expanded_conv_5/project/add_fold`, project folded bias/quant.
- **Dependencies & integration role:** Output used by residual add shard `020`.
- **Risks & study notes:** Verify projection output scale before add.

### `020.tflite`
- **Purpose:** Residual add shard for bottleneck-5.
- **Important symbols/config:** `expanded_conv_5/add`, references `expanded_conv_5/project/add_fold` and `expanded_conv_4/add`.
- **Dependencies & integration role:** Produces merged tensor for `021`.
- **Risks & study notes:** Long skip path adds sensitivity to accumulation/quant rounding.

### `021.tflite`
- **Purpose:** `expanded_conv_6/expand` shard.
- **Important symbols/config:** `expanded_conv_6/expand/Relu6`, folded bias/quant weights; input `expanded_conv_5/add`.
- **Dependencies & integration role:** Starts bottleneck-6; feeds `022`.
- **Risks & study notes:** Good continuity check across block index changes.

### `022.tflite`
- **Purpose:** `expanded_conv_6/depthwise` shard.
- **Important symbols/config:** `expanded_conv_6/depthwise/Relu6`, depthwise folded bias, quant weights.
- **Dependencies & integration role:** Mid bottleneck-6; feeds `023`.
- **Risks & study notes:** Small spatial/channel variants can expose backend edge cases.

### `023.tflite`
- **Purpose:** `expanded_conv_6/project` + `add_fold`.
- **Important symbols/config:** `expanded_conv_6/project/add_fold`, folded bias, quant weights.
- **Dependencies & integration role:** Feeds `024` (likely stride/channel transition zone).
- **Risks & study notes:** If residual omitted here, compare with reference architecture to confirm expected break in skip.

### `024.tflite`
- **Purpose:** `expanded_conv_7/expand` shard.
- **Important symbols/config:** `expanded_conv_7/expand/Relu6`, folded bias/quant; input `expanded_conv_6/project/add_fold`.
- **Dependencies & integration role:** Starts bottleneck-7; feeds `025`.
- **Risks & study notes:** Transition to high-channel phase; perf pressure rises.

### `025.tflite`
- **Purpose:** `expanded_conv_7/depthwise` shard.
- **Important symbols/config:** `expanded_conv_7/depthwise/Relu6`, depthwise folded bias, quant weights.
- **Dependencies & integration role:** Mid bottleneck-7; feeds `026`.
- **Risks & study notes:** Maintain consistent depthwise implementation across all similar shards.

### `026.tflite`
- **Purpose:** `expanded_conv_7/project` + `add_fold`.
- **Important symbols/config:** `expanded_conv_7/project/add_fold`, project folded bias, quant weights.
- **Dependencies & integration role:** Main path for residual add in `027`.
- **Risks & study notes:** Projection quant mismatch can cause add saturation later.

### `027.tflite`
- **Purpose:** Residual add shard for bottleneck-7.
- **Important symbols/config:** `expanded_conv_7/add`, combines `expanded_conv_7/project/add_fold` + `expanded_conv_6/project/add_fold`.
- **Dependencies & integration role:** Produces merged activation for `028`.
- **Risks & study notes:** Verify that both inputs share identical tensor layout/order.

### `028.tflite`
- **Purpose:** `expanded_conv_8/expand` shard.
- **Important symbols/config:** `expanded_conv_8/expand/Relu6`, folded bias/quant weights; input `expanded_conv_7/add`.
- **Dependencies & integration role:** Starts bottleneck-8; feeds `029`.
- **Risks & study notes:** Another add->expand boundary; useful for pipeline smoke tests.

### `029.tflite`
- **Purpose:** `expanded_conv_8/depthwise` shard.
- **Important symbols/config:** `expanded_conv_8/depthwise/Relu6`, depthwise folded bias, quant weights.
- **Dependencies & integration role:** Mid bottleneck-8; feeds `030`.
- **Risks & study notes:** Depthwise op plus heavy quantization data suggests good stress target for teflon tests.

### `030.tflite`
- **Purpose:** `expanded_conv_8/project` + `add_fold`.
- **Important symbols/config:** `expanded_conv_8/project/add_fold`, project folded bias/quant.
- **Dependencies & integration role:** Output participates in `031` residual add.
- **Risks & study notes:** Confirm folded-add semantics before explicit add stage.

### `031.tflite`
- **Purpose:** Residual add shard for bottleneck-8.
- **Important symbols/config:** `expanded_conv_8/add`, sources include `expanded_conv_8/project/add_fold` and `expanded_conv_7/add`.
- **Dependencies & integration role:** Produces merged tensor consumed by `032`.
- **Risks & study notes:** Deep skip chain makes numerical drift checks important.

### `032.tflite`
- **Purpose:** `expanded_conv_9/expand` shard.
- **Important symbols/config:** `expanded_conv_9/expand/Relu6`, folded bias/quant weights; input `expanded_conv_8/add`.
- **Dependencies & integration role:** Starts bottleneck-9; feeds `033`.
- **Risks & study notes:** Keep parity checks with earlier expand shards; same pattern, different params.

### `033.tflite`
- **Purpose:** `expanded_conv_9/depthwise` shard.
- **Important symbols/config:** `expanded_conv_9/depthwise/Relu6`, `depthwise_Fold_bias`, `weights_quant/FakeQuantWithMinMaxVars`, carries `expanded_conv_9/expand/Relu6`.
- **Dependencies & integration role:** Partial view of bottleneck-9 middle stage; likely followed by a project/add shard not included in this work item.
- **Risks & study notes:** Work item ends mid-block; defer final path validation until downstream shard(s) are analyzed.

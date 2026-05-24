## FILE: `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/mobilenetv1/000.tflite`
- **Purpose:** First MobileNetV1 test shard; starts the graph from `input` through `Conv2d_0` to `Relu6`.
- **Important symbols/config:** `TFL3`, `TOCO Converted.`, `MobilenetV1/.../Conv2d_0/Relu6`, `.../Conv2d_0/Conv2D_Fold_bias`, `.../weights_quant/FakeQuantWithMinMaxVars`, `input`.
- **Dependencies:** TFLite FlatBuffer runtime/schema; quantized Conv2D + folded bias + ReLU6 support in teflon.
- **Integration role:** Produces the activation consumed by `001.tflite` (`Conv2d_0/Relu6`).
- **Risks:** Legacy TOCO export; quantization min/max correctness is critical; binary-only artifact is hard to diff/review.
- **Study notes:** Decode with Netron/flatc to confirm tensor shapes/scales and operator codes.

## FILE: `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/mobilenetv1/001.tflite`
- **Purpose:** Depthwise stage for block 1 (`Conv2d_1_depthwise`).
- **Important symbols/config:** `.../Conv2d_1_depthwise/Relu6`, `.../depthwise_Fold_bias`, `.../weights_quant/FakeQuantWithMinMaxVars`, input tensor named `.../Conv2d_0/Relu6`.
- **Dependencies:** DepthwiseConv2D int8/uint8 path, bias add, ReLU6.
- **Integration role:** Consumes output of `000`; emits `Conv2d_1_depthwise/Relu6` for `002`.
- **Risks:** Depthwise kernel/channel multiplier handling and quantized bias scale alignment.
- **Study notes:** Verify per-channel quantization behavior for depthwise weights.

## FILE: `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/mobilenetv1/002.tflite`
- **Purpose:** Pointwise stage for block 1 (`Conv2d_1_pointwise`).
- **Important symbols/config:** `.../Conv2d_1_pointwise/Relu6`, `.../Conv2D_Fold_bias`, `.../weights_quant/FakeQuantWithMinMaxVars`, input `.../Conv2d_1_depthwise/Relu6`.
- **Dependencies:** 1x1 Conv2D quantized kernel path + folded bias + ReLU6.
- **Integration role:** Bridges block-1 depthwise output to block-2 depthwise input (`003`).
- **Risks:** 1x1 convolution accumulator range/saturation; channel reorder mistakes.
- **Study notes:** Check output tensor quant params against next shard input requirements.

## FILE: `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/mobilenetv1/003.tflite`
- **Purpose:** Depthwise stage for block 2 (`Conv2d_2_depthwise`).
- **Important symbols/config:** `.../Conv2d_2_depthwise/Relu6`, `.../depthwise_Fold_bias`, `.../weights_quant/FakeQuantWithMinMaxVars`, input `.../Conv2d_1_pointwise/Relu6`.
- **Dependencies:** Quantized DepthwiseConv2D operator stack.
- **Integration role:** Continues separable-conv chain; output feeds `004`.
- **Risks:** Same depthwise quantization pitfalls as `001`, plus propagation of prior rounding error.
- **Study notes:** Compare expected activation range pre/post ReLU6 clamp.

## FILE: `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/mobilenetv1/004.tflite`
- **Purpose:** Pointwise stage for block 2 (`Conv2d_2_pointwise`).
- **Important symbols/config:** `.../Conv2d_2_pointwise/Relu6`, `.../Conv2D_Fold_bias`, `.../weights_quant/FakeQuantWithMinMaxVars`, input `.../Conv2d_2_depthwise/Relu6`.
- **Dependencies:** Quantized Conv2D + bias + ReLU6.
- **Integration role:** Feeds block-3 depthwise shard (`005`).
- **Risks:** Bias folding mismatch or incorrect output scale can cascade into later shards.
- **Study notes:** Validate this shard in isolation, then in pair with `003` to localize regressions.

## FILE: `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/mobilenetv1/005.tflite`
- **Purpose:** Depthwise stage for block 3 (`Conv2d_3_depthwise`).
- **Important symbols/config:** `.../Conv2d_3_depthwise/Relu6`, `.../depthwise_Fold_bias`, `.../weights_quant/FakeQuantWithMinMaxVars`, input `.../Conv2d_2_pointwise/Relu6`.
- **Dependencies:** Depthwise quantized execution path.
- **Integration role:** Output is consumed by pointwise block-3 shard (`006`).
- **Risks:** Per-channel scales and bias quant can diverge from backend assumptions.
- **Study notes:** Confirm backend uses same kernel layout/orientation expected by TFLite op.

## FILE: `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/mobilenetv1/006.tflite`
- **Purpose:** Pointwise stage for block 3 (`Conv2d_3_pointwise`).
- **Important symbols/config:** `.../Conv2d_3_pointwise/Relu6`, `.../Conv2D_Fold_bias`, `.../weights_quant/FakeQuantWithMinMaxVars`, input `.../Conv2d_3_depthwise/Relu6`.
- **Dependencies:** Quantized 1x1 Conv2D and activation clamp.
- **Integration role:** Connects to `007` (block-4 depthwise).
- **Risks:** Large channel-mix operation may stress accumulator precision.
- **Study notes:** Useful checkpoint shard for profiling pointwise-heavy cost.

## FILE: `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/mobilenetv1/007.tflite`
- **Purpose:** Depthwise stage for block 4 (`Conv2d_4_depthwise`).
- **Important symbols/config:** `.../Conv2d_4_depthwise/Relu6`, `.../depthwise_Fold_bias`, `.../weights_quant/FakeQuantWithMinMaxVars`, input `.../Conv2d_3_pointwise/Relu6`.
- **Dependencies:** Depthwise Conv2D quant pipeline.
- **Integration role:** Produces activation for `008` pointwise stage.
- **Risks:** Depthwise channel mapping errors often appear only at intermediate blocks.
- **Study notes:** Pair-run with `008` to validate block-4 separable conv end-to-end.

## FILE: `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/mobilenetv1/008.tflite`
- **Purpose:** Pointwise stage for block 4 (`Conv2d_4_pointwise`).
- **Important symbols/config:** `.../Conv2d_4_pointwise/Relu6`, `.../Conv2D_Fold_bias`, `.../weights_quant/FakeQuantWithMinMaxVars`, input `.../Conv2d_4_depthwise/Relu6`.
- **Dependencies:** Quantized Conv2D backend path.
- **Integration role:** Emits tensor used by `009` depthwise stage.
- **Risks:** Potential backend differences in fused bias+activation behavior.
- **Study notes:** Good shard to compare teflon vs reference CPU delegate numerically.

## FILE: `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/mobilenetv1/009.tflite`
- **Purpose:** Depthwise stage for block 5 (`Conv2d_5_depthwise`).
- **Important symbols/config:** `.../Conv2d_5_depthwise/Relu6`, `.../depthwise_Fold_bias`, `.../weights_quant/FakeQuantWithMinMaxVars`, input `.../Conv2d_4_pointwise/Relu6`.
- **Dependencies:** Depthwise quantized op support.
- **Integration role:** Feeds `010` (`Conv2d_5_pointwise`).
- **Risks:** Repeated quantized clamping through many shards can hide small drift until later layers.
- **Study notes:** Track dequantized error statistics here vs earlier depthwise shards.

## FILE: `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/mobilenetv1/010.tflite`
- **Purpose:** Pointwise stage for block 5 (`Conv2d_5_pointwise`).
- **Important symbols/config:** `.../Conv2d_5_pointwise/Relu6`, `.../Conv2D_Fold_bias`, `.../weights_quant/FakeQuantWithMinMaxVars`, input `.../Conv2d_5_depthwise/Relu6`.
- **Dependencies:** Quantized 1x1 Conv2D path.
- **Integration role:** Output becomes input to `011` depthwise stage.
- **Risks:** Backend kernel selection/perf and numeric consistency for mid/late network layers.
- **Study notes:** Compare runtime and output checksum with prior pointwise shards (`002/004/006/008`).

## FILE: `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/mobilenetv1/011.tflite`
- **Purpose:** Depthwise stage for block 6 (`Conv2d_6_depthwise`) in this sequence.
- **Important symbols/config:** `.../Conv2d_6_depthwise/Relu6`, `.../depthwise_Fold_bias`, `.../weights_quant/FakeQuantWithMinMaxVars`, input `.../Conv2d_5_pointwise/Relu6`.
- **Dependencies:** Same depthwise quant stack; `TFL3` + `TOCO Converted.` metadata pattern persists.
- **Integration role:** Continues the staged MobileNetV1 execution chain beyond the first 11 shards.
- **Risks:** If this shard fails, issue may be cumulative quant drift or a depthwise-specific backend bug.
- **Study notes:** Next pass should map `012+` to confirm full-chain continuity and locate first divergence point in staged execution.

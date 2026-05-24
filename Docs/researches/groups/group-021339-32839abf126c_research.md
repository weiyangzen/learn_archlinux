## `082.tflite`
- Purpose: Quantized YOLOX block fixture, centered on two conv-add-relu tensors: `...relu_56/...convolution_56...Const_76` and `...relu_57/...convolution_60...Const_72`.
- Important symbols/config: `TFL3`, `serving_default`, `MLIR Converted.`, `tfl.pseudo_qconst68`, `tfl.pseudo_qconst69`.
- Dependencies: TFLite FlatBuffer runtime; quantized constants (`pseudo_qconst*`); delegate/operator support for Conv/Add/ReLU.
- Integration role (inferred from names): Produces feature tensors later fused by concat stages (notably `concat_11` in neighboring shards).
- Risks: Quantization parameter drift across shards; binary fixture is opaque in review; tensor-name coupling is brittle.
- Study notes: Decode with FlatBuffers schema to confirm tensor dtypes/scales and exact producer-consumer edges.

## `083.tflite`
- Purpose: Mixed shard containing a conv-add-relu path (`relu_53`) plus an explicit concat output tensor (`tf.concat_9/concat`).
- Important symbols/config: `serving_default`, `MLIR Converted.`, `tfl.pseudo_qconst66`, `tfl.pseudo_qconst67`.
- Dependencies: Conv/Add/ReLU + Concat operator coverage in TFLite/delegate.
- Integration role (inferred): Likely provides the `relu_53` branch used by later concat fusion (`concat_11`).
- Risks: If concat input ordering changes between shards, downstream numerics can silently diverge.
- Study notes: Verify `concat_9` output shape and channel order against adjacent model pieces.

## `084.tflite`
- Purpose: Very small glue shard for `model_6/tf.concat_11/concat`.
- Important symbols/config: Inputs named from `relu_53` branch and `relu_57` branch; `MLIR Converted.` marker present.
- Dependencies: Primarily Concat op behavior (shape/rank compatibility), minimal/no weight payload.
- Integration role (inferred): Structural merge point between two feature branches.
- Risks: High sensitivity to dimension mismatch; tiny shard can fail only at runtime if upstream metadata shifts.
- Study notes: Treat as a topology checkpoint; validate exact concat axis from decoded op options.

## `085.tflite`
- Purpose: Quantized compute shard around `relu_58` (`...convolution_61...Const_70`) with `concat_11` present as linked tensor context.
- Important symbols/config: `tfl.pseudo_qconst64`, `tfl.pseudo_qconst65`, `serving_default`, `MLIR Converted.`.
- Dependencies: Quantized Conv/Add/ReLU path plus compatibility with prior concat output.
- Integration role (inferred): Consumes concat-fused feature map and emits next activation stage (`relu_58`).
- Risks: Cross-shard scale/zero-point mismatch and channel-layout assumptions.
- Study notes: Confirm whether `concat_11` is true input vs. side reference by inspecting subgraph IO arrays.

## `086.tflite`
- Purpose: Tiny padding shard for `model_6/tf.compat.v1.pad_6/Pad`.
- Important symbols/config: `arith.constant` present (pad spec tensor), references `relu_58` tensor name, `MLIR Converted.`.
- Dependencies: Pad op semantics + constant tensor correctness.
- Integration role (inferred): Applies spatial/channel padding between compute stages.
- Risks: Wrong padding values/ordering can distort all downstream detections.
- Study notes: Decode `arith.constant` payload to confirm pad matrix and mode.

## `087.tflite`
- Purpose: Large quantized shard combining padded input context (`pad_6`) with next conv-add-relu stage (`relu_59`, `convolution_62`, `Const_67`).
- Important symbols/config: `tfl.pseudo_qconst62`, `tfl.pseudo_qconst63`, `serving_default`, `MLIR Converted.`.
- Dependencies: Pad + quantized Conv/Add/ReLU support and quantized weight decoding.
- Integration role (inferred): Major compute step after padding; likely emits branch used by later concat.
- Risks: Biggest payload in this group, so highest chance of quantized-weights corruption or delegate kernel edge cases.
- Study notes: Prioritize this file for per-op checksum/regression coverage.

## `088.tflite`
- Purpose: Small concat glue shard for `model_6/tf.concat_12/concat`.
- Important symbols/config: Inputs include `relu_36/...convolution_36...Const_105` and `relu_59/...convolution_62...Const_67`; `MLIR Converted.`.
- Dependencies: Concat op and strict tensor-shape alignment between an earlier branch (`relu_36`) and current branch (`relu_59`).
- Integration role (inferred): Cross-stage feature fusion point.
- Risks: Hidden branch skew (resolution/channels) can pass compile but fail delegate execution.
- Study notes: Validate that both concat inputs share expected spatial dims.

## `089.tflite`
- Purpose: Quantized compute shard around `relu_63` (`...convolution_66...Const_65`) with `concat_12` linkage.
- Important symbols/config: `tfl.pseudo_qconst60`, `tfl.pseudo_qconst61`, `serving_default`, `MLIR Converted.`.
- Dependencies: Quantized Conv/Add/ReLU path consuming prior concat output.
- Integration role (inferred): Downstream stage after `concat_12`; continues YOLOX feature-head processing.
- Risks: Final-stage quantization errors here can disproportionately affect detection head logits.
- Study notes: Check this shard jointly with `088` in sequence tests to catch fusion-to-compute interface issues.

**Cross-group note:** These eight files look like a contiguous YOLOX sub-chain split into per-op/per-cluster TFLite fixtures; most conclusions above are inferred from embedded tensor/op names, not full decoded graph metadata.

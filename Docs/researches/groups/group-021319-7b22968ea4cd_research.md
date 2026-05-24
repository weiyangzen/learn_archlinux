## [055.tflite](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/targets/teflon/tests/models/movenetthunder/055.tflite)
- **Purpose:** Binary TFLite (`TFL3`) test artifact for a **MoveNet Thunder** subgraph around `block_13_expand` / depthwise / BN / `Relu6`, with a residual input marker `block_12_add/add`.
- **Important symbols/config seen in blob:** `serving_default`, `main`, `MLIR Converted.`, and long tensor/op provenance names:
  - `.../block_13_expand/Conv2D`
  - `.../block_13_depthwise/depthwise`
  - `.../block_13_depthwise_BN/FusedBatchNormV3`
  - `.../block_13_expand_BN/FusedBatchNormV3`
  - `.../block_13_expand_relu/Relu6`
  - `.../block_12_add/add`
- **Dependencies implied:** TensorFlow Lite FlatBuffer runtime + builtin ops for Conv2D/DepthwiseConv2D + fused activation/BN patterns represented by converted graph nodes.
- **Integration role:** Fixture model in Mesa Teflon tests; likely used to validate delegate/compiler handling of this specific fused MBConv-style segment from MoveNet Thunder.
- **Risks:** Opaque binary-only review; converter-version coupling (`MLIR Converted.`); potential fragility if backend pattern-matching expects exact op ordering/naming or quantization metadata.
- **Study notes:** Decode with FlatBuffers tooling (`flatc`) to inspect operator codes, tensor shapes, and quant params; compare numerics against CPU TFLite reference for this subgraph.

## [056.tflite](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/targets/teflon/tests/models/movenetthunder/056.tflite)
- **Purpose:** Adjacent MoveNet Thunder shard, centered on `block_13_depthwise` output path (`depthwise_BN` + `Relu6`), still carrying links to upstream `block_13_expand` provenance.
- **Important symbols/config seen in blob:** `TFL3`, `serving_default`, `main`, `MLIR Converted.`, plus:
  - `.../block_13_depthwise_relu/Relu6`
  - `.../block_13_depthwise_BN/FusedBatchNormV3`
  - `.../block_13_depthwise/depthwise`
  - and repeated upstream chain including `.../block_13_expand/Conv2D`
- **Dependencies implied:** Same TFLite FlatBuffer and builtin op support, with emphasis on DepthwiseConv2D + fused post-ops.
- **Integration role:** Companion fixture to 055; appears to isolate/cover another step of the same block-13 pipeline for backend validation granularity.
- **Risks:** Same binary opacity and converter coupling; additional risk of silent regression in fused depthwise handling (activation placement, scale/zero-point propagation).
- **Study notes:** Diff decoded JSON of 055 vs 056 to map exact subgraph boundaries; verify operator/tensor count and IO tensors to confirm which stage each file targets.

## [sources/graphics/mesa/src/gallium/targets/teflon/tests/models/movenetlightning/051.tflite](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/targets/teflon/tests/models/movenetlightning/051.tflite)
- Purpose: Serialized TFLite subgraph fragment for MoveNet Lightning `block_12_expand` path (expand `Conv2D` + `FusedBatchNormV3` + `Relu6` naming sequence is present).
- Important symbols/configuration: `TFL3`, `serving_default`, `main`, `MLIR Converted`; key tensor/op names include `block_11_add/add`, `block_12_expand/Conv2D`, `block_12_expand_BN/FusedBatchNormV3`, `block_12_expand_relu/Relu6`.
- Dependencies: Appears to consume `block_11_add/add` output from an earlier residual stage; naming also references downstream `block_13_depthwise_*` context.
- Integration role: Likely the entry step of inverted residual block 12, feeding the depthwise phase captured in later files.
- Risks: Binary-only view hides operator options/shapes/quant scales; name drift (`Conv2D`/`Conv2D1` patterns elsewhere) can break name-based tooling.
- Study notes: Decode with TFLite schema (`flatc`/Netron) to confirm exact op list, tensor IDs, and quantization parameters before using as a correctness oracle.

## [sources/graphics/mesa/src/gallium/targets/teflon/tests/models/movenetlightning/052.tflite](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/targets/teflon/tests/models/movenetlightning/052.tflite)
- Purpose: Fragment centered on `block_12_depthwise` stage (`depthwise` + BN + ReLU6 naming chain).
- Important symbols/configuration: `block_12_depthwise/depthwise`, `block_12_depthwise_BN/FusedBatchNormV3`, `block_12_depthwise_relu/Relu6`; also includes context strings for `block_12_expand_*` and `block_13_depthwise_*`; contains `MLIR Converted`.
- Dependencies: Likely takes block-12 expand output (from 051) and propagates toward block-12 project.
- Integration role: Middle step of block 12 in MobileNetV2-style IRB pipeline.
- Risks: Mixed context strings from adjacent ops can confuse static parsers if they assume one-name-per-op semantics.
- Study notes: Verify whether this file is a single-op artifact or a small fused segment by extracting actual `OperatorCode` entries.

## [sources/graphics/mesa/src/gallium/targets/teflon/tests/models/movenetlightning/053.tflite](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/targets/teflon/tests/models/movenetlightning/053.tflite)
- Purpose: Block-12 projection fragment; naming indicates `block_12_project/Conv2D` with BN, plus linkage to `kpt_regress_0/separable_conv2d_5/separable_conv2d`.
- Important symbols/configuration: `block_12_project_BN/FusedBatchNormV3`, `block_12_project/Conv2D1` and `block_12_project/Conv2D` both appear; upstream `block_12_depthwise_*` lineage is embedded.
- Dependencies: Consumes block-12 depthwise output; may also be wired into keypoint regression branch via the `kpt_regress_0` symbol.
- Integration role: Projection/output transform of block 12, producing one input to residual add.
- Risks: Dual naming (`Conv2D` vs `Conv2D1`) is a practical hazard for fragile test scripts that match exact names.
- Study notes: Confirm whether regression-head naming is true data dependency or just preserved graph provenance metadata.

## [sources/graphics/mesa/src/gallium/targets/teflon/tests/models/movenetlightning/054.tflite](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/targets/teflon/tests/models/movenetlightning/054.tflite)
- Purpose: Small residual-add artifact for `block_12_add/add`.
- Important symbols/configuration: Explicit names are compact: `block_12_add/add`, `block_11_add/add`, and `block_12_project_BN.../Conv2D1`; includes `MLIR Converted`.
- Dependencies: Combines shortcut (`block_11_add/add`) with projected branch output from block 12.
- Integration role: Closes block 12 residual path and creates the tensor consumed by block 13 expand (seen in 055).
- Risks: Add-node correctness is highly shape/scale sensitive; hidden quant params make silent saturation/rounding regressions possible.
- Study notes: Good target for focused unit tests because behavior should be simple and deterministic once input tensors are fixed.

## [sources/graphics/mesa/src/gallium/targets/teflon/tests/models/movenetlightning/055.tflite](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/targets/teflon/tests/models/movenetlightning/055.tflite)
- Purpose: Block-13 expand fragment (`block_13_expand/Conv2D` + BN + ReLU6 path), analogous to 051 but one stage later.
- Important symbols/configuration: `block_13_expand_relu/Relu6`, `block_13_expand_BN/FusedBatchNormV3`, `block_13_expand/Conv2D`, with input context `block_12_add/add`; `MLIR Converted` present.
- Dependencies: Appears to consume residual output from 054 (`block_12_add/add`).
- Integration role: Entry of inverted residual block 13, feeding depthwise stage in 056.
- Risks: Large opaque constant blob; any quantization mismatch here will cascade through subsequent block-13 ops.
- Study notes: Compare decoded quant scales/options against 051 to verify expected architectural repetition between block 12 and 13 expand stages.

## [sources/graphics/mesa/src/gallium/targets/teflon/tests/models/movenetlightning/056.tflite](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/targets/teflon/tests/models/movenetlightning/056.tflite)
- Purpose: Block-13 depthwise fragment (`depthwise` + BN + ReLU6).
- Important symbols/configuration: `block_13_depthwise/depthwise`, `block_13_depthwise_BN/FusedBatchNormV3`, `block_13_depthwise_relu/Relu6`; includes upstream `block_13_expand_*` context.
- Dependencies: Expected input is block-13 expand output from 055.
- Integration role: Middle stage of block 13, preceding project/add artifacts not included in this work item.
- Risks: Partial-file analysis can misrepresent whole-block behavior; true graph boundaries require schema-level inspection.
- Study notes: Next pass should extract tensor index mapping and operator list to confirm exact handoff from 055 and identify the downstream consumer stage.

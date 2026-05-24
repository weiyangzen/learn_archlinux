### `044.tflite`
- **Purpose**: shard for **block 10 expand path** (`Conv2D -> BN -> Relu6` lineage), consuming `block_9_add/add`.
- **Important symbols/config**:
  - `serving_default`
  - `MLIR Converted.`
  - Long op name chain ending in `block_10_expand/Conv2D`
  - Explicit input provenance string: `.../block_9_add/add`
- **Dependencies**:
  - TFLite FlatBuffer runtime/importer (TFL3 header).
  - Upstream shard output from block 9 residual add.
- **Integration role**:
  - Entry point of this work-item slice; starts MBConv-style block 10 expansion.
- **Risks**:
  - Binary-only artifact: hard to diff semantically; fragile if regenerated with different converter/toolchain.
- **Study notes**:
  - File size (~37.8 KB) and embedded quantized blobs suggest operator + packed params, not just graph wiring.

### `045.tflite`
- **Purpose**: shard for **block 10 depthwise stage** (`depthwise -> BN -> Relu6` lineage).
- **Important symbols/config**:
  - `block_10_depthwise/depthwise`
  - `block_10_depthwise_BN/FusedBatchNormV3`
  - `block_10_depthwise_relu/Relu6`
- **Dependencies**:
  - Upstream block 10 expand output (from prior shard).
- **Integration role**:
  - Middle of block 10; transitions expand features into depthwise filtering.
- **Risks**:
  - Embedded naming includes mixed long ancestry strings; easy to misread actual active op boundary without full FlatBuffer decode.
- **Study notes**:
  - Much smaller than 044/046 (~17.2 KB), consistent with depthwise-stage shard footprint.

### `046.tflite`
- **Purpose**: shard for **block 10 project stage** (`Conv2D1`/project BN lineage), bridging toward next block.
- **Important symbols/config**:
  - `block_10_project/Conv2D1`
  - `block_10_project_BN/FusedBatchNormV3`
  - `kpt_regress_0/separable_conv2d_5/separable_conv2d` appears in provenance string
- **Dependencies**:
  - Upstream depthwise output from block 10.
- **Integration role**:
  - Closing stage of block 10 bottleneck (project back to residual channel width).
- **Risks**:
  - Presence of both `Conv2D1` and `Conv2D` strings can cause confusion in tooling/scripts that key on exact node names.
- **Study notes**:
  - Size (~42.1 KB) indicates substantial parameter payload for projection.

### `047.tflite`
- **Purpose**: shard for **block 11 expand stage**, consuming block 10 project output.
- **Important symbols/config**:
  - `block_11_expand/Conv2D`
  - `block_11_expand_BN/FusedBatchNormV3`
  - `block_11_expand_relu/Relu6`
  - Upstream reference includes `block_10_project/.../Conv2D1`
- **Dependencies**:
  - Output of block 10 project shard (`046.tflite` path).
- **Integration role**:
  - Starts next bottleneck block (block 11 expansion).
- **Risks**:
  - Embedded provenance includes `block_13_depthwise...` strings alongside block 11 names; can mislead static greps.
- **Study notes**:
  - Largest in this subset (~74.2 KB), likely due expanded-channel weight volume.

### `048.tflite`
- **Purpose**: shard for **block 11 depthwise stage**.
- **Important symbols/config**:
  - `block_11_depthwise/depthwise`
  - `block_11_depthwise_BN/FusedBatchNormV3`
  - `block_11_depthwise_relu/Relu6`
- **Dependencies**:
  - Upstream block 11 expand output (`047.tflite`).
- **Integration role**:
  - Middle operation stage in block 11 (depthwise filtering).
- **Risks**:
  - Mixed `block_13_depthwise...` provenance text again suggests converter naming carryover; not safe to infer full topology from string grep alone.
- **Study notes**:
  - Moderate size (~24.8 KB), consistent with depthwise shard + metadata.

### `049.tflite`
- **Purpose**: shard for **block 11 project stage** (`Conv2D1`/project BN lineage).
- **Important symbols/config**:
  - `block_11_project/Conv2D1`
  - `block_11_project_BN/FusedBatchNormV3`
  - Source side references block 11 depthwise chain
- **Dependencies**:
  - Upstream block 11 depthwise output (`048.tflite`).
- **Integration role**:
  - Final projection before residual merge.
- **Risks**:
  - Same `Conv2D1` vs `Conv2D` naming ambiguity for node-targeted automation.
- **Study notes**:
  - Size (~60.9 KB) aligns with projection weights.

### `050.tflite`
- **Purpose**: **residual add shard** for block 11 (`block_11_add/add`), merging projected block 11 output with skip path from block 10 project.
- **Important symbols/config**:
  - `block_11_add/add`
  - Two explicit upstream references:
    - `block_11_project.../Conv2D1`
    - `block_10_project.../Conv2D1`
  - `MLIR Converted.`
- **Dependencies**:
  - Requires both prior residual branch tensors (from block 10 and block 11 project paths).
- **Integration role**:
  - Residual closure point of block 11; critical graph join node.
- **Risks**:
  - Add-node shape/channel mismatch would fail at runtime; this shard is highly sensitive to upstream tensor contract stability.
  - CI evidence: `Models.Op/movenetlightning_050` is explicitly skipped on `rocket-rk3588`, indicating backend fragility around this op/path.
- **Study notes**:
  - Very small (~2.2 KB), consistent with mostly graph wiring + minimal constants for an elementwise op.

---

**Cross-file flow (044→050)**: `block_9_add` → block10 expand/depthwise/project → block11 expand/depthwise/project → `block_11_add`.  
This is a clean MBConv-style progression split into per-op test shards for teflon op-level validation.

### FILE: `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/movenetlightning/060.tflite`

- **Purpose**
  - FlatBuffer/TFLite artifact (`TFL3`) for a MoveNet Lightning subgraph used in Mesa Gallium `teflon` model tests.
  - Appears to cover **block_14 depthwise/project path** (with references into block_16 depthwise) in `center_net_mobile_net_v2fpn_feature_extractor`.

- **Important symbols/configuration observed**
  - Signature/default entrypoint: `serving_default`
  - Conversion marker: `MLIR Converted.`
  - Subgraph/function naming: `main`
  - Key op/name strings:
    - `.../block_14_project_BN/FusedBatchNormV3`
    - `.../block_15_project/Conv2D`
    - `.../block_14_project/Conv2D1`
    - `.../block_14_depthwise_relu/Relu6`
    - `.../block_14_depthwise_BN/FusedBatchNormV3`
    - `.../block_16_depthwise_BN/FusedBatchNormV3`
    - `.../block_16_depthwise/depthwise`
    - `.../block_14_depthwise/depthwise`
  - Large opaque tensor payloads indicate embedded weights/activations/quant params.

- **Dependencies**
  - TFLite FlatBuffer runtime support and schema-compatible tooling.
  - Test harness in Mesa `gallium/targets/teflon/tests` that loads per-layer/per-chunk MoveNet artifacts.
  - Logical graph dependency on adjacent MoveNet blocks (e.g., block_15/block_16 symbols are referenced).

- **Integration role**
  - Acts as a mid-network validation fixture for backend lowering/execution (conv/depthwise/bn/relu6 path).
  - Likely part of a sequence of numbered `.tflite` files that together exercise full model coverage in small graph slices.

- **Risks**
  - Binary-only asset: hard to diff/review semantically in source control.
  - If regenerated with different converter/version, silent numeric drift can break golden expectations.
  - Shape/quantization mismatches across neighboring block fixtures can cause backend test failures that are hard to localize.

- **Study notes**
  - Decode with Netron / `flatc` + TFLite schema to extract exact tensor dtypes, shapes, and op ordering.
  - Use `strings` + offset-aware dump to map symbol names to operator nodes.
  - Compare node/tensor metadata against neighboring files (`059/061`) to confirm block boundary assumptions.

---

### FILE: `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/movenetlightning/061.tflite`

- **Purpose**
  - Smaller FlatBuffer/TFLite fixture focused on **residual add** stage:
    - `.../block_14_add/add`
  - Continues MoveNet Lightning block-level test decomposition.

- **Important symbols/configuration observed**
  - Header/version: `TFL3`
  - Signature/default entrypoint: `serving_default`
  - Conversion marker: `MLIR Converted.`
  - Subgraph/function naming: `main`
  - Key op/name strings:
    - `.../block_14_add/add`
    - `.../block_14_project_BN/FusedBatchNormV3;.../block_15_project/Conv2D;.../block_14_project/Conv2D1`
    - `.../block_13_project_BN/FusedBatchNormV3;.../block_15_project/Conv2D;.../block_13_project/Conv2D1`
  - Indicates this add likely merges two branch outputs (skip + projected branch).

- **Dependencies**
  - Same TFLite interpreter/schema/toolchain expectations as other fixtures.
  - Upstream outputs from block_13/block_14 projection paths (as named in the graph strings).

- **Integration role**
  - Validates elementwise fusion/precision behavior around residual connection boundaries.
  - Useful checkpoint model in backend testing because add nodes are frequent precision/shape compatibility stress points.

- **Risks**
  - Ambiguity without decoded tensor metadata (cannot confirm exact dtypes/shapes from raw dump alone).
  - Backend regressions may appear here if broadcast/quant add rules differ from reference.
  - Asset corruption/regeneration can be hard to detect without automated model introspection checks.

- **Study notes**
  - Inspect with model analyzer to confirm:
    - exact input/output tensor shapes,
    - add op quantization scales/zero-points,
    - branch tensor provenance from block_13 vs block_14 paths.
  - Keep this fixture paired with neighboring block files for end-to-end residual path debugging.

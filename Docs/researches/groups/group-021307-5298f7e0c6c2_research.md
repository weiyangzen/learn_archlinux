## FILE: `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/movenetlightning/066.tflite`
- **Purpose:** Binary TensorFlow Lite shard for MoveNet Lightning, centered on `block_16_expand` flow and its link from `block_15_add`.
- **Important symbols/configuration:**  
  - FlatBuffer/TFLite header marker: `TFL3`  
  - Signature name: `serving_default`  
  - Conversion marker: `MLIR Converted.`  
  - Embedded op/tensor path strings include:  
    `.../block_16_expand/Conv2D`, `.../block_16_expand_BN/FusedBatchNormV3`, `.../block_16_expand_relu/Relu6`, `.../block_16_depthwise/depthwise`, `.../block_15_add/add`.
- **Dependencies:** Consumed by Mesa `teflon` test harness through TFLite C API (`TfLiteModelCreate`), with test-data root from `TEFLON_TEST_DATA`, and schema compatibility tied to repo TFLite schema tooling.
- **Integration role:** Auto-discovered by recursive `.tflite` scan in `test_teflon.cpp`; executed as a parameterized model test (CPU vs NPU output comparison with tolerance and optional cache).
- **Risks:**  
  - Opaque binary artifact (hard to code-review semantically).  
  - Sensitive to bit-level corruption or accidental text-mode handling.  
  - Behavior depends on embedded quantization/constants not human-readable in this form.
- **Study notes:**  
  - Size is **182,928 bytes**, noticeably larger than neighboring `067`, suggesting heavier parameter payload.  
  - Best inspection path is FlatBuffer decode (`flatc` + TFLite schema) when operator/tensor metadata must be audited.

## FILE: `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/movenetlightning/067.tflite`
- **Purpose:** Adjacent MoveNet Lightning TFLite shard focused on `block_16_depthwise` stage (depthwise + BN + ReLU6), with references that still tie it to the `block_16_expand` chain.
- **Important symbols/configuration:**  
  - `TFL3`, `serving_default`, `MLIR Converted.` present.  
  - Distinct embedded chain includes:  
    `.../block_16_depthwise_relu/Relu6`, `.../block_16_depthwise_BN/FusedBatchNormV3`, `.../block_16_depthwise/depthwise`.  
  - Also contains longer `block_16_expand...` composite naming strings.
- **Dependencies:** Same teflon/TFLite test stack and environment contract (`TEFLON_TEST_DATA`) as `066`.
- **Integration role:** Loaded and run as its own model test entry (`movenetlightning_067` pattern via directory+stem discovery), compared CPU vs NPU in the same harness path.
- **Risks:**  
  - Same binary-audit limitations as `066`.  
  - Mixed naming chains inside one blob can make manual stage attribution ambiguous without full FlatBuffer decode.
- **Study notes:**  
  - Size is **38,528 bytes** (much smaller than `066`), consistent with a narrower subgraph/parameter slice.  
  - For precise op inventory and tensor I/O, decode against the repo’s TFLite schema rather than relying on `strings` output alone.

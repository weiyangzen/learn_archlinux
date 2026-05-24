### `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/efficientdet/049.tflite`

- **Purpose**
  - Large TensorFlow Lite (`TFL3`) model artifact for EfficientDet-style detection testing in the Teflon Gallium target test suite.
  - Appears to be a full/near-full inference fixture (contains extensive tensor payload bytes plus many operator/layer names).

- **Important symbols / configuration seen in the binary**
  - `MLIR Converted.` marker: converted via TF Lite MLIR pipeline.
  - Subgraph name: `main`.
  - Backbone/layer symbols include many `efficientnet-lite0/...` nodes (e.g. conv, depthwise conv, fused batchnorm, relu).
  - Custom op string: `TFLite_Detection_PostProcess` (typical final detection/NMS stage in TFLite object detection models).
  - Node names indicate fused ops like:
    - `.../tpu_batch_normalization_2/FusedBatchNormV3`
    - `.../conv2d_1/Conv2D`
    - `.../depthwise_conv2d/depthwise`

- **Dependencies**
  - Requires a TFLite FlatBuffer consumer/runtime.
  - Requires support for the custom detection postprocess op (`TFLite_Detection_PostProcess`) in the test runtime/delegate path.
  - Depends on test harnesses that map expected EfficientDet tensor/output semantics.

- **Integration role**
  - Serves as a binary golden/test model under Mesa’s Teflon target model fixtures.
  - Likely used to validate import/compile/execute paths for non-trivial detection networks, especially fused conv/bn/relu and postprocess handling.

- **Risks**
  - Binary fixture is effectively opaque in code review; semantic changes are hard to detect from diffs.
  - Converter/runtime version drift can silently break compatibility (MLIR conversion details, custom op encoding).
  - Custom postprocess op support mismatch is a common failure point across backends/delegates.

- **Study notes**
  - If deeper analysis is needed, decode FlatBuffer schema fields (`tflite::Model`) with `flatc`/Netron to inspect:
    - subgraph IO tensors,
    - operator codes/custom options,
    - quantization parameters,
    - exact postprocess thresholds/NMS settings.

---

### `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/efficientdet/050.tflite`

- **Purpose**
  - Another TFLite EfficientDet-related fixture, but much smaller and structurally simpler than `049.tflite`.
  - Likely a reduced/targeted test model variant rather than a full payload model.

- **Important symbols / configuration seen in the binary**
  - `TFL3` + `MLIR Converted.` + `main` subgraph present.
  - Explicit layer strings:
    - `efficientnet-lite0/blocks_12/Add`
    - `efficientnet-lite0/blocks_13/Add`
  - Also references the same fused conv/bn chain name block and `TFLite_Detection_PostProcess`.
  - Presence of Add-only block names suggests this artifact may isolate residual/add-path behavior.

- **Dependencies**
  - Same base dependency on TFLite FlatBuffer runtime.
  - Same requirement for `TFLite_Detection_PostProcess` handling if executed end-to-end.
  - Test harness likely expects specific graph-node naming and output shape semantics.

- **Integration role**
  - Complements the larger fixture by covering a narrower graph slice/behavior (likely residual Add path + detection head linkage).
  - Useful for faster or more focused regression tests in backend graph lowering and op support.

- **Risks**
  - Small binary snapshots can still hide meaningful graph-option changes.
  - If this is meant as a reduced fixture, accidental regeneration may reintroduce extra ops/weights and invalidate test intent.
  - Naming-only assumptions in tests can become brittle if converter renames nodes.

- **Study notes**
  - Compare decoded operator list/tensor count of `050` vs `049` to confirm intended minimal scope.
  - Validate that tests using `050` are asserting targeted behavior (e.g., Add handling) rather than broad model correctness.

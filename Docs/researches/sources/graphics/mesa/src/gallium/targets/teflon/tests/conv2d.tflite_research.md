# Research: sources/graphics/mesa/src/gallium/targets/teflon/tests/conv2d.tflite

Source group: `group-021231-58c4cdffd12f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/src/gallium/targets/teflon/tests/add.tflite`

- **Purpose**: Baseline TFLite template used by `add_generate_model()` in `test_executor.cpp` to synthesize randomized ADD test models by patching tensor shapes/types/weights/bias and quantization.
- **Important symbols/configuration**:
  - Header shows `TFL3` FlatBuffer model.
  - Embedded strings include `TOCO Converted.`, `min_runtime_version`.
  - Tensor/op names include MobileDet-style paths such as `.../FusedConv_1/.../add`, `.../Conv2D_Fold_bias`, and `.../weights_quant/FakeQuantWithMinMaxVars`.
  - `patch_conv2d()` is applied to **operator 0 and 1**, and `patch_quant_for_add()` modifies quantization for ADD inputs at **operator 2**.
- **Dependencies**:
  - Parsed via FlatBuffers object API from `tflite-schema-v2.15.0_generated.h`.
  - Loaded from `TEFLON_TEST_DATA` path by `read_model("add.tflite", ...)`.
  - Executed through TFLite C API (`TfLiteModelCreate`) and compared CPU vs delegate (NPU) outputs.
- **Integration role**:
  - Serves as structural scaffold for dual-conv + add graph generation in TEFLON tests.
  - Enables broad randomized coverage without regenerating full graph topology from TensorFlow each run.
- **Risks**:
  - Generator is index-sensitive (expects operator ordering and tensor wiring to remain stable).
  - Embedded model metadata/names are from a different source model family; this can confuse maintenance/debugging.
  - Quantization patching uses randomized scales/zero-points; mismatch with backend assumptions can create hard-to-reproduce edge failures.
- **Study notes**:
  - If behavior changes, first inspect operator indices and input/output tensor mapping in the decoded JSON (`flatc --json`).
  - Verify whether extra embedded entries (for example `TFLite_Detection_PostProcess`) are inert metadata or part of active subgraph wiring.

---

## FILE: `sources/graphics/mesa/src/gallium/targets/teflon/tests/conv2d.tflite`

- **Purpose**: Canonical Conv2D template used by `conv2d_generate_model()` (and depthwise variant via patching) for synthetic model generation in TEFLON tests.
- **Important symbols/configuration**:
  - FlatBuffer model with `CONVERSION_METADATA`, `min_runtime_version`, and version string `2.15.0`.
  - Embedded markers include `MLIR Converted.`
  - Embedded names include `sequential/conv2d/Conv2D`, `sequential/conv2d/BiasAdd/ReadVariableOp/resource`, `input_1`, and `Identity`.
  - `patch_conv2d()` rewrites op options (stride/padding), tensor shapes, tensor types (`UINT8`/`INT8`), weight and bias buffers, and can switch operator code to `DEPTHWISE_CONV_2D`.
- **Dependencies**:
  - Same FlatBuffers schema path (`tflite-schema-v2.15.0.fbs` -> generated header).
  - Consumed by both C++ generator path and Python parity script (`test_model_generation.py`) that compares normalized JSON against Keras-converted output.
  - Runtime dependency on TFLite C API and delegate plugin interface for CPU/NPU comparison.
- **Integration role**:
  - Core seed artifact for coverage of Conv2D/Depthwise parameter matrix (input size, kernel, channels, stride, padding, signedness).
  - Keeps tests fast by mutating a known-good skeleton instead of converting new TF models in C++ test path.
- **Risks**:
  - Hardcoded assumptions in tooling (for example operator index 0; Python buffer index constants) can break if template graph layout changes.
  - Template contains converter-specific metadata; upgrading converter/schema may alter non-functional fields and create noisy diffs.
  - Signed INT8 path is only partially exercised in surrounding tests (`is_signed` currently mostly false), so latent signed-path issues may hide.
- **Study notes**:
  - Treat this file as a contract artifact: when replacing it, revalidate operator order, tensor buffer indices, and JSON normalization expectations.
  - For regressions, decode both old/new models and diff only structural fields (ignore randomized weights/bias and stripped metadata as done by `zero_irrelevant_values()`).


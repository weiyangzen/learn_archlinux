# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/check/elements/tfliteinference_data/offset_input_planar_chw_uint8in_float32out.tflite.modelinfo

Source group: `group-024636-9385d0f7ec24`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `corrupt_model.tflite`
- **Purpose:** Negative test artifact; deliberately invalid TFLite payload (`not-a-valid-tflite-model`).
- **Key symbols/config:** No `TFL3` header, no schema objects.
- **Dependencies/integration:** Used by `tfliteinference` element tests to validate model-load error handling.
- **Risks/study notes:** If loader starts accepting this file, corruption checks regressed; keep exact bytes stable.

### `dynamic_batch.tflite`
- **Purpose:** Valid model with dynamic batch input and flatten output.
- **Key symbols/config:** Input tensor `serving_default_input_dyn:0` shape signature `-1,4,4,3`; output `PartitionedCall_1:0` `-1,48`; reshape/strided-slice helper tensors present.
- **Dependencies/integration:** Exercises runtime handling of `-1` dimensions in Gst TensorFlow Lite inference path.
- **Risks/study notes:** Dynamic shapes are common failure points in buffer negotiation and caps mapping.

### `dynamic_batch.tflite.modelinfo`
- **Purpose:** Sidecar metadata consumed by tests for expected IO schema.
- **Key symbols/config:** `group-id=dynamic_batch-group`; input `float32` dims `-1,4,4,3`; output `float32` dims `-1,48`.
- **Dependencies/integration:** Must match interpreter-reported tensor names/types/shapes.
- **Risks/study notes:** Drift between `.tflite` and `.modelinfo` can create false failures.

### `flatten_3d_float32.tflite`
- **Purpose:** 3D float32 input reshaped to 2D output.
- **Key symbols/config:** Input `serving_default_input_3d:0` shape `3,4,4`; output `PartitionedCall_1:0` `3,16`.
- **Dependencies/integration:** Tests non-4D tensor acceptance with fixed batch-like leading dimension.
- **Risks/study notes:** Useful boundary case between standard image tensors and generic tensor mode.

### `flatten_3d_float32.tflite.modelinfo`
- **Purpose:** Declares expected schema for `flatten_3d_float32`.
- **Key symbols/config:** `group-id=flatten_3d_float32-group`; input/output both `float32`; dims `3,4,4` -> `3,16`.
- **Dependencies/integration:** Parsed by test harness for validation.
- **Risks/study notes:** Keep consistent with generated model to avoid shape mismatch noise.

### `flatten_float32in_float32out.tflite`
- **Purpose:** Baseline float32 flatten model.
- **Key symbols/config:** Input `serving_default_input_f32:0` `1,4,4,3`; output `PartitionedCall_1:0` `1,48`.
- **Dependencies/integration:** Reference “simple happy path” model for reshape-only inference.
- **Risks/study notes:** Serves as control when dtype/planar/dynamic variants fail.

### `flatten_float32in_float32out.tflite.modelinfo`
- **Purpose:** Metadata for baseline flatten model.
- **Key symbols/config:** `group-id=flatten_float32in_float32out-group`; float32 in/out; dims `1,4,4,3` -> `1,48`.
- **Dependencies/integration:** Consumed by test assertions.
- **Risks/study notes:** Expected to be least controversial; failures here usually indicate framework-wide breakage.

### `flatten_uint8in_float32out.tflite`
- **Purpose:** Input uint8 cast to float32 then flattened.
- **Key symbols/config:** Input `serving_default_input_u8:0` `uint8`; output `PartitionedCall_1:0` `float32` shape `1,48`; includes `Cast` op.
- **Dependencies/integration:** Validates dtype conversion path in inference handling.
- **Risks/study notes:** Dtype conversion bugs often surface as wrong quant/range handling.

### `flatten_uint8in_float32out.tflite.modelinfo`
- **Purpose:** Sidecar schema for uint8->float32 flatten case.
- **Key symbols/config:** `group-id=flatten_uint8in_float32out-group`; input `uint8` dims `1,4,4,3`; output `float32` dims `1,48`.
- **Dependencies/integration:** Ensures tests expect dtype conversion.
- **Risks/study notes:** `ranges=0.0,255.0` is declarative only; not full quant params.

### `generate_models.py`
- **Purpose:** Regenerates all `.tflite` and `.modelinfo` test artifacts in this directory.
- **Key symbols/config:** `convert_keras`, `convert_concrete`, `write_modelinfo`, `make_offset_input_model`; dtype mapping via `dtype_to_modelinfo`; dynamic dims via `shape_signature`; special `dims-order` support.
- **Dependencies/integration:** Requires `tensorflow`, `keras`, `numpy`, `flatbuffers`, and `tflite_schema`; deletes existing artifacts before regeneration.
- **Risks/study notes:** Non-hermetic outputs can change with TF/Keras version (tensor names/output ordering/min runtime). Manual flatbuffer model builders intentionally create non-default tensor index layouts for robustness tests.

### `grayscale_2d.tflite`
- **Purpose:** Identity model with 2D grayscale tensor (no batch/channel axes).
- **Key symbols/config:** Tensor name `input_gray2d`; dims `4,4`; float32 in/out.
- **Dependencies/integration:** Exercises invalid/edge dimensionality handling for image-oriented paths.
- **Risks/study notes:** Useful for rejecting/handling non-4D input assumptions.

### `grayscale_2d.tflite.modelinfo`
- **Purpose:** Metadata for 2D grayscale identity model.
- **Key symbols/config:** Both input and output sections named `[input_gray2d]`; dims `4,4`; float32.
- **Dependencies/integration:** Parser must handle repeated section headers for distinct `id`/`dir`.
- **Risks/study notes:** Duplicate section names may expose fragile INI parsers.

### `grayscale_4d.tflite`
- **Purpose:** Identity model for canonical grayscale NHWC tensor.
- **Key symbols/config:** Input `serving_default_input_gray4d:0` dims `1,4,4,1`; float32 pass-through.
- **Dependencies/integration:** Baseline grayscale path with explicit channel dimension.
- **Risks/study notes:** Helps distinguish valid grayscale 4D from invalid 2D cases.

### `grayscale_4d.tflite.modelinfo`
- **Purpose:** Sidecar schema for 4D grayscale float model.
- **Key symbols/config:** Reuses section name `[serving_default_input_gray4d:0]` for input and output; dims `1,4,4,1`.
- **Dependencies/integration:** Consumed by test harness for tensor mapping.
- **Risks/study notes:** Same repeated-header parsing caveat as 2D modelinfo.

### `grayscale_uint8in_float32out.tflite`
- **Purpose:** Grayscale uint8 input cast to float32 output.
- **Key symbols/config:** Input `serving_default_input_gray4d_u8:0` uint8 `1,4,4,1`; output `PartitionedCall_1:0` float32 same shape.
- **Dependencies/integration:** Tests grayscale + dtype conversion together.
- **Risks/study notes:** Detects channel=1 handling bugs in conversion path.

### `grayscale_uint8in_float32out.tflite.modelinfo`
- **Purpose:** Declares expected IO for grayscale uint8->float32 case.
- **Key symbols/config:** `group-id=grayscale_uint8in_float32out-group`; uint8 input, float32 output, dims `1,4,4,1`.
- **Dependencies/integration:** Used in conformance assertions.
- **Risks/study notes:** Keep tensor names aligned with generated model symbol names.

### `int8out.tflite`
- **Purpose:** Float32 input clipped to `[-128,127]` then cast to int8.
- **Key symbols/config:** Output `PartitionedCall_1:0` int8 `1,4,4,3`; internal `clip_by_value` ops.
- **Dependencies/integration:** Exercises signed integer output handling.
- **Risks/study notes:** Runtime/version sensitivity higher (`min_runtime_version` in blob is newer than basic models).

### `int8out.tflite.modelinfo`
- **Purpose:** Metadata for int8 output model.
- **Key symbols/config:** Input float32 `1,4,4,3`; output int8 `1,4,4,3`; `group-id=int8out-group`.
- **Dependencies/integration:** Confirms signed output type expectations in tests.
- **Risks/study notes:** Mis-typed output here can hide cast-path regressions.

### `invalid_dims_1d.tflite`
- **Purpose:** Identity model with 1D tensor (`48`).
- **Key symbols/config:** Tensor name `input_1d`; float32 in/out.
- **Dependencies/integration:** Negative/edge test for unsupported dimensionality.
- **Risks/study notes:** Should validate error paths that assume 3D/4D tensors.

### `invalid_dims_1d.tflite.modelinfo`
- **Purpose:** Sidecar metadata for 1D invalid-dims test.
- **Key symbols/config:** Dims `48`; same section name reused for input/output.
- **Dependencies/integration:** Used by dimension-validation checks.
- **Risks/study notes:** Parser behavior with repeated headers matters.

### `invalid_dims_5d.tflite`
- **Purpose:** Identity model with 5D tensor (`1,2,2,2,3`).
- **Key symbols/config:** Tensor name `input_5d`; float32 in/out.
- **Dependencies/integration:** Boundary case above expected image rank.
- **Risks/study notes:** Useful to catch accidental acceptance of unsupported high-rank tensors.

### `invalid_dims_5d.tflite.modelinfo`
- **Purpose:** Declares 5D IO shape expectations.
- **Key symbols/config:** `group-id=invalid_dims_5d-group`; dims `1,2,2,2,3`.
- **Dependencies/integration:** Paired with loader/validator tests.
- **Risks/study notes:** Keep synchronized with generated artifact names.

### `invalid_dims_channels_2.tflite`
- **Purpose:** Identity model with channel count 2 (NHWC).
- **Key symbols/config:** Input/output `serving_default_input_ch2:0` dims `1,4,4,2`.
- **Dependencies/integration:** Tests channel-layout validation (non-RGB/gray).
- **Risks/study notes:** Exposes hardcoded channel assumptions (`1` or `3` only).

### `invalid_dims_channels_2.tflite.modelinfo`
- **Purpose:** Sidecar for channels=2 invalid/edge test.
- **Key symbols/config:** Float32 in/out dims `1,4,4,2`; duplicated section name for input/output.
- **Dependencies/integration:** Parser + validator reference.
- **Risks/study notes:** Repeated-header behavior again relevant.

### `multi_input_two_tensors.tflite`
- **Purpose:** Two-input add model.
- **Key symbols/config:** Inputs `serving_default_input1:0` and `serving_default_input0:0`; output `PartitionedCall_1:0`; dims `1,4,4,3`.
- **Dependencies/integration:** Validates multi-input binding and ordering.
- **Risks/study notes:** Input order in model may differ from logical names; mapping by index/name must be explicit.

### `multi_input_two_tensors.tflite.modelinfo`
- **Purpose:** Metadata for multi-input model.
- **Key symbols/config:** `input-0` maps to `input1`, `input-1` maps to `input0`; output float32 same shape.
- **Dependencies/integration:** Critical for test harness to pass tensors in correct slot.
- **Risks/study notes:** Name/order mismatch is intentional test pressure.

### `multi_output.tflite`
- **Purpose:** One input, two outputs with different layouts/shapes.
- **Key symbols/config:** Outputs `PartitionedCall_1:1` and `PartitionedCall_1:0`; includes transpose + reshape path.
- **Dependencies/integration:** Tests multi-output retrieval and per-output metadata handling.
- **Risks/study notes:** Converter may reorder outputs; tests must rely on final exported tensor names/order, not model-construction assumptions.

### `multi_output.tflite.modelinfo`
- **Purpose:** Sidecar schema for dual-output model.
- **Key symbols/config:** Output-0 `1,3,16`; output-1 `1,48` plus `dims-order=col-major`.
- **Dependencies/integration:** Exercises custom `dims-order` key parsing.
- **Risks/study notes:** `dims-order` semantics are harness-specific; regressions possible if parser ignores/changes behavior.

### `offset_input_hwc_uint8in_float32out.tflite`
- **Purpose:** Manually built model with input tensor not at global tensor index 0.
- **Key symbols/config:** Description text explicitly states non-zero input index intent; input `input_hwc_u8` `1,4,4,3` uint8; output `output_flat_f32` `1,48` float32 via Cast+Reshape.
- **Dependencies/integration:** Stress-tests code that incorrectly assumes first tensor is input.
- **Risks/study notes:** Flatbuffer-level handcrafted models can break if schema expectations change.

### `offset_input_hwc_uint8in_float32out.tflite.modelinfo`
- **Purpose:** Metadata for offset-input HWC model.
- **Key symbols/config:** Input `input_hwc_u8` uint8 `1,4,4,3`; output `output_flat_f32` float32 `1,48`.
- **Dependencies/integration:** Used to validate that logical IO names are resolved despite tensor-index offset.
- **Risks/study notes:** Must stay aligned with handcrafted tensor names.

### `offset_input_planar_chw_uint8in_float32out.tflite`
- **Purpose:** Same offset-input concept for CHW layout.
- **Key symbols/config:** Input `input_chw_u8` uint8 `1,3,4,4`; output `output_flat_f32` float32 `1,48`; manual Cast+Reshape graph.
- **Dependencies/integration:** Combines non-zero input index with planar layout handling.
- **Risks/study notes:** Good detector for simultaneous indexing + layout bugs.

### `offset_input_planar_chw_uint8in_float32out.tflite.modelinfo`
- **Purpose:** Sidecar schema for offset-input CHW model.
- **Key symbols/config:** `group-id=offset_input_planar_chw_uint8in_float32out-group`; dims `1,3,4,4` -> `1,48`.
- **Dependencies/integration:** Interpreted by test harness for expected IO contract.
- **Risks/study notes:** Keep dims/layout unchanged to preserve targeted coverage.

### `planar_chw.tflite`
- **Purpose:** Identity model in CHW float32 layout.
- **Key symbols/config:** Input/output `serving_default_input_chw:0`; dims `1,3,4,4`.
- **Dependencies/integration:** Validates planar (channels-first) support path.
- **Risks/study notes:** Distinguishes NHWC assumptions from true tensor-agnostic handling.

### `planar_chw.tflite.modelinfo`
- **Purpose:** Metadata for CHW identity model.
- **Key symbols/config:** Float32 in/out `1,3,4,4`; repeated section name for input/output.
- **Dependencies/integration:** Parser and shape validator reference.
- **Risks/study notes:** Repeated-header handling required.

### `planar_chw_uint8in_float32out.tflite`
- **Purpose:** CHW uint8 input cast to float32 and flattened.
- **Key symbols/config:** Input `serving_default_input_chw_u8:0` uint8 `1,3,4,4`; output `PartitionedCall_1:0` float32 `1,48`.
- **Dependencies/integration:** Tests planar + dtype conversion + reshape together.
- **Risks/study notes:** Strong integration case for non-NHWC pipelines.

### `planar_chw_uint8in_float32out.tflite.modelinfo`
- **Purpose:** Sidecar for CHW uint8->float32 flatten model.
- **Key symbols/config:** `group-id=planar_chw_uint8in_float32out-group`; dims `1,3,4,4` -> `1,48`.
- **Dependencies/integration:** Used in expected-output schema checks.
- **Risks/study notes:** Any name/dims drift from generated model will break targeted test intent.

### `uint8out.tflite`
- **Purpose:** Float32 input clipped to `[0,255]` then cast to uint8 output.
- **Key symbols/config:** Output `PartitionedCall_1:0` uint8 `1,4,4,3`; internal `clip_by_value` sub-ops.
- **Dependencies/integration:** Exercises unsigned integer output path.
- **Risks/study notes:** Runtime compatibility can vary (`min_runtime_version` metadata differs from simpler models).

### `uint8out.tflite.modelinfo`
- **Purpose:** Metadata for uint8 output conversion model.
- **Key symbols/config:** Input float32 `1,4,4,3`; output uint8 `1,4,4,3`; `group-id=uint8out-group`.
- **Dependencies/integration:** Used to validate output dtype coercion behavior.
- **Risks/study notes:** Sidecar must remain consistent with cast target type (`uint8`).


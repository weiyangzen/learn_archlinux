# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/check/elements/onnxinference_data/flatten_float32in_float32out.onnx.modelinfo

Source group: `group-024635-8bc1b93240c1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/check/elements/onnxinference_data/corrupt_model.onnx`
- **Purpose:** Negative test fixture for invalid/corrupt ONNX parsing.
- **Important symbols/config:** Raw payload is literal `not-a-valid-onnx-model` (not protobuf ONNX).
- **Dependencies:** ONNX loader error handling in test runtime.
- **Integration role:** Verifies `onnxinference` rejects unreadable model blobs.
- **Risks:** If parser becomes too permissive, this test may stop catching malformed-input regressions.
- **Study notes:** Keep this intentionally non-ONNX; do not “fix” format.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/check/elements/onnxinference_data/dynamic_batch.onnx`
- **Purpose:** Valid model with dynamic batch flatten behavior.
- **Important symbols/config:** `input_dyn` `[-1,4,4,3]` -> `Reshape(shape_const=[-1,48])` -> `output_dyn` `[-1,48]`.
- **Dependencies:** ONNX `Reshape`, runtime support for symbolic/unknown first dim.
- **Integration role:** Exercises dynamic batch dimension acceptance/propagation.
- **Risks:** Dynamic-dim handling differs across runtimes/providers; shape inference edge cases.
- **Study notes:** Pair with `.modelinfo` for expected `dims=-1,...` metadata contract.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/check/elements/onnxinference_data/dynamic_batch.onnx.modelinfo`
- **Purpose:** Metadata contract consumed by `onnxinference` for `dynamic_batch.onnx`.
- **Important symbols/config:** `group-id=dynamic_batch-group`; input `type=float32,dims=-1,4,4,3`; output `type=float32,dims=-1,48`.
- **Dependencies:** Plugin parser for INI-style `.modelinfo`.
- **Integration role:** Declares tensor ids/types/dims independent of ONNX graph introspection.
- **Risks:** Drift vs ONNX file causes false failures or silent mismatch.
- **Study notes:** `ranges` assumes 3-channel RGB-like input normalization domain.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/check/elements/onnxinference_data/flatten_3d_float32.onnx`
- **Purpose:** Valid 3D input reshape case.
- **Important symbols/config:** `input_3d` `[3,4,4]` -> `Reshape([3,16])` -> `output_3d` `[3,16]`.
- **Dependencies:** ONNX `Reshape`.
- **Integration role:** Tests non-4D but still valid tensor rank path in plugin logic.
- **Risks:** Rank assumptions in downstream code may incorrectly require N(H)WC only.
- **Study notes:** Useful boundary between accepted “non-image-like” rank and explicit invalid-rank fixtures.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/check/elements/onnxinference_data/flatten_3d_float32.onnx.modelinfo`
- **Purpose:** Metadata for 3D flatten test model.
- **Important symbols/config:** Input `dims=3,4,4`; output `dims=3,16`; both `float32`.
- **Dependencies:** `.modelinfo` parser + shape validation code.
- **Integration role:** Confirms plugin handles rank-3 declarations consistently with ONNX.
- **Risks:** Any hardcoded 4D path in validator may conflict with this fixture.
- **Study notes:** Good probe for dimension-policy documentation.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/check/elements/onnxinference_data/flatten_float32in_float32out.onnx`
- **Purpose:** Baseline valid flatten model (`float32` in/out).
- **Important symbols/config:** `input_f32` `[1,4,4,3]` -> `Reshape([1,48])` -> `output_flat_f32` `[1,48]`.
- **Dependencies:** ONNX `Reshape`.
- **Integration role:** Core happy-path fixture for tensor flattening.
- **Risks:** Minimal graph; may not expose op-chain or memory-layout bugs.
- **Study notes:** Serves as canonical comparison model for type-conversion variants.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/check/elements/onnxinference_data/flatten_float32in_float32out.onnx.modelinfo`
- **Purpose:** Metadata for baseline flatten fixture.
- **Important symbols/config:** `group-id=flatten_float32in_float32out-group`; input `1,4,4,3`; output `1,48`.
- **Dependencies:** Plugin modelinfo ingestion.
- **Integration role:** Defines expected I/O schema for baseline inference tests.
- **Risks:** Inconsistent `id` ordering can break test harness mapping.
- **Study notes:** Keep aligned with generated ONNX names (`input_f32`, `output_flat_f32`).

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/check/elements/onnxinference_data/flatten_uint8in_float32out.onnx`
- **Purpose:** Valid mixed-type pipeline model.
- **Important symbols/config:** `input_u8` `uint8` -> `Cast(to=float)` -> `Reshape([1,48])` -> `output_flat_f32` `float32`.
- **Dependencies:** ONNX `Cast` + `Reshape`; runtime type conversion behavior.
- **Integration role:** Verifies input uint8 acceptance and conversion before inference output.
- **Risks:** Quantization/type-cast semantics may vary if backend changes cast rules.
- **Study notes:** Distinguishes input type support from output type support.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/check/elements/onnxinference_data/flatten_uint8in_float32out.onnx.modelinfo`
- **Purpose:** Metadata for uint8->float32 flatten model.
- **Important symbols/config:** Input `type=uint8,dims=1,4,4,3`; output `type=float32,dims=1,48`.
- **Dependencies:** Modelinfo parser and type mapping.
- **Integration role:** Ensures plugin maps external caps/types to model tensor types correctly.
- **Risks:** If modelinfo type taxonomy changes, this fixture can break parsing.
- **Study notes:** Useful for validating preprocessing/type adaptation codepaths.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/check/elements/onnxinference_data/float64out.onnx`
- **Purpose:** Unsupported-output-type fixture (float64 output).
- **Important symbols/config:** `input_f32` -> `Cast(to=DOUBLE)` -> `output_f64` shape `[1,4,4,3]`.
- **Dependencies:** ONNX `Cast`; plugin output type restrictions.
- **Integration role:** Negative/validation test for rejecting non-supported output tensor types.
- **Risks:** If support matrix expands, expectation must be updated.
- **Study notes:** Pair with `uint8out.onnx` for output-type rejection coverage.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/check/elements/onnxinference_data/float64out.onnx.modelinfo`
- **Purpose:** Metadata for float64 output rejection scenario.
- **Important symbols/config:** Output `type=float64` with 4D shape.
- **Dependencies:** Type parser handling of `float64`.
- **Integration role:** Declares unsupported output explicitly for validator tests.
- **Risks:** Mismatch between parser acceptance and runtime execution policy.
- **Study notes:** Confirms tests separate “parsable metadata” from “allowed runtime type”.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/check/elements/onnxinference_data/generate_models.py`
- **Purpose:** Source-of-truth generator for all ONNX/modelinfo fixtures in this folder.
- **Important symbols/config:** `dtype_to_modelinfo`, `dims_to_str`, `write_modelinfo`; model builders (`make_model_*`); `main()` cleans and regenerates all artifacts; ONNX opset 11 and `ir_version=10`.
- **Dependencies:** `onnx`, `onnxruntime`, Python stdlib (`os`,`sys`); CPUExecutionProvider for introspection.
- **Integration role:** Prevents manual binary editing; guarantees deterministic fixture set for tests.
- **Risks:** Destructive cleanup removes all `.onnx`/`.modelinfo` in directory; duplicated `model.ir_version = 10` line (harmless but noisy); `ranges` hardcoded to 3 channels even for non-image ranks.
- **Study notes:** Best entry point to understand each binary fixture’s intent; regenerate after any schema/name changes.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/check/elements/onnxinference_data/int32out.onnx`
- **Purpose:** Output-type conversion model producing int32.
- **Important symbols/config:** `input_f32` -> `Cast(to=INT32)` -> `output_i32`, shape preserved `[1,4,4,3]`.
- **Dependencies:** ONNX `Cast`.
- **Integration role:** Tests support/handling for int32 outputs.
- **Risks:** Numeric truncation semantics are backend-defined; tests should avoid value-sensitive ambiguity.
- **Study notes:** Complements unsupported-output fixtures to define allowed type boundaries.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/check/elements/onnxinference_data/int32out.onnx.modelinfo`
- **Purpose:** Metadata for int32 output fixture.
- **Important symbols/config:** Output `type=int32`; same spatial dims as input.
- **Dependencies:** Modelinfo type mapping (`int32`).
- **Integration role:** Ensures plugin’s metadata parser/runtime accepts int32 output declarations.
- **Risks:** If only float outputs are supported in some paths, this may expose inconsistency.
- **Study notes:** Good for validating post-processing path that reads non-float tensors.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/check/elements/onnxinference_data/invalid_dims_1d.onnx`
- **Purpose:** Invalid-rank input fixture (1D).
- **Important symbols/config:** Identity graph `input_1d[48]` -> `output_1d[48]`.
- **Dependencies:** ONNX `Identity`; plugin dimensionality validation.
- **Integration role:** Confirms rejection of unsupported rank-1 model inputs.
- **Risks:** If validation weakens, invalid model could pass and fail later in pipeline.
- **Study notes:** Minimal graph isolates rank validation from op complexity.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/check/elements/onnxinference_data/invalid_dims_1d.onnx.modelinfo`
- **Purpose:** Metadata for 1D invalid-dims scenario.
- **Important symbols/config:** `dims=48` for input/output, `float32`.
- **Dependencies:** Modelinfo parser must preserve scalar list correctly.
- **Integration role:** Enables tests of preflight dimension checks before inference.
- **Risks:** Ambiguity between flattened image and true 1D tensor policies.
- **Study notes:** Useful to verify explicit error messaging for rank constraints.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/check/elements/onnxinference_data/invalid_dims_5d.onnx`
- **Purpose:** Invalid-rank input fixture (5D).
- **Important symbols/config:** Identity `input_5d[1,2,2,2,3]` -> same output.
- **Dependencies:** ONNX `Identity`; rank validation logic.
- **Integration role:** Exercises upper-rank rejection path.
- **Risks:** Different components may disagree on max supported rank.
- **Study notes:** Together with 1D case, brackets accepted rank window.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/check/elements/onnxinference_data/invalid_dims_5d.onnx.modelinfo`
- **Purpose:** Metadata for 5D invalid-dims model.
- **Important symbols/config:** `dims=1,2,2,2,3` for input/output.
- **Dependencies:** Parser + validator.
- **Integration role:** Verifies detection of excessive tensor rank via modelinfo+ONNX consistency.
- **Risks:** If only ONNX dims are validated, stale modelinfo may mask issues.
- **Study notes:** Keep synchronized with ONNX fixture to avoid mixed-signal failures.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/check/elements/onnxinference_data/invalid_dims_channels_2.onnx`
- **Purpose:** Invalid channel-count fixture.
- **Important symbols/config:** Identity `input_ch2[1,4,4,2]` -> `output_ch2`; 2-channel input.
- **Dependencies:** Channel policy enforcement (likely expects 3 for RGB-like cases).
- **Integration role:** Tests rejection of unsupported channel dimension.
- **Risks:** Hardcoded channel assumptions can conflict with broader tensor use-cases.
- **Study notes:** Clarifies whether plugin is generic tensor inference or image-centric.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/check/elements/onnxinference_data/invalid_dims_channels_2.onnx.modelinfo`
- **Purpose:** Metadata for invalid 2-channel case.
- **Important symbols/config:** Input/output `dims=1,4,4,2`; `float32`.
- **Dependencies:** Modelinfo parsing and channel validation.
- **Integration role:** Supplies expected schema for negative test path.
- **Risks:** Fixed `ranges` still 3 triples despite 2 channels (intentional but potentially confusing).
- **Study notes:** Check test assertions for exact rejection reason (channels vs ranges).

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/check/elements/onnxinference_data/multi_input_two_tensors.onnx`
- **Purpose:** Invalid-for-plugin multi-input model fixture.
- **Important symbols/config:** Inputs `input0` + `input1` `[1,4,4,3]` -> `Add` -> `output_add`.
- **Dependencies:** ONNX `Add`; plugin limitation to single input tensor.
- **Integration role:** Confirms model is rejected when more than one input is declared.
- **Risks:** If multi-input support is added, this test expectation must change.
- **Study notes:** Clear negative case independent of datatype/dims complexity.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/check/elements/onnxinference_data/multi_input_two_tensors.onnx.modelinfo`
- **Purpose:** Metadata for multi-input rejection case.
- **Important symbols/config:** Two input sections (`id=input-0`, `id=input-1`), one output.
- **Dependencies:** Parser support for multiple input blocks.
- **Integration role:** Triggers validation path that enforces input-count constraints.
- **Risks:** Ordering/ID assumptions in parser may cause brittle failures.
- **Study notes:** Useful for checking error path determinism when multiple inputs exist.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/check/elements/onnxinference_data/multi_output.onnx`
- **Purpose:** Valid multi-output model with different layout semantics.
- **Important symbols/config:** Output0 `out1_flat` via `Reshape([1,48])`; Output1 `out0_chw` via `Transpose perm=[0,3,1,2]` + `Reshape([1,3,16])`.
- **Dependencies:** ONNX `Reshape`, `Transpose`.
- **Integration role:** Tests multi-output ordering and layout-sensitive output handling.
- **Risks:** Output index/name mapping mistakes; layout interpretation bugs.
- **Study notes:** Critical for validating `dims-order` behavior in companion modelinfo.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/check/elements/onnxinference_data/multi_output.onnx.modelinfo`
- **Purpose:** Metadata for multi-output fixture, including layout annotation.
- **Important symbols/config:** `out1_flat` as `output-0`; `out0_chw` as `output-1`; `dims-order=col-major` for output-1.
- **Dependencies:** Parser support for optional `dims-order`.
- **Integration role:** Encodes per-output memory/layout expectation for post-processing.
- **Risks:** Misinterpreting `dims-order` can silently scramble output tensor interpretation.
- **Study notes:** Verify tests assert both output presence and output order.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/check/elements/onnxinference_data/planar_chw.onnx`
- **Purpose:** Valid identity model in CHW planar layout.
- **Important symbols/config:** `input_chw/output_chw` shape `[1,3,4,4]`, `Identity` op.
- **Dependencies:** ONNX `Identity`.
- **Integration role:** Tests non-BHWC style tensor acceptance/path.
- **Risks:** Layout assumptions in plugin may incorrectly treat as BHWC.
- **Study notes:** Good control fixture for layout-only behavior without data transformation.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/check/elements/onnxinference_data/planar_chw.onnx.modelinfo`
- **Purpose:** Metadata for CHW planar identity model.
- **Important symbols/config:** Input/output `dims=1,3,4,4`, `float32`.
- **Dependencies:** Modelinfo parser and dimension handling.
- **Integration role:** Drives tests around CHW schema compatibility.
- **Risks:** Hardcoded RGB `ranges` may be interpreted as BHWC-specific in some code.
- **Study notes:** Compare behavior with `multi_output` col-major annotation.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/check/elements/onnxinference_data/uint8out.onnx`
- **Purpose:** Unsupported output uint8 fixture.
- **Important symbols/config:** `input_f32` -> `Cast(to=UINT8)` -> `output_u8` `[1,4,4,3]`.
- **Dependencies:** ONNX `Cast`; plugin output dtype policy.
- **Integration role:** Negative test for output type rejection.
- **Risks:** If uint8 output becomes supported, tests need reclassification.
- **Study notes:** Complements float64 unsupported-output coverage.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/check/elements/onnxinference_data/uint8out.onnx.modelinfo`
- **Purpose:** Metadata for uint8 output rejection scenario.
- **Important symbols/config:** Output `type=uint8`, dims `[1,4,4,3]`.
- **Dependencies:** Parser recognition of `uint8`.
- **Integration role:** Enables explicit unsupported-type checks at config/runtime boundary.
- **Risks:** Parser may accept type while executor rejects later; ensure error stage is asserted.
- **Study notes:** Useful for validating user-facing diagnostics for unsupported output dtypes.


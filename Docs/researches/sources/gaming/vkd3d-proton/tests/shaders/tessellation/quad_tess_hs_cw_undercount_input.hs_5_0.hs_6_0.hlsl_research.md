# Research: sources/gaming/vkd3d-proton/tests/shaders/tessellation/quad_tess_hs_cw_undercount_input.hs_5_0.hs_6_0.hlsl

Source group: `group-018405-e5ae60aba128`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/vkd3d-proton/tests/shaders/tessellation/control_point_phase_ds.ds_5_0.ds_6_0.hlsl`
- **Purpose:** Domain shader for a control-point-phase test; picks one control point based on domain location instead of interpolating.
- **Key symbols/config:** `domain("tri")`, `OutputPatch<data, 3>`, `SV_DomainLocation`, `index = uint(tess_coord.y + 2 * tess_coord.z)`.
- **Dependencies & integration:** Consumes HS output/control points from `control_point_phase_hs`; pipeline expects triangle tessellation.
- **Risks:** Float-to-uint index logic assumes canonical corner coordinates; non-corner coordinates could alias/truncate.
- **Study notes:** Good minimal case for verifying DS indexing behavior and control-point fetch correctness.

### `sources/gaming/vkd3d-proton/tests/shaders/tessellation/control_point_phase_hs.hs_5_0.hs_6_0.hlsl`
- **Purpose:** Hull shader that synthesizes a full-screen-like triangle from control-point ID.
- **Key symbols/config:** `outputcontrolpoints(3)`, `partitioning("integer")`, `outputtopology("triangle_cw")`, patch constants all `1.0`.
- **Dependencies & integration:** Feeds DS above; does not rely on VS attributes for geometry content.
- **Risks:** Hardcoded `if/else` on `SV_OutputControlPointID` assumes only IDs `0..2`.
- **Study notes:** Isolates control-point phase semantics from vertex-input complexity.

### `sources/gaming/vkd3d-proton/tests/shaders/tessellation/control_point_phase_vs.vs_5_0.vs_6_0.hlsl`
- **Purpose:** No-op VS used to keep focus on HS/DS behavior.
- **Key symbols/config:** Empty `main()`.
- **Dependencies & integration:** Pipeline scaffolding only; HS generates actual control points.
- **Risks:** Backend/compiler differences around empty entry points may be relevant in test harness.
- **Study notes:** Confirms tessellation stages can be tested with minimal VS contribution.

### `sources/gaming/vkd3d-proton/tests/shaders/tessellation/dcl_index_range_ds.ds_5_0.ds_6_0.hlsl`
- **Purpose:** Quad DS performing bilinear interpolation of 4 control points.
- **Key symbols/config:** `domain("quad")`, `OutputPatch<point_data, 4>`, `lerp` chain for `a/b` then final.
- **Dependencies & integration:** Paired with `dcl_index_range_hs*` variants; validates declared index ranges downstream.
- **Risks:** Assumes valid patch indexing and tess coords in `[0,1]`.
- **Study notes:** Canonical interpolation shader used as baseline for declaration/index tests.

### `sources/gaming/vkd3d-proton/tests/shaders/tessellation/dcl_index_range_hs.hs_5_0.hs_6_0.hlsl`
- **Purpose:** Pass-through quad HS with explicit patch constants.
- **Key symbols/config:** `InputPatch<point_data, 4>`, `outputcontrolpoints(4)`, all edge/inside factors set to `1.0`.
- **Dependencies & integration:** Supplies DS with unchanged control points and legal tess factors.
- **Risks:** Minimal; mostly correctness of declaration/IO plumbing.
- **Study notes:** Reference HS for index-range behavior without semantic complexity.

### `sources/gaming/vkd3d-proton/tests/shaders/tessellation/dcl_index_range_hs_complex.hs_5_0.hs_6_0.hlsl`
- **Purpose:** Stress HS indexing/semantic handling with struct arrays and custom semantics.
- **Key symbols/config:** `point_data_vs.positions[4] : FROG`, `uint p : PRIM`, `input[i].positions[input[0].p]`.
- **Dependencies & integration:** Expects VS to populate `FROG/PRIM` (`dcl_index_range_vs_complex`).
- **Risks:** Dynamic secondary index `input[0].p` can go out of range if instance ID not constrained.
- **Study notes:** Useful for validator and DXBC/DXIL translation edge cases around nested indexing.

### `sources/gaming/vkd3d-proton/tests/shaders/tessellation/dcl_index_range_vs.vs_5_0.vs_6_0.hlsl`
- **Purpose:** Simple VS pass-through for position.
- **Key symbols/config:** `POSITION -> SV_POSITION`.
- **Dependencies & integration:** Input source for standard `dcl_index_range` HS/DS.
- **Risks:** None beyond basic semantic linkage.
- **Study notes:** Baseline vertex stage for tessellation tests.

### `sources/gaming/vkd3d-proton/tests/shaders/tessellation/dcl_index_range_vs_complex.vs_5_0.vs_6_0.hlsl`
- **Purpose:** Produces per-vertex array payload and instance-derived selector for complex HS test.
- **Key symbols/config:** `positions[4] : FROG`, `prim : PRIM`, uses `SV_InstanceID`.
- **Dependencies & integration:** Consumed by `dcl_index_range_hs_complex`.
- **Risks:** `prim` directly used as array index later; instance count must be bounded.
- **Study notes:** Exercises nonstandard user semantics and array transport across stages.

### `sources/gaming/vkd3d-proton/tests/shaders/tessellation/fork_phase_ds.ds_5_0.ds_6_0.hlsl`
- **Purpose:** DS that interpolates quad position and outputs color from HS patch constants.
- **Key symbols/config:** `patch_constant_data.center : CENTER`, outputs `SV_Position` and `COLOR`.
- **Dependencies & integration:** Relies on HS `fork_phase_hs` to compute `center`.
- **Risks:** If center accumulation is wrong, color validation fails even with correct geometry.
- **Study notes:** Demonstrates fork phase data flow from patch constants to DS outputs.

### `sources/gaming/vkd3d-proton/tests/shaders/tessellation/fork_phase_hs.hs_5_0.hs_6_0.hlsl`
- **Purpose:** Expands 1 input control point into 4 output control points and computes patch center.
- **Key symbols/config:** `InputPatch<data, 1>`, `outputcontrolpoints(4)`, vertex offset table, loops filling tess factors and `center`.
- **Dependencies & integration:** Consumes single VS point (`fork_phase_vs`), feeds DS+PS.
- **Risks:** Unusual input/output patch size mismatch is intentional but sensitive to compiler/runtime correctness.
- **Study notes:** Core fork-phase coverage case: output patch constants depend on generated control points.

### `sources/gaming/vkd3d-proton/tests/shaders/tessellation/fork_phase_ps.ps_5_0.ps_6_0.hlsl`
- **Purpose:** Returns DS-provided color directly.
- **Key symbols/config:** `SV_Target = COLOR`.
- **Dependencies & integration:** Final verifier for fork-phase center propagation.
- **Risks:** None; pure passthrough.
- **Study notes:** Makes HS/DS data-path mismatches visible in render output.

### `sources/gaming/vkd3d-proton/tests/shaders/tessellation/fork_phase_vs.vs_5_0.vs_6_0.hlsl`
- **Purpose:** Emits a fixed base position for HS expansion.
- **Key symbols/config:** Returns `float4(-1, -1, 0, 0)`.
- **Dependencies & integration:** Input to `fork_phase_hs`.
- **Risks:** `w=0` is atypical; relies on downstream usage not requiring standard clip-space semantics.
- **Study notes:** Intentionally minimal seed for HS-generated geometry.

### `sources/gaming/vkd3d-proton/tests/shaders/tessellation/line_tessellation_ds.ds_5_0.ds_6_0.hlsl`
- **Purpose:** Isoline DS validating patch-constant payload (`color`, `prim_id`) and tess factors transport.
- **Key symbols/config:** `domain("isoline")`, `SV_TessFactor[2]`, `PRIMITIVE_ID` output, DXC overlap workaround comments.
- **Dependencies & integration:** Paired with `line_tessellation_hs` patch constants from control point + primitive ID.
- **Risks:** Compiler-specific register allocation issues documented inline; semantic overlap handling differs by compiler.
- **Study notes:** Important cross-compiler conformance case (FXC vs DXC behavior).

### `sources/gaming/vkd3d-proton/tests/shaders/tessellation/line_tessellation_hs.hs_5_0.hs_6_0.hlsl`
- **Purpose:** HS for isoline tessellation that forwards control-point attributes into patch constants.
- **Key symbols/config:** `outputcontrolpoints(1)`, `outputtopology("line")`, `tess_factor` from `line_density/detail`, captures `SV_PrimitiveID`.
- **Dependencies & integration:** Expects VS input fields `LINE_DENSITY`, `LINE_DETAIL`, `COLOR`.
- **Risks:** Tess factors depend entirely on incoming data; invalid factors can break tessellation.
- **Study notes:** Covers mapping of user attributes into `SV_TessFactor` for isolines.

### `sources/gaming/vkd3d-proton/tests/shaders/tessellation/line_tessellation_vs.vs_5_0.vs_6_0.hlsl`
- **Purpose:** VS passthrough for line tessellation payload.
- **Key symbols/config:** Struct includes `SV_Position`, `COLOR`, `LINE_DENSITY`, `LINE_DETAIL`.
- **Dependencies & integration:** Source stage for HS above.
- **Risks:** Semantic packing/order must stay consistent across stages.
- **Study notes:** Defines the canonical attribute layout for this test chain.

### `sources/gaming/vkd3d-proton/tests/shaders/tessellation/nop_cb.hs_5_0.hlsl`
- **Purpose:** HS variant reading tess factors from global `tess_factor` variable.
- **Key symbols/config:** `float4 tess_factor` drives `SV_TessFactor` + `SV_InsideTessFactor`.
- **Dependencies & integration:** Used with triangle DS (`nop_ds`) in tests around external factor binding.
- **Risks:** Requires correct resource/constant binding by harness; otherwise undefined factors.
- **Study notes:** Good for validating constant-buffer/global uniform hookup in HS patch-constant phase.

### `sources/gaming/vkd3d-proton/tests/shaders/tessellation/nop_ds.ds_5_0.hlsl`
- **Purpose:** Basic triangle DS doing barycentric interpolation.
- **Key symbols/config:** `domain("tri")`, weighted sum of 3 control-point positions.
- **Dependencies & integration:** Consumes outputs from `nop_hs*` family.
- **Risks:** None significant; reference shader.
- **Study notes:** Baseline DS often reused as control sample.

### `sources/gaming/vkd3d-proton/tests/shaders/tessellation/nop_ds_clip_distance.ds_5_0.hlsl`
- **Purpose:** DS validating clip-distance payload propagation from HS outputs.
- **Key symbols/config:** `hs_output` includes `SV_ClipDistance`; position multiplies each control point by corresponding `clip`.
- **Dependencies & integration:** Designed for `nop_hs_clip_distance`.
- **Risks:** Nonstandard use of clip distance in position math is test-specific, not production-like.
- **Study notes:** Explicitly checks that extra system-value semantics survive HS->DS link.

### `sources/gaming/vkd3d-proton/tests/shaders/tessellation/nop_hs.hs_5_0.hlsl`
- **Purpose:** Simple pass-through triangle HS with fixed tess factors.
- **Key symbols/config:** all edge/inside factors `1.0`, returns `input[i]`.
- **Dependencies & integration:** Companion to `nop_ds`.
- **Risks:** Minimal; intended as “known-good” HS.
- **Study notes:** Useful baseline when diagnosing failures in more complex HS variants.

### `sources/gaming/vkd3d-proton/tests/shaders/tessellation/nop_hs_clip_distance.hs_5_0.hlsl`
- **Purpose:** HS emitting control-point clip distance while configuring tess factors from global.
- **Key symbols/config:** `hs_output.clip : SV_ClipDistance = 1024.0`, patch constants from `tess_factor.x/y`.
- **Dependencies & integration:** Consumed by `nop_ds_clip_distance`.
- **Risks:** Clip distance magnitude is large and synthetic; only meaningful for transport checks.
- **Study notes:** Focuses on system semantic declaration/packing correctness.

### `sources/gaming/vkd3d-proton/tests/shaders/tessellation/nop_hs_index_range.hs_5_0.hlsl`
- **Purpose:** Another pass-through HS variant using external tess factors, likely for index-range validation path.
- **Key symbols/config:** identical control-point pass-through; selective factor assignment from `tess_factor`.
- **Dependencies & integration:** Intended to pair with generic `nop_ds` and harness-side index tests.
- **Risks:** Same binding sensitivity as `nop_cb`.
- **Study notes:** Redundant-looking shader likely exists to hit a distinct test case configuration in harness.

### `sources/gaming/vkd3d-proton/tests/shaders/tessellation/primitive_id_ds.ds_5_0.hlsl`
- **Purpose:** DS validator that checks primitive ID and per-patch buffer data consistency; encodes failures as colors.
- **Key symbols/config:** compares `patch[i].ref_buffer_data` vs `input.buffer_data`; checks `patch[i].primitive_id`, `invocation_id`.
- **Dependencies & integration:** Relies on HS-generated `PATCH_PRIM_ID`, `PRIM_ID`, `CP_ID` and buffer load.
- **Risks:** Test logic assumes exact IDs/order (`0,1,2`) and deterministic patch wiring.
- **Study notes:** Key semantic conformance shader; color codes are diagnostic outputs for specific failure modes.

### `sources/gaming/vkd3d-proton/tests/shaders/tessellation/primitive_id_hs.hs_5_0.hlsl`
- **Purpose:** HS that propagates primitive IDs into both patch constants and per-control-point outputs.
- **Key symbols/config:** `ByteAddressBuffer b`, `b.Load(4 * prim_id)`, `SV_PrimitiveID`, `SV_OutputControlPointID`.
- **Dependencies & integration:** Works with `primitive_id_vs` input and `primitive_id_ds` validator.
- **Risks:** Buffer indexing assumes 4-byte entries and valid `prim_id` range.
- **Study notes:** Exercises primitive-ID semantics in both patch-constant and control-point phases.

### `sources/gaming/vkd3d-proton/tests/shaders/tessellation/primitive_id_ps.ps_5_0.hlsl`
- **Purpose:** Displays DS-selected diagnostic color.
- **Key symbols/config:** `SV_Target` passthrough.
- **Dependencies & integration:** Terminal stage for primitive-ID test chain.
- **Risks:** None.
- **Study notes:** Keeps interpretation of DS verdict simple.

### `sources/gaming/vkd3d-proton/tests/shaders/tessellation/primitive_id_vs.vs_5_0.hlsl`
- **Purpose:** VS passthrough for position and reference buffer data.
- **Key symbols/config:** `data main(in data input)`.
- **Dependencies & integration:** Feeds HS primitive-ID tests.
- **Risks:** None, but struct semantic consistency is required across all stages.
- **Study notes:** Declares shared structs used by whole primitive-ID pipeline.

### `sources/gaming/vkd3d-proton/tests/shaders/tessellation/quad_tess_ds.ds_5_0.ds_6_0.hlsl`
- **Purpose:** Standard quad DS bilinear interpolation.
- **Key symbols/config:** `domain("quad")`, 4 control points, `lerp` interpolation.
- **Dependencies & integration:** Used by all `quad_tess_hs_*` variants.
- **Risks:** None significant.
- **Study notes:** Reference DS for winding/topology/tess-factor experiments.

### `sources/gaming/vkd3d-proton/tests/shaders/tessellation/quad_tess_hs_ccw.hs_5_0.hs_6_0.hlsl`
- **Purpose:** Quad HS with configurable tess factors and CCW output topology.
- **Key symbols/config:** globals `float4 tess_factors`, `float2 inside_tess_factors`, `outputtopology("triangle_ccw")`.
- **Dependencies & integration:** Paired with `quad_tess_ds` + `quad_tess_vs`.
- **Risks:** Runtime must bind tess factors; wrong winding may expose rasterizer-state assumptions.
- **Study notes:** Baseline CCW case for topology/winding validation.

### `sources/gaming/vkd3d-proton/tests/shaders/tessellation/quad_tess_hs_ccw_overcount_input.hs_5_0.hs_6_0.hlsl`
- **Purpose:** Negative/edge case HS declaring `InputPatch` size 5 while outputting 4 control points.
- **Key symbols/config:** `InputPatch<point_data, 5>`, `outputcontrolpoints(4)`, CCW topology.
- **Dependencies & integration:** Same DS/VS as normal quad test.
- **Risks:** Intentional declaration mismatch; may trigger validator/compiler/runtime differences.
- **Study notes:** Targets robustness of input patch count handling.

### `sources/gaming/vkd3d-proton/tests/shaders/tessellation/quad_tess_hs_cw.hs_5_0.hs_6_0.hlsl`
- **Purpose:** Quad HS equivalent to CCW variant but with CW topology.
- **Key symbols/config:** `outputtopology("triangle_cw")`, external tess-factor globals.
- **Dependencies & integration:** Companion to `quad_tess_ds`.
- **Risks:** Winding-sensitive expectations in rasterization/backface culling.
- **Study notes:** Useful A/B with CCW shader to isolate topology interpretation.

### `sources/gaming/vkd3d-proton/tests/shaders/tessellation/quad_tess_hs_cw_undercount_input.hs_5_0.hs_6_0.hlsl`
- **Purpose:** Edge case HS declaring too few input control points (`InputPatch<...,3>`) for quad output (`4`).
- **Key symbols/config:** `outputcontrolpoints(4)` with undercounted input patch.
- **Dependencies & integration:** Same quad DS/VS path.
- **Risks:** `main` returns `input[i]`; `i==3` is out-of-range by declaration, so behavior is intentionally invalid/stressful.
- **Study notes:** Strong validation case for index bounds and compiler diagnostics.

### `sources/gaming/vkd3d-proton/tests/shaders/tessellation/quad_tess_vs.vs_5_0.vs_6_0.hlsl`
- **Purpose:** Position passthrough VS for quad tessellation tests.
- **Key symbols/config:** `POSITION -> SV_POSITION`.
- **Dependencies & integration:** Upstream stage for all quad HS variants.
- **Risks:** None.
- **Study notes:** Stable baseline input stage.

### `sources/gaming/vkd3d-proton/tests/shaders/tessellation/read_tesslevel_ds.ds_5_0.hlsl`
- **Purpose:** DS explicitly reads tess factors and user patch constants via both struct input and explicit parameters.
- **Key symbols/config:** `float tess_factor[2] : SV_TessFactor`, `float3 a : A`, `float3 b : B`, outputs encoded color.
- **Dependencies & integration:** Requires HS to write `tess_factor`, `A`, `B`.
- **Risks:** Multiple bindings of same semantics can expose register aliasing/compiler quirks.
- **Study notes:** Designed to confirm DS-side visibility of tess levels/custom patch constants.

### `sources/gaming/vkd3d-proton/tests/shaders/tessellation/read_tesslevel_hs.hs_5_0.hlsl`
- **Purpose:** HS setting deterministic tess factors and custom patch constants for readback in DS.
- **Key symbols/config:** writes `tess_factor={2,1}`, `a=(2,4,10)`, `b=(3,3,12)`.
- **Dependencies & integration:** Source for `read_tesslevel_ds`.
- **Risks:** Minimal; values are fixed for easy assertions.
- **Study notes:** Clean producer side for patch-constant read tests.

### `sources/gaming/vkd3d-proton/tests/shaders/tessellation/read_tesslevel_vs.vs_5_0.hlsl`
- **Purpose:** VS emitting constant position data.
- **Key symbols/config:** returns fixed `float4(1,2,3,4)`.
- **Dependencies & integration:** Input seed for HS/DS read-tesslevel chain.
- **Risks:** None.
- **Study notes:** Deterministic geometry simplifies DS output checks.

### `sources/gaming/vkd3d-proton/tests/shaders/tessellation/vertex_input_patch_constant_phase_ds.ds_5_0.hlsl`
- **Purpose:** DS interpolates position and forwards selected per-control-point attributes to PS.
- **Key symbols/config:** barycentric `position`; passes `a` from cp0, `b` from cp1, `c` from cp2.
- **Dependencies & integration:** Consumes HS outputs from `vertex_input_patch_constant_phase_hs`.
- **Risks:** Assumes stable control-point ordering.
- **Study notes:** Separates interpolation (position) from direct attribute routing checks.

### `sources/gaming/vkd3d-proton/tests/shaders/tessellation/vertex_input_patch_constant_phase_hs.hs_5_0.hlsl`
- **Purpose:** HS verifies vertex-input visibility in patch-constant phase and forwards all per-vertex attributes.
- **Key symbols/config:** `patch_constant(OutputPatch..., InputPatch...)`, computes `should_be_one = vertices[0].a + vertices[2].c`, maps components to tess factors.
- **Dependencies & integration:** Depends on VS initializing `a` and `c` values that sum to `1`.
- **Risks:** If patch-constant phase sees wrong vertex inputs, tess factors become invalid and tessellation behavior breaks.
- **Study notes:** Central test for “vertex input in patch-constant phase” correctness.

### `sources/gaming/vkd3d-proton/tests/shaders/tessellation/vertex_input_patch_constant_phase_ps.ps_5_0.hlsl`
- **Purpose:** PS composes output color from routed DS attributes.
- **Key symbols/config:** `return float4(a.x, b.y, c.z, 1.0)`.
- **Dependencies & integration:** Final validator for attribute lane mapping across VS->HS->DS->PS.
- **Risks:** None; diagnostic mapping is straightforward.
- **Study notes:** Channel picking makes semantic mixups easy to detect.

### `sources/gaming/vkd3d-proton/tests/shaders/tessellation/vertex_input_patch_constant_phase_vs.vs_5_0.hlsl`
- **Purpose:** VS seeds position and controlled attribute values for patch-constant-phase test.
- **Key symbols/config:** `a=100/255`, `b=200/255`, `c=155/255`, positions selected by `SV_VertexID`.
- **Dependencies & integration:** Input producer for HS patch-constant validation math and DS/PS attribute checks.
- **Risks:** Test assumes exactly three vertices and specific ordering by `SV_VertexID`.
- **Study notes:** Chosen constants make `a + c = 1.0` (per channel), enabling robust tess-factor expectation.


# Research: sources/gaming/vkd3d-proton/tests/shaders/pso/headers/vs_multiview_export_layer_viewport.h

Source group: `group-018379-aab85454be42`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/vkd3d-proton/tests/shaders/pso/headers/ps_view_id_passthrough.h`
- **Purpose:** Embedded DXIL pixel shader for PSO tests around multiview/view-id data flow.
- **Important symbols/config:** `ps_view_id_passthrough_code_dxil` blob, `ps_view_id_passthrough_dxil` (`D3D12_SHADER_BYTECODE`), `UNUSED_ARRAY_ATTR`.
- **Dependencies:** D3D12 types (`BYTE`, `D3D12_SHADER_BYTECODE`), compiler-specific `__GNUC__` attribute path.
- **Integration role:** Referenced by test cases that pair VS/PS signatures involving `UV_VIEWID` and `SV_Position`/`SV_Target`.
- **Risks:** Opaque binary blob; semantic drift is hard to detect without disassembly.
- **Study notes:** Disassemble and verify ISG/OSG chunks when debugging view-id passthrough failures.

### `sources/gaming/vkd3d-proton/tests/shaders/pso/headers/vs_append_aligned_element.h`
- **Purpose:** DXBC vertex shader used to validate input-layout packing, likely including `D3D12_APPEND_ALIGNED_ELEMENT` behavior.
- **Important symbols/config:** `vs_append_aligned_element_code_dxbc`, `vs_append_aligned_element_dxbc`.
- **Dependencies:** DXBC container parsing in runtime/test harness; D3D12 shader bytecode wrapper.
- **Integration role:** Supplies a known signature mix (`POSITION`/color-ish/system-value inputs and `SV_Position` outputs) for layout compatibility tests.
- **Risks:** Any manual blob replacement can silently break register/component mapping assumptions.
- **Study notes:** Compare signature tables against input element descriptors before chasing rasterization bugs.

### `sources/gaming/vkd3d-proton/tests/shaders/pso/headers/vs_create_pso.h`
- **Purpose:** Minimal DXBC VS for baseline PSO creation validation.
- **Important symbols/config:** `vs_create_pso_code_dxbc`, `vs_create_pso_dxbc`.
- **Dependencies:** Standard D3D12 shader bytecode consumption path.
- **Integration role:** “Known-good” simple shader used to isolate PSO creation/runtime wiring from complex shader behavior.
- **Risks:** Very small shader can hide issues only triggered by richer signatures.
- **Study notes:** Use as control case when comparing failing PSO setups.

### `sources/gaming/vkd3d-proton/tests/shaders/pso/headers/vs_dynamic_depth_bias.h`
- **Purpose:** DXBC VS for dynamic depth-bias state coverage.
- **Important symbols/config:** `vs_dynamic_depth_bias_code_dxbc`, `vs_dynamic_depth_bias_dxbc`; input includes `SV_VertexID`.
- **Dependencies:** Vertex-id-driven shader execution and depth-bias PSO state.
- **Integration role:** Produces deterministic geometry/position output while tests vary depth-bias settings.
- **Risks:** Behavior is tightly coupled to assumed topology/indexing in the test.
- **Study notes:** Confirm topology and draw call parameters when depth-bias assertions fail.

### `sources/gaming/vkd3d-proton/tests/shaders/pso/headers/vs_index_strip_cut.h`
- **Purpose:** DXBC VS for strip-cut / index-restart related behavior.
- **Important symbols/config:** `vs_index_strip_cut_code_dxbc`, `vs_index_strip_cut_dxbc`; includes control-flow style opcodes and `SV_VertexID`.
- **Dependencies:** Index-buffer strip-cut semantics in IA stage.
- **Integration role:** Acts as stable shader while test logic stresses primitive strip restart handling.
- **Risks:** Misconfigured strip-cut value/topology can look like shader breakage.
- **Study notes:** Validate IA primitive restart settings first.

### `sources/gaming/vkd3d-proton/tests/shaders/pso/headers/vs_interstage.h`
- **Purpose:** DXBC VS for inter-stage signature/linkage tests.
- **Important symbols/config:** `vs_interstage_code_dxbc`, `vs_interstage_dxbc`; multiple `TEXCOORD`-style inputs/outputs plus `SV_Position`.
- **Dependencies:** Signature packing/linking rules between VS and downstream stages.
- **Integration role:** Exercises non-trivial semantic/register/component mapping across stage boundary.
- **Risks:** Easy to misread due to packed masks and split components.
- **Study notes:** Inspect ISG/OSG masks when debugging mismatched varying data.

### `sources/gaming/vkd3d-proton/tests/shaders/pso/headers/vs_line_raster.h`
- **Purpose:** DXBC VS for line rasterization tests.
- **Important symbols/config:** `vs_line_raster_code_dxbc`, `vs_line_raster_dxbc`; vertex-id-driven position construction.
- **Dependencies:** Line topology/raster rules in fixed-function pipeline.
- **Integration role:** Provides deterministic line geometry for raster behavior assertions.
- **Risks:** Line raster rules differ across implementations; failures may be backend-state, not shader.
- **Study notes:** Correlate with viewport/scissor/sample settings during investigation.

### `sources/gaming/vkd3d-proton/tests/shaders/pso/headers/vs_mismatch.h`
- **Purpose:** Deliberate shader-I/O mismatch coverage, with both DXBC and DXIL variants.
- **Important symbols/config:** `vs_mismatch_code_dxbc`, `vs_mismatch_dxbc`, `vs_mismatch_code_dxil`, `vs_mismatch_dxil`.
- **Dependencies:** Validation and linkage behavior for semantic/type/register mismatches.
- **Integration role:** Ensures runtime correctly rejects/handles incompatible stage interfaces.
- **Risks:** Easy to confuse intentional mismatch with regression.
- **Study notes:** Treat expected validation errors as success criteria in these tests.

### `sources/gaming/vkd3d-proton/tests/shaders/pso/headers/vs_mismatch_float16.h`
- **Purpose:** DXIL mismatch case focused on float16-capable I/O.
- **Important symbols/config:** `vs_mismatch_float16_code_dxil`, `vs_mismatch_float16_dxil`; container flags indicate 16-bit feature usage.
- **Dependencies:** DXIL 16-bit type support and signature validation.
- **Integration role:** Covers half-precision mismatch scenarios not representable in plain DXBC.
- **Risks:** Hardware/backend 16-bit capability differences can influence observed outcomes.
- **Study notes:** Check feature-capability gating before diagnosing as logic bug.

### `sources/gaming/vkd3d-proton/tests/shaders/pso/headers/vs_mismatch_min16float.h`
- **Purpose:** Mismatch coverage for `min16float` style precision, in DXBC and DXIL forms.
- **Important symbols/config:** `vs_mismatch_min16float_code_dxbc`, `..._dxbc`, `vs_mismatch_min16float_code_dxil`, `..._dxil`.
- **Dependencies:** Min-precision metadata handling across compilers/backends.
- **Integration role:** Verifies precision-qualification impacts on linkage/validation.
- **Risks:** Min-precision normalization may differ between DXBC and DXIL paths.
- **Study notes:** Compare DXBC vs DXIL outcomes to spot translation-layer inconsistencies.

### `sources/gaming/vkd3d-proton/tests/shaders/pso/headers/vs_multiview_export_layer_viewport.h`
- **Purpose:** DXIL VS for multiview export behavior.
- **Important symbols/config:** `vs_multiview_export_layer_viewport_code_dxil`, `..._dxil`; outputs include `SV_RenderTargetArrayIndex` and `SV_ViewportArrayIndex` plus `UV_VIEWID`.
- **Dependencies:** View instancing/multiview semantics and array-layer/viewport indexing support.
- **Integration role:** Core shader artifact for multiview PSO test coverage.
- **Risks:** Backend support gaps for view instancing can appear as shader/output mismatch.
- **Study notes:** Verify view-state PSO bits and output semantic mapping together.

### `sources/gaming/vkd3d-proton/tests/shaders/pso/headers/vs_no_ps.h`
- **Purpose:** Minimal DXBC VS used when no pixel shader is bound.
- **Important symbols/config:** `vs_no_ps_code_dxbc`, `vs_no_ps_dxbc`.
- **Dependencies:** Rasterization path that permits VS-only pipeline.
- **Integration role:** Validates PSO correctness and draw behavior for VS-only scenarios.
- **Risks:** Driver/backend differences in no-PS paths can be subtle.
- **Study notes:** Keep this as a baseline for failures in “null PS” tests.

### `sources/gaming/vkd3d-proton/tests/shaders/pso/headers/vs_null_root_signature.h`
- **Purpose:** DXBC VS that includes a root-signature chunk for null/empty-root-signature scenarios.
- **Important symbols/config:** `vs_null_root_signature_code_dxbc`, `vs_null_root_signature_dxbc`; includes `RTS0`-like chunk payload.
- **Dependencies:** Root-signature parsing/association logic in shader/PSO pipeline.
- **Integration role:** Ensures embedded root signature handling does not break PSO creation/execution.
- **Risks:** Root-signature version/chunk parsing regressions can surface here first.
- **Study notes:** Inspect embedded root-signature chunk when root-binding validation fails.

### `sources/gaming/vkd3d-proton/tests/shaders/pso/headers/vs_prim_id_read.h`
- **Purpose:** DXBC VS testing system-value read/export behavior tied to primitive/instance-id style paths.
- **Important symbols/config:** `vs_prim_id_read_code_dxbc`, `vs_prim_id_read_dxbc`; signature includes system-value input and integer output semantic.
- **Dependencies:** System-value semantic plumbing in VS stage.
- **Integration role:** Validates ID propagation logic used by PSO/IA-related tests.
- **Risks:** Semantic interpretation is easy to mis-assume from filename alone.
- **Study notes:** Trust signature chunk data over filename when triaging mismatches.

### `sources/gaming/vkd3d-proton/tests/shaders/pso/headers/vs_primitive_restart.h`
- **Purpose:** DXBC VS for primitive-restart test scenarios.
- **Important symbols/config:** `vs_primitive_restart_code_dxbc`, `vs_primitive_restart_dxbc`; simple position pass-through pattern.
- **Dependencies:** IA primitive-restart/topology settings.
- **Integration role:** Keeps shader simple so restart behavior is isolated to fixed-function state.
- **Risks:** Mis-set topology/restart flags can mask as shader issue.
- **Study notes:** Pair analysis with index buffer contents and restart index value.

### `sources/gaming/vkd3d-proton/tests/shaders/pso/headers/vs_sample_mask.h`
- **Purpose:** DXIL VS used in sample-mask PSO tests.
- **Important symbols/config:** `vs_sample_mask_code_dxil`, `vs_sample_mask_dxil`; minimal `SV_Position` output.
- **Dependencies:** Multisample/sample-mask pipeline state, not complex VS logic.
- **Integration role:** Provides stable shader while tests vary sample mask state.
- **Risks:** Failures often stem from raster/MSAA configuration rather than bytecode.
- **Study notes:** Correlate with render-target sample count and mask bits.

### `sources/gaming/vkd3d-proton/tests/shaders/pso/headers/vs_shader_io_1.h`
- **Purpose:** DXBC VS for shader I/O compatibility case #1.
- **Important symbols/config:** `vs_shader_io_1_code_dxbc`, `vs_shader_io_1_dxbc`; mixed scalar/vector and integer-like semantics.
- **Dependencies:** Stage linkage for mixed semantic types/components.
- **Integration role:** One member of a suite probing VS/PS signature matching edge cases.
- **Risks:** Component mask packing can make apparent “type bugs” that are really linkage issues.
- **Study notes:** Validate per-semantic register/mask alignment against paired PS.

### `sources/gaming/vkd3d-proton/tests/shaders/pso/headers/vs_shader_io_2.h`
- **Purpose:** DXBC VS for shader I/O compatibility case #2 with broader semantic set.
- **Important symbols/config:** `vs_shader_io_2_code_dxbc`, `vs_shader_io_2_dxbc`; several TEXCOORD-style vectors and rearranged outputs.
- **Dependencies:** Signature interpolation/location mapping across stages.
- **Integration role:** Expands coverage for multi-register/multi-semantic linkage.
- **Risks:** High chance of confusion if paired PS expects different swizzle/component order.
- **Study notes:** Dump both VS and PS signatures side-by-side during triage.

### `sources/gaming/vkd3d-proton/tests/shaders/pso/headers/vs_shader_io_5.h`
- **Purpose:** DXBC VS for shader I/O compatibility case #5.
- **Important symbols/config:** `vs_shader_io_5_code_dxbc`, `vs_shader_io_5_dxbc`; outputs include color-like semantics with different constant vectors.
- **Dependencies:** Output semantic typing/component handling.
- **Integration role:** Tests linkage behavior with multiple color outputs and fixed constants.
- **Risks:** Constant-output shaders can hide upstream input/transform bugs.
- **Study notes:** Use this to isolate linkage from vertex-fetch complexity.

### `sources/gaming/vkd3d-proton/tests/shaders/pso/headers/vs_topology.h`
- **Purpose:** Baseline topology-focused VS artifacts in both DXBC and DXIL.
- **Important symbols/config:** `vs_topology_code_dxbc`, `vs_topology_dxbc`, `vs_topology_code_dxil`, `vs_topology_dxil`.
- **Dependencies:** Primitive topology validation and DXBC/DXIL parity.
- **Integration role:** Control shader for topology tests without rich input dependencies.
- **Risks:** Divergence between DXBC and DXIL execution paths can cause split results.
- **Study notes:** Compare both variants when topology tests fail only on one backend path.

### `sources/gaming/vkd3d-proton/tests/shaders/pso/headers/vs_triangle_fan.h`
- **Purpose:** DXBC VS for triangle-fan topology coverage.
- **Important symbols/config:** `vs_triangle_fan_code_dxbc`, `vs_triangle_fan_dxbc`; position input with constant z/w fill.
- **Dependencies:** Triangle-fan support/emulation in pipeline setup.
- **Integration role:** Validates fan handling while shader remains simple.
- **Risks:** Many APIs/backends emulate fan topology; failures may be conversion logic.
- **Study notes:** Check topology translation layer before blaming shader blob.

### `sources/gaming/vkd3d-proton/tests/shaders/pso/headers/vs_view_id.h`
- **Purpose:** DXIL VS for view-id related semantics and ID propagation.
- **Important symbols/config:** `vs_view_id_code_dxil`, `vs_view_id_dxil`; inputs include `SV_VertexID` and `SV_InstanceID`, outputs include `UV_VIEWID` and extra ID semantics (`VID`, `IID`, `COOKIE`).
- **Dependencies:** View instancing semantics and system-value handling.
- **Integration role:** Exercises non-trivial ID export patterns used by multiview tests.
- **Risks:** Custom/user semantics adjacent to system semantics can cause mapping mistakes.
- **Study notes:** Confirm semantic indices and component masks in PSV/signature chunks.

### `sources/gaming/vkd3d-proton/tests/shaders/pso/headers/vs_view_id_passthrough.h`
- **Purpose:** DXIL VS that passes/generated view-id data to downstream stages.
- **Important symbols/config:** `vs_view_id_passthrough_code_dxil`, `vs_view_id_passthrough_dxil`; output includes `UV_VIEWID` with `SV_Position`.
- **Dependencies:** View-id transport from VS to PS and multiview state.
- **Integration role:** Paired with `ps_view_id_passthrough` for end-to-end view-id pipeline checks.
- **Risks:** If either stage signature changes, linkage breaks silently at bytecode level.
- **Study notes:** Debug as a VS+PS pair; verify both shaders’ semantic tables, not only one side.


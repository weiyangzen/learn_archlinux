# Research: sources/gaming/vkd3d-proton/tests/shaders/mesh_shader/headers/ms_execute_indirect_state_payload.h

Source group: `group-018372-f9b3ecf53ce3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/vkd3d-proton/tests/shaders/mesh_shader/headers/as_execute_indirect_state.h`
- **Purpose:** Embedded DXIL blob for an amplification shader variant used in execute-indirect state coverage.
- **Important symbols/config:** `as_execute_indirect_state_code_dxil[]`, `as_execute_indirect_state_dxil`; GCC-only `UNUSED_ARRAY_ATTR`; DXIL container chunks (`SFI0/ISG1/OSG1/PSV0/HASH/DXIL`).
- **Dependencies:** `BYTE`, `D3D12_SHADER_BYTECODE` (D3D12 headers/types), C compiler attribute support.
- **Integration role:** Fed directly into test PSO creation without runtime HLSL compilation.
- **Risks & study notes:** Opaque binary is hard to review; state-behavior intent must be inferred from test harness and filename.

### `sources/gaming/vkd3d-proton/tests/shaders/mesh_shader/headers/as_multi_workgroup.h`
- **Purpose:** Amplification shader blob for multi-workgroup behavior tests.
- **Important symbols/config:** `as_multi_workgroup_code_dxil[]`, `as_multi_workgroup_dxil`, shared `UNUSED_ARRAY_ATTR` pattern.
- **Dependencies:** D3D12 bytecode types and DXIL-capable runtime path.
- **Integration role:** Provides deterministic shader input for workgroup-scaling test cases.
- **Risks & study notes:** No source-level comments/IR; semantic intent primarily comes from filename + calling tests.

### `sources/gaming/vkd3d-proton/tests/shaders/mesh_shader/headers/as_simple.h`
- **Purpose:** Baseline/simple amplification shader fixture.
- **Important symbols/config:** `as_simple_code_dxil[]`, `as_simple_dxil`.
- **Dependencies:** Same D3D12 bytecode wrapper pattern as other shader headers.
- **Integration role:** Control case for amplification stage before more complex scenarios.
- **Risks & study notes:** Blob-only artifact; compare against complex variants to isolate regression root causes.

### `sources/gaming/vkd3d-proton/tests/shaders/mesh_shader/headers/ms_clip_distance.h`
- **Purpose:** Mesh shader fixture exercising clip-distance system output.
- **Important symbols/config:** `ms_clip_distance_code_dxil[]`, `ms_clip_distance_dxil`; visible semantic strings include `SV_Position` and `SV_ClipDistance`.
- **Dependencies:** Mesh-shader-capable pipeline + D3D12 bytecode ingestion.
- **Integration role:** Validates system-value export handling through mesh stage.
- **Risks & study notes:** Semantic correctness is hidden in binary; confirm expected behavior via paired test assertions and pixel stage consumers.

### `sources/gaming/vkd3d-proton/tests/shaders/mesh_shader/headers/ms_cull_primitive.h`
- **Purpose:** Mesh shader fixture for primitive-culling semantics.
- **Important symbols/config:** `ms_cull_primitive_code_dxil[]`, `ms_cull_primitive_dxil`; embedded strings include `SV_CullPrimitive`, `UV_PRIMITIVE_ID`, `SV_Position`.
- **Dependencies:** Mesh + raster pipeline handling of cull-primitive metadata.
- **Integration role:** Drives tests for primitive suppression/visibility decisions.
- **Risks & study notes:** Easy to misread intent without original HLSL; inspect matching test expectations and any pixel shader inputs.

### `sources/gaming/vkd3d-proton/tests/shaders/mesh_shader/headers/ms_culling.h`
- **Purpose:** General mesh culling test shader.
- **Important symbols/config:** `ms_culling_code_dxil[]`, `ms_culling_dxil`; includes `UV_PRIMITIVE_ID` in signatures.
- **Dependencies:** D3D12 mesh pipeline and signature linkage checks.
- **Integration role:** Used with culling-focused test scenarios and likely paired culling pixel shaders.
- **Risks & study notes:** Binary duplication/near-duplication across fixtures can hide accidental drift.

### `sources/gaming/vkd3d-proton/tests/shaders/mesh_shader/headers/ms_derivatives.h`
- **Purpose:** Mesh shader fixture for derivative-related behavior.
- **Important symbols/config:** `ms_derivatives_code_dxil[]`, `ms_derivatives_dxil`; visible semantics include `COLOR` and `SV_Position`.
- **Dependencies:** Correct interpolation path to a derivative-using pixel shader.
- **Integration role:** Producer side of mesh->pixel derivative validation.
- **Risks & study notes:** Derivative semantics are mostly a pixel-stage concern; review with `ps_derivatives.h` as a pair.

### `sources/gaming/vkd3d-proton/tests/shaders/mesh_shader/headers/ms_empty.h`
- **Purpose:** Minimal/empty mesh shader fixture.
- **Important symbols/config:** `ms_empty_code_dxil[]`, `ms_empty_dxil`; tiny PSV layout and no meaningful signatures.
- **Dependencies:** Mesh-stage pipeline creation tolerating minimal shader behavior.
- **Integration role:** Sanity/control case for “do-nothing” mesh stage execution.
- **Risks & study notes:** Useful for isolating framework/setup regressions from shader logic regressions.

### `sources/gaming/vkd3d-proton/tests/shaders/mesh_shader/headers/ms_execute_indirect.h`
- **Purpose:** Mesh shader fixture for execute-indirect flow.
- **Important symbols/config:** `ms_execute_indirect_code_dxil[]`, `ms_execute_indirect_dxil`.
- **Dependencies:** ExecuteIndirect command path and mesh shader compatibility.
- **Integration role:** Verifies command-buffer-driven dispatch wiring into mesh stage.
- **Risks & study notes:** Ensure test harness binds expected argument buffers/state layouts; shader blob itself is non-self-describing.

### `sources/gaming/vkd3d-proton/tests/shaders/mesh_shader/headers/ms_execute_indirect_state.h`
- **Purpose:** Execute-indirect mesh shader variant focused on state interactions.
- **Important symbols/config:** `ms_execute_indirect_state_code_dxil[]`, `ms_execute_indirect_state_dxil`.
- **Dependencies:** Same as above plus state persistence/reset semantics under indirect execution.
- **Integration role:** Captures corner cases where indirect dispatch and pipeline state transitions interact.
- **Risks & study notes:** State-oriented intent must be verified against surrounding C test logic, not from this header alone.

### `sources/gaming/vkd3d-proton/tests/shaders/mesh_shader/headers/ms_execute_indirect_state_payload.h`
- **Purpose:** Execute-indirect + payload-focused mesh shader variant.
- **Important symbols/config:** `ms_execute_indirect_state_payload_code_dxil[]`, `ms_execute_indirect_state_payload_dxil`.
- **Dependencies:** Task/amplification payload transport mechanics in addition to indirect dispatch.
- **Integration role:** Stress case for indirect path while passing payload data.
- **Risks & study notes:** Payload layout mismatches are high-risk and not visible here; rely on test-side struct/layout definitions.

### `sources/gaming/vkd3d-proton/tests/shaders/mesh_shader/headers/ms_interface_matching.h`
- **Purpose:** Mesh shader fixture for interface/signature matching tests.
- **Important symbols/config:** `ms_interface_matching_code_dxil[]`, `ms_interface_matching_dxil`; embedded semantics include `UV_COORD`, `UV_VERTEX_ID`, `UV_COLOR`, `UV_PRIMITIVE_DATA`.
- **Dependencies:** Strict signature linkage across shader stages.
- **Integration role:** Validates that produced mesh outputs match pixel shader expected inputs.
- **Risks & study notes:** Best studied together with corresponding PS fixtures to catch semantic/index/type mismatches.

### `sources/gaming/vkd3d-proton/tests/shaders/mesh_shader/headers/ms_multi_workgroup.h`
- **Purpose:** Mesh shader for multi-workgroup execution behavior.
- **Important symbols/config:** `ms_multi_workgroup_code_dxil[]`, `ms_multi_workgroup_dxil`.
- **Dependencies:** Runtime support for larger/multi-group dispatch characteristics.
- **Integration role:** Confirms correctness when work scales beyond single-group assumptions.
- **Risks & study notes:** Multi-group bugs often appear as race/order issues; shader blob alone won’t show synchronization intent.

### `sources/gaming/vkd3d-proton/tests/shaders/mesh_shader/headers/ms_nontrivial.h`
- **Purpose:** More complex mesh shader fixture (nontrivial control/data flow).
- **Important symbols/config:** `ms_nontrivial_code_dxil[]`, `ms_nontrivial_dxil`.
- **Dependencies:** General mesh pipeline plus whatever richer data path the test uses.
- **Integration role:** Regression target beyond simple baseline shader paths.
- **Risks & study notes:** Good candidate when simple fixtures pass but realistic logic fails.

### `sources/gaming/vkd3d-proton/tests/shaders/mesh_shader/headers/ms_payload.h`
- **Purpose:** Mesh shader fixture centered on payload usage.
- **Important symbols/config:** `ms_payload_code_dxil[]`, `ms_payload_dxil`; visible `UV_COLOR` handoff semantic.
- **Dependencies:** Payload transport and mesh output linkage to pixel stage.
- **Integration role:** Checks payload-driven data production in mesh stage.
- **Risks & study notes:** Payload ABI/layout drift is subtle; verify with producing stage and test-side struct definitions.

### `sources/gaming/vkd3d-proton/tests/shaders/mesh_shader/headers/ms_simple.h`
- **Purpose:** Baseline/simple mesh shader fixture.
- **Important symbols/config:** `ms_simple_code_dxil[]`, `ms_simple_dxil` (appears very similar to execute-indirect variant content).
- **Dependencies:** Standard mesh pipeline setup.
- **Integration role:** Control sample for mesh-stage correctness comparisons.
- **Risks & study notes:** Potential duplicated blobs across files can complicate fixture maintenance and intent clarity.

### `sources/gaming/vkd3d-proton/tests/shaders/mesh_shader/headers/ms_system_values.h`
- **Purpose:** Mesh shader fixture validating system-value propagation.
- **Important symbols/config:** `ms_system_values_code_dxil[]`, `ms_system_values_dxil`; embedded strings include `SV_PrimitiveID`, `SV_RenderTargetArrayIndex`, `UV_COLOR`.
- **Dependencies:** Correct system-value handling from mesh to pixel stage.
- **Integration role:** Ensures runtime maps system semantics correctly in mesh pipelines.
- **Risks & study notes:** System-value regressions are easy to miss without explicit assertions in downstream stage outputs.

### `sources/gaming/vkd3d-proton/tests/shaders/mesh_shader/headers/ps_color.h`
- **Purpose:** Pixel shader that consumes color input and writes `SV_Target`.
- **Important symbols/config:** `ps_color_code_dxil[]`, `ps_color_dxil`; visible `UV_COLOR` input and `SV_Target` output.
- **Dependencies:** PS signature matching with upstream mesh outputs.
- **Integration role:** Common consumer shader for color-path validation.
- **Risks & study notes:** If interface tests fail, verify semantic names/indexes between this PS and mesh fixtures.

### `sources/gaming/vkd3d-proton/tests/shaders/mesh_shader/headers/ps_culling.h`
- **Purpose:** Pixel shader used in culling-related tests.
- **Important symbols/config:** `ps_culling_code_dxil[]`, `ps_culling_dxil`; includes `UV_PRIMITIVE_ID` as input semantic.
- **Dependencies:** Correct primitive ID propagation into pixel stage.
- **Integration role:** Helps observe/validate mesh culling decisions.
- **Risks & study notes:** Culling failures can look like PS bugs; verify upstream mesh output semantics first.

### `sources/gaming/vkd3d-proton/tests/shaders/mesh_shader/headers/ps_derivatives.h`
- **Purpose:** Pixel shader fixture for derivative-sensitive rendering checks.
- **Important symbols/config:** `ps_derivatives_code_dxil[]`, `ps_derivatives_dxil`; `COLOR` input, `SV_Target` output.
- **Dependencies:** Proper raster/interpolation behavior needed for derivative ops.
- **Integration role:** Consumer side of derivative tests paired with `ms_derivatives`.
- **Risks & study notes:** Derivative correctness depends on full pipeline state, not just shader bytecode.

### `sources/gaming/vkd3d-proton/tests/shaders/mesh_shader/headers/ps_dummy.h`
- **Purpose:** Minimal/dummy pixel shader fixture.
- **Important symbols/config:** `ps_dummy_code_dxil[]`, `ps_dummy_dxil`; very small/simple signature footprint.
- **Dependencies:** Basic PSO completeness only.
- **Integration role:** Control case to isolate mesh/AS behavior from complex pixel processing.
- **Risks & study notes:** Limited observability; useful for setup validation, not rich functional checks.

### `sources/gaming/vkd3d-proton/tests/shaders/mesh_shader/headers/ps_execute_indirect_state.h`
- **Purpose:** Pixel shader variant for execute-indirect state scenarios.
- **Important symbols/config:** `ps_execute_indirect_state_code_dxil[]`, `ps_execute_indirect_state_dxil`.
- **Dependencies:** ExecuteIndirect-driven pipeline/state sequencing.
- **Integration role:** Paired with execute-indirect mesh/AS fixtures to validate end-to-end rendering state behavior.
- **Risks & study notes:** State regressions may originate outside this PS blob; correlate failures across all execute-indirect shader fixtures.


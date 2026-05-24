# Research: sources/gaming/vkd3d-proton/tests/shaders/command/headers/execute_indirect_multi_dispatch_root_descriptors.h

Source group: `group-018363-4bb34ce42111`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `cbv_hoisting.h`
- **Purpose:** Embedded shader payload for CBV-hoisting behavior tests (likely validating constant-buffer load hoisting correctness).
- **Symbols/config:** `cbv_hoisting_code_dxbc[]`, `cbv_hoisting_code_dxil[]`, wrapped as `D3D12_SHADER_BYTECODE` (`cbv_hoisting_dxbc`, `cbv_hoisting_dxil`); GNU-only `UNUSED_ARRAY_ATTR`.
- **Dependencies:** `DWORD`, `BYTE`, `D3D12_SHADER_BYTECODE` from D3D12 headers; consumed by command test harness.
- **Integration role:** Lets the same test run with legacy DXBC and DXIL backends.
- **Risks/study notes:** Binary-only blobs are opaque; behavior drift can occur if harness/root signature assumptions change.

## `command_list_initial_pipeline_state.h`
- **Purpose:** Minimal shader for validating command-list initial pipeline-state behavior.
- **Symbols/config:** Single DXBC blob + `command_list_initial_pipeline_state_dxbc`.
- **Dependencies:** D3D12 shader bytecode type; command-list test code.
- **Integration role:** Baseline shader for “initial PSO” correctness path.
- **Risks/study notes:** No DXIL variant here; test coverage may be backend-skewed if DXIL path is required elsewhere.

## `conditional_rendering.h`
- **Purpose:** Shader for conditional/predicated rendering tests.
- **Symbols/config:** `conditional_rendering_code_dxbc[]` + `conditional_rendering_dxbc`.
- **Dependencies:** D3D12 types; predication setup in test harness.
- **Integration role:** Provides deterministic shader side-effect/output when predication toggles draws.
- **Risks/study notes:** Logic is not human-readable from hex; predicate semantics must be inferred from external test code.

## `conservative_rasterization_ps.h`
- **Purpose:** Pixel shader used in conservative rasterization tests.
- **Symbols/config:** Both `*_code_dxbc[]` and `*_code_dxil[]`; bytecode wrappers for each.
- **Dependencies:** D3D12 runtime, conservative raster state in pipeline setup.
- **Integration role:** Paired with conservative-raster VS/state to verify fragment coverage behavior.
- **Risks/study notes:** Dual-format maintenance risk (DXBC/DXIL mismatch).

## `conservative_rasterization_ps_underestimate.h`
- **Purpose:** Pixel shader variant for conservative-raster “underestimate” mode checks.
- **Symbols/config:** DXBC + DXIL blobs and wrappers; includes SFI0 chunk in DXBC metadata.
- **Dependencies:** Conservative rasterization mode support in driver/runtime.
- **Integration role:** Distinguishes underestimate path from default/overestimate behavior.
- **Risks/study notes:** Easy to confuse with normal conservative PS due to similar structure; rely on filename/test binding.

## `conservative_rasterization_vs.h`
- **Purpose:** Vertex shader companion for conservative rasterization tests.
- **Symbols/config:** DXBC and DXIL bytecode; semantics include `POSITION`/`SV_Position`.
- **Dependencies:** Input layout/IA stage expectations in test setup.
- **Integration role:** Emits geometry for PS conservative coverage validation.
- **Risks/study notes:** Any vertex semantic mismatch breaks downstream PS tests silently.

## `dispatch_zero_thread_groups.h`
- **Purpose:** Shader for dispatch with zero thread-group dimension edge case.
- **Symbols/config:** DXBC-only blob + wrapper.
- **Dependencies:** Compute dispatch test path.
- **Integration role:** Confirms command processor behavior when no workgroups should execute.
- **Risks/study notes:** Output often “no-op”; test assertions must verify side effects remain unchanged.

## `draw_depth_no_ps.h`
- **Purpose:** Vertex-only depth draw test shader (no pixel shader bound).
- **Symbols/config:** DXBC VS-like blob with `SV_Position` output.
- **Dependencies:** Depth pipeline state configured without PS.
- **Integration role:** Validates legal draw path and depth writes with null PS.
- **Risks/study notes:** Sensitive to raster/depth-state defaults in harness.

## `draw_depth_only.h`
- **Purpose:** Pixel shader writing depth only (`SV_Depth`) for depth-only rendering tests.
- **Symbols/config:** DXBC blob + wrapper; output semantic appears as depth.
- **Dependencies:** Depth/stencil target and PS binding.
- **Integration role:** Exercises explicit depth output pipeline behavior.
- **Risks/study notes:** Depth precision/comparison mode can change expected results.

## `draw_uav_only.h`
- **Purpose:** Shader used when draw writes UAV without typical RT output.
- **Symbols/config:** DXBC blob with UAV-style instruction patterns.
- **Dependencies:** UAV binding/root signature correctness.
- **Integration role:** Validates UAV side effects from graphics pipeline.
- **Risks/study notes:** UAV hazards/barriers are external to shader and easy to mis-assert.

## `execute_indirect_cs.h`
- **Purpose:** Compute shader for `ExecuteIndirect` command stream validation.
- **Symbols/config:** DXBC blob; includes resource load/store-like opcodes.
- **Dependencies:** Indirect argument buffer format and root bindings.
- **Integration role:** Checks indirect dispatch execution and shader-visible results.
- **Risks/study notes:** Highly coupled to argument layout defined outside this file.

## `execute_indirect_multi_dispatch.h`
- **Purpose:** Shader for multi-dispatch indirect sequence tests.
- **Symbols/config:** DXBC blob + wrapper.
- **Dependencies:** Indirect command signature supporting multiple dispatches.
- **Integration role:** Verifies repeated/iterated indirect dispatch handling.
- **Risks/study notes:** Test failures can stem from command signature setup, not shader logic.

## `execute_indirect_multi_dispatch_root_constants.h`
- **Purpose:** Multi-dispatch indirect shader variant consuming root constants.
- **Symbols/config:** DXBC blob with multiple constant reads before write.
- **Dependencies:** Root constant mapping/order.
- **Integration role:** Ensures root constants are correctly propagated across indirect calls.
- **Risks/study notes:** Root slot/index mismatch is a common silent failure source.

## `execute_indirect_multi_dispatch_root_descriptors.h`
- **Purpose:** Multi-dispatch indirect variant for root-descriptor path.
- **Symbols/config:** DXBC blob, structurally similar to non-root-descriptor variant.
- **Dependencies:** Root descriptor binding validity.
- **Integration role:** Confirms descriptor-by-address usage in indirect execution.
- **Risks/study notes:** File appears byte-identical to `execute_indirect_multi_dispatch.h`; differentiation may be test-side only.

## `execute_indirect_ps.h`
- **Purpose:** Pixel shader for execute-indirect draw tests.
- **Symbols/config:** DXBC blob with input semantics (`SV_Position`, color-like input) and `SV_Target` output.
- **Dependencies:** VS/IA feeding matching semantics.
- **Integration role:** Produces deterministic color output for indirect draw assertions.
- **Risks/study notes:** PS correctness depends on VS packing and interpolation rules.

## `execute_indirect_state_predication_cs.h`
- **Purpose:** Compute shader variant testing interaction of ExecuteIndirect with predication/state.
- **Symbols/config:** DXBC includes two inputs/constants and conditional store pattern.
- **Dependencies:** Predication state setup + indirect dispatch.
- **Integration role:** Validates state gating of indirect compute writes.
- **Risks/study notes:** Ambiguous failures unless predication state transitions are logged.

## `execute_indirect_state_predication_ps.h`
- **Purpose:** Pixel shader variant for predicated execute-indirect graphics path.
- **Symbols/config:** DXBC with constant/input loads and UAV/RT write path.
- **Dependencies:** Predication + graphics indirect draw command signature.
- **Integration role:** Visual/output confirmation that predication enables/disables writes as expected.
- **Risks/study notes:** Easy confusion with CS variant; both target same behavior class differently.

## `execute_indirect_state_predication_vs.h`
- **Purpose:** Vertex shader generating geometry for predicated execute-indirect draw tests.
- **Symbols/config:** DXBC reads `SV_VertexID`, computes positions.
- **Dependencies:** Draw topology and vertex-ID-driven generation.
- **Integration role:** Removes vertex-buffer dependence to isolate predication/indirect behavior.
- **Risks/study notes:** VertexID math assumptions must match test’s expected primitive layout.

## `execute_indirect_state_vs_code_large_cbv.h`
- **Purpose:** VS for indirect-state tests with **large** CBV range/indexing.
- **Symbols/config:** DXBC with CBV declarations including larger range metadata; uses `SV_InstanceID`.
- **Dependencies:** Root CBV descriptor/range size.
- **Integration role:** Stress test for CBV address/range handling in indirect state.
- **Risks/study notes:** Very similar to small-CBV variant; primary distinction is CBV range metadata/indices.

## `execute_indirect_state_vs_code_small_cbv.h`
- **Purpose:** Companion VS for **small** CBV-range behavior.
- **Symbols/config:** DXBC near-identical structure to large-CBV file, but tighter CBV range declarations.
- **Dependencies:** Root signature small-range CBV mapping.
- **Integration role:** A/B comparison against large-CBV to catch range/offset bugs.
- **Risks/study notes:** High duplication invites accidental swap during harness wiring.

## `execute_indirect_tier11_dispatch.h`
- **Purpose:** Tier-1.1 indirect dispatch conformance shader.
- **Symbols/config:** DXBC with simple constant read/write path.
- **Dependencies:** Feature-tier specific command signature support.
- **Integration role:** Validates behavior under lower-capability indirect tier constraints.
- **Risks/study notes:** Tier gating must be explicit in tests to avoid false failures on unsupported hardware.

## `execute_indirect_tier11_draw.h`
- **Purpose:** Tier-1.1 indirect **draw** path validation shader.
- **Symbols/config:** DXBC blob + SFI0 metadata chunk.
- **Dependencies:** Graphics execute-indirect tier 1.1 path.
- **Integration role:** Ensures draw-indirect works with tier-specific limits.
- **Risks/study notes:** Similar opcode pattern to dispatch variant; semantics come from command signature.

## `execute_indirect_tier11_mesh.h`
- **Purpose:** DXIL mesh-shader payload for tier-1.1 execute-indirect mesh workflows.
- **Symbols/config:** DXIL-only blob + `execute_indirect_tier11_mesh_dxil`; PSV indicates mesh-stage profile metadata.
- **Dependencies:** Mesh shader support + indirect mesh command path.
- **Integration role:** Extends indirect-tier tests beyond VS/PS pipeline.
- **Risks/study notes:** No DXBC fallback; unsupported on older shader models/devices.

## `execute_indirect_vs.h`
- **Purpose:** Vertex shader for execute-indirect draw tests.
- **Symbols/config:** DXBC with two inputs/outputs (position + color-like channels).
- **Dependencies:** Matching PS (`execute_indirect_ps.h`) and IA semantics.
- **Integration role:** Feeds predictable per-vertex data for indirect validation.
- **Risks/study notes:** Shared blob pattern reused by multiple tests can hide case-specific regressions.

## `fractional_viewports_ps.h`
- **Purpose:** PS for fractional viewport coordinate behavior validation.
- **Symbols/config:** DXBC consumes position/texcoord-like inputs and writes target.
- **Dependencies:** Fractional viewport state configured by harness.
- **Integration role:** Measures rasterized/interpolated behavior under non-integer viewport params.
- **Risks/study notes:** Precision/tie-break differences across backends may need tolerant comparisons.

## `fractional_viewports_vs.h`
- **Purpose:** VS companion for fractional viewport tests.
- **Symbols/config:** DXBC passes through position and UV-like data.
- **Dependencies:** Input assembly format and viewport setup.
- **Integration role:** Generates geometry/input attributes used by fractional PS.
- **Risks/study notes:** Must stay in lockstep with PS semantic expectations.

## `indirect_state_vbo_offsets_ps.h`
- **Purpose:** PS for indirect-state tests involving vertex buffer offsets.
- **Symbols/config:** DXBC simple pass-through to target.
- **Dependencies:** VS-generated attributes from offset-sensitive vertex fetch.
- **Integration role:** Final observable output stage for VBO offset correctness.
- **Risks/study notes:** Most offset logic is in VS/IA setup, so PS alone gives limited diagnostic value.

## `indirect_state_vbo_offsets_vs.h`
- **Purpose:** VS exercising vertex fetch with offsets in indirect state scenarios.
- **Symbols/config:** DXBC reads `SV_VertexID`-style input plus additional attribute channel; computes position/output.
- **Dependencies:** Vertex buffer binding offsets/strides and indirect draw args.
- **Integration role:** Core shader for detecting misapplied VBO offsets.
- **Risks/study notes:** Complex compared to many headers; prime candidate for disassembly during deep debugging.

## `multiple_render_targets.h`
- **Purpose:** PS writing to multiple render targets (MRT).
- **Symbols/config:** DXBC outputs three `SV_Target` slots with distinct constants.
- **Dependencies:** RTV array configuration and format compatibility.
- **Integration role:** Verifies MRT binding/order/write-mask behavior.
- **Risks/study notes:** Failures may come from RT format/state mismatch, not shader payload.

## `negative_viewports_ps.h`
- **Purpose:** PS for negative viewport tests.
- **Symbols/config:** DXBC consumes transformed coords and outputs target data.
- **Dependencies:** Negative viewport dimensions/origin configuration.
- **Integration role:** Confirms interpolation/output expectations under flipped viewport mapping.
- **Risks/study notes:** Coordinate interpretation can differ subtly across implementations.

## `negative_viewports_vs.h`
- **Purpose:** VS companion for negative viewport scenarios.
- **Symbols/config:** DXBC pass-through of position + secondary attribute.
- **Dependencies:** Rasterizer viewport sign handling.
- **Integration role:** Supplies data path used to validate Y/X inversion behavior.
- **Risks/study notes:** Appears byte-identical to fractional VS blob; behavior distinction is state-driven.

## `null_vbv_ps.h`
- **Purpose:** PS used with null vertex-buffer-view tests.
- **Symbols/config:** DXBC same pattern as other simple pass-through PS files.
- **Dependencies:** VS behavior under missing VBV.
- **Integration role:** Observes whatever VS emits when VBV is null.
- **Risks/study notes:** Shader may be reused from other tests; null-VBV semantics are harness/state-centric.

## `null_vbv_vs.h`
- **Purpose:** VS for null VBV edge-case testing.
- **Symbols/config:** DXBC with two inputs/outputs; commonly reused blob.
- **Dependencies:** IA null binding behavior.
- **Integration role:** Detects default/zeroed fetch semantics and robustness.
- **Risks/study notes:** Identical payload reused in several stride-related tests; naming drives intent.

## `root_parameter_preservation_cs.h`
- **Purpose:** CS for verifying root parameter preservation across command operations.
- **Symbols/config:** DXBC references root parameter slot `1` in declarations.
- **Dependencies:** Root signature stability between command submissions.
- **Integration role:** Writes marker data contingent on preserved root state.
- **Risks/study notes:** Slot-specific assumptions make this brittle to root-signature refactors.

## `root_parameter_preservation_ps.h`
- **Purpose:** PS analog of root-parameter-preservation validation.
- **Symbols/config:** DXBC reads root parameter slot `1`; writes constant color after condition.
- **Dependencies:** Graphics root state continuity.
- **Integration role:** Visual/output validation that root bindings survive pipeline changes.
- **Risks/study notes:** Might mask partial preservation bugs if shader only probes one slot.

## `scissor.h`
- **Purpose:** Shader used in scissor-state tests.
- **Symbols/config:** DXBC writes constant color target.
- **Dependencies:** Scissor rectangle raster state.
- **Integration role:** Simple output allows area-based pass/fail on scissor clipping.
- **Risks/study notes:** Since shader is trivial, almost all behavior is fixed-function state dependent.

## `unaligned_vertex_stride_ps.h`
- **Purpose:** PS for unaligned vertex-stride tests.
- **Symbols/config:** DXBC pass-through from VS output to target.
- **Dependencies:** VS/IA with unaligned stride setup.
- **Integration role:** End-stage observer for vertex fetch correctness.
- **Risks/study notes:** Same PS blob reused widely; diagnosing stride issues requires VS + IA inspection.

## `unaligned_vertex_stride_vs.h`
- **Purpose:** VS for unaligned vertex-stride edge cases.
- **Symbols/config:** DXBC with dual input/output channels.
- **Dependencies:** IA vertex stride/alignment rules.
- **Integration role:** Exercises fetch path likely to expose alignment bugs.
- **Risks/study notes:** Blob matches other stride/null/zero variants; scenario is encoded by test state, not shader text.

## `uninit_root_parameters.h`
- **Purpose:** Shader for uninitialized root-parameter robustness testing.
- **Symbols/config:** DXBC includes unusual immediate patterns (`0x5555...`) and typed resource ops; more complex than typical trivial shaders.
- **Dependencies:** Root signature initialization guarantees.
- **Integration role:** Attempts to read/use root data to verify deterministic behavior when not explicitly initialized.
- **Risks/study notes:** High risk of backend-specific undefined behavior exposure; assertions must be conservative.

## `vbv_stride_edge_cases.h`
- **Purpose:** Shader used in vertex-buffer stride boundary tests.
- **Symbols/config:** DXBC VS-style minimal pass-through to `SV_Position`.
- **Dependencies:** IA stride values near edge conditions.
- **Integration role:** Provides stable transform so only stride behavior changes outputs.
- **Risks/study notes:** Likely shared with other simple depth/position tests; intent relies on harness naming.

## `zero_vertex_stride_ps.h`
- **Purpose:** PS for zero-stride VBV tests.
- **Symbols/config:** DXBC pass-through output shader.
- **Dependencies:** Zero-stride IA configuration.
- **Integration role:** Observes repeated-vertex/constant-fetch effects.
- **Risks/study notes:** Same blob as other PS files; differentiation entirely from IA state.

## `zero_vertex_stride_vs.h`
- **Purpose:** VS for zero vertex stride behavior checks.
- **Symbols/config:** DXBC with two channels (position/color-like).
- **Dependencies:** IA zero-stride fetch semantics.
- **Integration role:** Core stage for verifying data repetition and address calculation with stride=0.
- **Risks/study notes:** Shared bytecode across multiple tests can obscure intent; keep test-to-shader mapping documented.

**Cross-file study notes**
- Many headers are generated shader blobs with minimal source-level readability; practical debugging requires DXBC/DXIL disassembly plus corresponding C test file.
- Reused bytecode across different filenames is common; scenario semantics are frequently determined by pipeline state/root signature/command setup, not by shader binary differences.
- GNU `UNUSED_ARRAY_ATTR` wrapper pattern is consistent and prevents unused-symbol warnings when only one backend path is active.


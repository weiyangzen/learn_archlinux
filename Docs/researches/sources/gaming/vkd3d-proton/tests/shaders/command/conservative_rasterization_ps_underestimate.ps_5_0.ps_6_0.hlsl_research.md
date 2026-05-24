# Research: sources/gaming/vkd3d-proton/tests/shaders/command/conservative_rasterization_ps_underestimate.ps_5_0.ps_6_0.hlsl

Source group: `group-018362-2266c90f58cb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/vkd3d-proton/tests/shaders/command/cbv_hoisting.cs_5_1.cs_6_0.hlsl`
- Purpose: Validates CBV hoisting/descriptor lowering behavior, including array-of-1 non-uniform indexing.
- Important symbols/configuration: `cbuffer cbuf0:b0`, `ConstantBuffer<C> cbuf1[1]:b1`, `ConstantBuffer<C> cbufs[2]:b2`, `NonUniformResourceIndex()`, `RWByteAddressBuffer RWBuf:u0`, `numthreads(4,1,1)`.
- Dependencies/integration role: Bound by command-layer descriptor/root-signature tests; writes per-thread results to UAV for host-side validation.
- Risks/study notes: Key edge case is array size `1` with dynamic index; verifies compiler/runtime does not over-optimize or mis-handle non-uniform CBV fetches.

### `sources/gaming/vkd3d-proton/tests/shaders/command/command_list_initial_pipeline_state.ps_5_0.hlsl`
- Purpose: Minimal PS returning fixed color to verify initial PSO/pipeline binding state.
- Important symbols/configuration: `SV_Target` output constant `(0.0, 0.25, 0.5, 1.0)`.
- Dependencies/integration role: Paired with draw setup; host checks render target value.
- Risks/study notes: Very low shader risk; failures usually indicate pipeline state initialization issues, not shader math.

### `sources/gaming/vkd3d-proton/tests/shaders/command/conditional_rendering.cs_5_0.hlsl`
- Purpose: Computes a byte offseted UAV write for conditional-rendering/predication style validation.
- Important symbols/configuration: `cbuffer cb { offset, value; }`, `RWByteAddressBuffer b`, `b.Store(4 * offset, value)`.
- Dependencies/integration role: CPU-side controls cbuffer values to prove command execution path.
- Risks/study notes: Assumes offset indexing in 32-bit words; out-of-range offsets would corrupt validation buffer.

### `sources/gaming/vkd3d-proton/tests/shaders/command/conservative_rasterization_ps.ps_5_0.ps_6_0.hlsl`
- Purpose: No-op PS used to test conservative rasterization state without pixel payload logic.
- Important symbols/configuration: Empty `main()`.
- Dependencies/integration role: Behavior driven entirely by rasterizer state and geometry coverage.
- Risks/study notes: Any test failure implicates fixed-function/state translation, not shader code.

### `sources/gaming/vkd3d-proton/tests/shaders/command/conservative_rasterization_ps_underestimate.ps_5_0.ps_6_0.hlsl`
- Purpose: Tests conservative raster underestimation via `SV_InnerCoverage`.
- Important symbols/configuration: `main(in uint ic : SV_InnerCoverage)` and `discard` when `ic == 0`.
- Dependencies/integration role: Requires conservative raster mode exposing inner-coverage semantic.
- Risks/study notes: Semantic availability differs by backend/capability; discard path is the core assertion.

### `sources/gaming/vkd3d-proton/tests/shaders/command/conservative_rasterization_vs.vs_5_0.vs_6_0.hlsl`
- Purpose: Pass-through VS for conservative raster tests.
- Important symbols/configuration: `POSITION -> SV_Position` identity transform.
- Dependencies/integration role: Keeps vertex stage neutral so coverage behavior is isolated.
- Risks/study notes: None beyond basic input layout compatibility.

### `sources/gaming/vkd3d-proton/tests/shaders/command/dispatch_zero_thread_groups.cs_5_0.hlsl`
- Purpose: Side-effecting CS used to verify zero-thread-group dispatch suppression.
- Important symbols/configuration: Global `uint v`, UAV `o.Store(0, v)`, `numthreads(1,1,1)`.
- Dependencies/integration role: Host dispatches zero or non-zero groups and checks whether write occurred.
- Risks/study notes: `v` binding/root constant correctness matters; accidental execution indicates command processor bug.

### `sources/gaming/vkd3d-proton/tests/shaders/command/draw_depth_no_ps.vs_5_0.hlsl`
- Purpose: VS for depth draw path without PS.
- Important symbols/configuration: Copies `POSITION` to `SV_POSITION`.
- Dependencies/integration role: Supports depth-only pipeline validation.
- Risks/study notes: Ensures no PS dependency; failures typically in pipeline setup/depth state.

### `sources/gaming/vkd3d-proton/tests/shaders/command/draw_depth_only.ps_5_0.hlsl`
- Purpose: Explicit depth-writing PS.
- Important symbols/configuration: Global `float depth`; returns `SV_Depth`.
- Dependencies/integration role: Lets test harness control written depth via constant binding.
- Risks/study notes: Precision/format differences may affect comparisons if thresholds are tight.

### `sources/gaming/vkd3d-proton/tests/shaders/command/draw_uav_only.ps_5_0.hlsl`
- Purpose: PS with UAV-only side effect to test draw execution without color/depth outputs.
- Important symbols/configuration: `RWTexture2D<int> u`; `InterlockedAdd(u[0,0], 1)`.
- Dependencies/integration role: Requires PS UAV binding and correct raster invocation count.
- Risks/study notes: Result depends on fragment count/coverage; test should control geometry tightly.

### `sources/gaming/vkd3d-proton/tests/shaders/command/execute_indirect_cs.cs_5_0.hlsl`
- Purpose: Encodes dispatch group IDs into UAV for `ExecuteIndirect` dispatch validation.
- Important symbols/configuration: `SV_GroupID`, flatten formula `x + 2*y + 6*z`, byte-address writes.
- Dependencies/integration role: Host compares expected index mapping vs produced data.
- Risks/study notes: Assumes specific dispatched grid dimensions used by test.

### `sources/gaming/vkd3d-proton/tests/shaders/command/execute_indirect_multi_dispatch.cs_5_0.hlsl`
- Purpose: Per-dispatch atomic counter increment for multi-dispatch indirect execution tests.
- Important symbols/configuration: `RWStructuredBuffer<uint> RWBuf:u0`; `InterlockedAdd(RWBuf[0], 1, o)`.
- Dependencies/integration role: Counter accumulation validates command count/execution.
- Risks/study notes: Atomic avoids races; wrong totals indicate missed/extra dispatches.

### `sources/gaming/vkd3d-proton/tests/shaders/command/execute_indirect_multi_dispatch_root_constants.cs_5_0.hlsl`
- Purpose: Validates root constants during multi-dispatch indirect execution.
- Important symbols/configuration: `cbuffer C:b0 { uint4 v; }`, increment amount `v.x|v.y|v.z|v.w`.
- Dependencies/integration role: Checks per-dispatch root constant state propagation.
- Risks/study notes: Bitwise-OR collapsing can mask per-lane differences; test expects non-zero aggregate intent.

### `sources/gaming/vkd3d-proton/tests/shaders/command/execute_indirect_multi_dispatch_root_descriptors.cs_5_0.hlsl`
- Purpose: Same counter pattern focused on root-descriptor based binding path.
- Important symbols/configuration: UAV at `u0`, atomic `+1`.
- Dependencies/integration role: Distinguishes descriptor table vs root descriptor state handling.
- Risks/study notes: Functional shader is simple; failures implicate root descriptor plumbing.

### `sources/gaming/vkd3d-proton/tests/shaders/command/execute_indirect_ps.ps_5_0.hlsl`
- Purpose: PS pass-through color for indirect draw validation.
- Important symbols/configuration: `ps_data { SV_POSITION, COLOR }`; returns input `COLOR`.
- Dependencies/integration role: Works with matching VS; validates indirect draw argument/state usage.
- Risks/study notes: Color mismatch can come from upstream vertex/input-state errors.

### `sources/gaming/vkd3d-proton/tests/shaders/command/execute_indirect_state_predication_cs.cs_5_0.hlsl`
- Purpose: CS side-effect for testing interaction of `ExecuteIndirect` with predication/state.
- Important symbols/configuration: `C0:b0 offset`, `C1:b1 multiplier`, UAV `U:u0`, atomic add to `U[offset]`.
- Dependencies/integration role: Confirms correct root-parameter and predication gating in compute path.
- Risks/study notes: Out-of-bounds `offset` is a harness hazard; atomic ensures deterministic accumulation.

### `sources/gaming/vkd3d-proton/tests/shaders/command/execute_indirect_state_predication_ps.ps_5_0.hlsl`
- Purpose: Pixel-stage variant of state/predication validation.
- Important symbols/configuration: Same `offset/multiplier` cbuffers and UAV atomic as CS variant.
- Dependencies/integration role: Extends validation to graphics pipeline stage behavior.
- Risks/study notes: Invocation count tied to rasterization; test geometry/scissor must be controlled.

### `sources/gaming/vkd3d-proton/tests/shaders/command/execute_indirect_state_predication_vs.vs_5_0.hlsl`
- Purpose: VS generating fullscreen-ish triangle positions while sharing predication-state resources.
- Important symbols/configuration: `SV_VertexID` bit math to produce clip-space positions; same cbuffers/UAV declared.
- Dependencies/integration role: Used with graphics indirect/predication scenarios; resource declarations test state retention even if not consumed in VS math.
- Risks/study notes: Declared-but-unused resources may be optimized; harness should rely on stage-wide binding semantics carefully.

### `sources/gaming/vkd3d-proton/tests/shaders/command/execute_indirect_state_vs_code_large_cbv.vs_5_1.hlsl`
- Purpose: Stresses large root-constant block plus root CBV/SRV usage in VS code path.
- Important symbols/configuration: `RootCBV:b0` (`a`), `RootSRV:t0`, `RootConstants:b0,space1` with many `float4` pads + `root`.
- Dependencies/integration role: Exercises root signature space separation and large constant payload handling under indirect draws.
- Risks/study notes: Register-space collisions are intentional (`b0` in different spaces); translation bugs often appear here.

### `sources/gaming/vkd3d-proton/tests/shaders/command/execute_indirect_state_vs_code_small_cbv.vs_5_1.hlsl`
- Purpose: Small-control variant of previous large-CBV test.
- Important symbols/configuration: Same resource pattern but only `float4 root` in `space1`.
- Dependencies/integration role: A/B comparison isolates issues related to constant block size.
- Risks/study notes: Useful baseline when large variant fails.

### `sources/gaming/vkd3d-proton/tests/shaders/command/execute_indirect_tier11_dispatch.cs_5_0.hlsl`
- Purpose: Tier 1.1 indirect dispatch coverage using draw/dispatch ID indexed atomic counter.
- Important symbols/configuration: `cbuffer Cbuf:b0 { uint DrawID; }`, `InterlockedAdd(RWBuf[DrawID],1,o)`.
- Dependencies/integration role: Verifies argument-driven ID mapping and per-command side effects.
- Risks/study notes: Requires properly bounded `DrawID`; otherwise memory safety depends on harness.

### `sources/gaming/vkd3d-proton/tests/shaders/command/execute_indirect_tier11_draw.vs_5_0.hlsl`
- Purpose: Graphics draw variant of tier 1.1 indirect counter test.
- Important symbols/configuration: Same `DrawID` cbuffer and UAV atomic increment.
- Dependencies/integration role: Confirms graphics indirect command stream semantics match compute expectations.
- Risks/study notes: Invocation multiplicity depends on vertex count; expected totals must reflect that.

### `sources/gaming/vkd3d-proton/tests/shaders/command/execute_indirect_tier11_mesh.ms_6_5.hlsl`
- Purpose: Mesh shader variant for tier 1.1 indirect behavior.
- Important symbols/configuration: `ms_6_5`, `[outputtopology("triangle")]`, `numthreads(1,1,1)`, same `DrawID` atomic.
- Dependencies/integration role: Extends test coverage to modern mesh pipeline.
- Risks/study notes: Mesh shader support/capability gating is critical; failures may be feature-level rather than logic bugs.

### `sources/gaming/vkd3d-proton/tests/shaders/command/execute_indirect_vs.vs_5_0.hlsl`
- Purpose: VS pass-through for indirect draw tests.
- Important symbols/configuration: `vs_data` struct carrying `SV_POSITION` and `COLOR`.
- Dependencies/integration role: Paired with `execute_indirect_ps`; isolates command/state validation from transforms.
- Risks/study notes: Minimal shader; failures likely outside shader logic.

### `sources/gaming/vkd3d-proton/tests/shaders/command/fractional_viewports_ps.ps_5_0.hlsl`
- Purpose: Emits position/texcoord values to verify fractional viewport handling.
- Important symbols/configuration: Returns `float4(position.xy, texcoord)`.
- Dependencies/integration role: Host inspects render output to infer viewport transform precision.
- Risks/study notes: Floating-point tolerance and render target format affect assertions.

### `sources/gaming/vkd3d-proton/tests/shaders/command/fractional_viewports_vs.vs_5_0.hlsl`
- Purpose: Pass-through VS supplying position and texcoord for fractional viewport test.
- Important symbols/configuration: Straight copy of `POSITION` and `TEXCOORD`.
- Dependencies/integration role: Ensures PS receives unmodified interpolants.
- Risks/study notes: Input layout must match semantic/types exactly.

### `sources/gaming/vkd3d-proton/tests/shaders/command/indirect_state_vbo_offsets_ps.ps_5_0.hlsl`
- Purpose: PS outputs interpolated color from VS for VBO offset indirect-state testing.
- Important symbols/configuration: `float4 c : C` passthrough to `SV_Target`.
- Dependencies/integration role: Observes vertex attribute + constant-driven modifications from VS.
- Risks/study notes: Semantic `C` is custom; linkage must match VS output exactly.

### `sources/gaming/vkd3d-proton/tests/shaders/command/indirect_state_vbo_offsets_vs.vs_5_0.hlsl`
- Purpose: Builds clip-space position from `SV_VertexID` and perturbs color by vertex input `I`.
- Important symbols/configuration: `VIn { uint i:I; uint vid:SV_VertexID; }`, `cbuffer Cbuf:b0 { float4 v; }`, output semantic `C`.
- Dependencies/integration role: Validates VBO offsets/strides and indirect state interactions with input assembly.
- Risks/study notes: Bit-based position generation assumes expected vertex ordering; custom semantic mapping is a common failure point.

### `sources/gaming/vkd3d-proton/tests/shaders/command/multiple_render_targets.ps_5_0.hlsl`
- Purpose: Verifies MRT binding/order by writing distinct constants to RT0/RT1/RT2.
- Important symbols/configuration: Outputs `SV_Target0/1/2` values `1`, `2`, `3` in `.x`.
- Dependencies/integration role: Host checks each attachment independently.
- Risks/study notes: Misbound RTV slots or format mismatches are the primary failure modes.

### `sources/gaming/vkd3d-proton/tests/shaders/command/negative_viewports_ps.ps_5_0.hlsl`
- Purpose: Encodes `SV_Position` and texcoord into color for negative viewport transform validation.
- Important symbols/configuration: Returns `float4(position.xyz, texcoord.y)`.
- Dependencies/integration role: Used with corresponding VS and negative viewport state.
- Risks/study notes: Coordinate expectations are sign-sensitive; precision and origin conventions matter.

### `sources/gaming/vkd3d-proton/tests/shaders/command/negative_viewports_vs.vs_5_0.hlsl`
- Purpose: Pass-through vertex stage for negative viewport test.
- Important symbols/configuration: Copies `POSITION` and `TEXCOORD`.
- Dependencies/integration role: Keeps geometric input stable while viewport state flips/scales.
- Risks/study notes: Same linkage/layout sensitivity as fractional viewport variant.

### `sources/gaming/vkd3d-proton/tests/shaders/command/null_vbv_ps.ps_5_0.hlsl`
- Purpose: PS pass-through used with null vertex-buffer view scenarios.
- Important symbols/configuration: Returns input `COLOR`.
- Dependencies/integration role: Detects how pipeline behaves when VBV is null/unbound.
- Risks/study notes: Undefined/driver-specific input defaults may affect expected color if IA data missing.

### `sources/gaming/vkd3d-proton/tests/shaders/command/null_vbv_vs.vs_5_0.hlsl`
- Purpose: VS pass-through companion for null-VBV tests.
- Important symbols/configuration: Copies `SV_POSITION` and `COLOR` from input struct.
- Dependencies/integration role: Depends on IA feeding struct fields despite null VBV setup under test.
- Risks/study notes: Outcome may hinge on API-defined default values and robust buffer behavior.

### `sources/gaming/vkd3d-proton/tests/shaders/command/root_parameter_preservation_cs.cs_5_0.hlsl`
- Purpose: Confirms root parameter preservation across command transitions in compute stage.
- Important symbols/configuration: UAV bound at non-zero slot `u1`; atomic increment by `1`.
- Dependencies/integration role: Non-default register index stresses root signature remapping/state carryover.
- Risks/study notes: Slot mismatch (`u1` vs typical `u0`) is intentional and easy to misconfigure.

### `sources/gaming/vkd3d-proton/tests/shaders/command/root_parameter_preservation_ps.ps_5_0.hlsl`
- Purpose: Pixel-stage root parameter preservation test with visible render output plus UAV side effect.
- Important symbols/configuration: `RWBuf:u1`, atomic add `100`, returns `1.0.xxxx`.
- Dependencies/integration role: Simultaneously validates UAV binding persistence and PS execution.
- Risks/study notes: Requires PS UAV support and correct descriptor state retention across pipeline changes.

### `sources/gaming/vkd3d-proton/tests/shaders/command/scissor.ps_5_0.hlsl`
- Purpose: Constant green output shader for scissor-rect behavior checks.
- Important symbols/configuration: Ignores input position; returns `(0,1,0,1)`.
- Dependencies/integration role: Scissor state determines where green appears.
- Risks/study notes: Failures usually indicate raster/scissor state translation, not shader logic.

### `sources/gaming/vkd3d-proton/tests/shaders/command/unaligned_vertex_stride_ps.ps_5_0.hlsl`
- Purpose: PS pass-through for unaligned vertex-stride tests.
- Important symbols/configuration: `ps_data` with `SV_POSITION` and `COLOR`; returns color.
- Dependencies/integration role: Observes decoded vertex attributes from potentially unaligned IA layouts.
- Risks/study notes: Corruption indicates stride/alignment handling bugs in input fetch path.

### `sources/gaming/vkd3d-proton/tests/shaders/command/unaligned_vertex_stride_vs.vs_5_0.hlsl`
- Purpose: VS pass-through companion for unaligned stride validation.
- Important symbols/configuration: Copies position/color fields unchanged.
- Dependencies/integration role: Keeps shader stage neutral so IA behavior is test focus.
- Risks/study notes: Any anomalies likely originate in vertex fetch or format conversion.

### `sources/gaming/vkd3d-proton/tests/shaders/command/uninit_root_parameters.cs_5_0.hlsl`
- Purpose: Tests behavior when root parameters may be uninitialized/stale.
- Important symbols/configuration: `Buffer<float4> T:t0`, `RWStructuredBuffer<float4> U:u0`, `cbuffer C:b0 { float4 v; }`, `U[thr]=T.Load(thr)+v`.
- Dependencies/integration role: Reads SRV + constants and writes combined result for host verification.
- Risks/study notes: If root params are truly uninitialized, result may be nondeterministic; harness likely checks preservation/reset semantics.

### `sources/gaming/vkd3d-proton/tests/shaders/command/vbv_stride_edge_cases.vs_5_0.hlsl`
- Purpose: Identity VS for VBV stride edge-case coverage.
- Important symbols/configuration: `POSITION -> SV_Position`.
- Dependencies/integration role: Isolates input assembler stride behavior from shader transforms.
- Risks/study notes: Minimal logic; failures point to IA setup/stride interpretation.

### `sources/gaming/vkd3d-proton/tests/shaders/command/zero_vertex_stride_ps.ps_5_0.hlsl`
- Purpose: PS pass-through for zero-vertex-stride scenarios.
- Important symbols/configuration: Returns input `COLOR`.
- Dependencies/integration role: Combined with zero-stride VB setup to validate repeated/constant fetch behavior.
- Risks/study notes: Expected color pattern depends on API rules for zero stride and draw topology.

### `sources/gaming/vkd3d-proton/tests/shaders/command/zero_vertex_stride_vs.vs_5_0.hlsl`
- Purpose: VS pass-through companion for zero-stride input tests.
- Important symbols/configuration: Copies input `pos/color` to output.
- Dependencies/integration role: Ensures test signal comes from IA zero-stride semantics.
- Risks/study notes: Similar to unaligned/null VB tests, linkage is trivial; IA behavior is the real test target.


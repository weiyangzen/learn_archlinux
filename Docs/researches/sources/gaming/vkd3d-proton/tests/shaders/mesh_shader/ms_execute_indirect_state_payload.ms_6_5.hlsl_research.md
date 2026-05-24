# Research: sources/gaming/vkd3d-proton/tests/shaders/mesh_shader/ms_execute_indirect_state_payload.ms_6_5.hlsl

Source group: `group-018371-80b16c62de19`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/vkd3d-proton/tests/shaders/mesh_shader/as_execute_indirect_state.as_6_5.hlsl`
- **Purpose:** Amplification shader that forwards an externally provided primitive count to mesh stage via payload and records invocation state.
- **Important symbols/config:** `RWStructuredBuffer<uint> Buf(u0)`, `cbuffer Cbuf(b0){ uint3 groups; uint count; }`, `groupshared Payload p`, `DispatchMesh(groups.x, groups.y, groups.z, p)`.
- **Dependencies:** Requires a mesh shader consuming `payload Payload` (likely `ms_execute_indirect_state_payload`), and UAV readback for `Buf[0]`.
- **Integration role:** Validates indirect-like state propagation (`count`) plus AS-side atomic side effect.
- **Risks:** `Buf[0]` contention if multiple AS groups; payload depends on correct `groups`/`count` binding.
- **Study notes:** Good minimal example of AS->MS payload plus AS atomic instrumentation.

### `sources/gaming/vkd3d-proton/tests/shaders/mesh_shader/as_multi_workgroup.as_6_5.hlsl`
- **Purpose:** AS dispatches variable mesh workgroup counts per AS group.
- **Important symbols/config:** `StructuredBuffer<uint> srv(t0)` indexed by `SV_GroupID.x`; payload carries `as_gid`.
- **Dependencies:** Mesh shader must accept `Payload` and use `SV_GroupID` (`ms_multi_workgroup`).
- **Integration role:** Tests cross-stage mapping between AS group ID and spawned MS group IDs.
- **Risks:** Out-of-bounds if `srv` shorter than AS group count.
- **Study notes:** Demonstrates data-driven `DispatchMesh` fan-out.

### `sources/gaming/vkd3d-proton/tests/shaders/mesh_shader/as_simple.as_6_5.hlsl`
- **Purpose:** Simplest AS path: emit one mesh workgroup with constant payload color.
- **Important symbols/config:** `Payload { float4 color; }`, `DispatchMesh(1,1,1,payload)`.
- **Dependencies:** Mesh shader consuming `payload.color` (`ms_payload`).
- **Integration role:** Baseline AS/MS payload wiring sanity test.
- **Risks:** Mostly none; assumes payload layout/semantic matching.
- **Study notes:** Canonical “hello-world” AS.

### `sources/gaming/vkd3d-proton/tests/shaders/mesh_shader/ms_clip_distance.ms_6_5.hlsl`
- **Purpose:** Mesh shader exports `SV_CLIPDISTANCE` per vertex.
- **Important symbols/config:** `OutputVertex.clip : SV_CLIPDISTANCE`, `cbuffer input_data(b2){ float clip; }`, `SetMeshOutputCounts(4,2)`.
- **Dependencies:** Rasterization/clip stage behavior; optional PS can be trivial.
- **Integration role:** Verifies clip distance propagation from mesh output.
- **Risks:** Clip-space expectations can differ if test harness assumes specific clipping behavior.
- **Study notes:** Uses simple quad split into 2 triangles with per-vertex varying clip values.

### `sources/gaming/vkd3d-proton/tests/shaders/mesh_shader/ms_cull_primitive.ms_6_5.hlsl`
- **Purpose:** Tests `SV_CULLPRIMITIVE` emission per primitive.
- **Important symbols/config:** `PrimData { prim_id:UV_PRIMITIVE_ID; do_cull:SV_CULLPRIMITIVE; }`, `cull_mask = buf[gid.x]`, always outputs 32 primitive records.
- **Dependencies:** `StructuredBuffer<uint> buf(t0)` as cull bitmask; PS likely reads `UV_PRIMITIVE_ID` (`ps_culling`).
- **Integration role:** Checks primitive culling semantic without changing output count.
- **Risks:** Writes `i[tid]`/`p[tid]` for all 32 threads; requires exact thread count and array sizing alignment.
- **Study notes:** Contrast with `ms_culling`, which changes output count instead of using `SV_CULLPRIMITIVE`.

### `sources/gaming/vkd3d-proton/tests/shaders/mesh_shader/ms_culling.ms_6_5.hlsl`
- **Purpose:** Tests dynamic primitive compaction via atomics + `SetMeshOutputCounts`.
- **Important symbols/config:** `groupshared uint primitive_count`, barriers, `InterlockedAdd` to allocate compact primitive index.
- **Dependencies:** `buf(t0)` cull mask; PS consuming `UV_PRIMITIVE_ID` for visibility bookkeeping.
- **Integration role:** Validates synchronization, dynamic primitive count, and compact index writes.
- **Risks:** Barrier/ordering correctness is critical; undefined behavior if counts/indices diverge.
- **Study notes:** Useful reference for safe group-shared compaction pattern in mesh shaders.

### `sources/gaming/vkd3d-proton/tests/shaders/mesh_shader/ms_derivatives.ms_6_6.hlsl`
- **Purpose:** Exercises derivative ops (`ddx_fine/ddy_fine`) in mesh shader model 6.6.
- **Important symbols/config:** `numthreads(16,8,1)`, outputs `128` vertices and `210` triangles, helper index functions.
- **Dependencies:** SM 6.6-capable compiler/runtime; PS that passes through `COLOR` (`ps_derivatives`).
- **Integration role:** Validates derivative availability/behavior in mesh stage.
- **Risks:** Derivative semantics can be implementation-sensitive if quad formation assumptions change.
- **Study notes:** Builds a regular grid and encodes derivative magnitudes into color channels.

### `sources/gaming/vkd3d-proton/tests/shaders/mesh_shader/ms_empty.ms_6_5.hlsl`
- **Purpose:** Degenerate mesh shader with no outputs and no `SetMeshOutputCounts`.
- **Important symbols/config:** Empty `main`, `[outputtopology("triangle")]`.
- **Dependencies:** Pipeline must tolerate a no-op mesh shader.
- **Integration role:** Negative/boundary behavior test.
- **Risks:** Driver/runtime differences around omitted `SetMeshOutputCounts`.
- **Study notes:** Useful for validation/error-path coverage.

### `sources/gaming/vkd3d-proton/tests/shaders/mesh_shader/ms_execute_indirect.ms_6_5.hlsl`
- **Purpose:** Baseline mesh shader geometry for execute-indirect style tests.
- **Important symbols/config:** `numthreads(4,1,1)`, outputs 4 verts/2 tris.
- **Dependencies:** Typically paired with execute-indirect command setup in host test code.
- **Integration role:** Stable known output used to verify indirect dispatch control path.
- **Risks:** Minimal; fixed-size static output.
- **Study notes:** Functionally same pattern as `ms_simple`.

### `sources/gaming/vkd3d-proton/tests/shaders/mesh_shader/ms_execute_indirect_state.ms_6_5.hlsl`
- **Purpose:** Mesh output primitive count is driven by constant-buffer state; also records invocation to UAV.
- **Important symbols/config:** `cbuffer Cbuf(b0){ uint count; }`, `SetMeshOutputCounts(3,count)`, `Buf(u0)` atomic increment in `tid==0`.
- **Dependencies:** Host binds `count`; PS may also touch same UAV (`ps_execute_indirect_state`).
- **Integration role:** Validates state-controlled primitive count and per-dispatch side effects.
- **Risks:** `count` must be `<=64` for index writes; otherwise OOB.
- **Study notes:** Good for testing command/state transitions across indirect draws.

### `sources/gaming/vkd3d-proton/tests/shaders/mesh_shader/ms_execute_indirect_state_payload.ms_6_5.hlsl`
- **Purpose:** Same as above but primitive count comes from AS payload.
- **Important symbols/config:** `in payload Payload p`, `SetMeshOutputCounts(3,p.count)`, UAV atomic.
- **Dependencies:** Upstream AS populating `p.count` (`as_execute_indirect_state`).
- **Integration role:** Confirms AS-to-MS payload transport affects mesh output sizing.
- **Risks:** Same bound concern (`p.count <= 64`).
- **Study notes:** Complements constant-buffer path to isolate payload path correctness.

### `sources/gaming/vkd3d-proton/tests/shaders/mesh_shader/ms_interface_matching.ms_6_5.hlsl`
- **Purpose:** Verifies custom vertex/primitive attribute interfaces from mesh to pixel shader.
- **Important symbols/config:** Vertex outputs `UV_COORD`, `UV_VERTEX_ID`; primitive outputs `UV_COLOR`, `UV_PRIMITIVE_DATA`.
- **Dependencies:** Matching PS signature (`ps_interface_matching`) and UAV for captured values.
- **Integration role:** Interface/semantic matching conformance test.
- **Risks:** Any semantic/type mismatch causes linkage or data corruption.
- **Study notes:** Includes `nointerpolation` usage to keep IDs/primitive data stable.

### `sources/gaming/vkd3d-proton/tests/shaders/mesh_shader/ms_multi_workgroup.ms_6_5.hlsl`
- **Purpose:** Receives AS payload (`as_gid`) and marks which MS group IDs executed.
- **Important symbols/config:** `RWStructuredBuffer<uint> uav(u1)`, `InterlockedOr(uav[p.as_gid], 1u << gid.x)`, outputs 0 vertices/primitives.
- **Dependencies:** AS dispatch count control (`as_multi_workgroup`).
- **Integration role:** Observability shader for AS->MS multi-workgroup spawning.
- **Risks:** Bit-shift assumes `gid.x < 32`; larger group counts need wider mask.
- **Study notes:** Pure instrumentation mesh shader (no raster output).

### `sources/gaming/vkd3d-proton/tests/shaders/mesh_shader/ms_nontrivial.ms_6_5.hlsl`
- **Purpose:** Minimal structured-vertex output (custom struct instead of raw float4).
- **Important symbols/config:** `OutputVertex { float4 pos : SV_POSITION; }`, `SetMeshOutputCounts(3,1)`.
- **Dependencies:** Any PS/RT path accepting standard position output.
- **Integration role:** Ensures non-raw vertex struct output path works.
- **Risks:** No indices output argument present; relies on implementation defaults/validation expectations.
- **Study notes:** Very small but useful ABI/IR-shape coverage.

### `sources/gaming/vkd3d-proton/tests/shaders/mesh_shader/ms_payload.ms_6_5.hlsl`
- **Purpose:** Consumes AS payload color and emits it as per-primitive attribute.
- **Important symbols/config:** `in payload Payload in_p`, `Prim.color : UV_COLOR`, fullscreen-ish triangle setup.
- **Dependencies:** AS payload producer (`as_simple`), PS consuming `UV_COLOR` (`ps_color`).
- **Integration role:** End-to-end payload-to-fragment color propagation test.
- **Risks:** Interface semantic mismatch would break color path.
- **Study notes:** Common pattern for payload validation with visible render result.

### `sources/gaming/vkd3d-proton/tests/shaders/mesh_shader/ms_simple.ms_6_5.hlsl`
- **Purpose:** Basic mesh shader producing a quad via two triangles.
- **Important symbols/config:** `numthreads(4,1,1)`, `SetMeshOutputCounts(4,2)`, deterministic index pattern.
- **Dependencies:** Any simple PS (e.g., `ps_green`/`ps_dummy`).
- **Integration role:** Core smoke test for mesh stage execution.
- **Risks:** Minimal.
- **Study notes:** Reference geometry used repeatedly across tests.

### `sources/gaming/vkd3d-proton/tests/shaders/mesh_shader/ms_system_values.ms_6_5.hlsl`
- **Purpose:** Writes system-value-like primitive metadata for PS validation.
- **Important symbols/config:** Primitive struct fields include `SV_PRIMITIVEID`, `SV_RENDERTARGETARRAYINDEX`, plus color.
- **Dependencies:** PS reading color + `SV_PRIMITIVEID` (`ps_system_values`), UAV for bitmask capture.
- **Integration role:** Checks propagation/interpretation of mesh primitive outputs and system values.
- **Risks:** Semantics involving RT array layers depend on pipeline/render-target setup.
- **Study notes:** Generates 8 primitives sharing same triangle but different metadata.

### `sources/gaming/vkd3d-proton/tests/shaders/mesh_shader/ps_color.ps_6_0.hlsl`
- **Purpose:** Pass-through pixel shader for `UV_COLOR`.
- **Important symbols/config:** `nointerpolation float4 color : UV_COLOR -> SV_TARGET0`.
- **Dependencies:** Mesh primitive output `UV_COLOR`.
- **Integration role:** Validates color interface with no additional logic.
- **Risks:** None beyond semantic matching.
- **Study notes:** Ideal control PS for interface tests.

### `sources/gaming/vkd3d-proton/tests/shaders/mesh_shader/ps_culling.ps_6_0.hlsl`
- **Purpose:** Records received primitive IDs into UAV bitset.
- **Important symbols/config:** `UV_PRIMITIVE_ID` input, `uav(u1)`, `InterlockedOr` by `(p>>5, p&31)`.
- **Dependencies:** Mesh outputs custom primitive id semantic (`UV_PRIMITIVE_ID`).
- **Integration role:** Readback-based verification of which primitives survived culling.
- **Risks:** UAV must be zero-initialized and sized for max primitive ID.
- **Study notes:** Bitset encoding is compact and deterministic for test assertions.

### `sources/gaming/vkd3d-proton/tests/shaders/mesh_shader/ps_derivatives.ps_6_6.hlsl`
- **Purpose:** Displays derivative data computed upstream in mesh shader.
- **Important symbols/config:** `float4 color : COLOR -> SV_TARGET`.
- **Dependencies:** `ms_derivatives` color payload.
- **Integration role:** Keeps derivative test focused on mesh-stage behavior.
- **Risks:** None significant.
- **Study notes:** Pure pass-through sink.

### `sources/gaming/vkd3d-proton/tests/shaders/mesh_shader/ps_dummy.ps_6_0.hlsl`
- **Purpose:** No-op pixel shader.
- **Important symbols/config:** Empty `main`.
- **Dependencies:** Used when fragment output is irrelevant.
- **Integration role:** Minimizes PS-side effects in stage-specific tests.
- **Risks:** Some pipelines may still require valid RT state despite no writes.
- **Study notes:** Good for isolating mesh/AS behavior.

### `sources/gaming/vkd3d-proton/tests/shaders/mesh_shader/ps_execute_indirect_state.ps_6_0.hlsl`
- **Purpose:** Per-fragment UAV counter increment for execute-indirect state tests.
- **Important symbols/config:** `RWStructuredBuffer<uint> Buf(u0)`, `InterlockedAdd(Buf[0],1,...)`.
- **Dependencies:** Shared UAV with mesh/AS stages in some tests.
- **Integration role:** Confirms rasterization/fragment invocation happened.
- **Risks:** Fragment count depends on raster coverage; nondeterministic if geometry/state changes.
- **Study notes:** Distinguish “dispatch happened” (AS/MS counters) vs “fragments happened” (PS counter).

### `sources/gaming/vkd3d-proton/tests/shaders/mesh_shader/ps_green.ps_6_0.hlsl`
- **Purpose:** Constant green output.
- **Important symbols/config:** Returns `float4(0,1,0,1)`.
- **Dependencies:** None.
- **Integration role:** Visual sanity/debug shader.
- **Risks:** None.
- **Study notes:** Useful baseline when color interfaces are not under test.

### `sources/gaming/vkd3d-proton/tests/shaders/mesh_shader/ps_interface_matching.ps_6_0.hlsl`
- **Purpose:** Validates mesh-to-pixel semantic payload correctness by writing decoded values to UAV.
- **Important symbols/config:** Inputs `UV_COORD`, `UV_COLOR`, `UV_PRIMITIVE_DATA`, `UV_VERTEX_ID`; rounds `2*coord`; ORs into `uav[0..3]`.
- **Dependencies:** `ms_interface_matching` output contracts.
- **Integration role:** Assertion-oriented PS for interface-linkage test.
- **Risks:** OR-based accumulation assumes expected bits are unique/non-conflicting across fragments.
- **Study notes:** Combines render output (`color`) with machine-checkable side-channel (UAV).

### `sources/gaming/vkd3d-proton/tests/shaders/mesh_shader/ps_system_values.ps_6_0.hlsl`
- **Purpose:** Tracks seen `SV_PRIMITIVEID` values in UAV and outputs color.
- **Important symbols/config:** Input `SV_PRIMITIVEID`, bitset write pattern identical to `ps_culling`.
- **Dependencies:** Mesh outputs primitive IDs/colors (`ms_system_values`).
- **Integration role:** Confirms primitive ID behavior reaching PS.
- **Risks:** Same UAV sizing/initialization requirements as other bitset tests.
- **Study notes:** Pairs well with color checks for per-primitive differentiation.

### `sources/gaming/vkd3d-proton/tests/shaders/mesh_shader/vs_dummy.vs_6_0.hlsl`
- **Purpose:** Minimal vertex shader returning origin position.
- **Important symbols/config:** `float4 main() : SV_POSITION`.
- **Dependencies:** Likely used in non-mesh fallback or pipeline completeness scenarios.
- **Integration role:** Dummy stage when VS is required by harness/config despite mesh-focused testing.
- **Risks:** If actually rasterized, collapses geometry to a point.
- **Study notes:** Keep as inert baseline stage component.


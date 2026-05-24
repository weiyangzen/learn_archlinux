# Research: sources/gaming/vkd3d-proton/tests/shaders/rt/embedded_root_signature_subobject_rt_conflict_mixed.lib_6_3.hlsl

Source group: `group-018389-ec57331c7f9a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/vkd3d-proton/tests/shaders/rt/default.lib_6_3.hlsl`
- Purpose: Baseline DXR library test covering miss/closest-hit/any-hit/intersection/raygen interactions with local and global constants.
- Important symbols/configuration: `AS(t0)`, `RayPositions(t1)`, `Buf(u0)`, `Flags(b0,space0)`, local CBVs `LocalConstants(b0,space1)` and `LocalConstants2(b1,space1)`; `TraceRay(..., mask=0x01, hitGroupOffset=0, geomMultiplier=1, miss=0)`.
- Dependencies: Shader Model 6.3 DXR intrinsics (`TraceRay`, `IgnoreHit`, `ReportHit`, `DispatchRaysIndex`), host-provided TLAS/descriptor bindings.
- Integration role: Verifies per-stage payload mutation, local-root constant visibility in miss/closest-hit, and procedural hit path (`ReportHit` + AABB any-hit).
- Risks: Behavior depends on scene/hit-group wiring; `flags` can materially change traversal; register-space mistakes (`b0` in different spaces) are easy integration bugs.
- Study notes: Track expected `payload.color` contributions by path (triangle any-hit adds `x += 1`, miss/closest add local constants, AABB any-hit consumes custom attrib).

## `sources/gaming/vkd3d-proton/tests/shaders/rt/default_assignment_bindings_rt.lib_6_3.hlsl`
- Purpose: Tests default UAV binding assignment behavior across multiple raygen exports.
- Important symbols/configuration: UAVs `U0..U3` bound to `u0..u3`; entrypoints `Entry1..Entry4` each touch different UAV pairs.
- Dependencies: DXR library export handling, descriptor binding/reflection in test harness.
- Integration role: Ensures per-export used-resource sets are resolved correctly and do not collapse incorrectly to one binding map.
- Risks: If pipeline/reflection incorrectly unions or prunes resources, wrong UAVs may be required/bound.
- Study notes: Validate each export independently for required UAV slots, not just combined library-wide usage.

## `sources/gaming/vkd3d-proton/tests/shaders/rt/default_cs.cs_6_0.hlsl`
- Purpose: Simple compute post-pass style mutation of an RT output buffer.
- Important symbols/configuration: `RWStructuredBuffer<float2> Buf(u0)`, `[numthreads(8,1,1)]`, writes `Buf[id + 1] += float2(1,2)`.
- Dependencies: SM6.0 compute dispatch and UAV write support.
- Integration role: Likely companion shader to verify interop/consistency between RT-produced data and compute edits.
- Risks: `id + 1` requires host buffer sizing/dispatch bounds discipline to avoid OOB writes.
- Study notes: Expected index 0 remains untouched; all written lanes are offset by +1.

## `sources/gaming/vkd3d-proton/tests/shaders/rt/dummy_raygen.lib_6_3.hlsl`
- Purpose: Minimal raygen-only smoke shader.
- Important symbols/configuration: `RW(u0)` write `RW[0] = 0`.
- Dependencies: DXR pipeline creation with a single raygen export.
- Integration role: Sanity check for library compilation, export lookup, and dispatch wiring without traversal complexity.
- Risks: Very low shader-side risk; failures usually indicate pipeline setup/binding issues.
- Study notes: Useful as a control case when more complex RT tests fail.

## `sources/gaming/vkd3d-proton/tests/shaders/rt/embedded_root_signature_subobject_rt.lib_6_3.hlsl`
- Purpose: Tests embedded global root-signature subobject in RT library.
- Important symbols/configuration: `GlobalRootSignature grs = { "UAV(u0)" }`; raygen writes `float4(1,2,3,4)` to `U(u0)`.
- Dependencies: DXIL subobject parsing/consumption for embedded root signatures.
- Integration role: Verifies runtime/compiler can consume embedded RS metadata and match resource declarations.
- Risks: Conflicts if external pipeline RS disagrees with embedded definition.
- Study notes: Reference file for “single embedded GRS, no ambiguity” behavior.

## `sources/gaming/vkd3d-proton/tests/shaders/rt/embedded_root_signature_subobject_rt_conflict.lib_6_3.hlsl`
- Purpose: Negative/conflict scenario for embedded global root signatures.
- Important symbols/configuration: Two GRS subobjects (`"UAV(u0)"` and `"UAV(u1)"`) in one library.
- Dependencies: Compiler/runtime conflict resolution or validation path for duplicate global RS definitions.
- Integration role: Ensures toolchain flags or deterministically handles multiple incompatible global RS subobjects.
- Risks: Ambiguous behavior if implementation silently picks one; portability hazard.
- Study notes: Check expected test oracle (compile-time error vs runtime rejection vs deterministic selection).

## `sources/gaming/vkd3d-proton/tests/shaders/rt/embedded_root_signature_subobject_rt_conflict_mixed.lib_6_3.hlsl`
- Purpose: Tests mixed root-signature sources (embedded global RS vs entrypoint annotation) across shader kinds.
- Important symbols/configuration: Embedded `GlobalRootSignature("UAV(u1)")` plus function `[RootSignature("UAV(u0)")]` on compute `main`.
- Dependencies: Root-signature precedence rules in DXIL when both global subobject and per-entry RS exist.
- Integration role: Validates conflict handling in mixed-library contexts (file name says RT, content includes compute).
- Risks: Precedence differences across drivers/toolchains may cause non-portable outcomes.
- Study notes: Confirm whether per-entry RS overrides for that export while global RS remains for others.

## `sources/gaming/vkd3d-proton/tests/shaders/rt/embedded_subobject.lib_6_3.hlsl`
- Purpose: Comprehensive subobject association test: pipeline/shader config, hit groups, global/local root signatures, export associations.
- Important symbols/configuration:  
  `RaytracingShaderConfig`, `RaytracingPipelineConfig`, `TriangleHitGroup thg`, `ProceduralPrimitiveHitGroup phg`, `SubobjectToExportsAssociation exports1..4`, GRS/LRS objects, RW buffers `u0..u3`.
- Dependencies: DXR subobject graph resolution, per-export local root mapping, procedural primitive path (`ReportHit`).
- Integration role: Validates that specific exports/hitgroups receive intended root signatures and configuration in one library.
- Risks: `Attr v` in `RayIntersect` is not initialized before `ReportHit`; if consumed, may introduce nondeterminism; association string parsing (`"thg;phg;RayGen"`) is also sensitive.
- Study notes: Verify binding expectations per export/hitgroup separately; this file is a key reference for association semantics.

## `sources/gaming/vkd3d-proton/tests/shaders/rt/embedded_subobject_dupe.lib_6_3.hlsl`
- Purpose: Duplicate-subobject validation case.
- Important symbols/configuration: Two shader configs (`config`, `config1`) and two pipeline configs (`pconfig`, `pconfig1`) with different values.
- Dependencies: Compiler/runtime rules on multiple `RaytracingShaderConfig`/`RaytracingPipelineConfig` in one module.
- Integration role: Checks whether duplicates are rejected or resolved deterministically.
- Risks: Silent override could hide configuration bugs; behavior may vary by backend.
- Study notes: Treat as a conformance edge case rather than functional rendering shader.

## `sources/gaming/vkd3d-proton/tests/shaders/rt/misfire.lib_6_3.hlsl`
- Purpose: Ensures miss-shader execution and UAV side effects are observable.
- Important symbols/configuration: `MissShader` atomically adds `100/200`; `GenShader` traces short ray then atomically adds `1001/2001`.
- Dependencies: TLAS binding, miss-shader dispatch, UAV atomics (`InterlockedAdd`).
- Integration role: Validates miss path execution order and that both miss + caller UAV writes occur.
- Risks: If scene unexpectedly intersects the ray, miss contribution disappears; expected totals become scene-dependent.
- Study notes: Use controlled empty/non-intersecting AS for deterministic results.

## `sources/gaming/vkd3d-proton/tests/shaders/rt/multi_rs.lib_6_3.hlsl`
- Purpose: Multi-export raygen library exercising texture sampling + atomics via shared helper.
- Important symbols/configuration: `run(v)` samples `T(t0)` with `S(s0)` at `1.25.xx`, scales by 255, accumulates into `U(u0)`; exports `RayGen` (`v=1`) and `RayGenCol` (`v=10`).
- Dependencies: Descriptor binding for UAV/SRV/sampler in RT stage, floating-point-to-uint conversion behavior.
- Integration role: Tests consistent resource access across multiple raygen exports and shared function reuse.
- Risks: Numeric sensitivity from float sample/rounding (`+0.5` then cast) can differ if precision rules diverge.
- Study notes: Expected `RayGenCol` contribution should be 10x `RayGen` for same sampled texel.

## `sources/gaming/vkd3d-proton/tests/shaders/rt/omm.lib_6_8.hlsl`
- Purpose: SM6.8 RT test using annotated payload access and flag-driven traversal, likely targeting OMM-related behavior.
- Important symbols/configuration: `[raypayload] Payload` with explicit stage read/write annotations; miss adds `0.125`, any-hit sets `0.75` + `IgnoreHit`, closest-hit sets `1.0`; `flags` cbuffer controls `TraceRay`.
- Dependencies: Shader Model 6.8 support, payload annotation support, DXR traversal semantics under various ray flags.
- Integration role: Confirms payload state transitions across miss/any-hit/closest-hit with configurable traversal flags and per-ray `TMax` from `Origins.w`.
- Risks: Requires newer compiler/runtime feature support; results highly sensitive to `flags` and scene geometry setup.
- Study notes: Build expectation matrix by flag combination (e.g., any-hit skipping vs closest-hit commit vs miss).

## `sources/gaming/vkd3d-proton/tests/shaders/rt/rayquery.cs_6_5.hlsl`
- Purpose: Inline ray query conformance test that emulates RT shader stages in compute.
- Important symbols/configuration: `RayQuery<RAY_FLAG_NONE>`, `TraceRayInline`, loop with `Proceed()`, candidate branching on triangle vs procedural, uses `Abort`, `CommitProceduralPrimitiveHit`, and committed-status/color synthesis.
- Dependencies: SM6.5 ray query support, TLAS contents with both triangle/procedural coverage for full-path testing.
- Integration role: Validates candidate/committed state APIs, control-flow ops (`Abort/Commit`), and hit-group metadata queries.
- Risks: Output depends strongly on scene composition/order and `flags`; `Abort` on first non-opaque triangle intentionally truncates traversal.
- Study notes: Separate expected outputs for `COMMITTED_NOTHING` vs committed-hit paths; verify hit-group index math.

## `sources/gaming/vkd3d-proton/tests/shaders/rt/static_sampler_rt_lib.lib_6_3.hlsl`
- Purpose: Tests static sampler behavior in RT closest-hit shaders.
- Important symbols/configuration: `Tex(t1)`, samplers `s0/s1/s2` (`ClampSampler`, `WrapSampler`, `ClampWrapSampler`), two closest-hit exports with annotated expected sample sums in comments, miss sets `-1`.
- Dependencies: Correct static sampler definitions in pipeline/root signature and texture content matching assumed texel values.
- Integration role: Confirms sampler addressing modes are honored in RT stage and can differ across hit shaders.
- Risks: Fails nondeterministically if texture initialization/layout differs from assumptions; miss path indicates traversal/setup mismatch.
- Study notes: Dispatch writes 2x2 logical outputs to linear `Buf[index.y * 2 + index.x]`; validate both addressing-mode cases independently.


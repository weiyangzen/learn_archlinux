# Research: sources/gaming/vkd3d-proton/tests/shaders/bindless/vs_divergent_buffer_index_varying.vs_6_0.hlsl

Source group: `group-018358-d5ca25d9dcad`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/vkd3d-proton/tests/shaders/bindless/bindless_bufinfo.cs_5_1.cs_6_0.hlsl`
- Purpose: Validates bindless UAV indexing plus `GetDimensions()` on both `RWTexture2D` and `RWStructuredBuffer`.
- Important symbols/configuration: `RWBuf[]` at `u0,space0`, `RWTex[]` at `u0,space1`, `NonUniformResourceIndex(thr.x)`, writes only when `thr.y == 0`.
- Dependencies: HLSL CS 5.1/6.0 features, descriptor arrays, UAV dimension queries.
- Integration role: Test harness can verify returned texture width and buffer element count for each selected descriptor.
- Risks: Assumes dispatch/descriptor count matches `thr.x`; out-of-range nonuniform indices are undefined. `thr` is declared `uint2` for `SV_DispatchThreadID`, so caller must dispatch with expected dimensionality.
- Study notes: Confirms metadata path (dimensions/stride) works through bindless indirection, not only data load/store.

## `sources/gaming/vkd3d-proton/tests/shaders/bindless/bindless_cbv.cs_5_1.cs_6_0.hlsl`
- Purpose: Tests bindless CBV array indexing and scalar extraction into a raw UAV.
- Important symbols/configuration: `ConstantBuffer<Foo> CBVs[] : register(b2, space1)`, `RWByteAddressBuffer RWBuf : register(u0)`, offset write `Store(4 * index, value)`.
- Dependencies: Nonuniform descriptor indexing, CBV array binding, byte-address UAV writes.
- Integration role: Produces a linear output buffer mapping thread index to selected CBV value for validation.
- Risks: Output size must cover max `index`; descriptor table must supply enough CBVs.
- Study notes: Minimal CBV bindless smoke test with deterministic address calculation.

## `sources/gaming/vkd3d-proton/tests/shaders/bindless/bindless_full_root_parameters.cs_5_1.hlsl`
- Purpose: Stress test for many bindless root spaces/parameters (spaces `0..61`) and accumulation across all of them.
- Important symbols/configuration: Macro-generated `StructuredBuffer<uint> BuffersN[] : register(t0, spaceN)`, output `OBuffer : register(u0, space62)`, sum of `Load(0)` from each array element indexed by `idx`.
- Dependencies: Large root signature/descriptor-space support, nonuniform indexing, CS 5.1 compilation behavior.
- Integration role: Exercises descriptor-space plumbing limits and translation robustness under high parameter count.
- Risks: Easy to misbind one space and silently skew sum; descriptor count must be valid for every space at every `idx`.
- Study notes: Good canary for off-by-one space mapping and root-parameter packing bugs.

## `sources/gaming/vkd3d-proton/tests/shaders/bindless/bindless_heap_sm66.cs_6_6.hlsl`
- Purpose: Validates SM 6.6 descriptor heap indexing (`ResourceDescriptorHeap`/`SamplerDescriptorHeap`) across mixed SRV/UAV/CBV types.
- Important symbols/configuration: `heap_offsets` cbuffer defines descriptor base offsets; branches select texture SRV vs UAV, then CBV/ByteAddress/typed/structured SRV, then three UAV output types.
- Dependencies: Shader Model 6.6 dynamic resource binding, nonuniform indexing, typed and raw resource operations, sampler heap indexing.
- Integration role: Broad compatibility test for descriptor-heap based bindless path and type interpretation in one kernel.
- Risks: Strong dependence on correctly laid-out heap regions and alignment of offsets; wrong type at a slot causes invalid reads/writes.
- Study notes: Branching by `thr %` deliberately diversifies descriptor kinds to catch translation/type-lowering issues.

## `sources/gaming/vkd3d-proton/tests/shaders/bindless/bindless_heap_sm66_uav_counter.cs_6_6.hlsl`
- Purpose: Tests SM 6.6 heap-indexed UAV structured buffer with both atomic op and UAV counter increment.
- Important symbols/configuration: `Cbuf.index` selects descriptor slot; `InterlockedAdd(Buf[0], 3, o)` plus `Buf.IncrementCounter()`.
- Dependencies: `ResourceDescriptorHeap` typed as `RWStructuredBuffer<uint>`, UAV counter support, atomic semantics.
- Integration role: Validates that heap-selected UAVs preserve counter state and atomic correctness.
- Risks: Descriptor at `index` must be a structured UAV with counter enabled; otherwise behavior is invalid.
- Study notes: Combines two stateful UAV mechanisms in one invocation, useful for synchronization/counter translation checks.

## `sources/gaming/vkd3d-proton/tests/shaders/bindless/bindless_samplers.cs_5_1.cs_6_0.hlsl`
- Purpose: Tests bindless sampler array indexing independent of texture indexing.
- Important symbols/configuration: `Tex : t0`, `Samp[] : s0`, nonuniform sampler index per thread, sample coordinates `1.1.xx` to distinguish wrap vs clamp behavior.
- Dependencies: Sampler descriptor arrays, `SampleLevel`, nonuniform sampler index handling.
- Integration role: Output buffer captures sampled value pattern expected to alternate by sampler mode.
- Risks: Requires preconfigured sampler states and texture content; expectation comment implies strict test data setup.
- Study notes: Focuses specifically on sampler-state selection correctness, not resource selection.

## `sources/gaming/vkd3d-proton/tests/shaders/bindless/bindless_srv.cs_5_1.cs_6_0.hlsl`
- Purpose: Verifies bindless SRV indexing across multiple spaces with aliasing/offset patterns and standalone descriptors.
- Important symbols/configuration: `Buffers[]/Textures[]` at `space1/2`, fixed-size `AliasBuffers/AliasTextures` at `space3/4`, extra `StandaloneBuffer` (`t100,space3`) and `StandaloneTexture` (`t199,space3`), mixed load + bit-shift composition.
- Dependencies: Descriptor-table offset behavior across spaces, typed buffer/texture loads, nonuniform indexing.
- Integration role: Detects incorrect descriptor base offsets or space alias mapping by producing structured per-index result.
- Risks: Heavy reliance on exact descriptor layout comments; mismatch in host-side descriptor population invalidates expected pattern.
- Study notes: Useful for validating “effective offset” handling and coexistence of bindless arrays with standalone bindings in same space.

## `sources/gaming/vkd3d-proton/tests/shaders/bindless/bindless_uav.cs_5_1.cs_6_0.hlsl`
- Purpose: Tests bindless UAV writes to both structured buffers and textures.
- Important symbols/configuration: `Buffers[]` (`u2,space1`), `Textures[]` (`u2,space2`), guard `if (global_index < 512)` (compiler/workaround note), writes distinct value ranges.
- Dependencies: Nonuniform UAV indexing, typed UAV writes, CS 5.1/6.0 compiler behavior (FXC note).
- Integration role: Ensures runtime/compiler accept divergent UAV resource writes when guarded.
- Risks: Without guard, FXC compile issues per comment; descriptor arrays must include at least 512 entries for both spaces.
- Study notes: Explicitly documents a tooling/compiler limitation shaping shader structure.

## `sources/gaming/vkd3d-proton/tests/shaders/bindless/bindless_uav_counter.cs_5_1.cs_6_0.hlsl`
- Purpose: Tests bindless structured UAV write plus counter increment on grouped indices.
- Important symbols/configuration: `Buffers[] : u2,space1`, guarded region `< 512`, direct write to `Buffers[global_index][0]`, counter increment on `Buffers[global_index & ~3]`.
- Dependencies: UAV counters on structured buffers, nonuniform indexing, FXC race-analysis workaround branch.
- Integration role: Validates counter operations under divergent indexing and intentional index coalescing (`& ~3`).
- Risks: Host resources must be counter-enabled and sized for both direct and masked indices; counter contention is intentional.
- Study notes: Good test for atomic/counter handling when many lanes map to fewer counters.

## `sources/gaming/vkd3d-proton/tests/shaders/bindless/ps_divergent_buffer_index_varying.ps_6_0.hlsl`
- Purpose: Pixel-stage test for divergent CBV indexing from interpolated per-primitive value.
- Important symbols/configuration: `ConstantBuffer<Cbuf> Bufs[] : b0`, index from `uint(vin.i)`, explicit comment says nonuniform qualifier intentionally omitted for compatibility behavior.
- Dependencies: PS 6.0, nointerpolation varying from VS, driver/runtime handling of divergent descriptor indexing without explicit annotation.
- Integration role: Captures real-world compatibility case (“game relies on this behavior”) across backends/drivers.
- Risks: Behavior may be vendor-specific; omission of `NonUniformResourceIndex` is non-portable by strict rules.
- Study notes: Important conformance-vs-compatibility edge case, not a pure spec-clean path.

## `sources/gaming/vkd3d-proton/tests/shaders/bindless/vs_divergent_buffer_index_varying.vs_6_0.hlsl`
- Purpose: Generates geometry and flat varying index used by paired pixel shader divergent CBV test.
- Important symbols/configuration: Builds an 8x8 grid of quads from `SV_VertexID`; computes clip-space position and Y-flip; exports `nointerpolation float i = quad_index`.
- Dependencies: VS 6.0, fixed vertex-id procedural generation, flat interpolation contract with PS.
- Integration role: Supplies stable per-quad integer-like index so PS can choose CBV descriptor per primitive.
- Risks: Assumes draw call emits expected vertex sequence (groups of 4 per quad).
- Study notes: Serves as deterministic index generator; correctness here is prerequisite for interpreting PS bindless results.


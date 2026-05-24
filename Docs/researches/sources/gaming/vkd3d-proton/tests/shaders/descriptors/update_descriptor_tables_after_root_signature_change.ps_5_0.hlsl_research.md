# Research: sources/gaming/vkd3d-proton/tests/shaders/descriptors/update_descriptor_tables_after_root_signature_change.ps_5_0.hlsl

Source group: `group-018368-fff5f2862282`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/vkd3d-proton/tests/shaders/descriptors/broken_table.cs_5_1.hlsl`
- Purpose: Exercise descriptor-table lookup when bindings are sparse/non-zero and across register spaces.
- Important symbols/configuration: `Buf:t10`, `Buf2:t0,space1`, `RWStruct:u0`, `numthreads(64,1,1)`.
- Dependencies: `Buffer.Load`, `RWStructuredBuffer` write semantics, SM5.1 compute.
- Integration role: Validates host-side descriptor-table address calculation and cross-space resolution.
- Risks: Bad table base/range math can read wrong descriptors silently.
- Study notes: Good minimal repro for “broken descriptor table” regressions.

### `sources/gaming/vkd3d-proton/tests/shaders/descriptors/copy_descriptors.cs_5_0.hlsl`
- Purpose: Validate descriptor copy correctness across CBV/SRV/UAV/sampler types.
- Important symbols/configuration: `cb0..cb2`, `s0..s3`, `t0..t6`, `u0/u1/u2`; writes packed results into `u2`.
- Dependencies: Sampling, typed/raw/structured loads, comparison sampling, UAV byte stores.
- Integration role: Golden-output shader for descriptor-copy API tests.
- Risks: Packing/bit-cast assumptions (`Store` float/uint/int) can hide type-conversion issues.
- Study notes: Output layout is effectively a conformance trace; offsets are test contract.

### `sources/gaming/vkd3d-proton/tests/shaders/descriptors/copy_descriptors_range_sizes.ps_5_0.hlsl`
- Purpose: Simple texture sample used to verify descriptor range sizing/copy boundaries.
- Important symbols/configuration: `Texture2D t`, `SamplerState s`, UV from `position/32`.
- Dependencies: PS sampling path.
- Integration role: Visual/RT output should reflect whichever descriptor ended up in range.
- Risks: Very small shader; failures usually indicate descriptor management, not shader logic.
- Study notes: Same pattern appears in multiple descriptor update tests.

### `sources/gaming/vkd3d-proton/tests/shaders/descriptors/custom_border_color.cs_5_1.hlsl`
- Purpose: Test custom border color with dynamically indexed sampler array.
- Important symbols/configuration: `Samplers[]` + `NonUniformResourceIndex(thr)`, sample at out-of-range UV `1.5.xx`.
- Dependencies: Non-uniform indexing and border-color sampler behavior.
- Integration role: Confirms sampler descriptor fetch and border color application per index.
- Risks: Missing non-uniform decoration can cause wrong descriptor selection.
- Study notes: Coordinates intentionally force border path.

### `sources/gaming/vkd3d-proton/tests/shaders/descriptors/custom_border_color_swizzle.cs_5_1.hlsl`
- Purpose: Test custom border behavior when texture is dynamically indexed instead of sampler.
- Important symbols/configuration: `Texture2D<float4> T[]`, fixed `Sampler`, `NonUniformResourceIndex(thr)`.
- Dependencies: Descriptor array indexing for SRVs.
- Integration role: Complements previous case by moving dynamic index to resource side.
- Risks: Descriptor-swizzle/view state bugs can appear only in arrayed SRV path.
- Study notes: Pair with previous shader to isolate sampler-vs-texture indexing faults.

### `sources/gaming/vkd3d-proton/tests/shaders/descriptors/descriptors_visibility.vs_5_0.hlsl`
- Purpose: Verify descriptor visibility in vertex stage.
- Important symbols/configuration: checks `cb`, `ByteAddressBuffer b` values `0..6`, and sampled texture color.
- Dependencies: VS resource access, `SampleLevel`, `SV_VertexID` full-screen triangle positioning.
- Integration role: Returns zero position on failure, effectively culling output.
- Risks: Any stage-visibility mismatch collapses geometry silently.
- Study notes: Multi-resource gate makes root-signature visibility issues obvious.

### `sources/gaming/vkd3d-proton/tests/shaders/descriptors/descriptors_visibility_ps.ps_5_0.hlsl`
- Purpose: Verify descriptor visibility in pixel stage.
- Important symbols/configuration: CB must be `(1,2,3,4)`, buffer values `(2,4,8)`, else output red.
- Dependencies: PS buffer loads and texture sampling.
- Integration role: Produces failure color when PS-visible descriptors are incorrect.
- Risks: False positives if render-target clear/blend setup is wrong.
- Study notes: Explicit red sentinel simplifies automated comparison.

### `sources/gaming/vkd3d-proton/tests/shaders/descriptors/large_buffer_descriptors.cs_6_2.enable-16bit-types.hlsl`
- Purpose: Stress large-buffer descriptor addressing and 16-bit typed loads.
- Important symbols/configuration: `InputsU32`, `InputsU16`, two `ByteAddressBuffer`s, offsets `o0..o3`.
- Dependencies: SM6.2 + `enable-16bit-types`, templated `Load<uint16_t>`.
- Integration role: Confirms offset application and element-size handling per resource kind.
- Risks: Byte/element stride confusion, especially mixed 16/32-bit access.
- Study notes: Output is segmented by 64-lane blocks per source path.

### `sources/gaming/vkd3d-proton/tests/shaders/descriptors/null_cbv.ps_5_0.hlsl`
- Purpose: Probe behavior when CBV may be null/unbound.
- Important symbols/configuration: global `index`, `cbuffer null_cb { float4 data[1024]; }`.
- Dependencies: PS constant-buffer read path.
- Integration role: Used to validate null-descriptor defaulting/robustness policy.
- Risks: Null behavior is API/driver-policy sensitive; expected value may be test-defined.
- Study notes: Large array prevents trivial constant-fold assumptions.

### `sources/gaming/vkd3d-proton/tests/shaders/descriptors/null_descriptor_resinfo.cs_5_0.cs_6_0.hlsl`
- Purpose: Validate `GetDimensions` results on potentially null SRV/UAV descriptors of many classes.
- Important symbols/configuration: SRV `t0..t4`, UAV `u5..u9`, `Outputs[10]` of `{width,height,layers,levels}`.
- Dependencies: Overloaded `GetDimensions` signatures for textures/buffers/raw/structured.
- Integration role: Canonical matrix test for null-descriptor metadata behavior.
- Risks: Backends may diverge on undefined/null dimension return values.
- Study notes: Uses `~0` sentinels to detect untouched fields per overload.

### `sources/gaming/vkd3d-proton/tests/shaders/descriptors/null_srv_buffer.ps_5_0.hlsl`
- Purpose: Test null SRV behavior for `ByteAddressBuffer.Load`.
- Important symbols/configuration: `ByteAddressBuffer t`, scalar `location`.
- Dependencies: Raw buffer SRV in PS.
- Integration role: Isolates buffer-SRV null semantics from texture sampling path.
- Risks: Returning zero vs fault/undefined is backend-sensitive.
- Study notes: Single read keeps failure attribution clean.

### `sources/gaming/vkd3d-proton/tests/shaders/descriptors/null_srv_ld.ps_5_0.hlsl`
- Purpose: Test null texture SRV with explicit `Load`.
- Important symbols/configuration: `Texture2D t`, `uint4 location`, returns `t.Load(location.xyz)`.
- Dependencies: Unfiltered texel fetch path.
- Integration role: Separates null `Load` behavior from sampler-dependent `Sample`.
- Risks: Coordinate component handling can mask null-descriptor effects.
- Study notes: Good companion to `null_srv_sample`.

### `sources/gaming/vkd3d-proton/tests/shaders/descriptors/null_srv_sample.ps_5_0.hlsl`
- Purpose: Test null texture SRV with `Sample`.
- Important symbols/configuration: `Texture2D t`, `SamplerState s`, UV from pixel position.
- Dependencies: Sampler + SRV binding interaction.
- Integration role: Checks sampled null descriptor path (including potential border/default values).
- Risks: Sampler state can influence observed “null” output.
- Study notes: Compare against `null_srv_ld` to split sampling vs descriptor issues.

### `sources/gaming/vkd3d-proton/tests/shaders/descriptors/null_uav_ld_buffer.ps_5_0.hlsl`
- Purpose: Probe load from potentially null UAV raw buffer.
- Important symbols/configuration: `RWByteAddressBuffer u`, `u.Load(4 * location)`.
- Dependencies: UAV read support in PS.
- Integration role: Covers null UAV read semantics (less common than SRV null tests).
- Risks: Some stacks treat UAV null reads as undefined rather than zero.
- Study notes: Offset multiply ensures dword addressing.

### `sources/gaming/vkd3d-proton/tests/shaders/descriptors/null_uav_ld_texture.ps_5_0.hlsl`
- Purpose: Probe load from potentially null `RWTexture2D`.
- Important symbols/configuration: calls `u.GetDimensions`, then indexes with normalized screen ratio.
- Dependencies: UAV texture read + dimension query in PS.
- Integration role: Validates null UAV texture metadata/data behavior together.
- Risks: If dimensions are zero/garbage, computed index may become invalid.
- Study notes: Couples metadata and data-path robustness in one shader.

### `sources/gaming/vkd3d-proton/tests/shaders/descriptors/overlapping_bindings.cs_5_0.hlsl`
- Purpose: Test handling of descriptor tables with overlapping/explicit register starts.
- Important symbols/configuration: implicit `t0/u0` plus explicit `t4/u2`; loops parameterized by `size/size2`.
- Dependencies: Raw buffer copy loops.
- Integration role: Detects register-range aliasing mistakes during root-signature translation.
- Risks: Off-by-one in binding ranges can swap `t0`/`t4` or `u0`/`u2`.
- Study notes: Two independent loops make cross-range corruption visible.

### `sources/gaming/vkd3d-proton/tests/shaders/descriptors/root_descriptor_offset_sign.cs_6_0.hlsl`
- Purpose: Stress signed/overflow root-descriptor offsets.
- Important symbols/configuration: negative index `R0[-1]`, huge index `1u<<30`, negative byte offset `R1.Load(-4)`.
- Dependencies: SM6.0 indexing semantics and robust addressing.
- Integration role: Finds incorrect sign-extension/wraparound in descriptor address math.
- Risks: Behavior can be undefined; backend may diverge without robust-buffer guarantees.
- Study notes: Output packs all four probes for direct comparison.

### `sources/gaming/vkd3d-proton/tests/shaders/descriptors/rwtex1d_array_reinterpretation.cs_5_1.cs_6_0.hlsl`
- Purpose: Verify reinterpretation/consistency between `RWTexture1D` and `RWTexture1DArray` views.
- Important symbols/configuration: arrays in `space1/space2`, `GetDimensions`, per-lane `Load`, struct `OutputInfo`.
- Dependencies: UAV texture arrays, group/lane IDs.
- Integration role: Confirms descriptor/view creation preserves dimensions and layer addressing.
- Risks: Layer-vs-width confusion and view-compatibility edge cases.
- Study notes: `gid` selects descriptor, `lid` selects array slice.

### `sources/gaming/vkd3d-proton/tests/shaders/descriptors/rwtex2d_array_reinterpretation.cs_5_1.cs_6_0.hlsl`
- Purpose: Same reinterpretation check for 2D vs 2DArray UAV views.
- Important symbols/configuration: `RWTexture2D[]` and `RWTexture2DArray[]`, dimension/sample comparisons.
- Dependencies: UAV `Load` on typed textures.
- Integration role: Validates 2D array-layer mapping under alternate view types.
- Risks: Incorrect Z/layer mapping or descriptor stride bugs.
- Study notes: Uses constant XY and varying `lid` to isolate layer behavior.

### `sources/gaming/vkd3d-proton/tests/shaders/descriptors/sampler_border_color.ps_5_0.hlsl`
- Purpose: Validate border-color sampling with out-of-range UV.
- Important symbols/configuration: samples at `(-0.5, 1.5)`.
- Dependencies: Sampler address mode + border color state.
- Integration role: Pixel-path sentinel for sampler descriptor correctness.
- Risks: If addressing mode not border, expected output changes completely.
- Study notes: Minimal shader; all signal comes from sampler state.

### `sources/gaming/vkd3d-proton/tests/shaders/descriptors/sampler_non_normalized_coordinates.ps_5_0.hlsl`
- Purpose: Test non-normalized coordinate sampling.
- Important symbols/configuration: `t.Sample(s, pos.xy).xxxx`.
- Dependencies: Sampler flag for unnormalized coordinates.
- Integration role: Ensures backend respects non-normalized sampling mode.
- Risks: Treating coords as normalized yields obviously wrong fetches.
- Study notes: Replicates scalar result into RGBA for easy validation.

### `sources/gaming/vkd3d-proton/tests/shaders/descriptors/sampler_rounding.cs_5_0.hlsl`
- Purpose: Check sampling coordinate rounding/precision behavior.
- Important symbols/configuration: `uv`, `uv_stride` in CB; `SampleLevel(..., 0.0)`.
- Dependencies: Fixed LOD sampling and float coordinate math.
- Integration role: Produces sequence values to compare rounding across implementations.
- Risks: Minor FP differences can cause per-texel divergence near boundaries.
- Study notes: Designed for deterministic stepping across sample points.

### `sources/gaming/vkd3d-proton/tests/shaders/descriptors/sampler_rounding_gather.cs_5_0.hlsl`
- Purpose: Rounding test for gather path instead of scalar sample.
- Important symbols/configuration: `GatherRed(...).w` with same `uv/uv_stride` scheme.
- Dependencies: Gather footprint rules and component ordering.
- Integration role: Catches gather-specific coordinate rounding bugs.
- Risks: `.w` component mapping differences can be mistaken for rounding issues.
- Study notes: Compare against `sampler_rounding` to isolate gather behavior.

### `sources/gaming/vkd3d-proton/tests/shaders/descriptors/static_sampler_dynamic_index.cs_6_0.hlsl`
- Purpose: Validate dynamic indexing into static samplers in high register space.
- Important symbols/configuration: `SamplerState S[] : register(s0, space100)`, index by `gid`.
- Dependencies: SM6.0 descriptor indexing rules.
- Integration role: Tests static-sampler table addressing under dynamic group-based index.
- Risks: Unsized array may depend on root-signature declaration consistency.
- Study notes: Paired with fixed-size variant for differential diagnosis.

### `sources/gaming/vkd3d-proton/tests/shaders/descriptors/static_sampler_dynamic_index_fixed.cs_6_0.hlsl`
- Purpose: Baseline for dynamic indexing with explicitly sized static sampler array.
- Important symbols/configuration: `SamplerState S[4] : register(s0, space100)`.
- Dependencies: Same sample path as unsized variant.
- Integration role: Determines whether failures are from unsized-array lowering vs indexing core.
- Risks: Out-of-range `gid` still undefined if dispatch exceeds 4.
- Study notes: Useful control case when unsized variant fails.

### `sources/gaming/vkd3d-proton/tests/shaders/descriptors/tex1d_array_reinterpretation.cs_5_1.cs_6_0.hlsl`
- Purpose: Verify SRV reinterpretation between `Texture1D` and `Texture1DArray`.
- Important symbols/configuration: descriptor arrays in `space0/space1`, mip-aware `GetDimensions(lid, ...)`.
- Dependencies: SRV `Load` with explicit mip/layer coordinates.
- Integration role: Confirms SRV view metadata/data consistency across reinterpretations.
- Risks: Mis-handled mip parameter or layer indexing.
- Study notes: `lid%4` and `lid/4` intentionally map lanes to layer/mip combinations.

### `sources/gaming/vkd3d-proton/tests/shaders/descriptors/tex2d_array_reinterpretation.cs_5_1.cs_6_0.hlsl`
- Purpose: Same reinterpretation validation for `Texture2D` vs `Texture2DArray` SRVs.
- Important symbols/configuration: mip-aware `GetDimensions`, `Load(int3)` vs `Load(int4)`.
- Dependencies: Typed texture SRV load semantics.
- Integration role: Checks that layer/mip interpretation matches host-created views.
- Risks: Wrong Z-as-layer handling in non-array view reinterpretation.
- Study notes: Writes per-thread structured records for offline comparison.

### `sources/gaming/vkd3d-proton/tests/shaders/descriptors/typed_buffer_many_objects.cs_5_1.cs_6_0.hlsl`
- Purpose: Stress descriptor indexing over many typed buffer objects with mixed large/small views.
- Important symbols/configuration: `RWBufs[]`, `Bufs[]`, `first`, interlocked adds, `GetDimensions`, bitfield `success`.
- Dependencies: UAV atomics, descriptor array indexing, robust view bounds masking.
- Integration role: High-coverage correctness test for descriptor selection + bounds + dimensions.
- Risks: Data races if dispatch shape changes; assumptions tied to test harness initialization.
- Study notes: `idx==0` acts as special large-view sentinel; others expect narrow view behavior.

### `sources/gaming/vkd3d-proton/tests/shaders/descriptors/uav_3d_sliced_view_actual.cs_5_0.hlsl`
- Purpose: Validate 3D UAV sliced-view dimensions and write masking.
- Important symbols/configuration: `GetDimensions(w,h,d)`, guard `if (thr.z < d)`.
- Dependencies: 3D UAV indexing and dimension query.
- Integration role: Confirms translated view exposes expected `d` and bounds.
- Risks: If `d` is wrong, either missed writes or OOB writes occur.
- Study notes: Encodes dimensions into stored value for direct decode.

### `sources/gaming/vkd3d-proton/tests/shaders/descriptors/uav_3d_sliced_view_poison.cs_5_0.hlsl`
- Purpose: Poison-fill path for detecting writes outside intended 3D slice.
- Important symbols/configuration: unconditional `T[thr] = 0xdeadca7`.
- Dependencies: Raw UAV write dispatch extent.
- Integration role: Paired with guarded shader to reveal leakage/incorrect clipping.
- Risks: Without harness-side clipping, can intentionally overwrite unintended regions.
- Study notes: Distinct magic constant aids post-pass diffing.

### `sources/gaming/vkd3d-proton/tests/shaders/descriptors/uav_counters_null_behavior.cs_5_1.cs_6_0.hlsl`
- Purpose: Test UAV counter behavior (including potential null/alias cases) under indexing.
- Important symbols/configuration: `RWBuf[4]`, `IncrementCounter()`, index math `wg >> 2` / `wg & 3`.
- Dependencies: Append/consume-style hidden UAV counters.
- Integration role: Validates counter state isolation per descriptor and returned pre-increment value.
- Risks: Counter backing allocation/alias bugs are common in translation layers.
- Study notes: Adds `+64` sentinel to make counter-origin obvious.

### `sources/gaming/vkd3d-proton/tests/shaders/descriptors/uav_robustness_oob_structure_element.cs_5_0.cs_6_0.hlsl`
- Purpose: Probe robustness for out-of-bounds struct-member element writes.
- Important symbols/configuration: `struct A { uint arr[4]; }`, indices `elem` and `index` from CB.
- Dependencies: Structured UAV indexing and robust access policy.
- Integration role: Catches missing bounds checks in element/member addressing.
- Risks: Undefined behavior without robust UAV access guarantees.
- Study notes: Two-dimensional OOB surface (`elem` and `arr[index]`) broadens coverage.

### `sources/gaming/vkd3d-proton/tests/shaders/descriptors/undefined_descriptor_heap_mismatch_types_cbv.cs_6_6.hlsl`
- Purpose: Test undefined behavior when descriptor-heap entry is interpreted as mismatched CBV type.
- Important symbols/configuration: `ConstantBuffer<Data> T = ResourceDescriptorHeap[0]`.
- Dependencies: SM6.6 descriptor heap indexing.
- Integration role: Ensures backend handles type-mismatch cases consistently with test expectations.
- Risks: Explicitly undefined territory; results may vary across hardware/drivers.
- Study notes: Reads `T.v[4+thr]` to make mismatch observable in output buffer.

### `sources/gaming/vkd3d-proton/tests/shaders/descriptors/undefined_descriptor_heap_mismatch_types_srv_raw.cs_6_6.hlsl`
- Purpose: Mismatch test using heap entry cast to `StructuredBuffer<float>`.
- Important symbols/configuration: `T.Load(thr)` from heap-derived descriptor.
- Dependencies: SM6.6 dynamic resource descriptors.
- Integration role: One case in mismatch-type matrix for SRV-like interpretations.
- Risks: Backend may crash/return garbage if mismatch handling is weak.
- Study notes: Keeps logic minimal so behavior reflects descriptor typing only.

### `sources/gaming/vkd3d-proton/tests/shaders/descriptors/undefined_descriptor_heap_mismatch_types_srv_tex.cs_6_6.hlsl`
- Purpose: Mismatch test with heap entry treated as `Texture2D<float>`.
- Important symbols/configuration: `T.Load(int3(thr,0,0))`.
- Dependencies: Texture load path from dynamic descriptor heap.
- Integration role: Covers texture interpretation branch in mismatch matrix.
- Risks: Coord-based fetch may hit unmapped memory if descriptor is incompatible.
- Study notes: Complements raw/typed buffer mismatch variants.

### `sources/gaming/vkd3d-proton/tests/shaders/descriptors/undefined_descriptor_heap_mismatch_types_srv_typed.cs_6_6.hlsl`
- Purpose: Mismatch test with heap entry interpreted as typed `Buffer<float>`.
- Important symbols/configuration: `Buffer<float> T`, `T.Load(thr)`.
- Dependencies: Typed buffer SRV path via descriptor heap.
- Integration role: Extends mismatch coverage for typed SRV path.
- Risks: Undefined behavior; output stability not guaranteed across vendors.
- Study notes: Useful for regression tracking, not for portable semantics.

### `sources/gaming/vkd3d-proton/tests/shaders/descriptors/undefined_descriptor_heap_mismatch_types_uav_raw.cs_6_6.hlsl`
- Purpose: Mismatch test with heap entry cast to `RWStructuredBuffer<float>`.
- Important symbols/configuration: reads `T.Load(thr)` from UAV-typed view.
- Dependencies: UAV descriptor heap access in SM6.6.
- Integration role: Tests RW/UA path in mismatch matrix.
- Risks: UAV mismatch can be harsher than SRV mismatch (access hazards).
- Study notes: Read-only use reduces side effects while still exercising type decode.

### `sources/gaming/vkd3d-proton/tests/shaders/descriptors/undefined_descriptor_heap_mismatch_types_uav_tex.cs_6_6.hlsl`
- Purpose: Mismatch test with heap entry treated as `RWTexture2D<float>`.
- Important symbols/configuration: `T.Load(int2(thr,0))`.
- Dependencies: UAV texture load from dynamic heap.
- Integration role: Texture UAV branch of mismatch-type suite.
- Risks: Undefined descriptor/view-type pairing may produce non-deterministic data.
- Study notes: Parallel structure with SRV texture case aids A/B debugging.

### `sources/gaming/vkd3d-proton/tests/shaders/descriptors/undefined_descriptor_heap_mismatch_types_uav_typed.cs_6_6.hlsl`
- Purpose: Mismatch test with heap entry interpreted as `RWBuffer<float>`.
- Important symbols/configuration: typed UAV buffer `Load(thr)`.
- Dependencies: SM6.6 resource descriptor heap + typed UAV access.
- Integration role: Completes typed UAV mismatch branch.
- Risks: Undefined behavior; harness should treat as robustness regression signal, not strict value spec.
- Study notes: Matrix-style suite likely compared for crash/no-crash and sanity patterns.

### `sources/gaming/vkd3d-proton/tests/shaders/descriptors/update_compute_descriptor_tables_buffer.cs_5_0.hlsl`
- Purpose: Validate descriptor-table updates for buffer SRV/UAV resources.
- Important symbols/configuration: size metadata in `cb0` (`srv_size`, `uav_size`), accumulates `t0/t1/u4/u7` into `u0`.
- Dependencies: Buffer loads, UAV reads, byte-address output.
- Integration role: Confirms that post-update descriptors point to expected resources/sizes.
- Risks: Incorrect size metadata can cause OOB reads in loops.
- Study notes: `offset` allows multiple test records in one output buffer.

### `sources/gaming/vkd3d-proton/tests/shaders/descriptors/update_compute_descriptor_tables_texture.cs_5_0.hlsl`
- Purpose: Same update-validation concept but for texture resources.
- Important symbols/configuration: nested loops over `srv_size[*].xy` and `uav_size[1].xy`, reads `t0/t1/u6`.
- Dependencies: Texture `Load`, RWTexture read, RWBuffer read.
- Integration role: Detects stale/wrong descriptors after table edits in compute path.
- Risks: 2D iteration magnifies stride/dimension mismatches.
- Study notes: Produces four scalar checksums mirroring buffer variant.

### `sources/gaming/vkd3d-proton/tests/shaders/descriptors/update_descriptor_heap_after_closing.ps_5_0.hlsl`
- Purpose: Smoke test that descriptor heap updates after command-list close are honored.
- Important symbols/configuration: standard `t.Sample(s, position/32)` PS.
- Dependencies: Descriptor heap rebinding lifecycle in host runtime.
- Integration role: Shader is intentionally trivial; lifecycle logic is tested outside shader.
- Risks: Failures are timing/state bugs, not shader math.
- Study notes: Reuses common sample pattern for deterministic color checks.

### `sources/gaming/vkd3d-proton/tests/shaders/descriptors/update_descriptor_tables.ps_5_0.hlsl`
- Purpose: Verify updating multiple SRV descriptors in a table (`t0`,`t1`) is reflected in draw.
- Important symbols/configuration: outputs `r` from both textures into RG.
- Dependencies: Dual texture sampling with shared sampler.
- Integration role: Directly exposes whether each table slot maps to correct texture.
- Risks: UV uses `position.x` for both components; intentional but easy to misread as typo.
- Study notes: Channel packing makes per-slot validation straightforward.

### `sources/gaming/vkd3d-proton/tests/shaders/descriptors/update_descriptor_tables_after_root_signature_change.ps_5_0.hlsl`
- Purpose: Confirm descriptor table updates remain correct after root-signature switch.
- Important symbols/configuration: simple `t.Sample(s, p)` with `p=position/32`.
- Dependencies: Root-signature compatibility + descriptor remapping.
- Integration role: Shader output acts as post-switch correctness probe.
- Risks: Root-parameter layout mismatch can silently bind wrong descriptors.
- Study notes: Same texture-sample template isolates RS-change effects.

### `sources/gaming/vkd3d-proton/tests/shaders/descriptors/update_root_descriptors.cs_5_0.cs_6_0.hlsl`
- Purpose: Test updating root descriptors by writing value at dynamic offset.
- Important symbols/configuration: CB params `offset`, `value`; `b.Store(4*offset, value)`.
- Dependencies: Root UAV descriptor binding and byte-address write.
- Integration role: Minimal compute kernel for root-descriptor update sequencing tests.
- Risks: Misaligned offset handling (dword vs byte) is common failure mode.
- Study notes: Cross-targeted for both SM5.0 and SM6.0 behavior parity.

### `sources/gaming/vkd3d-proton/tests/shaders/descriptors/view_min_lod_load.ps_5_0.hlsl`
- Purpose: Validate SRV view minimum-LOD behavior for explicit `Load`.
- Important symbols/configuration: `testLod` cast to `int` for mip selection.
- Dependencies: Texture load with mip index.
- Integration role: Checks whether view LOD restrictions affect explicit load path as expected.
- Risks: Float-to-int cast semantics around boundaries can shift mip choice.
- Study notes: Complements sampling-based min-LOD test below.

### `sources/gaming/vkd3d-proton/tests/shaders/descriptors/view_min_lod_sample.ps_5_0.hlsl`
- Purpose: Validate view minimum-LOD behavior for `SampleLevel`.
- Important symbols/configuration: `SampleLevel(..., testLod)` at `(0,0)`.
- Dependencies: Sampler+SRV LOD clamping rules.
- Integration role: Confirms sampled path honors min-LOD view state.
- Risks: Backend may clamp differently between load and sample paths.
- Study notes: Best interpreted together with `view_min_lod_load` for path parity.


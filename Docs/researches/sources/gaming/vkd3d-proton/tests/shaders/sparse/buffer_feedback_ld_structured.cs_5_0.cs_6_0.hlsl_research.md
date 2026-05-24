# Research: sources/gaming/vkd3d-proton/tests/shaders/sparse/buffer_feedback_ld_structured.cs_5_0.cs_6_0.hlsl

Source group: `group-018401-2d5fae5a1369`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/vkd3d-proton/tests/shaders/sparse/buffer_feedback_ld_raw.cs_5_0.cs_6_0.hlsl`
- **Purpose:** Tests sparse-feedback behavior for `ByteAddressBuffer.Load(offset, feedback)`.
- **Important symbols/config:** `buf:t0`, `uav:u0`, `args.stride`, `numthreads(64,1,1)`, stores `(value, mapped_flag)` via `Store2(8*tid.x, ...)`.
- **Dependencies:** HLSL sparse-feedback overload + `CheckAccessFullyMapped(fb)`.
- **Integration role:** Baseline raw-buffer variant in a matrix of buffer feedback tests (raw/structured/typed/UAV typed).
- **Risks:** `tid.x * stride` is unguarded; host dispatch/stride must keep accesses valid for intended scenario.
- **Study notes:** Output packing is deterministic: 8 bytes per thread, first dword=data, second dword=1/0 mapped state.

### `sources/gaming/vkd3d-proton/tests/shaders/sparse/buffer_feedback_ld_structured.cs_5_0.cs_6_0.hlsl`
- **Purpose:** Same feedback validation, but for `StructuredBuffer<uint>`.
- **Important symbols/config:** `buf.Load(index, fb)` with index from `tid.x * stride`; same writeback format to byte-address UAV.
- **Dependencies:** Structured buffer load feedback support + `CheckAccessFullyMapped`.
- **Integration role:** Confirms sparse feedback consistency across resource type change (raw vs structured).
- **Risks:** `stride` here is element stride in index space, not bytes; easy to misconfigure in harness.
- **Study notes:** Useful for isolating translation differences between typed element indexing and raw byte addressing.

### `sources/gaming/vkd3d-proton/tests/shaders/sparse/buffer_feedback_ld_typed.cs_5_0.cs_6_0.hlsl`
- **Purpose:** Feedback test for SRV typed buffer (`Buffer<uint>`).
- **Important symbols/config:** Same pattern as above; `Buffer.Load(idx, fb)` and mapped-bit emission.
- **Dependencies:** Typed buffer sparse feedback path.
- **Integration role:** Completes SRV-side coverage across buffer view kinds.
- **Risks:** Same index-scaling ambiguity (`stride`) and no bounds checks.
- **Study notes:** Compare against raw/structured outputs to catch backend-specific typed-buffer handling bugs.

### `sources/gaming/vkd3d-proton/tests/shaders/sparse/buffer_feedback_ld_typed_uav.cs_5_0.cs_6_0.hlsl`
- **Purpose:** Tests feedback from UAV typed buffer loads (`RWBuffer<uint4>`).
- **Important symbols/config:** Comment documents FXC workaround (`uint4`), reads `.r` from `Load(..., fb)`.
- **Dependencies:** UAV typed-load feedback support + compiler behavior differences (FXC/DXC).
- **Integration role:** Exercises writable typed resource path, not just SRV.
- **Risks:** Compiler-specific quirks explicitly present; behavior portability is a central concern.
- **Study notes:** The `uint4` workaround is a key historical artifact to preserve when refactoring tests.

### `sources/gaming/vkd3d-proton/tests/shaders/sparse/ds_sparse_ps.ps_5_0.hlsl`
- **Purpose:** Pixel shader for depth-sparse test; returns depth-derived color and increments a global counter.
- **Important symbols/config:** `cbuffer { col, iid_delta }`, custom varying `iid:IID`, `RWStructuredBuffer<uint> Counter:u1`, `InterlockedAdd`.
- **Dependencies:** UAV writes from PS stage and instance-id propagation from VS.
- **Integration role:** Measures how many fragments execute while encoding per-instance depth contribution in output.
- **Risks:** Single-counter atomic contention; expected for test, but can mask timing-related behavior.
- **Study notes:** Returned value formula (`col + iid * iid_delta`) ties visibility to instance identity.

### `sources/gaming/vkd3d-proton/tests/shaders/sparse/ds_sparse_vs.vs_5_0.hlsl`
- **Purpose:** Vertex shader generating fullscreen-ish primitive positions with instance-dependent depth.
- **Important symbols/config:** Inputs `SV_VertexID`, `SV_InstanceID`; outputs `SV_Position` and custom `IID`.
- **Dependencies:** Paired with `ds_sparse_ps` expecting `IID` semantic.
- **Integration role:** Drives depth/stencil sparse scenario by spacing instance depth via `iid_delta`.
- **Risks:** Bitwise position construction assumes specific topology/vertex count setup in harness.
- **Study notes:** `pos.z = depth + iid_delta * iid` is the core signal for per-instance depth separation.

### `sources/gaming/vkd3d-proton/tests/shaders/sparse/sparse_init_access.cs_6_0.hlsl`
- **Purpose:** Initializes/queries sparse access state for both buffer and texture resources and writes bitmasks.
- **Important symbols/config:** `RWStructuredBuffer<uint2> uav`, `Buffer<float4>`, `Texture2D<float4>`, args include page size/texture size/mips/stride; `groupshared` arrays `[8]`; `numthreads(4,4,16)` (=256 threads).
- **Dependencies:** SM6 feature set, feedback-capable `Load` overloads, atomics, barriers.
- **Integration role:** Produces compact per-thread mapped/unmapped masks for later CPU-side validation.
- **Risks:** Bitmask logic assumes exactly 256 threads (8 dwords); changing threadgroup size requires synchronized mask-layout updates.
- **Study notes:** Two-phase shared-memory reduction pattern: zero shared state, per-thread OR, then first 8 threads commit results.

### `sources/gaming/vkd3d-proton/tests/shaders/sparse/sparse_query.cs_5_0.cs_6_0.hlsl`
- **Purpose:** Probes feedback codes for two scenarios: previously mapped/freed memory and never-mapped memory.
- **Important symbols/config:** `RWBuf:u0`, `Buf:t0`, `numthreads(1,1,1)`, writes two entries per thread (`2*thr+0/1`), embeds mapped bit at bit 16 + low 16 bits of data.
- **Dependencies:** Buffer feedback and `CheckAccessFullyMapped`.
- **Integration role:** Encodes compact diagnostic tuples for host assertions about sparse residency semantics.
- **Risks:** Semantics of “freed memory” are API/runtime-specific; this test can expose backend policy differences.
- **Study notes:** Data+flag packing makes it easy to diff result buffers across drivers/compilers.

### `sources/gaming/vkd3d-proton/tests/shaders/sparse/texture_feedback_gather.ps_5_0.ps_6_0.hlsl`
- **Purpose:** Tests texture gather feedback path.
- **Important symbols/config:** `tex.Gather(samp, uv, int2(0,0), fb)` outputs gathered color and mapped flag to MRT (`o0`, `o1`).
- **Dependencies:** Sampler + Texture2D gather overload with feedback.
- **Integration role:** Verifies feedback behavior for gather operation class, not just load/sample.
- **Risks:** UV edge behavior and gather footprint can hit neighboring tiles/mips, affecting expected mapping.
- **Study notes:** Uses explicit integer offset zero to keep sample footprint controlled.

### `sources/gaming/vkd3d-proton/tests/shaders/sparse/texture_feedback_gather_po.ps_5_0.ps_6_0.hlsl`
- **Purpose:** Gather-feedback test with programmable offsets (`GatherRed` with per-component offsets).
- **Important symbols/config:** `cbuffer args.offset`, cast to `int2 ofs`, passes same `ofs` 4 times.
- **Dependencies:** `GatherRed(..., ofs0,ofs1,ofs2,ofs3,fb)` overload.
- **Integration role:** Stress-tests offset gather path in sparse feedback handling.
- **Risks:** Float-to-int cast of `offset` truncates; test harness must feed exact integral values.
- **Study notes:** Single-channel gather simplifies validation while still exercising offset logic.

### `sources/gaming/vkd3d-proton/tests/shaders/sparse/texture_feedback_ld.ps_5_0.ps_6_0.hlsl`
- **Purpose:** Direct `Texture2D.Load` sparse-feedback test at explicit mip.
- **Important symbols/config:** `cbuffer lod`, uses `int3(pos.xy, int(lod))`, writes color + mapped flag.
- **Dependencies:** Pixel-position-driven coordinate selection and load feedback overload.
- **Integration role:** Baseline texel-fetch feedback case.
- **Risks:** `SV_POSITION` to integer conversion ties behavior to rasterization coordinates; viewport setup matters.
- **Study notes:** No sampler path here, so it isolates fetch residency semantics.

### `sources/gaming/vkd3d-proton/tests/shaders/sparse/texture_feedback_ld_uav.ps_5_0.ps_6_0.hlsl`
- **Purpose:** Tests sparse feedback on UAV texture load (`RWTexture2D`).
- **Important symbols/config:** `RWTexture2D<unorm float4> tex:u2`, `tex.Load(int2(pos.xy), fb)`.
- **Dependencies:** Typed UAV load feedback support.
- **Integration role:** Covers writable texture path analogous to typed UAV buffer test.
- **Risks:** UAV format normalization (`unorm`) may obscure raw value expectations if color is also validated.
- **Study notes:** Good for separating residency flag correctness from exact sampled numeric value.

### `sources/gaming/vkd3d-proton/tests/shaders/sparse/texture_feedback_sample.ps_5_0.ps_6_0.hlsl`
- **Purpose:** Sparse-feedback test for regular filtered `Sample` with LOD clamp.
- **Important symbols/config:** `cbuffer lod_clamp`, call `tex.Sample(..., int2(0,0), lod_clamp, fb)`.
- **Dependencies:** Sampler filtering path + feedback-enabled sample overload.
- **Integration role:** Exercises common sampling path under residency tracking.
- **Risks:** Filtering footprint may span mapped/unmapped tiles; expected flag behavior must account for that.
- **Study notes:** LOD clamp gives harness control over mip selection during sampling.

### `sources/gaming/vkd3d-proton/tests/shaders/sparse/texture_feedback_sample_bias.ps_5_0.ps_6_0.hlsl`
- **Purpose:** Tests `SampleBias` feedback behavior.
- **Important symbols/config:** `lod_clamp`, `lod_bias` constants; call `SampleBias(..., lod_bias, ..., lod_clamp, fb)`.
- **Dependencies:** Biased LOD sampling path.
- **Integration role:** Adds derivative/LOD-manipulated sampling coverage.
- **Risks:** Bias and clamp interaction can vary if precision/rounding differences exist between compilers/drivers.
- **Study notes:** Compare mapped flags against `SampleLevel`/`SampleGrad` to triangulate mip-choice issues.

### `sources/gaming/vkd3d-proton/tests/shaders/sparse/texture_feedback_sample_grad.ps_5_0.ps_6_0.hlsl`
- **Purpose:** Tests `SampleGrad` feedback using explicit gradients.
- **Important symbols/config:** `lod_clamp`, `ddx`, `ddy`; call `SampleGrad(..., ddx, ddy, ..., lod_clamp, fb)`.
- **Dependencies:** Gradient-based sampling overload with feedback.
- **Integration role:** Validates residency behavior when mip is gradient-derived, not implicit.
- **Risks:** Scalar `ddx/ddy` passed where vector gradients are expected can rely on implicit splat/coercion rules.
- **Study notes:** Useful for backend translation correctness around explicit-derivative ops.

### `sources/gaming/vkd3d-proton/tests/shaders/sparse/texture_feedback_sample_lod.ps_5_0.ps_6_0.hlsl`
- **Purpose:** Tests `SampleLevel` feedback at explicit LOD.
- **Important symbols/config:** `cbuffer lod`; `SampleLevel(samp, uv, lod, int2(0,0), fb)`.
- **Dependencies:** Explicit mip sampling overload.
- **Integration role:** Controlled reference point for sampled-path residency, minimizing derivative ambiguity.
- **Risks:** Fractional LOD handling and rounding rules can still vary subtly.
- **Study notes:** Typically the cleanest sampled-path comparator against `Load` mip behavior.

### `sources/gaming/vkd3d-proton/tests/shaders/sparse/texture_feedback_vs.vs_5_0.vs_6_0.hlsl`
- **Purpose:** Minimal fullscreen-triangle/quad vertex shader producing UV + clip-space position.
- **Important symbols/config:** Uses `SV_VERTEXID` bit tricks to derive `uv` and `pos`.
- **Dependencies:** Paired with texture-feedback pixel shaders expecting `UV_TEXCOORD`.
- **Integration role:** Common VS feeder for multiple PS sparse-feedback variants.
- **Risks:** Assumes draw call uses matching vertex count/order.
- **Study notes:** Compact utility shader to standardize sampling coordinates across PS tests.

### `sources/gaming/vkd3d-proton/tests/shaders/sparse/update_tile_mappings.cs_5_0.hlsl`
- **Purpose:** Reads one value per large stride from a tiled buffer and writes compact results.
- **Important symbols/config:** `tiled_buffer[16384 * thread_id.x]`, `numthreads(64,1,1)`.
- **Dependencies:** Sparse/tiled buffer resource setup in host side.
- **Integration role:** Verifies tile mapping updates by probing representative addresses.
- **Risks:** Hardcoded stride (`16384`) bakes tile-size assumptions into shader.
- **Study notes:** Simple probe kernel; interpretation depends heavily on host mapping pattern.

### `sources/gaming/vkd3d-proton/tests/shaders/sparse/update_tile_mappings_cs_clear.cs_5_0.hlsl`
- **Purpose:** Clears/fills a 3D UAV subregion.
- **Important symbols/config:** `RWTexture3D<uint>`, cbuffer `offset` + `value`, `numthreads(4,4,4)`, write `uav[offset+coord]`.
- **Dependencies:** Dispatch dimensions chosen by host to cover target box.
- **Integration role:** Utility step for initializing state before/after tile mapping tests.
- **Risks:** No bounds checks; invalid offset/dispatch can write out of intended region.
- **Study notes:** Straightforward deterministic clear primitive for sparse 3D texture tests.

### `sources/gaming/vkd3d-proton/tests/shaders/sparse/update_tile_mappings_smem.cs_5_0.hlsl`
- **Purpose:** Group-based variant of tile-mapping probe (index by `SV_GroupID`).
- **Important symbols/config:** `numthreads(1,1,1)`, output index `group_id.x`, same `16384` stride probe.
- **Dependencies:** Host must dispatch groups equal to probe count.
- **Integration role:** Isolates behavior differences between thread-id and group-id addressing setups.
- **Risks:** Naming (`smem`) suggests shared-memory context but shader itself does none; easy to misread intent.
- **Study notes:** Useful control variant for dispatch-index semantics.

### `sources/gaming/vkd3d-proton/tests/shaders/sparse/update_tile_mappings_texture.cs_5_0.hlsl`
- **Purpose:** Probes representative texels at tile origins across 2D texture mip chain tiling layout.
- **Important symbols/config:** `numthreads(28,1,1)`, hardcoded base `tile_count=4`, `mip_count=10`, `tile_size=128x128`; computes `mip_level` and `tile_coord`.
- **Dependencies:** Texture must be arranged/mapped consistently with encoded tile assumptions.
- **Integration role:** Validates update-tile-mappings effects for 2D sparse textures.
- **Risks:** Strongly hardcoded topology (counts/sizes); brittle if resource dimensions/layout differ.
- **Study notes:** The while-loop maps linear thread index to per-mip tile grid coordinates.

### `sources/gaming/vkd3d-proton/tests/shaders/sparse/update_tile_mappings_texture_3d.cs_5_0.hlsl`
- **Purpose:** 3D analogue of tile probe across mip levels.
- **Important symbols/config:** `numthreads(9,1,1)`, `tile_size=32x32x16`, `tile_count=2`, `mip_count=2`; linear index to 3D tile coord mapping.
- **Dependencies:** Sparse 3D texture with matching tile geometry assumptions.
- **Integration role:** Confirms mapping updates for volumetric tiled resources.
- **Risks:** Hardcoded mip/tile configuration and index math must match host resource exactly.
- **Study notes:** Coordinate decomposition logic is key: `% tile_count`, `/ tile_count`, `/ (tile_count*tile_count)`.

### `sources/gaming/vkd3d-proton/tests/shaders/sparse/update_tile_mappings_texture_array.cs_5_0.hlsl`
- **Purpose:** Probes tile/mip mapping for `Texture2DArray`.
- **Important symbols/config:** `numthreads(36,1,1)`, derives `mip_level = x % 9`, `array_layer = x / 9`, samples `[0,0,layer]` in each mip.
- **Dependencies:** Array texture with at least 4 layers and 9 mips implied by indexing scheme.
- **Integration role:** Extends tile-mapping verification to array textures.
- **Risks:** Implicit assumption of exactly `9 * layer_count` probe threads; no guards for extra/missing dispatch.
- **Study notes:** Samples fixed texel origin per mip/layer, making expected data easy to precompute in harness.


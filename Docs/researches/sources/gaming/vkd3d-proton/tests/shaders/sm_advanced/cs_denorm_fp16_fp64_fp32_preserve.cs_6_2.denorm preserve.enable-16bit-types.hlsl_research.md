# Research: sources/gaming/vkd3d-proton/tests/shaders/sm_advanced/cs_denorm_fp16_fp64_fp32_preserve.cs_6_2.denorm preserve.enable-16bit-types.hlsl

Source group: `group-018393-f8477801b2cf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/vkd3d-proton/tests/shaders/sm_advanced/cs_64bit_atomics.cs_6_6.hlsl`
- **Purpose:** Validates 64-bit UAV atomics on structured buffers (unsigned + signed min/max paths).
- **Key symbols/config:** `RO`, `RW`, `RWSigned`; `numthreads(4,1,1)`; init of indices `1/4/7` to `-1`; full atomic suite (`Add/And/Or/Max/Min/Xor/Exchange/CompareStore/CompareExchange`).
- **Dependencies/integration:** Relies on SM 6.6 64-bit atomic support; output layout is index-based golden-data contract.
- **Risks/study notes:** Order-sensitive behavior for exchange/CAS across threads; signed-vs-unsigned semantics are intentionally mixed and easy to misread.

### `sources/gaming/vkd3d-proton/tests/shaders/sm_advanced/cs_64bit_atomics_shared.cs_6_6.hlsl`
- **Purpose:** Same 64-bit atomic coverage as above, but in `groupshared` memory.
- **Key symbols/config:** `groupshared uint64_t uv[11]`, `int64_t sv[11]`; two group barriers; only `thr<4` performs atomics; final flatten to `RW`.
- **Dependencies/integration:** Tests LDS/shared-memory atomic lowering and barrier correctness.
- **Risks/study notes:** Barrier placement is critical; signed results are cast back to `uint64_t` on writeout (`thr==5/6`).

### `sources/gaming/vkd3d-proton/tests/shaders/sm_advanced/cs_64bit_atomics_typed.cs_6_6.hlsl`
- **Purpose:** 64-bit atomics on typed UAV (`RWTexture2D<uint64_t>`) plus signed buffer atomics.
- **Key symbols/config:** Same op set as structured version, but coordinates `int2(n,n)` for typed texels.
- **Dependencies/integration:** Exercises typed-UAV atomic path separately from structured UAV path.
- **Risks/study notes:** Coordinate mapping is sparse and diagonal; host validation must match texture addressing exactly.

### `sources/gaming/vkd3d-proton/tests/shaders/sm_advanced/cs_ags_float8_conversion.cs_6_6.hlsl`
- **Purpose:** Tests AGS magic-backed FP8/BF8<->FP32 conversion helpers, with/without saturate.
- **Key symbols/config:** Includes `wmma_ags.h`; writes two `uint4` outputs per thread (`non_sat`, `sat`); `MAGIC` UAV in high-numbered space.
- **Dependencies/integration:** Depends on vendor extension emulation path (`AGSMagic` in header).
- **Risks/study notes:** Saturating decode paths are intentionally “weird” test cases; host must compare bit patterns (`asuint`).

### `sources/gaming/vkd3d-proton/tests/shaders/sm_advanced/cs_cbv_layout_legacy_uint16.cs_6_2.enable-16bit-types.hlsl`
- **Purpose:** Verifies legacy cbuffer packing for 16-bit vector struct arrays across root/table bindings.
- **Key symbols/config:** `Vec8 {uint16_t4 lo, hi}`; two `cbuffer Cbuf` at `b0` and `b0,space1`; `pack4` compresses low 8 bits.
- **Dependencies/integration:** Requires `-enable-16bit-types`; compares legacy layout behavior.
- **Risks/study notes:** `pack4` drops high bits intentionally, so this is mostly layout/projection validation.

### `sources/gaming/vkd3d-proton/tests/shaders/sm_advanced/cs_cbv_layout_legacy_uint64.cs_6_0.hlsl`
- **Purpose:** Legacy cbuffer layout validation for `uint64_t4`.
- **Key symbols/config:** Root+table cbuffers, sum vectors, split low/high 32 bits, then `pack4`.
- **Dependencies/integration:** 64-bit cbuffer load behavior + legacy layout path.
- **Risks/study notes:** Endianness/bit-shift assumptions are implicit in `v >> 32`.

### `sources/gaming/vkd3d-proton/tests/shaders/sm_advanced/cs_cbv_layout_modern_uint16.cs_6_2.enable-16bit-types.no-legacy-cbuf-layout.hlsl`
- **Purpose:** Same kernel as legacy uint16 variant, compiled for modern cbuffer layout.
- **Key symbols/config:** Filename flag `no-legacy-cbuf-layout` is the real test axis.
- **Dependencies/integration:** Compiler/layout mode switch coverage.
- **Risks/study notes:** Body equality means failures isolate to layout mode, not shader logic.

### `sources/gaming/vkd3d-proton/tests/shaders/sm_advanced/cs_cbv_layout_modern_uint32.cs_6_0.no-legacy-cbuf-layout.hlsl`
- **Purpose:** Modern layout check for plain `uint4` cbuffer arrays.
- **Key symbols/config:** Direct load+pack from root/table buffers.
- **Dependencies/integration:** Baseline control case for modern layout without 16/64-bit complications.
- **Risks/study notes:** Pack step can hide upper-byte differences; host vectors must be crafted accordingly.

### `sources/gaming/vkd3d-proton/tests/shaders/sm_advanced/cs_cbv_layout_modern_uint64.cs_6_0.no-legacy-cbuf-layout.hlsl`
- **Purpose:** Modern-layout counterpart of legacy uint64 test.
- **Key symbols/config:** Same split/pack flow as legacy file.
- **Dependencies/integration:** Distinguishes layout-mode issues from 64-bit arithmetic issues.
- **Risks/study notes:** As above, packed output is lossy by design.

### `sources/gaming/vkd3d-proton/tests/shaders/sm_advanced/cs_denorm_fp16_fp32_any.cs_6_2.denorm any.enable-16bit-types.hlsl`
- **Purpose:** Denorm-mode test (any) for FP32 + FP16 arithmetic and IO.
- **Key symbols/config:** `ByteAddressBuffer` typed loads/stores at fixed offsets; `precise` sums.
- **Dependencies/integration:** Compile flag in filename drives denorm behavior.
- **Risks/study notes:** `precise` constrains optimization, but hardware denorm mode still governs subnormal handling.

### `sources/gaming/vkd3d-proton/tests/shaders/sm_advanced/cs_denorm_fp16_fp32_ftz.cs_6_2.denorm ftz.enable-16bit-types.hlsl`
- **Purpose:** Same as previous, FTZ mode.
- **Key symbols/config:** Identical body; mode conveyed by filename.
- **Dependencies/integration:** FTZ compiler/runtime path.
- **Risks/study notes:** Differences should be numeric edge cases only (subnormals).

### `sources/gaming/vkd3d-proton/tests/shaders/sm_advanced/cs_denorm_fp16_fp32_preserve.cs_6_2.denorm preserve.enable-16bit-types.hlsl`
- **Purpose:** Same kernel for preserve-denorm mode.
- **Key symbols/config:** Identical code, distinct denorm mode.
- **Dependencies/integration:** Preserve path validation.
- **Risks/study notes:** Requires carefully chosen subnormal inputs to detect divergence.

### `sources/gaming/vkd3d-proton/tests/shaders/sm_advanced/cs_denorm_fp16_fp64_fp32_any.cs_6_2.denorm any.enable-16bit-types.hlsl`
- **Purpose:** Extends denorm testing to FP64 + FP32 + FP16 in one pass.
- **Key symbols/config:** Three typed blocks (`double2`, `float2`, `half4`) with precise adds.
- **Dependencies/integration:** Mixed-width denorm policy coverage.
- **Risks/study notes:** Different precisions may be governed by different hardware modes/paths.

### `sources/gaming/vkd3d-proton/tests/shaders/sm_advanced/cs_denorm_fp16_fp64_fp32_ftz.cs_6_2.denorm ftz.enable-16bit-types.hlsl`
- **Purpose:** FTZ variant of mixed FP64/FP32/FP16 denorm test.
- **Key symbols/config:** Body identical to `any`.
- **Dependencies/integration:** FTZ behavior across all three types.
- **Risks/study notes:** FP64 denorm behavior may differ from FP16/FP32 on some backends.

### `sources/gaming/vkd3d-proton/tests/shaders/sm_advanced/cs_denorm_fp16_fp64_fp32_preserve.cs_6_2.denorm preserve.enable-16bit-types.hlsl`
- **Purpose:** Preserve variant of mixed-width denorm test.
- **Key symbols/config:** Same code; compile mode differs.
- **Dependencies/integration:** Preserve-denorm matrix across FP16/32/64.
- **Risks/study notes:** Validation must be tolerance-aware but mode-sensitive.

### `sources/gaming/vkd3d-proton/tests/shaders/sm_advanced/cs_denorm_fp64_fp32_any.cs_6_2.denorm any.hlsl`
- **Purpose:** Denorm test for FP64 + FP32 without FP16.
- **Key symbols/config:** Two precise additions with fixed byte offsets.
- **Dependencies/integration:** Useful control for platforms lacking 16-bit native behavior.
- **Risks/study notes:** Header comment mentions alternate flags; filename is authoritative for this artifact.

### `sources/gaming/vkd3d-proton/tests/shaders/sm_advanced/cs_denorm_fp64_fp32_any_dxbc.cs_5_0.hlsl`
- **Purpose:** DXBC/SM5 fallback version of FP64+FP32 denorm test.
- **Key symbols/config:** Manual `Load4` + `asdouble` + `Store2` packing for double path.
- **Dependencies/integration:** Legacy compiler backend compatibility check.
- **Risks/study notes:** Bit-casting path is more fragile than typed `Load<double2>`.

### `sources/gaming/vkd3d-proton/tests/shaders/sm_advanced/cs_denorm_fp64_fp32_ftz.cs_6_2.denorm ftz.hlsl`
- **Purpose:** FTZ variant for FP64+FP32.
- **Key symbols/config:** Same body as `any`.
- **Dependencies/integration:** FTZ-only mode coverage.
- **Risks/study notes:** Distinguishing FP64 FTZ support may require device-specific expectations.

### `sources/gaming/vkd3d-proton/tests/shaders/sm_advanced/cs_denorm_fp64_fp32_preserve.cs_6_2.denorm preserve.hlsl`
- **Purpose:** Preserve variant for FP64+FP32.
- **Key symbols/config:** Same body as other variants.
- **Dependencies/integration:** Preserve mode end of trio.
- **Risks/study notes:** Needs subnormal-focused vectors for meaningful assertions.

### `sources/gaming/vkd3d-proton/tests/shaders/sm_advanced/cs_denorm_ftz.cs_6_2.denorm ftz.hlsl`
- **Purpose:** Minimal FTZ behavior check using single float doubling.
- **Key symbols/config:** Structured buffer input/output; one element per dispatch thread.
- **Dependencies/integration:** Simple sanity test for denorm mode in mainstream path.
- **Risks/study notes:** Too simple to localize failures deeply; mainly smoke test.

### `sources/gaming/vkd3d-proton/tests/shaders/sm_advanced/cs_denorm_preserve.cs_6_2.denorm preserve.hlsl`
- **Purpose:** Preserve counterpart of minimal denorm smoke test.
- **Key symbols/config:** Identical kernel; mode in filename.
- **Dependencies/integration:** Pairwise compare with FTZ version.
- **Risks/study notes:** As above, requires crafted subnormal inputs.

### `sources/gaming/vkd3d-proton/tests/shaders/sm_advanced/cs_derivative_1d.cs_6_6.hlsl`
- **Purpose:** Tests derivative/Lod behavior with intentionally remapped 1D-like thread ordering.
- **Key symbols/config:** Custom `coord` bit-twiddle mapping; `ddx_fine`, `ddy_fine`, `CalculateLevelOfDetailUnclamped`.
- **Dependencies/integration:** Compute-derivative semantics and quad formation assumptions.
- **Risks/study notes:** Any backend quad-lane remapping bug will show as `dx/dy/w` mismatches.

### `sources/gaming/vkd3d-proton/tests/shaders/sm_advanced/cs_derivative_2d_aligned.cs_6_6.hlsl`
- **Purpose:** Baseline aligned 2D derivative behavior.
- **Key symbols/config:** `numthreads(8,8,1)`; UV from dispatch coords; captures sample + derivatives + LOD.
- **Dependencies/integration:** Expected to produce clean 2D quads.
- **Risks/study notes:** Comment documents expected LOD regime (approx level 2).

### `sources/gaming/vkd3d-proton/tests/shaders/sm_advanced/cs_derivative_2d_unaligned.cs_6_6.hlsl`
- **Purpose:** Derivative behavior when group size (`8x9`) is unaligned; emulates coordinate rewrite.
- **Key symbols/config:** `rewrite_id` redistributes lanes; same derivative probes as aligned test.
- **Dependencies/integration:** Detects fallback to 1D derivative behavior under misalignment.
- **Risks/study notes:** Mapping complexity can obscure whether errors are in rewrite logic or backend quad logic.

### `sources/gaming/vkd3d-proton/tests/shaders/sm_advanced/cs_dynamic_texture_offset.cs_6_7.hlsl`
- **Purpose:** Verifies dynamic integer texture offsets in `SampleLevel`.
- **Key symbols/config:** `TestInput {uv,mip,offsets}` from structured buffer; per-thread sampled result.
- **Dependencies/integration:** SM6.7 dynamic-offset sampling path.
- **Risks/study notes:** Offset legality/clamping behavior depends on sampler/texture setup outside shader.

### `sources/gaming/vkd3d-proton/tests/shaders/sm_advanced/cs_integer_sampling.cs_6_7.hlsl`
- **Purpose:** Broad integer texture sampling matrix across signed/unsigned formats and samplers.
- **Key symbols/config:** Uses `ResourceDescriptorHeap` + `SamplerDescriptorHeap`; dynamic and static samplers; special-case `Texture2D<uint2>` for index 6.
- **Dependencies/integration:** Descriptor heap indexing, integer filtering semantics, border/wrap behavior.
- **Risks/study notes:** Many branches; host-side descriptor layout must exactly match shader assumptions (`7` textures, sampler indexing rules).

### `sources/gaming/vkd3d-proton/tests/shaders/sm_advanced/cs_multisample_uav.cs_6_7.hlsl`
- **Purpose:** Tests read/write of `RWTexture2DMS` and `RWTexture2DMSArray`, including per-sample indexed access.
- **Key symbols/config:** Writes to XOR-remapped coords, then barrier, then reads all samples; outputs packed `float4`.
- **Dependencies/integration:** SM6.7 multisample UAV API surface + `.sample[i]` syntax.
- **Risks/study notes:** Synchronization only within threadgroup; cross-group assumptions would be invalid.

### `sources/gaming/vkd3d-proton/tests/shaders/sm_advanced/cs_pack_s16_s8_clamp.cs_6_6.enable-16bit-types.hlsl`
- **Purpose:** Tests `pack_clamp_s8` from `int16_t4`.
- **Key symbols/config:** Single-lane dispatch; direct intrinsic call.
- **Dependencies/integration:** 16-bit type enablement + pack intrinsic lowering.
- **Risks/study notes:** Edge-value clamp behavior is the key validation axis.

### `sources/gaming/vkd3d-proton/tests/shaders/sm_advanced/cs_pack_s16_u8_clamp.cs_6_6.enable-16bit-types.hlsl`
- **Purpose:** Tests `pack_clamp_u8` from signed 16-bit input.
- **Key symbols/config:** Same structure as previous.
- **Dependencies/integration:** Unsigned clamp path.
- **Risks/study notes:** Negative input handling (clamp-to-zero) is critical.

### `sources/gaming/vkd3d-proton/tests/shaders/sm_advanced/cs_pack_s32_s8_clamp.cs_6_6.hlsl`
- **Purpose:** Tests `pack_clamp_s8` from `int4` (32-bit source).
- **Key symbols/config:** Same kernel pattern, wider source type.
- **Dependencies/integration:** Confirms 32-bit path semantics match 16-bit path.
- **Risks/study notes:** Overflow/clamp boundaries must be bit-exact.

### `sources/gaming/vkd3d-proton/tests/shaders/sm_advanced/cs_pack_s32_u8_clamp.cs_6_6.hlsl`
- **Purpose:** Tests `pack_clamp_u8` from `int4`.
- **Key symbols/config:** Minimal intrinsic harness.
- **Dependencies/integration:** Unsigned packing from signed input.
- **Risks/study notes:** Signed negatives and >255 values exercise clamp correctness.

### `sources/gaming/vkd3d-proton/tests/shaders/sm_advanced/cs_pack_u16_u8.cs_6_6.enable-16bit-types.hlsl`
- **Purpose:** Tests `pack_u8` for `uint16_t4`.
- **Key symbols/config:** One-call pack kernel.
- **Dependencies/integration:** 16-bit unsigned pack path.
- **Risks/study notes:** Non-clamping behavior means out-of-range high bits are truncation-sensitive.

### `sources/gaming/vkd3d-proton/tests/shaders/sm_advanced/cs_pack_u32_u8.cs_6_6.hlsl`
- **Purpose:** Tests `pack_u8` for `uint4`.
- **Key symbols/config:** Equivalent to u16 case with 32-bit inputs.
- **Dependencies/integration:** Baseline unsigned pack intrinsic support.
- **Risks/study notes:** Host vectors should include >255 values to detect truncation semantics.

### `sources/gaming/vkd3d-proton/tests/shaders/sm_advanced/cs_packed_dot2add.cs_6_4.enable-16bit-types.hlsl`
- **Purpose:** Validates packed dot intrinsics (`dot4add_u8packed`, `dot4add_i8packed`) and `dot2add` half path.
- **Key symbols/config:** Three entry points (`main_u8dot`, `main_i8dot`, `main`); helper bitcasts `ashalf2`/`asuint`.
- **Dependencies/integration:** SM6.4 packed-dot support + 16-bit conversion utilities.
- **Risks/study notes:** Multiple entry points require harness selecting correct symbol at compile/dispatch time.

### `sources/gaming/vkd3d-proton/tests/shaders/sm_advanced/cs_packed_i8dot.cs_6_4.hlsl`
- **Purpose:** Focused test of signed packed dot4add.
- **Key symbols/config:** Single `main` on `Inputs {a,b,acc}`.
- **Dependencies/integration:** Packed i8 dot hardware/compiler lowering.
- **Risks/study notes:** Signed interpretation of byte lanes is primary hazard.

### `sources/gaming/vkd3d-proton/tests/shaders/sm_advanced/cs_packed_u8dot.cs_6_4.hlsl`
- **Purpose:** Focused test of unsigned packed dot4add.
- **Key symbols/config:** Same structure as i8 variant.
- **Dependencies/integration:** Packed u8 path.
- **Risks/study notes:** Must avoid conflating with signed test expectations.

### `sources/gaming/vkd3d-proton/tests/shaders/sm_advanced/cs_quad_swap_2d_sm60.cs_6_0.hlsl`
- **Purpose:** Tests quad-read intrinsics in compute on SM6.0.
- **Key symbols/config:** `QuadReadAcrossX/Y/Diagonal` over loaded texel.
- **Dependencies/integration:** Early shader-model quad-op support.
- **Risks/study notes:** Quad topology assumptions can vary with dispatch geometry/device.

### `sources/gaming/vkd3d-proton/tests/shaders/sm_advanced/cs_quad_swap_2d_sm66.cs_6_6.hlsl`
- **Purpose:** Same quad swap test on SM6.6 for regression comparison.
- **Key symbols/config:** Body identical to SM6.0 variant.
- **Dependencies/integration:** Detects model-version-specific backend changes.
- **Risks/study notes:** Any delta vs SM6.0 should be treated as potential compiler/driver regression.

### `sources/gaming/vkd3d-proton/tests/shaders/sm_advanced/cs_quad_swap_2d_unaligned.cs_6_6.hlsl`
- **Purpose:** Quad read test with unaligned group size (`8x9`) to stress helper/quad mapping.
- **Key symbols/config:** Same quad reads, different `numthreads`.
- **Dependencies/integration:** Non-ideal group shape behavior.
- **Risks/study notes:** Results may differ by design from aligned tests; expectations must reflect that.

### `sources/gaming/vkd3d-proton/tests/shaders/sm_advanced/cs_quad_vote.cs_6_7.hlsl`
- **Purpose:** Tests `QuadAny/QuadAll` behavior in unconditional and branch-conditional paths.
- **Key symbols/config:** Input bitfields drive branch/discard-like behavior; outputs four flags per lane.
- **Dependencies/integration:** SM6.7 quad vote semantics.
- **Risks/study notes:** Branch-dependent invocation of quad ops can expose helper-lane corner cases.

### `sources/gaming/vkd3d-proton/tests/shaders/sm_advanced/cs_raw_gather_16.cs_6_7.enable-16bit-types.hlsl`
- **Purpose:** Tests `GatherRaw` and channel gathers on `Texture2D<uint16_t>`.
- **Key symbols/config:** Writes 5 gather results into byte-address UAV at fixed offsets.
- **Dependencies/integration:** SM6.7 raw gather + 16-bit typed path.
- **Risks/study notes:** Byte offsets are dense and type-sized; host decode must match 16-bit element packing.

### `sources/gaming/vkd3d-proton/tests/shaders/sm_advanced/cs_raw_gather_32.cs_6_7.hlsl`
- **Purpose:** 32-bit counterpart to raw gather tests.
- **Key symbols/config:** `Texture2D<uint>`; stores `uint4` blocks at 16-byte steps.
- **Dependencies/integration:** Validates raw vs channel-specific gathers for 32-bit integer textures.
- **Risks/study notes:** Channel gather expectations depend on texture format swizzle setup.

### `sources/gaming/vkd3d-proton/tests/shaders/sm_advanced/cs_raw_gather_64.cs_6_7.hlsl`
- **Purpose:** Verifies legal gather surface for 64-bit texture data.
- **Key symbols/config:** Uses only `GatherRaw`; comments state channel gathers are illegal for 64-bit.
- **Dependencies/integration:** Frontend legality + backend support checks.
- **Risks/study notes:** Any attempt to compile channel gathers here should fail by design.

### `sources/gaming/vkd3d-proton/tests/shaders/sm_advanced/cs_sample_cmp_level.cs_6_7.hlsl`
- **Purpose:** Tests `SampleCmpLevel` with varying compare reference and mip.
- **Key symbols/config:** Per-pixel `ref_value` from x, `mip` from y; writes to `RWTexture2D<float>`.
- **Dependencies/integration:** Comparison sampler path with explicit level parameter.
- **Risks/study notes:** Interpretation of mip parameter and compare precision can differ subtly across implementations.

### `sources/gaming/vkd3d-proton/tests/shaders/sm_advanced/cs_unpack_s8_s16.cs_6_6.enable-16bit-types.hlsl`
- **Purpose:** Tests `unpack_s8s16` into `int16_t4`.
- **Key symbols/config:** One intrinsic call per dispatch.
- **Dependencies/integration:** 16-bit output type support.
- **Risks/study notes:** Sign extension correctness per byte lane is key.

### `sources/gaming/vkd3d-proton/tests/shaders/sm_advanced/cs_unpack_s8_s32.cs_6_6.hlsl`
- **Purpose:** Intended signed unpack to 32-bit lanes.
- **Key symbols/config:** Calls `unpack_s8s16` but writes to `int4`.
- **Dependencies/integration:** Tests implicit widening/overload behavior.
- **Risks/study notes:** Name suggests `s32`; intrinsic call name suggests `s16`, so this is worth explicit expectation review.

### `sources/gaming/vkd3d-proton/tests/shaders/sm_advanced/cs_unpack_u8_u16.cs_6_6.enable-16bit-types.hlsl`
- **Purpose:** Tests `unpack_u8u16`.
- **Key symbols/config:** `uint -> uint16_t4`.
- **Dependencies/integration:** 16-bit unpack unsigned path.
- **Risks/study notes:** Zero-extension per lane must be verified.

### `sources/gaming/vkd3d-proton/tests/shaders/sm_advanced/cs_unpack_u8_u32.cs_6_6.hlsl`
- **Purpose:** Tests `unpack_u8u32`.
- **Key symbols/config:** `uint -> uint4`.
- **Dependencies/integration:** 32-bit unpack unsigned path.
- **Risks/study notes:** Straightforward sanity anchor for unpack family.

### `sources/gaming/vkd3d-proton/tests/shaders/sm_advanced/cs_wave_match.cs_6_5.hlsl`
- **Purpose:** Validates `WaveMatch` bitmask output.
- **Key symbols/config:** 16-thread group; writes `.x` component of match mask per lane.
- **Dependencies/integration:** SM6.5 wave op support.
- **Risks/study notes:** Wave size affects interpretation; harness should control/record lane count.

### `sources/gaming/vkd3d-proton/tests/shaders/sm_advanced/cs_wave_multi_prefix.cs_6_5.hlsl`
- **Purpose:** Tests multi-prefix wave operations across sum/product/countbits/bitwise ops.
- **Key symbols/config:** `mask` sourced from `RO`; writes six result blocks with fixed strides.
- **Dependencies/integration:** SM6.5 advanced wave multi-prefix intrinsics.
- **Risks/study notes:** Uses only `mask.x`; other mask lanes are zero by design.

### `sources/gaming/vkd3d-proton/tests/shaders/sm_advanced/cs_wave_size_range_16.cs_6_8.hlsl`
- **Purpose:** Tests fixed wave size attribute in SM6.8.
- **Key symbols/config:** `[WaveSize(16)]`, `WavePrefixSum`, and reporting `WaveGetLaneCount`.
- **Dependencies/integration:** Compiler/runtime honoring wave-size contract.
- **Risks/study notes:** Device may reject unsupported size; host must handle capability gating.

### `sources/gaming/vkd3d-proton/tests/shaders/sm_advanced/cs_wave_size_range_16_32.cs_6_8.hlsl`
- **Purpose:** Tests wave-size range attribute.
- **Key symbols/config:** `[WaveSize(16,32)]`.
- **Dependencies/integration:** Range selection policy validation.
- **Risks/study notes:** Result variability is expected within allowed range.

### `sources/gaming/vkd3d-proton/tests/shaders/sm_advanced/cs_wave_size_range_32.cs_6_8.hlsl`
- **Purpose:** Fixed wave size 32 test.
- **Key symbols/config:** `[WaveSize(32)]`.
- **Dependencies/integration:** Same harness as other range tests.
- **Risks/study notes:** Prefix results implicitly depend on wave partitioning.

### `sources/gaming/vkd3d-proton/tests/shaders/sm_advanced/cs_wave_size_range_64.cs_6_8.hlsl`
- **Purpose:** Fixed wave size 64 test.
- **Key symbols/config:** `[WaveSize(64)]`.
- **Dependencies/integration:** Large-wave path validation.
- **Risks/study notes:** On unsupported hardware this may fail compile/dispatch.

### `sources/gaming/vkd3d-proton/tests/shaders/sm_advanced/cs_wave_size_range_64_128.cs_6_8.hlsl`
- **Purpose:** Range test favoring large waves.
- **Key symbols/config:** `[WaveSize(64,128)]`.
- **Dependencies/integration:** Upper-end wave-size negotiation.
- **Risks/study notes:** `numthreads(128,1,1)` interacts directly with range ceiling.

### `sources/gaming/vkd3d-proton/tests/shaders/sm_advanced/cs_wave_size_range_8_16.cs_6_8.hlsl`
- **Purpose:** Small-wave range test.
- **Key symbols/config:** `[WaveSize(8,16)]`.
- **Dependencies/integration:** Low-width wave behavior.
- **Risks/study notes:** Prefix sums are especially sensitive to lane count changes here.

### `sources/gaming/vkd3d-proton/tests/shaders/sm_advanced/cs_wave_size_range_prefer_16.cs_6_8.hlsl`
- **Purpose:** Tests preferred-wave-size hint variant.
- **Key symbols/config:** `[WaveSize(4,128,16)]` (min,max,preferred).
- **Dependencies/integration:** Preference hint honoring in scheduler/compiler.
- **Risks/study notes:** Preferred size is not absolute; lane count output is required for validation.

### `sources/gaming/vkd3d-proton/tests/shaders/sm_advanced/cs_wave_size_range_prefer_32.cs_6_8.hlsl`
- **Purpose:** Preferred wave size 32 variant.
- **Key symbols/config:** `[WaveSize(4,128,32)]`.
- **Dependencies/integration:** Same as above.
- **Risks/study notes:** Compare against `prefer_16/64` to detect heuristic ignoring.

### `sources/gaming/vkd3d-proton/tests/shaders/sm_advanced/cs_wave_size_range_prefer_64.cs_6_8.hlsl`
- **Purpose:** Preferred wave size 64 variant.
- **Key symbols/config:** `[WaveSize(4,128,64)]`.
- **Dependencies/integration:** Preference mechanism stress at higher width.
- **Risks/study notes:** Hardware with natural wave32 may still choose 32.

### `sources/gaming/vkd3d-proton/tests/shaders/sm_advanced/cs_wave_size_wave16.cs_6_6.hlsl`
- **Purpose:** SM6.6 fixed wave16 test.
- **Key symbols/config:** `[WaveSize(16)]` with same `run()` helper.
- **Dependencies/integration:** Pre-SM6.8 fixed-size attribute behavior.
- **Risks/study notes:** Useful baseline against SM6.8 range variants.

### `sources/gaming/vkd3d-proton/tests/shaders/sm_advanced/cs_wave_size_wave32.cs_6_6.hlsl`
- **Purpose:** SM6.6 fixed wave32 test.
- **Key symbols/config:** `[WaveSize(32)]`.
- **Dependencies/integration:** Wave-size fixed selection.
- **Risks/study notes:** Compare output lane counts for runtime compliance.

### `sources/gaming/vkd3d-proton/tests/shaders/sm_advanced/cs_wave_size_wave64.cs_6_6.hlsl`
- **Purpose:** SM6.6 fixed wave64 test.
- **Key symbols/config:** `[WaveSize(64)]`.
- **Dependencies/integration:** Large-wave fixed contract path.
- **Risks/study notes:** Capability-gated.

### `sources/gaming/vkd3d-proton/tests/shaders/sm_advanced/cs_wmma_alloca.cs_6_6.hlsl`
- **Purpose:** Stress-tests WMMA matrix objects in arrays/loops with varied indexing.
- **Key symbols/config:** Includes `wmma_ags.h`; `WMMA_Matrix as/bs/cs/ds[2]`; multiple `WMMA_Load`, `MatMulAcc`, `Store`.
- **Dependencies/integration:** AGS magic WMMA protocol + wave32 requirement.
- **Risks/study notes:** Tests static/dynamic indexing patterns that can break register allocation/liveness.

### `sources/gaming/vkd3d-proton/tests/shaders/sm_advanced/cs_wmma_copy_transpose_fp16.cs_6_6.hlsl`
- **Purpose:** Exercises WMMA type conversion, transpose flags, mixed-format store/reload.
- **Key symbols/config:** Converts `TypeC(F16)` -> `TypeA/B/C32/B8`; then stores FP32 and FP8 segments.
- **Dependencies/integration:** `WMMA_Convert` behavior across matrix roles/layout flags.
- **Risks/study notes:** Comments note surprising transpose semantics; cross-vendor behavior may diverge.

### `sources/gaming/vkd3d-proton/tests/shaders/sm_advanced/cs_wmma_element_wise.cs_6_6.hlsl`
- **Purpose:** Validates WMMA element-wise ops (`Add/Sub/Mul/Div/Times`) for F32 and F16 paths.
- **Key symbols/config:** Uses `WMMA_ElementWiseOp`; converts F16 results back to F32 for unified output.
- **Dependencies/integration:** WMMA non-matmul opcodes from `wmma_ags.h`.
- **Risks/study notes:** FP8 explicitly avoided due to noted instability; result comparison should account for F16 roundtrip.

### `sources/gaming/vkd3d-proton/tests/shaders/sm_advanced/cs_wmma_extract_insert.cs_6_6.hlsl`
- **Purpose:** Tests element extraction/fill on tightly packed FP8 WMMA matrices.
- **Key symbols/config:** Iterates `WMMA_MatrixLength`, `WMMA_MatrixElementExtract`, modifies then `MatrixElementFill`.
- **Dependencies/integration:** WMMA element-addressing logic.
- **Risks/study notes:** Tight packing and per-thread output offseting are easy to mis-index.

### `sources/gaming/vkd3d-proton/tests/shaders/sm_advanced/cs_wmma_f32_16x16x16_f16_quant_f16.cs_6_6.hlsl`
- **Purpose:** F16xF16->F32 matmul accumulate, then quantize accumulator to F16.
- **Key symbols/config:** `WMMA_F32_16X16X16_F16`; load A/B/C then `Convert` to `TypeC16`.
- **Dependencies/integration:** Core WMMA matmul + conversion pipeline.
- **Risks/study notes:** Quantization precision loss is expected; compare against reference with tolerance or bit-exact conversion rules.

### `sources/gaming/vkd3d-proton/tests/shaders/sm_advanced/cs_wmma_f32_16x16x16_f16_quant_f16_at.cs_6_6.hlsl`
- **Purpose:** Same as prior, with A matrix transpose flag set.
- **Key symbols/config:** `TypeA ... transposed=true`.
- **Dependencies/integration:** Layout flag handling for A operand.
- **Risks/study notes:** Output differences should map to transpose semantics, not random drift.

### `sources/gaming/vkd3d-proton/tests/shaders/sm_advanced/cs_wmma_f32_16x16x16_f16_quant_f16_bt.cs_6_6.hlsl`
- **Purpose:** Same base test with B transposed.
- **Key symbols/config:** `TypeB ... transposed=true`.
- **Dependencies/integration:** B-layout handling.
- **Risks/study notes:** Distinguish operand-layout bugs from conversion bugs.

### `sources/gaming/vkd3d-proton/tests/shaders/sm_advanced/cs_wmma_f32_16x16x16_f16_quant_f16_ct.cs_6_6.hlsl`
- **Purpose:** Same base test with C accumulator type marked transposed.
- **Key symbols/config:** `TypeC ... transposed=true`.
- **Dependencies/integration:** Accumulator layout handling.
- **Risks/study notes:** Can expose store/load interpretation mismatches for C tiles.

### `sources/gaming/vkd3d-proton/tests/shaders/sm_advanced/cs_wmma_f32_16x16x16_f16_quant_f16_ot.cs_6_6.hlsl`
- **Purpose:** Same base test with output quantized type transposed.
- **Key symbols/config:** `TypeC16 ... transposed=true`.
- **Dependencies/integration:** Conversion output layout semantics.
- **Risks/study notes:** Host-side decode must honor output tile layout.

### `sources/gaming/vkd3d-proton/tests/shaders/sm_advanced/cs_wmma_f32_16x16x16_f16_quant_fp8.cs_6_0.hlsl`
- **Purpose:** Quantizes F32 accumulator to FP8 using saturating convert; SM6.0 variant.
- **Key symbols/config:** Uses `WMMA_ConvertSaturate` to `TypeC8`.
- **Dependencies/integration:** Saturating FP8 conversion path.
- **Risks/study notes:** Saturation behavior near extremes is primary assertion target.

### `sources/gaming/vkd3d-proton/tests/shaders/sm_advanced/cs_wmma_f32_16x16x16_f16_quant_fp8.cs_6_6.hlsl`
- **Purpose:** Similar FP8 quantization on SM6.6/wave32, but non-saturating `Convert`.
- **Key symbols/config:** `[WaveSize(32)]`; `WMMA_Convert` instead of saturate.
- **Dependencies/integration:** Non-saturating FP8 conversion semantics.
- **Risks/study notes:** Compare carefully against SM6.0 saturating variant; expectations differ intentionally.

### `sources/gaming/vkd3d-proton/tests/shaders/sm_advanced/cs_wmma_f32_16x16x16_fp8.cs_6_6.hlsl`
- **Purpose:** Native FP8 A/B matmul accumulating into F32.
- **Key symbols/config:** `WMMA_F32_16X16X16_FP8_FP8`; input strides reflect FP8 density.
- **Dependencies/integration:** FP8 tensor-core-like path coverage.
- **Risks/study notes:** FP8 encoding/rounding can be backend-specific; ensure same encoding assumptions end-to-end.

### `sources/gaming/vkd3d-proton/tests/shaders/sm_advanced/cs_wmma_f32_16x16x16_fp8_quant_f16.cs_6_6.hlsl`
- **Purpose:** FP8 matmul then F32->F16 quantization.
- **Key symbols/config:** Non-transposed types, compact FP8 loads.
- **Dependencies/integration:** Mixed FP8 compute + F16 output conversion.
- **Risks/study notes:** Two precision transitions (FP8 input, FP16 output) compound error.

### `sources/gaming/vkd3d-proton/tests/shaders/sm_advanced/cs_wmma_f32_16x16x16_fp8_quant_f16_strided.cs_6_6.hlsl`
- **Purpose:** Same as previous, but strided memory layout for A/B/C.
- **Key symbols/config:** Larger offsets/strides (`32/32/64`) vs compact version.
- **Dependencies/integration:** Stride handling in WMMA load/store protocol.
- **Risks/study notes:** Misinterpreting stride units (bytes vs logical) is a common failure mode.

### `sources/gaming/vkd3d-proton/tests/shaders/sm_advanced/cs_wmma_f32_16x16x16_fp8_quant_f16_strided_transpose.cs_6_6.hlsl`
- **Purpose:** Strided FP8 test with transpose flags enabled for all types.
- **Key symbols/config:** `TypeA/B/C/C16` all `transposed=true`.
- **Dependencies/integration:** Combined stress of stride + layout transforms.
- **Risks/study notes:** Highest combinational complexity among FP8 quant tests.

### `sources/gaming/vkd3d-proton/tests/shaders/sm_advanced/cs_wmma_f32_16x16x16_fp8_quant_f32.cs_6_6.hlsl`
- **Purpose:** FP8 matmul baseline storing F32 accumulator directly.
- **Key symbols/config:** No post-matmul conversion.
- **Dependencies/integration:** Reference-like control for quantized variants.
- **Risks/study notes:** Useful to isolate conversion bugs from matmul bugs.

### `sources/gaming/vkd3d-proton/tests/shaders/sm_advanced/cs_wmma_fp16_fp8_conversions.cs_6_6.hlsl`
- **Purpose:** Tests sign-sensitive FP16->FP8 matrix conversion by filling positive/negative patterns.
- **Key symbols/config:** `WMMA_MatrixFill` with `gid` and sign-bit variant; extract element `0`.
- **Dependencies/integration:** FP8 encoding of signed values via `WMMA_Convert`.
- **Risks/study notes:** Writes only from `thr==0`; harness must dispatch multiple groups to cover `gid` range.

### `sources/gaming/vkd3d-proton/tests/shaders/sm_advanced/cs_wmma_fp32_fp8_conversions.cs_6_6.hlsl`
- **Purpose:** Tests FP32->FP8 saturating conversion across generated signed half-derived values.
- **Key symbols/config:** Uses `f16tof32` source expansion then `WMMA_ConvertSaturate`.
- **Dependencies/integration:** Saturation and special-value handling in FP32-to-FP8 path.
- **Risks/study notes:** Using half-derived FP32 narrows input domain; good for deterministic stepping.

### `sources/gaming/vkd3d-proton/tests/shaders/sm_advanced/cs_wmma_fp32_fp8_special_conversions.cs_6_6.hlsl`
- **Purpose:** Compares non-saturating vs saturating FP32->FP8 conversion on explicit input buffer values.
- **Key symbols/config:** `Inputs[gid]` -> fill matrix -> `Convert` and `ConvertSaturate`; store both extracts.
- **Dependencies/integration:** Special-case behavior (NaN/Inf/extremes if provided by host).
- **Risks/study notes:** Actual edge coverage depends entirely on supplied `Inputs`.

### `sources/gaming/vkd3d-proton/tests/shaders/sm_advanced/cs_wmma_fp8_fp32_conversions.cs_6_6.hlsl`
- **Purpose:** Tests FP8->FP16->LDS->FP16C->FP32 conversion chain.
- **Key symbols/config:** `WMMA_StoreLDS` / `LoadLDS` with barrier in between.
- **Dependencies/integration:** LDS WMMA path + cross-type conversion compatibility.
- **Risks/study notes:** Confirms both data conversion and LDS layout assumptions simultaneously.

### `sources/gaming/vkd3d-proton/tests/shaders/sm_advanced/cs_wmma_layout_assumptions.cs_6_6.hlsl`
- **Purpose:** Probes WMMA matrix length/layout assumptions and element-wise mutation behavior.
- **Key symbols/config:** Reads `len_b`, `len`, iterates `MatrixElementExtract/Fill`, stores `len_b` as capability marker.
- **Dependencies/integration:** WMMA metadata correctness plus per-element addressing.
- **Risks/study notes:** Comment flags RDNA3 divergence possibility; this test may intentionally detect architecture-specific layout changes.

### `sources/gaming/vkd3d-proton/tests/shaders/sm_advanced/cs_wmma_lds_layout.cs_6_6.hlsl`
- **Purpose:** Validates WMMA LDS store layout for F32 accumulator and FP8 A-type.
- **Key symbols/config:** Zeroes shared `LDS`, stores matrices with offset/stride, dumps raw LDS words to `Outputs`.
- **Dependencies/integration:** `wmma_ags.h` internal `groupshared LDS[512]` contract.
- **Risks/study notes:** Offsets/strides are in u32 units (explicitly documented); misinterpretation causes false failures.

### `sources/gaming/vkd3d-proton/tests/shaders/sm_advanced/cs_wmma_lds_transpose.cs_6_6.hlsl`
- **Purpose:** Tests transpose reinterpretation through LDS roundtrip before matmul.
- **Key symbols/config:** Load A16 -> store LDS -> load as A16T and B16 -> matmul -> store F32.
- **Dependencies/integration:** Cross-role reuse of same LDS payload under different WMMA types.
- **Risks/study notes:** Strongly dependent on agreed-internal tile layouts.

### `sources/gaming/vkd3d-proton/tests/shaders/sm_advanced/cs_wmma_matrix_length.cs_6_6.hlsl`
- **Purpose:** Enumerates `WMMA_MatrixLength` across types/layout flags (10 cases).
- **Key symbols/config:** Types A/B/C and FP8 variants, transposed/non-transposed; stored sequentially.
- **Dependencies/integration:** Metadata query opcode validation.
- **Risks/study notes:** Good low-noise diagnostic for capability mismatches before deeper WMMA tests.

### `sources/gaming/vkd3d-proton/tests/shaders/sm_advanced/cs_wmma_multi_matmul.cs_6_6.hlsl`
- **Purpose:** Composes two WMMA matmuls to emulate `X * Y * Z`.
- **Key symbols/config:** Intermediate `yz32` (F32), saturates to FP8 B, then second matmul, final saturating convert to FP8 C.
- **Dependencies/integration:** Chained WMMA ops + repeated conversion cycles.
- **Risks/study notes:** Precision/saturation in intermediate step can dominate final error profile.

### `sources/gaming/vkd3d-proton/tests/shaders/sm_advanced/cs_wmma_special_conversions.cs_6_6.hlsl`
- **Purpose:** Tests conversion from FP8 B-type matrix to F32 accumulator type.
- **Key symbols/config:** Single load-convert-store flow.
- **Dependencies/integration:** Cross matrix-role conversion correctness.
- **Risks/study notes:** Layout/type-role interactions are subtle; good focused regression target.

### `sources/gaming/vkd3d-proton/tests/shaders/sm_advanced/helper_lane_only_wave_ops.ps_6_0.hlsl`
- **Purpose:** Examines helper-lane participation in wave/quad ops under discard/control flow.
- **Key symbols/config:** Uses `discard`, `WaveActiveAllTrue`, `WaveReadLaneFirst`, and quad reads.
- **Dependencies/integration:** Pixel shader helper-lane semantics in SM6.0.
- **Risks/study notes:** Behavior around helper-only paths is intentionally ambiguous (“Big question” comment).

### `sources/gaming/vkd3d-proton/tests/shaders/sm_advanced/helper_lane_only_wave_ops_sm67.ps_6_7.hlsl`
- **Purpose:** Same helper-lane test with `[WaveOpsIncludeHelperLanes]`.
- **Key symbols/config:** Adds `WaveActiveCountBits(true)` and attribute on `main`.
- **Dependencies/integration:** SM6.7 helper-lane inclusion control.
- **Risks/study notes:** Direct comparison with SM6.0 file isolates effect of helper-lane inclusion attribute.

### `sources/gaming/vkd3d-proton/tests/shaders/sm_advanced/ps_barycentrics.ps_6_1.hlsl`
- **Purpose:** Validates perspective and noperspective barycentric interpolation and attribute reconstruction.
- **Key symbols/config:** `SV_Barycentrics` and `SV_Barycentrics1`; `GetAttributeAtVertex`; error outputs in `res.xy`, sums in `res.w`.
- **Dependencies/integration:** PS barycentric system-value support (SM6.1+).
- **Risks/study notes:** Uses scaled absolute errors, so thresholds matter in host validation.

### `sources/gaming/vkd3d-proton/tests/shaders/sm_advanced/ps_discard_atomic_loop.ps_6_6.hlsl`
- **Purpose:** Stress test combining helper-lane quad reads, discard, and atomics in PS.
- **Key symbols/config:** `build_alpha_shuffle`, staged masks (`mask0/1/2`), `InterlockedAdd` with `last_value` feedback.
- **Dependencies/integration:** Descriptor heap resource indexing + PS atomics + helper semantics.
- **Risks/study notes:** Multiple discard points make control flow highly data-dependent; race expectations must be defined.

### `sources/gaming/vkd3d-proton/tests/shaders/sm_advanced/ps_fp16_native.ps_6_2.enable-16bit-types.hlsl`
- **Purpose:** Pixel test for native 16-bit arithmetic/storage behavior.
- **Key symbols/config:** `min16float` IO, computes sum/diff into UAV, returns scaled varying.
- **Dependencies/integration:** Requires `-enable-16bit-types`; paired with nonnative variant.
- **Risks/study notes:** `min16float` can still map differently per backend; compare with explicit tolerances.

### `sources/gaming/vkd3d-proton/tests/shaders/sm_advanced/ps_fp16_nonnative.ps_6_2.hlsl`
- **Purpose:** Same shader body without native-16bit compile flag.
- **Key symbols/config:** Identical code to native version.
- **Dependencies/integration:** Distinguishes true-native vs emulated/min-precision handling.
- **Risks/study notes:** Any output drift vs native variant is signal for precision mode differences.

### `sources/gaming/vkd3d-proton/tests/shaders/sm_advanced/ps_helper_lane_wave_ops_disabled.ps_6_7.hlsl`
- **Purpose:** Measures wave/quad/helper behavior without helper-lane inclusion attribute.
- **Key symbols/config:** Encodes many wave metrics into packed uint return; custom `QuadAny_war`/`QuadAll_war`.
- **Dependencies/integration:** SM6.7 wave intrinsics under discard-heavy control flow.
- **Risks/study notes:** Comments note AMD-specific breakage for native QuadAny/All in this shader; workaround is intentional.

### `sources/gaming/vkd3d-proton/tests/shaders/sm_advanced/ps_helper_lane_wave_ops_enabled.ps_6_7.hlsl`
- **Purpose:** Same as disabled version, but with `[WaveOpsIncludeHelperLanes]`.
- **Key symbols/config:** Attribute applied on `main`; otherwise identical logic.
- **Dependencies/integration:** A/B comparison for helper-lane inclusion policy.
- **Risks/study notes:** Bitfield deltas should be attributable to helper participation, not algorithm changes.

### `sources/gaming/vkd3d-proton/tests/shaders/sm_advanced/ps_sample_cmp_grad_bias.ps_6_8.hlsl`
- **Purpose:** Tests `SampleCmpBias`, `SampleCmpGrad`, and LOD calculation consistency.
- **Key symbols/config:** CBuffer args (`grad`, `bias`, `min_lod`, `dref`); returns 4-channel diagnostic output.
- **Dependencies/integration:** SM6.8 comparison sampling with explicit grad/bias/min-lod overloads.
- **Risks/study notes:** Precision and clamping rules for LOD can vary subtly; interpret with expected API semantics.

### `sources/gaming/vkd3d-proton/tests/shaders/sm_advanced/vs_barycentrics.vs_6_0.hlsl`
- **Purpose:** Vertex stage feeder for barycentrics PS test.
- **Key symbols/config:** Emits `attr0` nointerp, `attr1` perspective, `attr2` noperspective; custom projected position.
- **Dependencies/integration:** Paired with `ps_barycentrics`.
- **Risks/study notes:** Position math (`pos.xy * pos.z`) intentionally affects interpolation behavior.

### `sources/gaming/vkd3d-proton/tests/shaders/sm_advanced/vs_draw_args.vs_6_8.hlsl`
- **Purpose:** Verifies draw argument system values (`SV_StartVertexLocation`, `SV_StartInstanceLocation`) against expected buffer data.
- **Key symbols/config:** `DrawInfo` struct, cbuffer-selected `draw_id`, packed match mask and `InterlockedOr`.
- **Dependencies/integration:** SM6.8 draw-system-value plumbing.
- **Risks/study notes:** Bit shift by `(vertex_id + instance_id * vertex_count)` assumes bounded range fitting uint mask.

### `sources/gaming/vkd3d-proton/tests/shaders/sm_advanced/vs_fp16_native.vs_6_2.enable-16bit-types.hlsl`
- **Purpose:** Full-screen triangle VS providing `min16float2` varying for fp16 PS tests (native mode).
- **Key symbols/config:** 3-vertex hardcoded positions; normalized varying from position.
- **Dependencies/integration:** Paired with `ps_fp16_native`.
- **Risks/study notes:** Simple geometry, but interpolation precision through pipeline is under test.

### `sources/gaming/vkd3d-proton/tests/shaders/sm_advanced/vs_fp16_nonnative.vs_6_2.hlsl`
- **Purpose:** Same VS body as native variant, non-native compile mode.
- **Key symbols/config:** Identical logic.
- **Dependencies/integration:** Provides controlled VS input for PS mode comparison.
- **Risks/study notes:** Any differences should come from precision mode, not VS math.

### `sources/gaming/vkd3d-proton/tests/shaders/sm_advanced/vs_helper_lane_wave_ops.vs_6_0.hlsl`
- **Purpose:** Minimal full-screen triangle VS used by helper-lane PS tests.
- **Key symbols/config:** Hardcoded positions by `SV_VertexID`.
- **Dependencies/integration:** Feeds both enabled/disabled helper-lane PS variants.
- **Risks/study notes:** No dynamic behavior; acts as stable harness component.

### `sources/gaming/vkd3d-proton/tests/shaders/sm_advanced/vs_instance_input_nonuniform_workarounds.vs_6_0.hlsl`
- **Purpose:** Tests non-uniform instance-indexed CBV access and wave-uniform optimization path.
- **Key symbols/config:** `Bufs[]` descriptor array, `Indices` indirection, `WaveReadLaneFirst` + `WaveActiveAllTrue` fast path.
- **Dependencies/integration:** Descriptor indexing correctness for CBVs under nonuniform access.
- **Risks/study notes:** Comment notes AMD driver auto-promotion behavior; portability-sensitive area.

### `sources/gaming/vkd3d-proton/tests/shaders/sm_advanced/vs_sample_cmp_grad_bias.vs_6_8.hlsl`
- **Purpose:** VS generating positions and UVs for `ps_sample_cmp_grad_bias`.
- **Key symbols/config:** Derives `coord` from `SV_VertexID`; maps to clip space.
- **Dependencies/integration:** Simple test pattern generator for sample-compare PS.
- **Risks/study notes:** Coordinate generation is intentionally minimal; any sampling anomalies likely in PS/sampler path.

### `sources/gaming/vkd3d-proton/tests/shaders/sm_advanced/wmma_ags.h`
- **Purpose:** Core helper library implementing AGS “magic” protocol wrappers for WMMA and float8 conversion operations.
- **Key symbols/config:** Opcode enums/constants; `AGSMagic`; `WMMA_Type`, `WMMA_Matrix`; full API (`Load/Store`, `LoadLDS/StoreLDS`, `MatMulAcc`, `Convert`, `ConvertSaturate`, `MatrixLength`, `ElementExtract/Fill`, `ElementWiseOp`, FP8/BF8 conversions).
- **Dependencies/integration:** Requires `RWByteAddressBuffer MAGIC` bound in all including shaders; many tests in this group directly include and depend on its ABI/layout assumptions.
- **Risks/study notes:** This is the highest-risk integration point: protocol is opcode/phase/immediate-bitfield driven, stride/offset unit conventions differ across paths, and `groupshared LDS[512]` behavior is coupled to wrapper expectations. Any change here can invalidate most WMMA/FP8 tests simultaneously.


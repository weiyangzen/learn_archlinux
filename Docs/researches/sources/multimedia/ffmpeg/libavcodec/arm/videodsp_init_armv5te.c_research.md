# Research: sources/multimedia/ffmpeg/libavcodec/arm/videodsp_init_armv5te.c

Source group: `group-023421-0f0ddd1f8ffd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/ffmpeg/libavcodec/arm/vc1dsp_neon.S`
- **Purpose:** ARM NEON implementation of VC-1 hot paths: inverse transforms (4x4/8x4/4x8/8x8 + DC-only), motion compensation (mspel put paths), loop deblocking filters (4/8/16), pixel copy, and unescape-buffer helper.
- **Important symbols/config:** `transpose16`, `vc1_inv_trans_*_helper`, `mspel_constants`, `mspel_filter`, `mspel_filter.16`, macro-generated `ff_put_vc1_mspel_mcXY_neon` family, loop-filter functions `ff_vc1_{v,h}_loop_filter{4,8,16}_neon`, `ff_vc1_unescape_buffer_helper_neon`.
- **Dependencies:** `libavutil/arm/asm.S`, `neon.S`, `config.h`; assumes FFmpeg ARM asm macro environment and architecture feature guards from build system.
- **Integration role:** Provides codec-specific acceleration hooks consumed by VC-1 DSP/context init code elsewhere; most functions match DSP callback signatures (`dest/stride/block`, `dst/src/stride/rnd`, etc.).
- **Risks:** Very high register/ordering sensitivity; mixed A/T syntax paths; explicit overflow workarounds (`vhadd`/`vhsub`, half-value strategy) indicate known numerical edge cases; stack realignment in HV mspel path must remain ABI-safe.
- **Study notes:** Track the two-pass transform pattern (row/column via transpose), then map macro expansions to generated symbols. Validate rounding/shift constants against C reference loops first, then check saturation points (`vqmovun`, `vqshrun`).

## `sources/multimedia/ffmpeg/libavcodec/arm/videodsp_arm.h`
- **Purpose:** ARM private header for VideoDSP init declarations.
- **Important symbols/config:** `ff_videodsp_init_armv5te(VideoDSPContext*, int bpc)`.
- **Dependencies:** `avcodec.h`, `videodsp.h`.
- **Integration role:** Bridge between generic ARM init and ARMv5TE specialization unit.
- **Risks:** Minimal; API/ABI drift if function signatures change.
- **Study notes:** Use as the declaration anchor when tracing `VideoDSPContext` function-pointer population.

## `sources/multimedia/ffmpeg/libavcodec/arm/videodsp_armv5te.S`
- **Purpose:** ARMv5TE assembly for generic video DSP prefetch helper.
- **Important symbols/config:** `ff_prefetch_arm(mem, stride, h)` loop with `pld`.
- **Dependencies:** `config.h`, `libavutil/arm/asm.S`.
- **Integration role:** Backend implementation assigned to `ctx->prefetch` on ARMv5TE.
- **Risks:** `pld` behavior is microarchitecture-dependent (hint only, can be neutral/negative on some cores).
- **Study notes:** Straight-line routine; main value is matching the expected calling convention and loop count semantics.

## `sources/multimedia/ffmpeg/libavcodec/arm/videodsp_init_arm.c`
- **Purpose:** Runtime dispatcher for ARM VideoDSP init.
- **Important symbols/config:** `ff_videodsp_init_arm`, `av_get_cpu_flags()`, `have_armv5te`.
- **Dependencies:** ARM CPU feature helpers from `libavutil/arm/cpu.h`.
- **Integration role:** First-stage arch dispatch from generic codec init into ARMv5TE-specific setup.
- **Risks:** If CPU flag detection is wrong, function pointers remain generic or select unsupported paths.
- **Study notes:** Small but important control point for all ARM VideoDSP acceleration.

## `sources/multimedia/ffmpeg/libavcodec/arm/videodsp_init_armv5te.c`
- **Purpose:** ARMv5TE-specific population of `VideoDSPContext`.
- **Important symbols/config:** `HAVE_ARMV5TE_EXTERNAL`; assigns `ctx->prefetch = ff_prefetch_arm`.
- **Dependencies:** `videodsp_armv5te.S` symbol; build-time feature macro.
- **Integration role:** Leaf initializer called by `ff_videodsp_init_arm`.
- **Risks:** `bpc` is unused here; future bit-depth-specific behavior would require extension.
- **Study notes:** Confirms prefetch is the only ARMv5TE specialization in this slice.

## `sources/multimedia/ffmpeg/libavcodec/arm/vorbisdsp_init_arm.c`
- **Purpose:** Runtime NEON dispatch for Vorbis DSP.
- **Important symbols/config:** assigns `c->vorbis_inverse_coupling = ff_vorbis_inverse_coupling_neon` when `have_neon`.
- **Dependencies:** `libavutil/cpu.h` + `libavutil/arm/cpu.h`.
- **Integration role:** Connects Vorbis decode pipeline to NEON coupling kernel.
- **Risks:** If NEON unavailable/misdetected, falls back to non-NEON path.
- **Study notes:** Single-function dispatch; easy entry point to trace Vorbis ARM acceleration.

## `sources/multimedia/ffmpeg/libavcodec/arm/vorbisdsp_neon.S`
- **Purpose:** NEON implementation of Vorbis inverse coupling on `float` vectors.
- **Important symbols/config:** `ff_vorbis_inverse_coupling_neon(float *mag, float *ang, ptrdiff_t blocksize)`; sign-mask constant `1<<31`; compare/mask arithmetic sequence.
- **Dependencies:** `libavutil/arm/asm.S`; called from Vorbis DSP init.
- **Integration role:** In-place transform of `mag/ang` channels during Vorbis reconstruction.
- **Risks:** Assumes block processing in chunks of 4 floats and careful tail handling; pointer aliasing or unexpected blocksize could break correctness/perf.
- **Study notes:** Read algorithm as bitwise sign handling + conditional add/sub without scalar branches.

## `sources/multimedia/ffmpeg/libavcodec/arm/vp3dsp_init_arm.c`
- **Purpose:** Runtime NEON dispatch for VP3/Theora DSP primitives.
- **Important symbols/config:** sets IDCT (`put/add/dc_add`) and loop filters (`v/h`).
- **Dependencies:** `av_get_cpu_flags`, `have_neon`, VP3DSPContext API.
- **Integration role:** Binds VP3 decode stages to NEON routines.
- **Risks:** Pointer table completeness matters; missing assignments would silently use slower/default implementations.
- **Study notes:** Good map of required VP3 accelerated entry points.

## `sources/multimedia/ffmpeg/libavcodec/arm/vp3dsp_neon.S`
- **Purpose:** NEON VP3 DSP core: IDCT pipeline and loop filters.
- **Important symbols/config:** `vp3_idct_constants`, `vp3_loop_filter` macro, `vp3_idct_start/core/end_{row,col}`, exported `ff_vp3_idct_{put,add,dc_add}_neon`, `ff_vp3_{v,h}_loop_filter_neon`.
- **Dependencies:** `libavutil/arm/asm.S`; constants table and macro choreography are tightly coupled.
- **Integration role:** Implements both coefficient-domain transform and pixel-domain postfilter used by VP3 decode.
- **Risks:** Multi-stage IDCT state lives in vector registers across helper calls; fragile to register-clobber changes. `vp3_idct_start_neon` also zeroes source block memory as side effect.
- **Study notes:** Understand as a staged 2D IDCT: row pass, transpose/repack, column pass, then write/add/saturate variants.

## `sources/multimedia/ffmpeg/libavcodec/arm/vp8.h`
- **Purpose:** ARM-specific VP8 decoder header hook for block-coefficient decode override.
- **Important symbols/config:** `#if HAVE_ARMV6_EXTERNAL`, macro alias `vp8_decode_block_coeffs_internal` to `ff_decode_block_coeffs_armv6`.
- **Dependencies:** `vpx_rac.h`, `vp8.h`, `config.h`.
- **Integration role:** Compile-time redirection of entropy decode inner function to ARMv6 asm.
- **Risks:** Macro-based replacement can obscure call graph and complicate debugging if multiple variants exist.
- **Study notes:** Key file for understanding why C decoder path calls ARM asm without explicit function-pointer assignment.

## `sources/multimedia/ffmpeg/libavcodec/arm/vp8_armv6.S`
- **Purpose:** ARMv6 assembly entropy decoder for VP8 block coefficients.
- **Important symbols/config:** `rac_get_prob`, `rac_get_128` macros; `ff_decode_block_coeffs_armv6`; `zigzag_scan` table; references `ff_vpx_norm_shift` and `ff_vp8_dct_cat_prob`.
- **Dependencies:** Range-coder state layout from `VPXRangeCoder`; external probability tables/symbols.
- **Integration role:** Replaces scalar coefficient token decode in VP8 bitstream parsing.
- **Risks:** Highly branchy and stateful; subtle bugs can desync range coder or overrun bit-buffer. Correctly restoring `high/bits/buf/code_word` is critical.
- **Study notes:** Validate against VP8 token tree/category spec; treat macro-expanded renormalization as the core correctness hotspot.

## `sources/multimedia/ffmpeg/libavcodec/arm/vp8dsp.h`
- **Purpose:** ARM VP8/VP7 DSP declaration hub and prototype-generating macros.
- **Important symbols/config:** init prototypes (`ff_vp78dsp_init_*`, `ff_vp8dsp_init_*`), function-family macros `VP8_LF*`, `VP8_EPEL`, `VP8_BILIN`.
- **Dependencies:** `libavcodec/vp8dsp.h`.
- **Integration role:** Shared declaration contract used by ARMv6/NEON init C files.
- **Risks:** Macro misuse can silently change function signatures across compilation units.
- **Study notes:** Use this to decode naming conventions (e.g., `h6v4`, `*_inner`, `*_simple`).

## `sources/multimedia/ffmpeg/libavcodec/arm/vp8dsp_armv6.S`
- **Purpose:** Large ARMv6 VP8 DSP implementation: WHT/IDCT, loop filters (simple/normal/inner, luma/chroma, h/v), and MC (copy/epel/bilinear, including HV compositions).
- **Important symbols/config:** transform funcs (`ff_vp8_luma_dc_wht_*`, `ff_vp8_idct_*`), filter macros (`filter_mask_*`, `filter_*`), MC filter tables (`sixtap_filters_13245600`, `fourtap_filters_1324`), macro-generated `ff_put_vp8_*_armv6`.
- **Dependencies:** `libavutil/arm/asm.S`; relies on ARMv6 SIMD-like integer ops (`uadd16`, `qadd8`, `sel`, etc.) and build guards like `HAVE_ARMV6T2_EXTERNAL`.
- **Integration role:** Core non-NEON acceleration backend for VP8 DSP context tables.
- **Risks:** Very high complexity; custom calling conventions for internal MC helpers via stack slots; many packed-byte arithmetic tricks are fragile to refactors.
- **Study notes:** Split study by subsystem (IDCT, loopfilter, MC) instead of linear reading; macro expansion mapping is essential to understand generated entry points.

## `sources/multimedia/ffmpeg/libavcodec/arm/vp8dsp_init_arm.c`
- **Purpose:** Runtime dispatcher for VP7/VP8 DSP ARM backends.
- **Important symbols/config:** `ff_vp78dsp_init_arm`, `ff_vp8dsp_init_arm`; calls armv6 init then neon init if available.
- **Dependencies:** CPU flag detection (`have_armv6`, `have_neon`) and both init layers.
- **Integration role:** Orchestrates priority/override order (NEON typically supersedes ARMv6 assignments).
- **Risks:** Ordering matters; changing call order can regress function selection.
- **Study notes:** This file explains why partially filled NEON tables can still work (fallback values may already be set by ARMv6 init).

## `sources/multimedia/ffmpeg/libavcodec/arm/vp8dsp_init_armv6.c`
- **Purpose:** Populates `VP8DSPContext` with ARMv6 implementations for VP7/VP8.
- **Important symbols/config:** declarations via `VP8_LF`, `VP8_EPEL`, `VP8_BILIN`; functions `ff_vp78dsp_init_armv6` and `ff_vp8dsp_init_armv6`.
- **Dependencies:** symbol set from `vp8dsp_armv6.S`; context layout from `vp8dsp.h`.
- **Integration role:** Assigns MC tables (`put_vp8_epel_pixels_tab`, `put_vp8_bilinear_pixels_tab`) and VP8 transform/filter callbacks.
- **Risks:** Dense manual table assignment is error-prone (index mixups, missing combinations).
- **Study notes:** Verify indices as `(block_size_idx, y_frac_idx, x_frac_idx)` while cross-checking against macro-generated function names.

## `sources/multimedia/ffmpeg/libavcodec/arm/vp8dsp_init_neon.c`
- **Purpose:** Populates `VP8DSPContext` with NEON implementations for VP7/VP8.
- **Important symbols/config:** same macro-generated prototype families as ARMv6 init; `ff_vp78dsp_init_neon` and `ff_vp8dsp_init_neon`.
- **Dependencies:** NEON symbol implementations (in other `.S` files) and existing context state.
- **Integration role:** Overrides many ARMv6 entries with NEON for higher throughput; also sets VP8 IDCT/filter/WHT NEON pointers.
- **Risks:** Not every table cell is assigned (notably some 4-pixel direct-copy entries), so correctness depends on prior defaults/ARMv6 init order.
- **Study notes:** Compare against ARMv6 init to identify intentional NEON coverage gaps versus inherited fallbacks.


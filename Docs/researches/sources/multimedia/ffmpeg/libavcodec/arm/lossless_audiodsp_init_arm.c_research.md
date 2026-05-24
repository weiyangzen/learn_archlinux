# Research: sources/multimedia/ffmpeg/libavcodec/arm/lossless_audiodsp_init_arm.c

Source group: `group-023419-d49fcadcf1c0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/ffmpeg/libavcodec/arm/hevcdsp_init_neon.c`
- **Purpose:** ARM NEON function-table wiring for HEVC DSP paths (SAO, loop filter, residual add, IDCT, qpel interpolation) for 8-bit and partial 10-bit.
- **Important symbols/config:** `ff_hevc_dsp_init_neon`, `put_hevc_qpel_neon[4][4]`, `put_hevc_qpel_uw_neon[4][4]`, SAO wrappers building lookup/stride params, `MAX_PB_SIZE`.
- **Dependencies:** `HEVCDSPContext` layout (`libavcodec/hevc/dsp.h`), ARM cpu feature gating done by higher-level init, NEON asm symbols declared here.
- **Integration role:** Bridges generic HEVC decode pipeline to hand-written NEON kernels; wrappers normalize API differences between C-level tables and asm call signatures.
- **Risks:** Table indexing by `mx/my` and width-index mapping is brittle; implicit constants (`MAX_PB_SIZE`, synthetic `stride_src` in SAO edge wrapper) must match decoder assumptions.
- **Study notes:** Read together with `hevcdsp_qpel_neon.S` and `hevcdsp_sao_neon.S` to verify each assigned slot has a real implementation.

## `sources/multimedia/ffmpeg/libavcodec/arm/hevcdsp_qpel_neon.S`
- **Purpose:** Core HEVC quarter-pel interpolation kernels (vertical, horizontal, HV, uni/bi prediction, multiple block widths) for 8-bit on NEON.
- **Important symbols/config:** `qpel_filter_{1,2,3}` and `_32b` variants, macro families `hevc_put_qpel_*`, exported functions `ff_hevc_put_qpel_*_neon_8`, `ff_hevc_put_pixels_w{2..64}_neon_8`.
- **Dependencies:** `asm.S` function macros, shared `neon.S`, init mapping in `hevcdsp_init_neon.c`.
- **Integration role:** Provides motion-comp interpolation outputs both in intermediate 16-bit buffers and final uchar outputs (uni/bi).
- **Risks:** Heavy stack-arg offset usage and hand-managed register shuffles; small ABI drift or wrong width path can silently corrupt output.
- **Study notes:** Track the two execution modes in `*_uw_*` macros (`src2 == NULL` vs bi-pred add) and how rounding shifts differ (`#6` vs `#7`).

## `sources/multimedia/ffmpeg/libavcodec/arm/hevcdsp_sao_neon.S`
- **Purpose:** NEON kernels for HEVC SAO band and SAO edge filtering.
- **Important symbols/config:** `ff_hevc_sao_band_filter_neon_8`, `ff_hevc_sao_edge_filter_neon_8`; uses `vtbx` table lookups for offset selection.
- **Dependencies:** Wrapper-prepared offset tables/strides from `hevcdsp_init_neon.c`; ARM asm helpers.
- **Integration role:** Pixel-domain post-processing stage after reconstruction/deblocking in HEVC decode.
- **Risks:** Lookup index arithmetic and signed/unsigned lane handling are easy failure points; width==4 special-case path duplicates logic and must stay equivalent.
- **Study notes:** Verify edge class mapping (`edge_idx`) at wrapper level since kernel assumes pre-encoded class IDs.

## `sources/multimedia/ffmpeg/libavcodec/arm/hpeldsp_arm.S`
- **Purpose:** ARMv4-era halfpel put/interp primitives for 8x/16x blocks, with rounded and no-round variants.
- **Important symbols/config:** alignment macros (`ALIGN_*`, `JMP_ALIGN`), averaging macros (`RND_AVG32`, `NO_RND_AVG32`), exported `ff_put_pixels*_*_arm`.
- **Dependencies:** `config.h` (`HAVE_ARMV5TE_EXTERNAL` affects `pld`), `asm.S`.
- **Integration role:** Baseline non-NEON motion compensation backend selected in HpelDSP init.
- **Risks:** Alignment branch fanout and manual byte-lane recomposition are hard to maintain; performance/behavior sensitive to pointer alignment.
- **Study notes:** `xy2` paths are macro-generated and more complex than x2/y2; test coverage for all align cases matters.

## `sources/multimedia/ffmpeg/libavcodec/arm/hpeldsp_arm.h`
- **Purpose:** Declares ARM-specific HpelDSP init entry points.
- **Important symbols/config:** `ff_hpeldsp_init_armv6`, `ff_hpeldsp_init_neon`.
- **Dependencies:** `HpelDSPContext` from `libavcodec/hpeldsp.h`.
- **Integration role:** Header boundary between generic ARM init and ISA-specific overrides.
- **Risks:** Low; mainly interface drift risk if context API changes.
- **Study notes:** Useful map for where capability-specific table overrides happen.

## `sources/multimedia/ffmpeg/libavcodec/arm/hpeldsp_armv6.S`
- **Purpose:** ARMv6-optimized halfpel put/avg/no-round kernels using packed SIMD-like ARMv6 ops (`uhadd8`, `uadd8`, etc.).
- **Important symbols/config:** `call_2x_pixels` macro wrappers, `ff_put_pixels8_*_armv6`, `ff_avg_pixels8_armv6`, 16px functions built from 8px.
- **Dependencies:** `asm.S` helpers and ARMv6 instruction set.
- **Integration role:** Faster middle tier between generic ARM and NEON for motion-comp blocks.
- **Risks:** Interleaved load/store scheduling and pairwise row loops depend on exact height assumptions (often even-row processing).
- **Study notes:** Compare with `hpeldsp_arm.S` for algorithm equivalence; this file trades portability for packed-op throughput.

## `sources/multimedia/ffmpeg/libavcodec/arm/hpeldsp_init_arm.c`
- **Purpose:** Main ARM HpelDSP initializer; installs baseline ARM funcs then upgrades to ARMv6/NEON when available.
- **Important symbols/config:** `ff_hpeldsp_init_arm`, `CALL_2X_PIXELS` generated wrappers, `have_armv6`, `have_neon`.
- **Dependencies:** CPU flags (`av_get_cpu_flags`), symbols from arm/armv6/neon files.
- **Integration role:** Central dispatch table population for halfpel/avg ops used in MPEG/H.26x MC.
- **Risks:** Ordering matters (later ISA init overrides earlier entries); inconsistent coverage can leave mixed old/new slots.
- **Study notes:** Good top-level view of table topology (`put_pixels_tab`, `put_no_rnd_pixels_tab`).

## `sources/multimedia/ffmpeg/libavcodec/arm/hpeldsp_init_armv6.c`
- **Purpose:** ARMv6-specific table overrides for HpelDSP.
- **Important symbols/config:** `ff_hpeldsp_init_armv6`; leaves some `xy2` slots commented out.
- **Dependencies:** ARMv6 asm symbols.
- **Integration role:** Selective override of baseline entries where ARMv6 implementations exist/stable.
- **Risks:** Partial coverage (commented-out `xy2`) means fallback behavior must be intentional and benchmarked.
- **Study notes:** Shows conservative enablement strategy vs full NEON coverage.

## `sources/multimedia/ffmpeg/libavcodec/arm/hpeldsp_init_neon.c`
- **Purpose:** Full NEON override for HpelDSP put/avg/no-round operations.
- **Important symbols/config:** `ff_hpeldsp_init_neon`; fills `put_*`, `avg_*`, and `avg_no_rnd_pixels_tab`.
- **Dependencies:** NEON asm symbols in `hpeldsp_neon.S`.
- **Integration role:** Highest-performance path for supported ARM cores.
- **Risks:** Function signature mismatch would be catastrophic; wide table population raises maintenance overhead.
- **Study notes:** Compare with ARMv6 init to identify missing coverage/feature parity.

## `sources/multimedia/ffmpeg/libavcodec/arm/hpeldsp_neon.S`
- **Purpose:** NEON implementations of put/avg for 8/16 blocks with x2/y2/xy2 interpolation and no-round variants.
- **Important symbols/config:** macro families `pixels*`, generator macros `pixfunc`/`pixfunc2`; `avg` and rounding behavior toggled at macro-time.
- **Dependencies:** `asm.S`; HpelDSP init for binding.
- **Integration role:** Main SIMD workhorse for classic halfpel MC in many codecs.
- **Risks:** Macro metaprogramming is dense; subtle bug in one macro can impact many exported functions.
- **Study notes:** `NRND` macro toggles extra biasing operations; read generated pair (`*_no_rnd`) together.

## `sources/multimedia/ffmpeg/libavcodec/arm/idct.h`
- **Purpose:** Prototypes for ARM IDCT kernels across ARM, ARMv5TE, ARMv6, NEON.
- **Important symbols/config:** `ff_j_rev_dct_arm`, `ff_simple_idct_*`, `*_put_*`, `*_add_*`.
- **Dependencies:** standard int types; consumers in IDCTDSP init.
- **Integration role:** Declares architecture-specific transform and reconstruction helpers.
- **Risks:** Interface skew across C/asm implementations.
- **Study notes:** `put` and `add` entry points are key integration hooks in `IDCTDSPContext`.

## `sources/multimedia/ffmpeg/libavcodec/arm/idctdsp_arm.S`
- **Purpose:** ARM baseline `ff_add_pixels_clamped_arm` for adding int16 residual blocks into uint8 destination with saturation.
- **Important symbols/config:** manual per-byte saturation logic repeated for 8x8 rows.
- **Dependencies:** `asm.S`, ARM conditionals.
- **Integration role:** Used after IDCT to merge residuals for non-NEON paths.
- **Risks:** Hand-rolled saturation bit-tests are verbose and error-prone; tiny logic changes can break clipping correctness.
- **Study notes:** Acts as fallback replaced by ARMv6/NEON faster variants in init chain.

## `sources/multimedia/ffmpeg/libavcodec/arm/idctdsp_arm.h`
- **Purpose:** Declarations for ISA-specific IDCTDSP initializers.
- **Important symbols/config:** `ff_idctdsp_init_armv5te`, `ff_idctdsp_init_armv6`, `ff_idctdsp_init_neon`.
- **Dependencies:** `IDCTDSPContext`, `AVCodecContext`.
- **Integration role:** Shared contract for staged override in `idctdsp_init_arm.c`.
- **Risks:** Minimal; mostly API compatibility.
- **Study notes:** Useful when tracing initializer call chain.

## `sources/multimedia/ffmpeg/libavcodec/arm/idctdsp_armv6.S`
- **Purpose:** ARMv6 optimized `ff_add_pixels_clamped_armv6` using packed halfword ops (`uxtab16`, `usat16`).
- **Important symbols/config:** 8-row loop, loads 4 residual words and 8 dest bytes per iteration.
- **Dependencies:** ARMv6 ISA; called via init.
- **Integration role:** Replaces baseline clamped add for faster post-IDCT reconstruction.
- **Risks:** Correctness hinges on byte-lane packing/unpacking order.
- **Study notes:** Compact counterpart to `idctdsp_arm.S` with same semantics.

## `sources/multimedia/ffmpeg/libavcodec/arm/idctdsp_init_arm.c`
- **Purpose:** Primary ARM IDCTDSP init, choosing IDCT algorithm and clamped pixel helpers based on codec settings and CPU.
- **Important symbols/config:** `ff_idctdsp_init_arm`, wrappers `j_rev_dct_arm_put/add`, `simple_idct_arm_put/add`, `perm_type` selection.
- **Dependencies:** CPU flags, codec flags (`FF_IDCT_*`, `AV_CODEC_FLAG_BITEXACT`), subordinate init functions.
- **Integration role:** Policy layer combining user codec settings with ISA capabilities.
- **Risks:** Algorithm/perm mismatch can break bitexactness or motion compensation expectations.
- **Study notes:** Read condition ordering carefully; higher ISA init can override function pointers set earlier.

## `sources/multimedia/ffmpeg/libavcodec/arm/idctdsp_init_armv5te.c`
- **Purpose:** ARMv5TE-specific override to simple IDCT implementations.
- **Important symbols/config:** checks `idct_algo` for `AUTO/SIMPLEAUTO/SIMPLEARMV5TE`, sets `perm_type = FF_IDCT_PERM_NONE`.
- **Dependencies:** `idct.h` symbols.
- **Integration role:** Mid-tier optimization between base ARM and newer ISA paths.
- **Risks:** Only active in narrow config set; easy to overlook in testing.
- **Study notes:** No override for high-bit-depth or lowres paths.

## `sources/multimedia/ffmpeg/libavcodec/arm/idctdsp_init_armv6.c`
- **Purpose:** ARMv6 IDCT override and clamped-add replacement.
- **Important symbols/config:** chooses `ff_simple_idct_*_armv6` for `AUTO` (non-bitexact) or `SIMPLEARMV6`; sets `add_pixels_clamped`.
- **Dependencies:** ARMv6 asm and simple IDCT symbols.
- **Integration role:** Improves IDCT speed while respecting codec flags.
- **Risks:** `AUTO && !BITEXACT` gate can surprise users expecting deterministic output.
- **Study notes:** Distinct from ARMv5TE in `perm_type` (`LIBMPEG2` here).

## `sources/multimedia/ffmpeg/libavcodec/arm/idctdsp_init_neon.c`
- **Purpose:** NEON IDCTDSP override including put/add/signed-clamped pixel helpers.
- **Important symbols/config:** chooses `ff_simple_idct_*_neon` for `AUTO/SIMPLEAUTO/SIMPLENEON`, sets `perm_type = FF_IDCT_PERM_PARTTRANS`.
- **Dependencies:** NEON funcs in `idctdsp_neon.S`.
- **Integration role:** Highest-performance IDCTDSP path on NEON-capable ARM.
- **Risks:** `perm_type` change affects coefficient layout expectations; must match codec pipeline.
- **Study notes:** Also replaces all clamped write helpers, not just IDCT core.

## `sources/multimedia/ffmpeg/libavcodec/arm/idctdsp_neon.S`
- **Purpose:** NEON kernels for clamped put/add and signed-clamped put of 8x8 blocks.
- **Important symbols/config:** `ff_put_pixels_clamped_neon`, `ff_put_signed_pixels_clamped_neon`, `ff_add_pixels_clamped_neon`.
- **Dependencies:** called from IDCTDSP init and generic reconstruction paths.
- **Integration role:** Pixel conversion/output stage after transform decode.
- **Risks:** Sequential load/store choreography is tight; wrong stride handling would corrupt frame memory.
- **Study notes:** `signed` variant biases by +128 for centered signed data.

## `sources/multimedia/ffmpeg/libavcodec/arm/int_neon.S`
- **Purpose:** NEON scalar product for int16 vectors.
- **Important symbols/config:** `ff_scalarproduct_int16_neon`, vector accumulators `q0..q3`, horizontal reduction via `vpadd`.
- **Dependencies:** generic DSP callers expecting length multiple behavior.
- **Integration role:** Utility primitive reused by audio/math DSP modules.
- **Risks:** Loop decrements by 16 elements; caller must supply compatible `len`.
- **Study notes:** Return value moved from 64-bit reduced lane to `r0` (32-bit result domain).

## `sources/multimedia/ffmpeg/libavcodec/arm/jrevdct_arm.S`
- **Purpose:** Full ARM implementation of integer JPEG-style reverse DCT (`ff_j_rev_dct_arm`).
- **Important symbols/config:** fixed-point constants table `const_array`, two-pass row/column transform, empty-row/empty-odd-column fast paths.
- **Dependencies:** used by IDCTDSP wrappers in `idctdsp_init_arm.c`.
- **Integration role:** Legacy high-compatibility IDCT algorithm option (`FF_IDCT_ARM`/AUTO non-bitexact path).
- **Risks:** Complex control flow and many magic constants; maintenance is difficult and correctness-sensitive.
- **Study notes:** Good reference for scalar IDCT math and optimized zero-coefficient shortcuts.

## `sources/multimedia/ffmpeg/libavcodec/arm/lossless_audiodsp_init_arm.c`
- **Purpose:** ARM init for lossless audio DSP.
- **Important symbols/config:** sets `scalarproduct_and_madd_int16` to NEON version when available.
- **Dependencies:** CPU flags, symbol in `lossless_audiodsp_neon.S`.
- **Integration role:** Tiny dispatch layer for lossless codec inner loop acceleration.
- **Risks:** Minimal; single function pointer replacement.
- **Study notes:** Indicates only one hot path currently ARM-specialized.

## `sources/multimedia/ffmpeg/libavcodec/arm/lossless_audiodsp_neon.S`
- **Purpose:** NEON implementation of combined scalar product + multiply-add update (`ff_scalarproduct_and_madd_int16_neon`).
- **Important symbols/config:** loads mul from stack, processes 16 samples/iter, writes updated vector back to `v1`.
- **Dependencies:** `LLAudDSPContext` callback signature.
- **Integration role:** Accelerates predictor/filter steps in lossless audio decode.
- **Risks:** In-place update semantics and pointer increments must match caller expectations exactly.
- **Study notes:** Function both accumulates dot-product and mutates destination in one pass.

## `sources/multimedia/ffmpeg/libavcodec/arm/mathops.h`
- **Purpose:** ARM inline-asm math helpers/macros for fast multiply/divide primitives.
- **Important symbols/config:** `MULH` (`smmul`), `FASTDIV` (armv6/non-armv6 forms), `MAC16`, `MUL16`, `MLS64`.
- **Dependencies:** compile-time ISA macros (`HAVE_INLINE_ASM`, `HAVE_ARMV6_INLINE`, `HAVE_ARMV5TE_INLINE`), `ff_inverse` table.
- **Integration role:** Low-level arithmetic acceleration used by codec C code.
- **Risks:** Inline asm constraints and condition flags are compiler-sensitive; portability issues across toolchains.
- **Study notes:** `FASTDIV` has two different algorithms depending on ISA support.

## `sources/multimedia/ffmpeg/libavcodec/arm/me_cmp_armv6.S`
- **Purpose:** ARMv6 motion-estimation comparison kernels (SAD-like abs, interpolated abs, SSE).
- **Important symbols/config:** `ff_pix_abs16_armv6`, `ff_pix_abs16_x2_armv6`, `ff_pix_abs16_y2_armv6`, `ff_pix_abs8_armv6`, `ff_sse16_armv6`.
- **Dependencies:** ARMv6 packed ops (`usada8`, `uhadd8`, `smlad`), init in `me_cmp_init_arm.c`.
- **Integration role:** Critical scoring primitives for encoder motion search.
- **Risks:** Height/stride loop assumptions and interpolation math must align with C reference; tiny deviation impacts rate-distortion decisions.
- **Study notes:** `x2`/`y2` variants include on-the-fly averaging to compare halfpel candidates.

## `sources/multimedia/ffmpeg/libavcodec/arm/me_cmp_init_arm.c`
- **Purpose:** Installs ARMv6 motion comparison callbacks in `MECmpContext`.
- **Important symbols/config:** populates `pix_abs`, `sad`, and partial `sse`.
- **Dependencies:** CPU flags and `me_cmp_armv6.S` symbols.
- **Integration role:** Encoder-side dispatch for ME cost functions.
- **Risks:** Partial table coverage (e.g., only `sse[0]`) relies on safe fallbacks.
- **Study notes:** Straightforward mapping file; easiest entry point for tracing which asm gets used.

## `sources/multimedia/ffmpeg/libavcodec/arm/mlpdsp_armv5te.S`
- **Purpose:** ARMv5TE MLP/TrueHD DSP kernels: channel filtering and rematrixing with many parameter-specialized macro paths.
- **Important symbols/config:** `ff_mlp_filter_channel_arm`, `ff_mlp_rematrix_channel_arm`, large macro switch ladders over FIR/IIR taps, shifts, channel counts, mask behavior.
- **Dependencies:** ARM/Thumb PIC branch-table mechanics, MLP constants (`MAX_*`), C fallback symbol `ff_mlp_rematrix_channel`.
- **Integration role:** High-performance core for TrueHD decode filtering/rematrix steps.
- **Risks:** Very high complexity; correctness depends on exhaustive parameter dispatch, stack-layout stability, and mode-specific assumptions.
- **Study notes:** Generated control flow is dense; use alongside `mlpdsp_init_arm.c` and test vectors for each channel/topology.

## `sources/multimedia/ffmpeg/libavcodec/arm/mlpdsp_armv6.S`
- **Purpose:** ARMv6 output-pack kernels for MLP, covering in-order/out-of-order channel maps and shift patterns.
- **Important symbols/config:** macro-generated family `ff_mlp_pack_output_*_armv6` over `{2,6,8}ch` and shift modes `{0..5,mixed}`.
- **Dependencies:** `asm.S`; runtime selector in `mlpdsp_init_arm.c`.
- **Integration role:** Final sample packing/checksum-related output formatting for decoded MLP samples.
- **Risks:** Huge combinatorial codegen; some variants unavailable in Thumb/out-of-order+mixed combos.
- **Study notes:** Many paths intentionally fallback to C when unsupported configuration is detected.

## `sources/multimedia/ffmpeg/libavcodec/arm/mlpdsp_init_arm.c`
- **Purpose:** MLP DSP ARM dispatcher: enables filter/rematrix on ARMv5TE and dynamic pack-output selector on ARMv6.
- **Important symbols/config:** `mlp_select_pack_output_armv6`, `PACK_ALL` routine table, guards for `CONFIG_THUMB`, checks `is32`, `max_matrix_channel`, shift uniformity/order.
- **Dependencies:** CPU flags, generated symbols from `mlpdsp_armv6.S`.
- **Integration role:** Policy logic selecting best specialized pack routine or C fallback.
- **Risks:** Complex indexing math into routine table; invalid assumptions on channel order/shift can choose wrong function.
- **Study notes:** Selector logic documents practical constraints (e.g., mixed shift + out-of-order unsupported).

## `sources/multimedia/ffmpeg/libavcodec/arm/mpegaudiodsp_fixed_armv6.S`
- **Purpose:** ARMv6 fixed-point MPEG audio synthesis window apply kernel.
- **Important symbols/config:** `ff_mpadsp_apply_window_fixed_armv6`, macros `sum8` and `round`, dither handling, mirrored synth buffer copy.
- **Dependencies:** MPADSP fixed-point pipeline expectations, `incr` stride argument.
- **Integration role:** Final PCM synthesis stage in fixed-point MP3 decode path.
- **Risks:** Dense accumulator math and pointer choreography; rounding/saturation errors would produce audible artifacts.
- **Study notes:** Uses 64-bit accumulators via register pairs; reading with a signal-processing diagram helps.

## `sources/multimedia/ffmpeg/libavcodec/arm/mpegaudiodsp_init_arm.c`
- **Purpose:** ARM init for MPEG audio DSP fixed window routine.
- **Important symbols/config:** `ff_mpadsp_init_arm` sets `apply_window_fixed` when ARMv6 exists.
- **Dependencies:** CPU flags and asm symbol above.
- **Integration role:** Small dispatch hook for MPADSP.
- **Risks:** Minimal.
- **Study notes:** Only fixed-point path is specialized here.

## `sources/multimedia/ffmpeg/libavcodec/arm/mpegvideo_arm.c`
- **Purpose:** ARM MPEG video unquantization init and NEON struct-offset safety checks.
- **Important symbols/config:** `CHECK_OFFSET` static_asserts for `MpegEncContext` fields; `ff_mpv_unquantize_init_arm`.
- **Dependencies:** `mpegvideo_unquantize` context, `asm-offsets.h`, ARMv5TE and NEON implementations.
- **Integration role:** Ensures asm hardcoded offsets stay valid and wires best unquant funcs.
- **Risks:** Offset mismatch breaks NEON asm silently; asserts are compile-time guardrails.
- **Study notes:** Good example of C-to-asm ABI contract enforcement.

## `sources/multimedia/ffmpeg/libavcodec/arm/mpegvideo_arm.h`
- **Purpose:** Declaration for ARMv5TE MPEG unquant init helper.
- **Important symbols/config:** `ff_mpv_unquantize_init_armv5te`.
- **Dependencies:** `MPVUnquantDSPContext`.
- **Integration role:** Header bridge.
- **Risks:** Low.
- **Study notes:** Minimal interface file.

## `sources/multimedia/ffmpeg/libavcodec/arm/mpegvideo_armv5te.c`
- **Purpose:** ARMv5TE H.263 dequantization policy wrappers and table init.
- **Important symbols/config:** `dct_unquantize_h263_intra_armv5te`, `_inter_`, uses `ff_dct_unquantize_h263_armv5te`; handles DC scaling, `ac_pred`, scan-table extent.
- **Dependencies:** `MPVContext` fields (`block_last_index`, scales, scan tables), asm helper in `_s.S`.
- **Integration role:** Codec-aware wrapper around fast per-coefficient dequant loop.
- **Risks:** Relies on block metadata invariants; wrong `nCoeffs` extent can over/under-process.
- **Study notes:** Clear separation of policy (C) and vectorized arithmetic (asm).

## `sources/multimedia/ffmpeg/libavcodec/arm/mpegvideo_armv5te_s.S`
- **Purpose:** ARMv5TE inner-loop implementation of H.263 dequant helper.
- **Important symbols/config:** `ff_dct_unquantize_h263_armv5te`, macros `dequant_t`/`dequant_b`, processes mostly in 8-element chunks plus tail.
- **Dependencies:** Called by C wrappers above.
- **Integration role:** Hot loop for per-block coefficient scaling/sign-adjust.
- **Risks:** Assumes alignment and may process slightly beyond requested count within bounded safe range.
- **Study notes:** Tail handling for 2 elements explains why C wrapper passes `nCoeffs+1`.

## `sources/multimedia/ffmpeg/libavcodec/arm/mpegvideo_neon.S`
- **Purpose:** NEON H.263 intra/inter dequantization routines.
- **Important symbols/config:** `ff_dct_unquantize_h263_inter_neon`, `ff_dct_unquantize_h263_intra_neon`, shared core `ff_dct_unquantize_h263_neon`.
- **Dependencies:** hardcoded `MpegEncContext` offsets via `asm-offsets.h`; init in `mpegvideo_arm.c`.
- **Integration role:** NEON fast path replacing ARMv5TE/C dequant when available.
- **Risks:** Context offset mismatch is high-risk; handled by compile-time `CHECK_OFFSET`.
- **Study notes:** Intra path preserves/restores DC and handles `h263_aic`/`ac_pred` branch logic before vector core call.

## `sources/multimedia/ffmpeg/libavcodec/arm/mpegvideoencdsp_armv6.S`
- **Purpose:** ARMv6 encoder-side pixel statistics (`norm` and `sum`) on 16x16 blocks.
- **Important symbols/config:** `ff_pix_norm1_armv6` (sum of squares), `ff_pix_sum_armv6` (sum of bytes).
- **Dependencies:** used by encoder DSP init.
- **Integration role:** Fast metrics for motion estimation / variance-like calculations.
- **Risks:** Hardcoded 16-row loops and packed-byte operations assume 8-bit pixels.
- **Study notes:** `smlad` and `usada8` usage gives concise per-word reductions.

## `sources/multimedia/ffmpeg/libavcodec/arm/mpegvideoencdsp_init_arm.c`
- **Purpose:** Installs ARMv6 encoder DSP metric callbacks.
- **Important symbols/config:** `ff_mpegvideoencdsp_init_arm`, assigns `pix_norm1`, `pix_sum`.
- **Dependencies:** CPU flags and asm symbols above.
- **Integration role:** Encoder dispatch point.
- **Risks:** Low.
- **Study notes:** No NEON path here in this file set; ARMv6 only.

## `sources/multimedia/ffmpeg/libavcodec/arm/neon.S`
- **Purpose:** Shared NEON utility macros for transposes/swaps used by many asm files.
- **Important symbols/config:** `transpose_8x8`, `transpose_4x4`, `swap4`, `transpose16_4x4`.
- **Dependencies:** Included by multiple NEON asm translation units.
- **Integration role:** Reduces duplication and keeps SIMD lane choreography consistent.
- **Risks:** Macro change impacts many codecs; regression blast radius is broad.
- **Study notes:** Conceptually a tiny SIMD “standard library” for FFmpeg ARM asm.

## `sources/multimedia/ffmpeg/libavcodec/arm/neontest.c`
- **Purpose:** Wrapper layer to test NEON register clobber correctness around selected libavcodec API calls.
- **Important symbols/config:** `wrap(...)` + `testneonclobbers(...)` invocations for open/decode/send/receive APIs.
- **Dependencies:** `libavutil/arm/neontest.h` instrumentation.
- **Integration role:** Validation/debug support, not decode hot path.
- **Risks:** Mainly test harness drift as API signatures evolve.
- **Study notes:** Useful for ABI discipline in handwritten asm (callee-saved NEON regs).

## `sources/multimedia/ffmpeg/libavcodec/arm/pixblockdsp_armv6.S`
- **Purpose:** ARMv6 `get_pixels` and `diff_pixels` for 8x8 blocks to int16 domain.
- **Important symbols/config:** `ff_get_pixels_armv6`, `ff_diff_pixels_armv6`, uses `uxtb16`, `ssub16`, packing macros.
- **Dependencies:** pixblockdsp init and higher-level transform/ME code.
- **Integration role:** Prepares residual blocks (load/difference) for DCT/analysis.
- **Risks:** Lane packing order and signed subtraction must match C reference exactly.
- **Study notes:** Straightforward fixed 8-row loops; NEON versions supersede when present.

## `sources/multimedia/ffmpeg/libavcodec/arm/pixblockdsp_init_arm.c`
- **Purpose:** Dispatches pixblockdsp ops to ARMv6/NEON variants, with high-bit-depth gating.
- **Important symbols/config:** `ff_pixblockdsp_init_arm`, separate aligned/unaligned NEON function pointers.
- **Dependencies:** CPU flags, asm symbols from ARMv6 and NEON files.
- **Integration role:** Selects fastest per-pixel block extraction/diff primitives.
- **Risks:** Correct assignment of aligned vs unaligned functions matters for safety/perf.
- **Study notes:** `get_pixels` disabled for high-bit-depth on these 8-bit-specific kernels.

## `sources/multimedia/ffmpeg/libavcodec/arm/pixblockdsp_neon.S`
- **Purpose:** NEON `get_pixels`/`diff_pixels` implementations with aligned and unaligned load modes.
- **Important symbols/config:** macro `vld1_8`, generators `get_pixels` and `diff_pixels`.
- **Dependencies:** init wiring above.
- **Integration role:** SIMD fast path for block load/difference pre-transform.
- **Risks:** Alignment hints (`:64`) must only be used when guaranteed; wrong use can fault/perf regress.
- **Study notes:** Very compact; good example of parameterized aligned/unaligned codegen.

## `sources/multimedia/ffmpeg/libavcodec/arm/rv34dsp_init_arm.c`
- **Purpose:** NEON init for RV34 inverse transform and IDCT add paths.
- **Important symbols/config:** sets `rv34_inv_transform`, `rv34_inv_transform_dc`, `rv34_idct_add`, `rv34_idct_dc_add`.
- **Dependencies:** CPU flags and `rv34dsp_neon.S`.
- **Integration role:** Codec-specific DSP dispatch for RealVideo 3/4 decode.
- **Risks:** Low at init level.
- **Study notes:** Only NEON specialization present in this slice.

## `sources/multimedia/ffmpeg/libavcodec/arm/rv34dsp_neon.S`
- **Purpose:** NEON RV34 transform/idct kernels, including DC-only fast paths.
- **Important symbols/config:** macro `rv34_inv_transform`, exported `ff_rv34_*_neon` functions, uses transpose helpers from `neon.S`.
- **Dependencies:** `asm.S`, `neon.S`, RV34 DSP context init.
- **Integration role:** Performs block-domain inverse transform and pixel add for RV34 decode.
- **Risks:** Transform constants/scaling (`>>10`, `*3>>11`) are algorithm-critical; any drift causes visible artifacts.
- **Study notes:** `idct_add` path also zeroes block memory after use (important side effect).


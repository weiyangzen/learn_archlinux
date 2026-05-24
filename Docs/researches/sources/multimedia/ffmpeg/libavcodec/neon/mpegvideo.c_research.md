# Research: sources/multimedia/ffmpeg/libavcodec/neon/mpegvideo.c

Source group: `group-023456-803e9c53f43e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/ffmpeg/libavcodec/neon/Makefile`

**Purpose**
- Registers ARM NEON-specific codec objects for `libavcodec` and defines cleanup behavior for generated/temporary NEON artifacts.

**Important symbols/configuration**
- `clean:: $(RM) $(CLEANSUFFIXES:%=libavcodec/neon/%)`
  - Extends the `clean` target to remove files under `libavcodec/neon/` matching `CLEANSUFFIXES`.
- `OBJS-$(CONFIG_MPEGVIDEO) += neon/mpegvideo.o`
  - Conditionally compiles and links `neon/mpegvideo.o` only when MPEG video support is enabled.

**Dependencies**
- Build-system variables/macros from FFmpeg’s top-level make framework: `RM`, `CLEANSUFFIXES`, `CONFIG_MPEGVIDEO`, `OBJS-*`.

**Integration role**
- Build-time gate that wires NEON MPEG unquantization implementation into `libavcodec` for relevant configurations.

**Risks**
- If `CONFIG_MPEGVIDEO` is off or misconfigured, NEON optimization object is silently excluded.
- Cleanup pattern depends on shared `CLEANSUFFIXES`; incorrect suffix config could miss files or over-remove if globally misdefined.

**Study notes**
- This file is minimal glue logic; functional behavior is in `neon/mpegvideo.c`.
- To trace full inclusion path, follow how `CONFIG_MPEGVIDEO` is defined in FFmpeg configure/build outputs.


## `sources/multimedia/ffmpeg/libavcodec/neon/mpegvideo.c`

**Purpose**
- Provides NEON-optimized H.263 DCT unquantization paths for MPEG video decoding, then registers them at runtime when NEON is available.

**Important symbols/configuration**
- `ff_dct_unquantize_h263_neon(...)` (static inline):
  - Core vectorized routine applying H.263 unquantization transform across coefficient blocks.
  - Uses NEON intrinsics (`vld1q_s16`, `vmulq_s16`, `vaddq_s16`, `vbslq_s16`, etc.) to process 8/16 coefficients at a time.
  - Handles sign-dependent addend (`qadd` / `-qadd`) and preserves zeros via mask-select.
- `dct_unquantize_h263_inter_neon(...)`:
  - Computes `nCoeffs` from `inter_scantable.raster_end[...]`, sets `qadd = (qscale - 1) | 1`, invokes core routine.
- `dct_unquantize_h263_intra_neon(...)`:
  - Applies intra DC scaling unless `h263_aic`.
  - Handles `ac_pred` vs scan-table-derived coefficient range.
  - Preserves/restores `block[0]` around vectorized call to keep DC semantics.
- `ff_mpv_unquantize_init_neon(...)`:
  - Runtime dispatch: if `have_neon(av_get_cpu_flags())`, installs NEON function pointers into `MPVUnquantDSPContext`.

**Dependencies**
- Architecture and CPU feature plumbing:
  - `libavutil/cpu.h`, plus arch-specific CPU headers (`aarch64/cpu.h` or `arm/cpu.h`) via `ARCH_AARCH64` / `ARCH_ARM`.
- Codec internals:
  - `libavcodec/mpegvideo.h`
  - `libavcodec/mpegvideo_unquantize.h`
- NEON intrinsics:
  - `<arm_neon.h>`

**Integration role**
- Acts as an architecture-specific backend selected by DSP init.
- Integrates through function-pointer assignment (`s->dct_unquantize_h263_intra/inter`), leaving higher-level decode pipeline unchanged.

**Risks**
- SIMD arithmetic is on `int16_t`; behavior relies on expected coefficient/qscale ranges to avoid harmful overflow artifacts.
- Tail handling is subtle (`nCoeffs` arithmetic, loop decrement by 16, final 8-lane pass); off-by-one mistakes would corrupt blocks, though current call sites pass `nCoeffs + 1`.
- Architecture guards must remain correct; wrong include/feature detection would cause build or runtime dispatch issues.
- `bitexact` parameter is currently unused in init; future bitexact constraints might require separate dispatch logic.

**Study notes**
- The core transform pattern is: `coef * (2*qscale) + sign_adjust(qadd)`, with zero coefficients untouched.
- Intra path’s `block[0]` save/restore is key to preserving DC treatment across vectorized AC-oriented processing.
- Useful follow-up: compare against scalar C reference in FFmpeg unquantization code to verify exact bitstream-equivalent behavior and edge-case handling.


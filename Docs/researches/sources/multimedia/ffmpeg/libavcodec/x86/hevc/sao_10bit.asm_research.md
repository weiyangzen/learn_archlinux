# Research: sources/multimedia/ffmpeg/libavcodec/x86/hevc/sao_10bit.asm

Source group: `group-023484-0f299cb93c25`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/ffmpeg/libavcodec/x86/hevc/Makefile`
- **Purpose:** Registers x86 HEVC decoder SIMD object files and cleanup targets for this subdir.
- **Important symbols/config:** `X86ASM-OBJS-$(CONFIG_HEVC_DECODER)` gates all HEVC x86 asm objects behind decoder config; `clean::` removes generated suffix artifacts in both `x86/hevc` and shared `x86/h26x`.
- **Dependencies:** Relies on FFmpeg top-level build variables (`RM`, `CLEANSUFFIXES`, `CONFIG_HEVC_DECODER`) and objects from both HEVC-specific and shared H26x code.
- **Integration role:** Build-time entry point that ensures `dsp_init.o`, `add_res.o`, `deblock.o`, `dequant.o`, `idct.o`, `mc.o`, `sao*.o` are linked into `libavcodec`.
- **Risks:** Misaligned object list vs exported symbols in `dsp_init.c` will fail at link/runtime dispatch.
- **Study notes:** Use this file as the map of optimized HEVC x86 modules to inspect first.

## `sources/multimedia/ffmpeg/libavcodec/x86/hevc/add_res.asm`
- **Purpose:** SIMD add-residual kernels for HEVC transform-add stage (8-bit and 10-bit paths, multiple block sizes).
- **Important symbols/config:** `cglobal hevc_add_residual_{4,8,16,32}_{8,10}` with MMXEXT/SSE2/AVX2 variants; `max_pixels_10` (`pw_1023`) for clipping 10-bit output.
- **Dependencies:** `libavutil/x86/x86util.asm` macros (`INIT_*`, `CLIPW`, `cglobal`), exported constants (`pw_1023`).
- **Integration role:** Populates `HEVCDSPContext.add_residual[]` entries in `dsp_init.c`, used after inverse transform.
- **Risks:** Pointer arithmetic/stride assumptions are tight; wrong bit-depth routing causes clipping errors or wraparound.
- **Study notes:** Match each symbol here with assignments in `ff_hevc_dsp_init_x86()` to confirm CPU-path precedence.

## `sources/multimedia/ffmpeg/libavcodec/x86/hevc/deblock.asm`
- **Purpose:** SSE2/SSSE3/AVX deblocking filters for HEVC luma/chroma, vertical and horizontal, 8/10/12-bit.
- **Important symbols/config:** Core macros `CHROMA_DEBLOCK_BODY`, `LUMA_DEBLOCK_BODY`; many transpose helpers for lane orientation; constants `pw_pixel_max_10/12`, `pw_m2`, `pd_1`.
- **Dependencies:** `x86util.asm` SIMD utilities and mask/clip helpers.
- **Integration role:** Provides `ff_hevc_{h,v}_loop_filter_{chroma,luma}_{8,10,12}_{sse2,ssse3,avx}` wired into DSP context.
- **Risks:** Highly branchy mask logic (weak/strong filtering) is correctness-sensitive; architecture gating (`ARCH_X86_64`) limits luma SIMD availability on 32-bit.
- **Study notes:** Focus on macro expansion flow (`LUMA_DEBLOCK_BODY`) before reading function wrappers.

## `sources/multimedia/ffmpeg/libavcodec/x86/hevc/dequant.asm`
- **Purpose:** SSSE3 dequant for 8-bit HEVC coefficient blocks.
- **Important symbols/config:** Single kernel `hevc_dequant_8`; scales by `256 << log2_size` using `pmulhrsw` in-place over block.
- **Dependencies:** ABI adaptation macros in `x86util.asm` (`DECLARE_REG_TMP`, platform register handling).
- **Integration role:** Assigned as `c->dequant` for 8-bit+SSSE3 in `dsp_init.c`.
- **Risks:** Only 8-bit variant exists here; bit-depth dispatch must avoid calling it for 10/12-bit.
- **Study notes:** Check scalar/reference dequant to verify this shift/scaling formulation.

## `sources/multimedia/ffmpeg/libavcodec/x86/hevc/dsp.h`
- **Purpose:** Prototype surface for x86 HEVC DSP routines (MC, weighted prediction, qpel/epel/pel, transform-add).
- **Important symbols/config:** `BI_PEL_PROTOTYPE`, `WEIGHTING_PROTOTYPES`, explicit add-residual declarations, AVX512 ICL qpel prototypes.
- **Dependencies:** Consumed by `dsp_init.c` and must match asm symbol names exactly.
- **Integration role:** Contract between generated/asm implementations and HEVC DSP init dispatch.
- **Risks:** Prototype/signature drift can silently corrupt calls in asm-heavy codepaths.
- **Study notes:** Use as symbol index; cross-check unresolved externs against this header.

## `sources/multimedia/ffmpeg/libavcodec/x86/hevc/dsp_init.c`
- **Purpose:** CPU-feature and bit-depth based function-pointer initialization for `HEVCDSPContext`.
- **Important symbols/config:** Extensive macro generators (`FW_*`, `mc_rep_*`, `PEL_LINK`, `EPEL_LINKS`, `QPEL_LINKS`); CPU gates (`EXTERNAL_SSE2/SSSE3/SSE4/AVX/AVX2/AVX512ICL`, `*_FAST`).
- **Dependencies:** asm exports from `add_res`, `deblock`, `idct`, `mc`, `sao`, plus shared h26x helpers (`h2656dsp.h`).
- **Integration role:** Central runtime dispatcher selecting fastest safe implementation per bit depth and block geometry.
- **Risks:** Very high combinatorial complexity; ordering matters (later assignments override earlier). Non-obvious mixed-width/mixed-opt wrappers are easy to regress.
- **Study notes:** Read by bit-depth branch (`8/10/12`) and track overrides in chronological order.

## `sources/multimedia/ffmpeg/libavcodec/x86/hevc/idct.asm`
- **Purpose:** SIMD inverse transform kernels: DC-only and full IDCT for 4x4/8x8/16x16/32x32 HEVC blocks.
- **Important symbols/config:** `IDCT_DC`, `IDCT_4x4`, `IDCT_8x8`, `IDCT_16x16`, `IDCT_32x32`; large transform coefficient tables (`trans_coeffs16`, `trans_coeff32`).
- **Dependencies:** `x86util.asm` transpose/butterfly and register macros; constants (`pd_64`, bias tables).
- **Integration role:** Supplies `idct[]` and `idct_dc[]` entries used before residual add.
- **Risks:** 12-bit full IDCT init is commented out (`INIT_IDCT 12` disabled), so only DC IDCT has explicit 12-bit SIMD here.
- **Study notes:** Understand two-pass pattern (transform -> transpose -> transform -> transpose) for each size.

## `sources/multimedia/ffmpeg/libavcodec/x86/hevc/mc.asm`
- **Purpose:** Motion compensation SIMD kernels: pel copy, epel/qpel filtering (h/v/hv), bi/uni weighting, multi-bit-depth variants.
- **Important symbols/config:** Filter tables (`hevc_epel_filters_*`, `hevc_qpel_filters_*`), heavy macro families (`HEVC_PUT_HEVC_*`, `WEIGHTING_FUNCS`, `QPEL_*`), AVX512 ICL qpel special paths.
- **Dependencies:** `x86util.asm`, shared constants (`pw_*`, `pd_1`, `pb_0`), and CPU init macros (`INIT_XMM/YMM/ZMM`).
- **Integration role:** Core prediction backend for functions linked into `put_hevc_{epel,qpel}` and weighted prediction tables in `dsp_init.c`.
- **Risks:** Extremely macro-dense; subtle width/bit-depth storage macros (`PEL_*STORE*`) are easy to misuse. AVX2/AVX512 paths are partially width/feature specific.
- **Study notes:** Start with one path (e.g., `hevc_put_bi_qpel_h8_8_sse4`) and expand macro chain manually.

## `sources/multimedia/ffmpeg/libavcodec/x86/hevc/sao.asm`
- **Purpose:** SAO band/edge SIMD filters for 8-bit HEVC.
- **Important symbols/config:** Thin wrappers around shared h26x SAO macros via `H2656_SAO_BAND_FILTER` and `H2656_SAO_EDGE_FILTER`; width specializations (8/16/32/48/64).
- **Dependencies:** Includes `libavcodec/x86/h26x/h2656_sao.asm`.
- **Integration role:** Provides 8-bit SAO implementations selected by `SAO_BAND_INIT` / `SAO_EDGE_INIT`.
- **Risks:** Wrapper-level file; correctness mostly depends on shared h26x macro backend and correct init mapping.
- **Study notes:** Compare with `sao_10bit.asm` to see bit-depth parameterization strategy.

## `sources/multimedia/ffmpeg/libavcodec/x86/hevc/sao_10bit.asm`
- **Purpose:** SAO band/edge SIMD filters for 10-bit and 12-bit HEVC.
- **Important symbols/config:** Includes h26x 10-bit SAO macros; generates SSE2/AVX/AVX2 variants via `HEVC_SAO_*_FUNCS` macros and width-dependent scaling factors.
- **Dependencies:** `libavcodec/x86/h26x/h2656_sao_10bit.asm`.
- **Integration role:** Backend for 10/12-bit SAO pointer setup in `dsp_init.c`.
- **Risks:** Dual-bit-depth macro generation is compact but opaque; width-factor parameters must stay consistent with underlying h26x macro expectations.
- **Study notes:** Verify per-width init coverage against `SAO_BAND_FILTER_FUNCS` / `SAO_EDGE_FILTER_FUNCS` declarations in `dsp_init.c`.


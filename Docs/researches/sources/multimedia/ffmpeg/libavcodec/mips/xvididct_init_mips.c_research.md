# Research: sources/multimedia/ffmpeg/libavcodec/mips/xvididct_init_mips.c

Source group: `group-023455-5de9bbb9c766`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/ffmpeg/libavcodec/mips/vp9_mc_msa.c`
- **Purpose:** MIPS MSA-optimized VP9 motion-compensation kernels for 8-bit decode paths: copy, avg, bilinear, and 8-tap subpel filtering in horizontal/vertical/hv modes across block widths 4/8/16/32/64.
- **Important symbols/configuration:** `mc_filt_mask_arr`, `vp9_bilinear_filters_msa`, `vp9_subpel_filters_msa`; heavy macro layer (`FILT_8TAP_DPADD_S_H`, `HORIZ_8TAP_*`, `VP9_8TAP_MIPS_MSA_FUNC`, `VP9_COPY_AVG_MIPS_MSA_FUNC`) generating large function families.
- **Dependencies:** `vp9dsp.h` enums/layout (`FILTER_*`, DSP table indexing), MSA intrinsics/macros from `generic_macros_msa.h`, exported prototypes in `vp9dsp_mips.h`.
- **Integration role:** Provides concrete function implementations wired into `VP9DSPContext.mc` by `vp9dsp_init_mips.c`; this is the core SIMD backend for VP9 MC on MSA CPUs.
- **Risks:** `mx-1` / `my-1` table indexing assumes valid nonzero subpel phase; many width/height-specialized loops assume VP9 block-size constraints; pointer pre-offsets (`src -= 3`, `src -= 3*stride`) depend on caller-provided border padding.
- **Study notes:** Read as layered templates: (1) filter constants, (2) primitive SIMD macros, (3) width-specialized `common_*` kernels, (4) public `ff_put_*`/`ff_avg_*` wrappers emitted by macros.

### `sources/multimedia/ffmpeg/libavcodec/mips/vp9dsp_init_mips.c`
- **Purpose:** Runtime dispatch/registration of MIPS VP9 DSP functions (MSA and MMI) into `VP9DSPContext`.
- **Important symbols/configuration:** `HAVE_MSA`, `HAVE_MMI`, `have_msa()`, `have_mmi()`, `bpp == 8` gating; helper initializers for intra pred, inverse transforms, MC, loopfilter.
- **Dependencies:** `libavutil/mips/cpu.h` CPU flags, `vp9dsp.h` context layout/enums, declarations from `vp9dsp_mips.h`, build-time `config.h`.
- **Integration role:** Entry point `ff_vp9dsp_init_mips()` conditionally installs optimized callbacks; MMI init currently covers MC subpel 8-tap tables, MSA init covers broader VP9 DSP set.
- **Risks:** Ordering means MSA init runs after MMI and can overwrite entries on CPUs exposing both flags; only 8-bit path is populated.
- **Study notes:** Best viewed as pointer-table mapping logic, not algorithmic DSP code.

### `sources/multimedia/ffmpeg/libavcodec/mips/vp9dsp_mips.h`
- **Purpose:** Central prototype header for MIPS VP9 DSP optimized symbols (MSA/MMI).
- **Important symbols/configuration:** Prototype-generating macros `VP9_8TAP_MIPS_MSA_FUNC`, `VP9_BILINEAR_MIPS_MSA_FUNC`, `VP9_COPY_AVG_MIPS_MSA_FUNC`, plus explicit loopfilter/itxfm/intrapred declarations.
- **Dependencies:** `vp9dsp_init_mips.c` uses these declarations for assignment; implementation units (`vp9_mc_msa.c` and peers) must match signatures exactly.
- **Integration role:** ABI contract between init/dispatch code and optimized implementation files.
- **Risks:** Macro-expanded declaration volume increases mismatch risk during refactors; any signature drift breaks function-pointer assignment safety.
- **Study notes:** Cross-check this header against generated function families in `vp9_mc_msa.c` first when tracing symbol resolution.

### `sources/multimedia/ffmpeg/libavcodec/mips/wmv2dsp_init_mips.c`
- **Purpose:** Runtime install of WMV2 MIPS DSP hooks into `IDCTDSPContext`.
- **Important symbols/configuration:** `ff_wmv2dsp_init_mips`, `have_mmi(cpu_flags)`, assignments to `c->idct_add` and `c->idct_put`.
- **Dependencies:** MMI CPU feature detection and prototypes in `wmv2dsp_mips.h`.
- **Integration role:** Dispatch glue that enables Loongson MMI WMV2 IDCT routines.
- **Risks:** No non-MMI fallback here (fallback is expected from generic init path elsewhere); only two callbacks overridden.
- **Study notes:** Minimal file; behavior is entirely in the selected implementation file.

### `sources/multimedia/ffmpeg/libavcodec/mips/wmv2dsp_mips.h`
- **Purpose:** Declares MMI WMV2 IDCT entry points.
- **Important symbols/configuration:** `ff_wmv2_idct_add_mmi`, `ff_wmv2_idct_put_mmi`.
- **Dependencies:** Consumed by `wmv2dsp_init_mips.c` and implemented in `wmv2dsp_mmi.c`.
- **Integration role:** Thin ABI surface for WMV2 MIPS acceleration.
- **Risks:** Small surface, but any signature mismatch directly affects context hook assignment.
- **Study notes:** Straightforward; use as symbol map when navigating call sites.

### `sources/multimedia/ffmpeg/libavcodec/mips/wmv2dsp_mmi.c`
- **Purpose:** Loongson MMI-optimized WMV2 inverse transform and pixel write/add paths.
- **Important symbols/configuration:** IDCT constants `W0..W7`; scalar stages `wmv2_idct_row_mmi` / `wmv2_idct_col_mmi`; inline MMI asm in `ff_wmv2_idct_add_mmi` and `ff_wmv2_idct_put_mmi`.
- **Dependencies:** `mmiutils.h` macro helpers (`MMI_LDC1`, `MMI_SDC1`, `PTR_ADDU`...), WMV2 constants header, function declarations header.
- **Integration role:** Implements the function pointers installed by `ff_wmv2dsp_init_mips`.
- **Risks:** Inline asm is architecture/toolchain sensitive; uses floating-point register variables (`double ftmp[]`) as vector register carriers; maintainability/debug difficulty is high.
- **Study notes:** Algorithm is two-pass IDCT in C, then SIMD saturating pack/store in asm. Verify correctness by comparing with scalar WMV2 IDCT output under edge coefficients.

### `sources/multimedia/ffmpeg/libavcodec/mips/xvid_idct_mmi.c`
- **Purpose:** Loongson MMI-optimized Xvid-style IDCT core plus put/add wrappers.
- **Important symbols/configuration:** Accuracy/rounding constants (`BITS_INV_ACC`, `SHIFT_*`, `RND_*`), aligned coefficient tables (`tg_1_16`, `rounder_0`, `tab_i_04_mmi`), large asm macros `DCT_8_INV_ROW_MMI` and `DCT_8_INV_COL`.
- **Dependencies:** `idctdsp_mips.h` clamping helpers (`ff_put_pixels_clamped_mmi`, `ff_add_pixels_clamped_mmi`), `xvididct_mips.h`, alignment utilities.
- **Integration role:** Backend for `IDCTDSPContext` when xvid IDCT is selected on MMI-capable MIPS.
- **Risks:** Heavy macroized inline asm is brittle and hard to modify safely; correctness depends on fixed-point scaling constants and table integrity.
- **Study notes:** `ff_xvid_idct_mmi` computes transform in-place; `ff_xvid_idct_put_mmi`/`add_mmi` only differ in final pixel combine path.

### `sources/multimedia/ffmpeg/libavcodec/mips/xvididct_init_mips.c`
- **Purpose:** Installs MMI Xvid IDCT callbacks into `IDCTDSPContext`.
- **Important symbols/configuration:** `ff_xvid_idct_init_mips`, `have_mmi(cpu_flags)`, assignments to `idct_put`, `idct_add`, `idct`, and `perm_type = FF_IDCT_PERM_NONE`.
- **Dependencies:** CPU feature detection and prototypes in `xvididct_mips.h`.
- **Integration role:** Dispatch glue selecting the MMI Xvid IDCT implementation.
- **Risks:** Assumes permutation contract of implementation; incorrect `perm_type` would corrupt downstream block interpretation.
- **Study notes:** Small but important for transform ABI correctness.

### `sources/multimedia/ffmpeg/libavcodec/mips/xvididct_mips.h`
- **Purpose:** Prototype header for MMI Xvid IDCT entry points.
- **Important symbols/configuration:** `ff_xvid_idct_mmi`, `ff_xvid_idct_put_mmi`, `ff_xvid_idct_add_mmi`.
- **Dependencies:** Used by init and implementation files.
- **Integration role:** Declares the callable MIPS-optimized Xvid IDCT surface.
- **Risks:** Minimal; primarily a linkage/signature contract.
- **Study notes:** Include chain brings `IDCTDSPContext`-related types via `libavcodec/xvididct.h`; this header is intentionally narrow.


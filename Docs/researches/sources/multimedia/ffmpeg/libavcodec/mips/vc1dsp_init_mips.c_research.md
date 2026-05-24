# Research: sources/multimedia/ffmpeg/libavcodec/mips/vc1dsp_init_mips.c

Source group: `group-023451-0b04c0ab1c37`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/ffmpeg/libavcodec/mips/qpeldsp_mips.h`
- **Purpose:** Declaration hub for MIPS MSA quarter-pel (qpel) motion-compensation kernels used by MPEG-style decoders.
- **Important symbols/configuration:** Large prototype matrix encodes operation variant in function names: direction (`horiz`/`vert`/`hv`), block size (`8x8`, `16x16`, width 8/16), rounding (`no_rnd`), destination combine (`avg_dst`), and source averaging mode (`aver_src0` / `aver_src1` / `aver_hv_srcXY`).
- **Dependencies:** Includes `../mpegvideo.h`; relies on FFmpeg DSP type conventions (`uint8_t*`, `ptrdiff_t stride`).
- **Integration role:** Used by MIPS init code to wire architecture-specific qpel function pointers into codec DSP contexts.
- **Risks:** Very large API surface increases mismatch risk between declarations and implementations; name-encoded semantics are easy to misuse without a mapping table.
- **Study notes:** Build a naming glossary first (operation axes + mode bits) before tracing call sites.

### FILE: `sources/multimedia/ffmpeg/libavcodec/mips/simple_idct_mmi.c`
- **Purpose:** Loongson MMI (MMX-like MIPS SIMD) implementation of 8x8 simple IDCT plus `put`/`add` pixel writeback helpers.
- **Important symbols/configuration:** `W1..W7` cosine constants, `ROW_SHIFT/COL_SHIFT/DC_SHIFT`, aligned `W_arr` constant table, heavy inline-asm macros (`IDCT_ROW_COND_DC`, `IDCT_COL_CASE1/2`) for fast paths.
- **Dependencies:** `idctdsp_mips.h`, `constants.h`, `asmdefs.h`, `mmiutils.h`, `mem_internal.h`; output stages call `ff_put_pixels_clamped_mmi` / `ff_add_pixels_clamped_mmi`.
- **Integration role:** Provides `ff_simple_idct_8_mmi`, `ff_simple_idct_put_8_mmi`, `ff_simple_idct_add_8_mmi` for IDCTDSP initialization on MIPS/Loongson.
- **Risks:** Inline asm complexity and register constraints are fragile; correctness depends on exact rounding/bias behavior and architecture-specific instruction semantics.
- **Study notes:** Verify against scalar IDCT for DC-only and sparse-AC cases first; those are explicitly optimized here.

### FILE: `sources/multimedia/ffmpeg/libavcodec/mips/simple_idct_msa.c`
- **Purpose:** MSA intrinsic-based simple IDCT implementation with raw transform, `put`, and `add` variants.
- **Important symbols/configuration:** `weights` vector (cosine factors), two-stage 8x8 transform with transpose steps, DC/sparse shortcut via `select_vec` + `__msa_bmnz_v`, shifts `11` and `20` for row/column normalization.
- **Dependencies:** `generic_macros_msa.h` and `idctdsp_mips.h` macros/intrinsics.
- **Integration role:** Exports `ff_simple_idct_msa`, `ff_simple_idct_put_msa`, `ff_simple_idct_add_msa` for MSA-capable CPU paths.
- **Risks:** Duplicated transform logic across three routines can drift; subtle rounding differences vs reference implementation are the main regression risk.
- **Study notes:** Compare numeric path to MMI version: same algorithmic structure, different SIMD idioms.

### FILE: `sources/multimedia/ffmpeg/libavcodec/mips/vc1dsp_init_mips.c`
- **Purpose:** Runtime dispatcher wiring VC-1 DSP context to MMI/MSA implementations based on CPU flags.
- **Important symbols/configuration:** `FN_ASSIGN` macro fills both 8x8 and 16x16 mspel tables; `_MIPS_SIM != _ABIO32` guards some MMI transform assignments.
- **Dependencies:** `av_get_cpu_flags`, `have_mmi`, `have_msa`, `VC1DSPContext`, `vc1dsp_mips.h`, `config.h`.
- **Integration role:** Central entrypoint (`ff_vc1dsp_init_mips`) that decides which optimized functions replace generic VC-1 DSP hooks.
- **Risks:** Some MMI mspel modes are explicitly missing (`//FIXME`); MSA block only assigns selected functions (not full avg-path parity), so behavior depends on fallback layering.
- **Study notes:** Read this file together with `vc1dsp_mips.h` to understand exact function-pointer coverage.

### FILE: `sources/multimedia/ffmpeg/libavcodec/mips/vc1dsp_mips.h`
- **Purpose:** Public prototype contract for MIPS VC-1 DSP implementations (MMI + MSA).
- **Important symbols/configuration:** Full set of `put/avg vc1_mspel_mcXY` and `_16` variants for MMI, inverse transforms (normal + DC), overlap/loop filters, chroma MC, and MSA declarations generated partly via `FF_PUT_VC1_MSPEL_MC_MSA`.
- **Dependencies:** `libavcodec/vc1dsp.h` types and context expectations.
- **Integration role:** Shared declaration layer used by init and implementation files to bind symbols correctly.
- **Risks:** Header size and macro-generated declarations can hide omissions or signature drift.
- **Study notes:** Use as capability index: what exists in ABI, then confirm runtime assignment in init file.

### FILE: `sources/multimedia/ffmpeg/libavcodec/mips/vc1dsp_mmi.c`
- **Purpose:** Main Loongson MMI VC-1/WMV3 DSP backend: inverse transforms, overlap transforms, loop filters, mspel interpolation, and chroma MC.
- **Important symbols/configuration:**  
  - Transform macros `VC1_INV_TRANCS_8_TYPE1/TYPE2` and many inline-asm kernels for 8x8/8x4/4x8/4x4 + DC-only paths.  
  - Scalar overlap/filter helpers (`ff_vc1_[hv]_overlap_mmi`, `vc1_filter_line`, `vc1_loop_filter`).  
  - Massive macro-generated mspel pipeline (`VC1_SHIFT2`, `MSPEL_FILTER13_*`, `VC1_MSPEL_MC`, `DECLARE_FUNCTION`) with rounding/bias tuning and 16-bit intermediate buffers.  
  - Chroma interpolation macros `CHROMA_MC_8_MMI` / `CHROMA_MC_4_MMI`.
- **Dependencies:** `constants.h` (packed constants), `hpeldsp_mips.h` base pixel ops, `mmiutils.h` asm helpers, `avassert/av_clip`.
- **Integration role:** Supplies most functions assigned by `ff_vc1dsp_init_mips` for MMI CPUs.
- **Risks:** High complexity and heavy macro/asm metaprogramming make maintenance and auditing difficult; subtle bias/shift math is error-prone; ABI-guarded sections create architecture-dependent coverage.
- **Study notes:** Treat as subsystems: (1) inverse transform, (2) in-loop/overlap filters, (3) mspel/chroma MC. Validate each separately.

### FILE: `sources/multimedia/ffmpeg/libavcodec/mips/vc1dsp_msa.c`
- **Purpose:** MSA implementation of selected VC-1 DSP paths (inverse transforms and put-mode mspel interpolation).
- **Important symbols/configuration:**  
  - `ff_vc1_inv_trans_8x8_msa`, `ff_vc1_inv_trans_4x8_msa`, `ff_vc1_inv_trans_8x4_msa` with explicit constant-vector math.  
  - `put_vc1_mspel_mc_h_v_msa` generic bicubic filter core using `para_value` and `shift_value` tables; wrappers generated by `PUT_VC1_MSPEL_MC_MSA`.
- **Dependencies:** `vc1dsp_mips.h`, `constants.h`, `generic_macros_msa.h`.
- **Integration role:** In init, MSA overrides some MMI/generic functions, especially missing MMI mspel diagonal modes.
- **Risks:** Only put-path mspel wrappers are present (no avg counterparts in this file); correctness depends on exact rounding compatibility with VC-1 spec and other backends.
- **Study notes:** Compare filter coefficients and shift handling with MMI `MSPEL_FILTER13_*` macros to confirm parity.

### FILE: `sources/multimedia/ffmpeg/libavcodec/mips/videodsp_init.c`
- **Purpose:** MIPS-specific VideoDSP init; currently provides only a prefetch callback.
- **Important symbols/configuration:** `prefetch_mips()` issues `pref` on two cache lines per row; `ff_videodsp_init_mips()` installs it when `have_msa(cpu_flags)`.
- **Dependencies:** `libavutil/mips/cpu.h`, `asmdefs.h`, `videodsp.h`, `config.h`.
- **Integration role:** Hooks low-level memory prefetch optimization into generic `VideoDSPContext`.
- **Risks:** Prefetch strategy is fixed and heuristic; may be neutral or suboptimal on some microarchitectures even when MSA is available.
- **Study notes:** Small file but important for memory behavior; useful to benchmark with/without prefetch on target Loongson cores.


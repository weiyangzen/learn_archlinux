# Research: sources/multimedia/ffmpeg/libavcodec/x86/vvc/sao_10bit.asm

Source group: `group-023485-9f818846b0db`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/ffmpeg/libavcodec/x86/vvc/Makefile`
- **Purpose:** Registers x86 VVC decoder assembly objects and clean targets for this subdir.
- **Important symbols/config:** `X86ASM-OBJS-$(CONFIG_VVC_DECODER)` gates all listed objects on VVC decoder enablement; clean rule removes generated suffix targets in both `x86/vvc` and shared `x86/h26x`.
- **Dependencies:** Pulls VVC-specific asm/object files plus shared H26x helpers (`h2656dsp.o`, `h2656_inter.o`).
- **Integration role:** Build-system entrypoint wiring SIMD modules into libavcodec when VVC is enabled.
- **Risks:** Missing object here silently drops optimized codepaths; cross-dir clean pattern coupling to `h26x` layout can break if directory naming changes.
- **Study notes:** Use this as the index of performance-critical VVC x86 modules.

### `sources/multimedia/ffmpeg/libavcodec/x86/vvc/alf.asm`
- **Purpose:** AVX2 ALF (Adaptive Loop Filter) filtering and classification kernels for VVC luma/chroma.
- **Important symbols/config:**  
  - `ALF_FILTER` macro emits `vvc_alf_filter_{luma,chroma}_{8,10,12}` variants.  
  - `ALF_CLASSIFY_GRAD` + `ALF_CLASSIFY` emit classify pipeline (`*_classify_grad_*bpc`, `*_classify_*bpc`).  
  - Border/VB handling via `GET_SRCS`, `SHIFT_VB`, `FILTER_VB`, `vb_pos` logic.  
  - Constants/tables: `param_shuffe_*`, `CLASSIFY_SHUFFE`, `ARG_VAR_SHUFFE`, `pd_64`, `dd448`, etc.
- **Dependencies:** `x86util.asm` macros (`cglobal`, `CLIPW`, register ABI helpers), external constants (`pd_64`), C-side callers in `dsp_init.c`.
- **Integration role:** Provides core ALF reconstruction primitives selected at runtime for AVX2.
- **Risks:** Very macro-dense; subtle ABI/register-swap differences (`WIN64`, `ps`) are fragile. VB edge conditions are complex and easy to regress.
- **Study notes:** Read top-down by macro layers (`LOAD_*` → `FILTER` → `ALF_FILTER`; separately `ALF_CLASSIFY_*` chain).

### `sources/multimedia/ffmpeg/libavcodec/x86/vvc/dmvr.asm`
- **Purpose:** AVX2 DMVR interpolation kernels (base/h/v/hv) for 8/10/12-bit VVC.
- **Important symbols/config:**  
  - Generated entrypoints: `vvc_dmvr_*`, `vvc_dmvr_h_*`, `vvc_dmvr_v_*`, `vvc_dmvr_hv_*`.  
  - `pstride (bd / 10 + 1)` controls source byte step by bit depth.  
  - Bilinear path built from `LOAD_COEFFS`, `LOAD_SHIFT`, `BILINEAR`.
- **Dependencies:** `x86util.asm`, fixed `MAX_PB_SIZE`, function pointers assigned in `dsp_init.c`.
- **Integration role:** Produces intermediate int16 DMVR prediction buffers used by inter prediction refinement.
- **Risks:** Width-tail handling depends on block multiples and `OFFSET_TO_W4`; correctness tied to VVC-valid sizes. Bit-depth-dependent shifts are easy to mis-tune.
- **Study notes:** Compare `DMVR_AVX2` vs `DMVR_H/V/HV_AVX2` to see plain load/convert vs interpolation math.

### `sources/multimedia/ffmpeg/libavcodec/x86/vvc/dsp_init.c`
- **Purpose:** Runtime dispatch table initializer binding x86 SIMD VVC DSP functions by bit depth and CPU flags.
- **Important symbols/config:**  
  - Feature gates: `EXTERNAL_SSE4`, `EXTERNAL_AVX2_FAST`.  
  - Init macros: `AVG_INIT`, `DMVR_INIT`, `MC_LINK*`, `OF_INIT`, `ALF_INIT`, `SAO_INIT`, `SAD_INIT`.  
  - Prototypes for asm symbols (DMVR/ALF/SAO/MC wrappers).
- **Dependencies:** `libavutil/cpu.h`, `libavutil/x86/cpu.h`, VVC DSP context headers, shared h2656 x86 kernels.
- **Integration role:** Central wiring point from generic decoder pipeline (`VVCDSPContext`) to optimized x86 implementations.
- **Risks:** Macro-heavy pointer linking can hide mismatches; wrong bd/capability mapping causes bad-function selection rather than compile error.
- **Study notes:** This is the best file for understanding “which asm routine is used when”.

### `sources/multimedia/ffmpeg/libavcodec/x86/vvc/mc.asm`
- **Purpose:** AVX2 motion-compensation averaging kernels (`avg`, `w_avg`) over VVC block widths.
- **Important symbols/config:**  
  - Width dispatch via generated jump tables (`AVG_JMP_TABLE`).  
  - Exported functions: `vvc_avg_{8,10,12}` and `vvc_w_avg_{8,10,12}` variants.  
  - Macros `AVG_FN`, `AVG`, `W_AVG` encode per-width loops and clipping.
- **Dependencies:** `x86util.asm`; shared assumptions like `MAX_PB_SIZE*2` source stride.
- **Integration role:** Combines two int16 predictors into destination pixels for inter prediction/blending.
- **Risks:** Width decoding via `tzcnt` implies power-of-two width classes; unsupported widths would misdispatch if called incorrectly.
- **Study notes:** Trace from `VVC_AVG_AVX2`/`VVC_W_AVG_AVX2` into `.w2..w128` labels to understand block-size specialization.

### `sources/multimedia/ffmpeg/libavcodec/x86/vvc/of.asm`
- **Purpose:** AVX2 BDOF (bi-directional optical flow) application for luma prediction refinement.
- **Important symbols/config:**  
  - Wrappers: `vvc_apply_bdof_{8,10,12}` with shared core label `vvc_apply_bdof_avx2`.  
  - Gradient/profile accumulation macros: `BDOF_PROF_GRAD`, `BDOF_VX_VY`, `APPLY_BDOF_MIN_BLOCK`.  
  - Uses stack ring-buffer (`BDOF_STACK_SIZE`) for per-line gradient differences.
- **Dependencies:** `x86util.asm`, fixed source stride (`SRC_STRIDE`), called through `OF_INIT` in dsp init.
- **Integration role:** Post-processes two predictors (`src0`,`src1`) to produce compensated output block.
- **Risks:** High algorithmic complexity with signed shifts/log2 approximations and many shuffle paths; sensitive to ABI differences and block-height assumptions (notably 8/16 paths).
- **Study notes:** Start at `VVC_OF_AVX2` wrappers, then inspect one mini-block flow (`BDOF_MINI_BLOCKS`).

### `sources/multimedia/ffmpeg/libavcodec/x86/vvc/sad.asm`
- **Purpose:** AVX2 SAD for DMVR candidate evaluation.
- **Important symbols/config:**  
  - Single entrypoint `vvc_sad` (`ff_vvc_sad_avx2` from C prototype).  
  - Uses `ROWS=2`; comments state only even-row SAD and valid sizes `8x16`, `16x8`, `16x16`.  
  - Core helpers: `MIN_MAX_SAD`, `HORIZ_ADD`.
- **Dependencies:** `x86util.asm`, `MAX_PB_SIZE` addressing model, hooked by `SAD_INIT`.
- **Integration role:** Fast cost metric inside DMVR search/refinement loop.
- **Risks:** Assumes constrained block geometries and row stepping; caller misuse on other sizes may produce incorrect results.
- **Study notes:** Key logic is offset construction from `(dx,dy)` and split width paths (`vvc_sad_8` vs `vvc_sad_16`).

### `sources/multimedia/ffmpeg/libavcodec/x86/vvc/sao.asm`
- **Purpose:** AVX2 SAO band/edge filters for 8-bit path (plus width-specialized variants).
- **Important symbols/config:**  
  - Delegates to shared macros in `h2656_sao.asm` via `H2656_SAO_BAND_FILTER` / `H2656_SAO_EDGE_FILTER`.  
  - Generates functions for widths 8..128 with XMM/YMM splits.
- **Dependencies:** Shared H26x SAO macro implementation file; CPU-gated by `HAVE_AVX2_EXTERNAL`.
- **Integration role:** Supplies 8-bit SAO function family wired into `c->sao.*_filter[]`.
- **Risks:** Most logic is inherited from shared include; regressions can originate outside this file.
- **Study notes:** Treat this as a thin instantiation layer, not standalone algorithm source.

### `sources/multimedia/ffmpeg/libavcodec/x86/vvc/sao_10bit.asm`
- **Purpose:** AVX2 SAO band/edge filters for high bit depth (10/12-bit).
- **Important symbols/config:**  
  - Includes `h2656_sao_10bit.asm` and instantiates `VVC_SAO_BAND_FILTER_FUNCS_AVX2` and `VVC_SAO_EDGE_FILTER_FUNCS_AVX2` for bit depths 10 and 12.  
  - Width coverage 8..128 with per-width shift parameter.
- **Dependencies:** Shared 10-bit H26x SAO macro backend; runtime dispatch from `dsp_init.c`.
- **Integration role:** High-bit-depth SAO backend for VVC decoder post-filtering.
- **Risks:** Parameterized shift table values must match bit-depth math; errors would manifest as subtle banding/clipping artifacts.
- **Study notes:** Pair review with shared include file to understand actual per-pixel arithmetic.


# Research: sources/multimedia/ffmpeg/libavcodec/aarch64/vvc/alf_template.c

Source group: `group-023417-96939f589356`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/ffmpeg/libavcodec/aarch64/vvc/Makefile`
- **Purpose:** Wires AArch64 VVC decoder objects into FFmpeg’s build, separating baseline init, NEON paths, and SME2 paths.
- **Important symbols/config:**
  - `OBJS-$(CONFIG_VVC_DECODER) += aarch64/vvc/dsp_init.o`
  - `NEON-OBJS-$(CONFIG_VVC_DECODER)` adds `alf.o`, `inter.o`, `sad.o`, plus shared h26x epel/qpel/sao NEON objects.
  - `SME2-OBJS-$(CONFIG_VVC_DECODER) += aarch64/vvc/inter_sme2.o`
- **Dependencies:** Build-time CPU feature partitions (NEON/SME2), and `CONFIG_VVC_DECODER`.
- **Integration role:** Entry point that ensures runtime dispatch code (`dsp_init.o`) and ISA-specific kernels are present for VVC decode.
- **Risks:** If object lists drift from `dsp_init.c` function assignments, runtime may select missing symbols on some feature combos.
- **Study notes:** Start from this file when mapping “which optimized path is even compiled”.

---

## FILE: `sources/multimedia/ffmpeg/libavcodec/aarch64/vvc/alf.S`
- **Purpose:** NEON ALF primitives for VVC: luma/chroma per-block filter kernels plus gradient/classification helpers.
- **Important symbols/config:**
  - Exported filter kernels: `ff_alf_filter_luma_kernel_{8,10,12}_neon`, `ff_alf_filter_chroma_kernel_{8,10,12}_neon`.
  - Classification exports: `ff_alf_classify_sum_neon`, `ff_alf_classify_grad_{8,10,12}_neon`.
  - Constants: `ALF_BLOCK_SIZE`, gradient step/border/stride macros used by classify logic.
  - Reusable macros encapsulate clip/filter accumulation and VB-near rounding behavior.
- **Dependencies:** `libavutil/aarch64/asm.S` macro framework; C template calls from `alf_template.c`; VVC ALF coefficient layout assumptions.
- **Integration role:** Provides the hot inner loops called by C wrappers in `alf_template.c`, then selected in `dsp_init.c`.
- **Risks:**
  - `ff_alf_classify_grad_10_neon` appears empty in this snippet; if truly empty in source, 10-bit classification can break.
  - Subtle VB boundary handling (`is_near_vb` path changes shift from 7 to 10) is correctness-critical.
  - Heavy macro indirection makes register-lifetime bugs hard to spot.
- **Study notes:** Verify bit-depth-specific entrypoints all map to real bodies; then validate VB edge cases against scalar/reference ALF.

---

## FILE: `sources/multimedia/ffmpeg/libavcodec/aarch64/vvc/alf_template.c`
- **Purpose:** Bit-depth-templated C orchestration around ALF assembly kernels (block traversal, VB boundary pointer shaping, class decision logic).
- **Important symbols/config:**
  - Declares NEON asm kernels (`ff_alf_filter_*_kernel_*_neon`, `ff_alf_classify_grad_*_neon`).
  - `alf_filter_luma/chroma_*_neon`: builds neighbor pointer arrays (`p0..p6` / `p0..p4`) and applies VB proximity rules.
  - `alf_get_idx`: class/transpose derivation from directional sums, including overflow-safe `uint64_t` comparison.
  - `alf_classify_*_neon`: two-stage classify (`ff_alf_classify_grad` then `ff_alf_classify_sum_neon` + `alf_get_idx`).
  - SME2 luma wrapper: `alf_filter_luma_*_sme2` fast path for `width>=16 && height>=16`, else NEON fallback.
- **Dependencies:** `bit_depth_template.c` macros/types (`pixel`, `FUNC/FUNC2`), ALF constants from VVC headers, asm symbols from `alf.S`/`inter_sme2.S`.
- **Integration role:** Bridges high-level DSP API and low-level kernels; owns block iteration and function-selection fallback logic.
- **Risks:**
  - Correctness depends on exact pointer rewrites near VB; off-by-one here causes visible artifacts.
  - `gradient_tmp` cast between `int*` and `int16_t*` relies on caller allocation discipline.
  - SME2 path is compile-guarded and runtime-gated; mismatched guards/dispatch can silently drop optimization.
- **Study notes:** Read together with `dsp_init.c` to understand when NEON vs SME2 path is selected.

---

## FILE: `sources/multimedia/ffmpeg/libavcodec/aarch64/vvc/dsp_init.c`
- **Purpose:** Runtime dispatch table initialization for AArch64 VVC DSP operations across bit depths and CPU features.
- **Important symbols/config:**
  - `ff_vvc_dsp_init_aarch64(VVCDSPContext *c, int bd)` is the central installer.
  - Uses `av_get_cpu_flags()`, `have_neon()`, `have_i8mm()`, `have_sme2()`, `have_sme_i16i64()`.
  - Includes `alf_template.c` three times for `BIT_DEPTH` 8/10/12.
  - Populates many `c->inter.put[...]` variants (pel/qpel/epel, h/v/hv, uni/weighted), plus DMVR/BDOF/SAO/ALF/SAD hooks.
  - `W_AVG_FUN` wrappers pack args to avoid Apple stack-ABI divergence for asm calls.
- **Dependencies:** VVC DSP context layout (`libavcodec/vvc/dsp.h`), inter/sao/h26x asm symbols, ALF template outputs.
- **Integration role:** Single point connecting decoder core with architecture-optimized function pointers.
- **Risks:**
  - Large manual assignment matrix is error-prone (wrong slot, missing width case, inconsistent bd coverage).
  - Feature-gated overrides (i8mm/SME2) can mask bugs unless tested on multiple CPU classes.
  - Wrapper packing (`w0_w1`, `offset_shift`) must match asm unpack semantics exactly.
- **Study notes:** For any runtime behavior issue, confirm table slot assignment first before debugging assembly.

---

## FILE: `sources/multimedia/ffmpeg/libavcodec/aarch64/vvc/inter.S`
- **Purpose:** Main NEON implementation file for VVC inter-prediction helpers: average/weighted-average, DMVR, BDOF, and many luma/chroma h/v/hv filter kernels across widths/bit-depths.
- **Important symbols/config:**
  - Averaging: `ff_vvc_avg_{8,10,12}_neon`, `ff_vvc_w_avg_{8,10,12}_neon`.
  - DMVR: `ff_vvc_dmvr_*_neon` (base/h/v/hv, per bit-depth variants).
  - BDOF pipeline: gradient filters, derive `vx/vy`, and apply blocks (`ff_vvc_apply_bdof_*_neon`).
  - Motion-comp kernels: extensive `ff_vvc_put_luma_*` and `ff_vvc_put_chroma_*` for h/v/hv and variable widths.
  - Key constants: `VVC_MAX_PB_SIZE=128`, `BDOF_BLOCK_SIZE=16`, `BDOF_MIN_BLOCK_SIZE=4`.
- **Dependencies:** `asm.S` macro system; filter coefficient tables (e.g., `ff_vvc_inter_luma_dmvr_filters`); dispatch hookups in `dsp_init.c`.
- **Integration role:** Provides nearly all hot-path per-pixel math used by VVC motion compensation and refinement stages.
- **Risks:**
  - High complexity and macro density raise maintenance risk; tiny shift/stride mistakes can corrupt output.
  - Many kernels assume width sets allowed by spec (often 8/16 or multiples); invalid caller dimensions are hazardous.
  - Significant stack/temp buffer usage in BDOF paths; ABI/stack alignment must remain exact.
- **Study notes:** Analyze by subsystem (avg, DMVR, BDOF, put-filters) instead of top-to-bottom; each subsystem is mostly self-contained.

---

## FILE: `sources/multimedia/ffmpeg/libavcodec/aarch64/vvc/inter_sme2.S`
- **Purpose:** SME2-accelerated ALF luma filter implementations for 8/10/12-bit (10/12 under `HAVE_SME_I16I64`).
- **Important symbols/config:**
  - `ENABLE_SME2`, optional `ENABLE_SME_I16I64`.
  - Exported: `ff_vvc_alf_filter_luma_8_sme2`, `ff_vvc_alf_filter_luma_10_sme2`, `ff_vvc_alf_filter_luma_12_sme2`.
  - Uses ZA accumulation (`sdot` into `za.d[...]`) and predication for width tails.
  - Macros compute neighbor offsets by VB-relative state, grouped into three coefficient groups.
- **Dependencies:** SME2-capable toolchain/CPU, `asm.S` SME entry/exit helpers, C wrapper in `alf_template.c`, dispatch in `dsp_init.c`.
- **Integration role:** Optional fast path replacing NEON luma ALF on sufficiently large blocks when runtime CPU features allow.
- **Risks:**
  - Complex predication/tail handling and packed-offset logic are correctness-sensitive.
  - Compile/runtime feature mismatch can lead to unavailable symbols or dead code paths if guards are misconfigured.
  - Two code paths (8-bit byte loads vs 10/12-bit halfword loads) must stay behaviorally aligned.
- **Study notes:** Validate against NEON outputs for VB-boundary rows and odd widths; those are highest-risk zones.

---

## FILE: `sources/multimedia/ffmpeg/libavcodec/aarch64/vvc/sad.S`
- **Purpose:** NEON SAD helper (`ff_vvc_sad_neon`) for VVC block matching.
- **Important symbols/config:**
  - Inputs include `dx/dy` offset handling and `block_w/block_h`.
  - Uses fixed-buffer stride assumption via `VVC_MAX_PB_SIZE`.
  - Supports width branches for 8 and 16 (comment notes no `>16` per spec).
- **Dependencies:** Called via `c->inter.sad` assignment in `dsp_init.c`; relies on int16 source buffers prepared by inter pipeline.
- **Integration role:** Cost metric primitive used by motion refinement/search logic.
- **Risks:**
  - Width assumption is hardcoded; caller passing unexpected width would be unsafe.
  - Offset arithmetic (`dx/dy` transformed around `4`) is easy to misuse if external conventions change.
- **Study notes:** Good first target for unit tests: deterministic, small API, and easy scalar cross-check.


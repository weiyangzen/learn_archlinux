# Research: sources/multimedia/ffmpeg/libavcodec/loongarch/hevcdsp_init_loongarch.c

Source group: `group-023434-b4a40d1f5cc7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/ffmpeg/libavcodec/loongarch/hevc_mc_bi_lsx.c`

- **Purpose:** LSX SIMD implementation of HEVC **bi-prediction** motion compensation for 8-bit paths. Combines an 8-bit predictor (`src`) with a 16-bit intermediate predictor (`src_16bit`) for pel/qpel/epel, in copy/h/v/hv modes.
- **Important symbols/config:**
  - `hevc_bi_rnd_clip(...)`: core combine path (`vsadd_h` + rounded narrowing to `uint8`).
  - `ff_hevc_mask_arr`: shuffle masks for packed horizontal tap windows.
  - Width-specialized kernels (`*_4w`, `*_6w`, ... `*_64w`) and composition wrappers (`24w = 16w+8w`, etc.).
  - Export macros: `BI_MC_COPY`, `BI_MC`, `BI_MC_HV` generate public `ff_hevc_put_hevc_bi_*_lsx` entrypoints.
- **Dependencies:** `loongson_intrinsics.h` (LSX intrinsics/macros), `hevcdsp_lsx.h` (filter tables like `ff_hevc_qpel_filters`, `ff_hevc_epel_filters`, constants like `MAX_PB_SIZE`).
- **Integration role:** Provides function bodies consumed by HEVC DSP dispatch tables (`put_hevc_qpel_bi`, `put_hevc_epel_bi`) during LoongArch init.
- **Risks/edge cases:** Heavy pointer/stride arithmetic and height-tail branching (`>>3`, `>>2`, `>>1`, residual loops) are error-prone; correctness depends on exact block-size/height contracts and filter phase selection.
- **Study notes:** Start from generated `ff_hevc_put_hevc_bi_*` wrappers, then trace into `hevc_hz_*`, `hevc_vt_*`, `hevc_hv_*`; treat `hevc_bi_rnd_clip` as the final normalization stage.

## `sources/multimedia/ffmpeg/libavcodec/loongarch/hevc_mc_uni_lsx.c`

- **Purpose:** LSX SIMD implementation of HEVC **uni-prediction** (single reference, non-weighted) for selected qpel/epel h/v/hv paths.
- **Important symbols/config:**
  - `ff_hevc_mask_arr` (3 mask banks) supports 8-wide and split 4-wide shuffle layouts.
  - `common_hz_8t_*`, `common_vt_8t_*`, `common_vt_2t_*`: reusable horizontal/vertical kernels.
  - `hevc_hv_8t_*`, `hevc_hv_4t_*`: combined h+v filtering kernels.
  - `UNI_MC` and `UNI_MC_HV` export `ff_hevc_put_hevc_uni_*_lsx`.
- **Dependencies:** Same LSX intrinsics layer and HEVC filter tables (`ff_hevc_*pel_filters`).
- **Integration role:** Backs `put_hevc_qpel_uni` / `put_hevc_epel_uni` slots in `HEVCDSPContext`.
- **Risks/edge cases:** Coverage is intentionally partial per width/direction; dispatcher must only bind supported shapes. Multiple specialized kernels for small heights (`2`, `6`, or `height % 4 == 0`) require careful call-site constraints.
- **Study notes:** Compare with bi/uni-w files: uni path writes filtered pixels directly (no second predictor add), so rounding/clip stages are simpler.

## `sources/multimedia/ffmpeg/libavcodec/loongarch/hevc_mc_uniw_lsx.c`

- **Purpose:** LSX SIMD implementation of **weighted uni-prediction**, focused here on HV (horizontal+vertical) paths.
- **Important symbols/config:**
  - Core kernel `hevc_hv_8t_8x2_lsx(...)` processes qpel HV with `weight`, `offset`, `rnd_val`.
  - Weight pipeline: filter accumulation → shift → multiply by `weight` → rounded shift (`rnd_val`) → add `offset` → clamp to 8-bit.
  - `UNI_W_MC_HV` exports `ff_hevc_put_hevc_uni_w_qpel_hv{8..64}_8_lsx`; shift computed as `denom + 14 - 8`.
- **Dependencies:** LSX intrinsics, HEVC qpel filter tables, dispatcher-provided weighting parameters.
- **Integration role:** Supplies `put_hevc_qpel_uni_w` HV entries for 8-bit LoongArch LSX.
- **Risks/edge cases:** Integer-range behavior depends on correct `denom/weight/offset` contract from HEVC spec path; wrong shift/offset handling would produce visible luminance bias or clipping artifacts.
- **Study notes:** This file is the weighted counterpart of uni HV kernels; review alongside call-site parameter derivation in decoder weighting logic.

## `sources/multimedia/ffmpeg/libavcodec/loongarch/hevcdsp_init_loongarch.c`

- **Purpose:** Runtime dispatch initializer for LoongArch HEVC DSP (`HEVCDSPContext`) based on CPU features (`LSX`, `LASX`) and `bit_depth`.
- **Important symbols/config:**
  - `ff_hevc_dsp_init_loongarch(HEVCDSPContext *c, int bit_depth)`.
  - Feature gates: `have_lsx(cpu_flags)`, `have_lasx(cpu_flags)`.
  - Large matrix assignments into `put_hevc_qpel`, `put_hevc_epel`, `*_bi`, `*_uni`, `*_uni_w`, SAO, loop filters, IDCT, residual-add.
- **Dependencies:** `av_get_cpu_flags()`, `hevcdsp_lsx.h`, `hevcdsp_lasx.h`, and all exported function symbols from implementation units.
- **Integration role:** Central binding point connecting codec-generic HEVC decode flow to LoongArch-optimized kernels.
- **Risks/edge cases:** Manual pointer-table population is brittle (indexing, width slot mapping, missing fallbacks). LASX overrides must remain signature-compatible and semantically identical to LSX/base C behavior.
- **Study notes:** Verify behavior by checking which table indices are intentionally left unset vs overridden, then cross-check with HEVC block-size index conventions.

## `sources/multimedia/ffmpeg/libavcodec/loongarch/hevcdsp_lasx.h`

- **Purpose:** LASX-side declaration header for HEVC optimized functions used by dispatcher overrides.
- **Important symbols/config:**
  - Prototype-generating macros: `PEL_UNI_W`, `UNI_MC`, `BI_MC`.
  - Declares LASX weighted-uni, uni, and selected bi entrypoints across width variants.
  - Declares `ff_hevc_idct_32x32_lasx`.
- **Dependencies:** `libavcodec/hevc/dsp.h` for shared HEVC DSP types/signatures.
- **Integration role:** Contract between LASX implementation files and `hevcdsp_init_loongarch.c` assignment logic.
- **Risks/edge cases:** Macro-generated prototypes can hide naming/signature mismatches; if declarations drift from definitions, init-time bindings may compile but fail linkage or call ABI expectations.
- **Study notes:** Use this file as the LASX capability map: compare declared symbols against LSX defaults and init overrides to understand what LASX accelerates.


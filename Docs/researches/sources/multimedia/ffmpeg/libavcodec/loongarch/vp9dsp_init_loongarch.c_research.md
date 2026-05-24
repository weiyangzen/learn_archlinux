# Research: sources/multimedia/ffmpeg/libavcodec/loongarch/vp9dsp_init_loongarch.c

Source group: `group-023437-21cd2a939e22`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/ffmpeg/libavcodec/loongarch/vp9_lpf_lsx.c`

**Purpose**
- LSX-optimized VP9 deblocking loop filter implementation for 8-bit paths on LoongArch.
- Implements horizontal/vertical edge filters for multiple edge shapes (`4`, `8`, `16`, mixed `44/48/84/88`) and both 8-pixel and 16-pixel pipelines.

**Important symbols / configuration**
- Core filter macros:
  - `LPF_MASK_HEV`: computes `mask` + high-edge-variance (`hev`) gating from neighborhood deltas.
  - `VP9_LPF_FILTER4_4W`: base 4-tap filtering on `p1 p0 | q0 q1`.
  - `VP9_FLAT4`, `VP9_FLAT5`: flatness tests deciding 8-tap/16-tap extension.
  - `VP9_FILTER8`: wider smoothing path when flatness allows.
- Transpose helpers:
  - `vp9_transpose_16x8_to_8x16`, `vp9_transpose_8x16_to_16x8`, `vp9_transpose_16x16`.
  - Used to reuse vertical-style SIMD logic for horizontal filtering.
- Public entrypoints exported via header:
  - `ff_loop_filter_{h,v}_*_lsx` variants.

**Dependencies**
- `libavcodec/vp9dsp.h`: VP9 DSP contracts and calling conventions.
- `libavutil/loongarch/loongson_intrinsics.h`: LSX vector intrinsics.
- `vp9dsp_loongarch.h`: local prototypes/macros.

**Integration role**
- Provides loop-filter function bodies that are registered in `ff_vp9dsp_init_loongarch()` for bpp=8.
- Critical post-prediction/transform stage quality path in VP9 decode.

**Risks**
- Heavy macro/intrinsic density makes correctness review difficult.
- Flatness/early-exit branches are performance-critical and easy to regress subtly.
- Many near-duplicate width/mix variants increase maintenance surface.

**Study notes**
- Read in this order: `LPF_MASK_HEV` → `VP9_LPF_FILTER4_4W` → `VP9_FLAT4/5` → one vertical function (e.g. `ff_loop_filter_v_8_8_lsx`) → one horizontal transpose-based function (e.g. `ff_loop_filter_h_16_8_lsx`).
- Compare early-exit paths vs full 8/16-tap paths to understand dataflow.

---

## `sources/multimedia/ffmpeg/libavcodec/loongarch/vp9_mc_lsx.c`

**Purpose**
- LSX-optimized VP9 motion compensation (MC) kernels:
  - 8-tap horizontal / vertical / hv filtering.
  - “put” and “avg” variants.
  - plain copy/avg block ops for full-pel paths.

**Important symbols / configuration**
- Filter coefficient table: `vp9_subpel_filters_lsx[3][15][8]`
  - 3 filter families: `REGULAR`, `SHARP`, `SMOOTH`.
  - 15 subpel phases (selected by `mx-1` / `my-1`).
- Shuffle mask table: `mc_filt_mask_arr` for lane extraction patterns.
- Core macros:
  - `HORIZ_8TAP_*`, `FILT_8TAP_DPADD_S_H`, `HORIZ_8TAP_FILT`.
- Generator macros:
  - `VP9_8TAP_LOONGARCH_LSX_FUNC`: emits all `ff_put_8tap_*` / `ff_avg_8tap_*` APIs per size+type.
  - `VP9_COPY_LOONGARCH_LSX_FUNC`: emits `ff_copy*` + `ff_avg*` full-pel helpers.

**Dependencies**
- `vp9dsp.h` enums/types (filter type indices, DSP signatures).
- LSX intrinsics header for vector math/shuffles.
- `vp9dsp_loongarch.h` for shared declarations.

**Integration role**
- Supplies all MC function implementations assigned into `VP9DSPContext.mc[][][][][]` by init code.
- Covers block widths 4/8/16/32/64 and both interpolation and blend-with-destination flows.

**Risks**
- Indexing assumes valid subpel phase (`mx`, `my` in 1..15); invalid inputs would index outside table.
- Many specialized kernels can diverge behavior if one path is patched inconsistently.
- High reliance on packed shuffle patterns; off-by-one byte-lane bugs are hard to diagnose.

**Study notes**
- Start from generated public APIs at bottom (macro expansions), then trace to `common_*` helpers.
- For correctness, follow one width end-to-end (e.g. `8w`) across `hz`, `vt`, `hv`, then `avg` variants.
- Keep an eye on normalization steps (`>>7`, saturation, xor 128 re-bias).

---

## `sources/multimedia/ffmpeg/libavcodec/loongarch/vp9dsp_init_loongarch.c`

**Purpose**
- Runtime binding of VP9 DSP function pointers to LSX implementations when CPU supports LSX and `bpp == 8`.

**Important symbols / configuration**
- CPU gate: `have_lsx(av_get_cpu_flags())`.
- Registration macros:
  - `init_subpel*` for MC put/avg and filter families.
  - `init_copy`, `init_fpel` for full-pel copy/avg.
  - `init_intra_pred*`, `init_itxfm`, `init_idct`.
- Explicit loop filter assignments:
  - `dsp->loop_filter_8`, `dsp->loop_filter_16`, `dsp->loop_filter_mix2`.

**Dependencies**
- `libavutil/loongarch/cpu.h` for feature detection.
- `libavcodec/vp9dsp.h` for `VP9DSPContext` layout/enums.
- `vp9dsp_loongarch.h` for symbol declarations.

**Integration role**
- Central glue layer connecting decoder core to LoongArch-optimized VP9 kernels.
- Determines which acceleration paths become active at runtime.

**Risks**
- Missing assignment silently falls back (or leaves path unoptimized), hard to spot without coverage.
- Macro-heavy initialization can hide mismatched indices in multidimensional `mc` table.

**Study notes**
- Cross-check each assigned symbol exists in `vp9_mc_lsx.c` / loop-filter file.
- Validate matrix dimensions (`idx1/idx2/idxh/idxv`) against `VP9DSPContext` definition when auditing changes.

---

## `sources/multimedia/ffmpeg/libavcodec/loongarch/vp9dsp_loongarch.h`

**Purpose**
- Declaration hub for LoongArch VP9 DSP symbols used across init and implementation units.

**Important symbols / configuration**
- Prototype-generation macros matching `.c` generators:
  - `VP9_8TAP_LOONGARCH_LSX_FUNC`
  - `VP9_COPY_LOONGARCH_LSX_FUNC`
- Declares:
  - MC put/avg functions for all sizes/filter types.
  - Intra predictors (`vert/hor/dc/tm` etc.).
  - Loop filter variants.
  - IDCT add functions.

**Dependencies**
- Standard types (`stddef.h`, `stdint.h`).
- Assumes VP9 enums/constants from including C units (`FILTER_*`, transform/pred enums) are available where used.

**Integration role**
- Compile-time contract between implementations (`vp9_mc_lsx.c`, `vp9_lpf_lsx.c`, other vp9 loongarch files) and init wiring.
- Helps keep function naming scheme consistent across generated declarations/definitions.

**Risks**
- Declaration/definition drift is possible because many symbols are macro-generated in separate files.
- Wide API surface increases chance of stale prototypes during refactors.

**Study notes**
- Use this header as index of all LSX VP9 entrypoints, then map to implementation files.
- When adding/removing kernels, update both declaration macro coverage and init registration together.


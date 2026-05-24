# Research: sources/multimedia/ffmpeg/libavcodec/vp9dsp_template.c

Source group: `group-023399-0fd97bb4a89b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/ffmpeg/libavcodec/vp9data.c`
- **Purpose:** Central VP9 static data table unit: entropy trees, default probabilities, quantizer lookup tables, transform scan orders, neighbor maps, and model tables used by decode/adaptation paths.
- **Important symbols/config:**
  - Syntax trees: `ff_vp9_partition_tree`, `ff_vp9_segmentation_tree`, `ff_vp9_intramode_tree`, `ff_vp9_inter_mode_tree`, `ff_vp9_mv_joint_tree`, `ff_vp9_mv_class_tree`, `ff_vp9_mv_fp_tree`.
  - Default probs: `ff_vp9_default_probs`, `ff_vp9_default_coef_probs`, keyframe mode/partition tables.
  - Quantization: `ff_vp9_dc_qlookup`, `ff_vp9_ac_qlookup`.
  - Transform/scan: `ff_vp9_intra_txfm_type`, `ff_vp9_scans`, `ff_vp9_scans_nb` (+ per-size arrays).
  - Interp/filter helpers: `ff_vp9_filter_lut`, `ff_vp9_model_pareto8`.
- **Dependencies:** `vp9.h` enums/constants and `vp9data.h` declarations; `ProbContext` layout from decoder headers must match table shapes.
- **Integration role:** Read-only canonical constants consumed by bitstream parsing, coefficient decode, MV decode, dequant, and transform reconstruction.
- **Risks:** Extremely high brittleness to dimension/order mismatches; silent decode corruption if enum order changes or table indexing assumptions drift.
- **Study notes:** Verify each table axis against VP9 spec semantics and corresponding access sites in entropy decode/adaptation code before modifying anything.

## `sources/multimedia/ffmpeg/libavcodec/vp9data.h`
- **Purpose:** Public declarations for VP9 data tables/constants used across decoder modules.
- **Important symbols/config:** `extern` declarations mirror all major data in `vp9data.c`, including scan arrays, probs, trees, and quant lookup tables.
- **Dependencies:** Includes `vp9dec.h` for `ProbContext`, `FilterMode`, `TxfmType`, and size enums.
- **Integration role:** Type/shape contract between table definitions and all consumers.
- **Risks:** Header/source drift (wrong dimensions/types) can compile but misindex at runtime.
- **Study notes:** Treat as ABI-like internal contract; changes require coordinated update with all indexing code.

## `sources/multimedia/ffmpeg/libavcodec/vp9dec.h`
- **Purpose:** Core VP9 decoder state and API header for FFmpeg’s libavcodec VP9 path.
- **Important symbols/config:**
  - `ProbContext` probability model layout (critical for entropy decode/adapt).
  - `VP9Context` global/frame/thread state; `VP9TileData` per-tile decode scratch and counts.
  - `VP9Block`, `VP9Filter`, MV enums and decoder function prototypes.
- **Dependencies:** FFmpeg threading, pixel format, DSP, bitreader/range coder, shared VP9 structs (`vp9shared.h`, `cbs_vp9.h`, etc.).
- **Integration role:** Shared structural backbone joining parser, entropy decoder, reconstruction, loopfilter, and probability adaptation.
- **Risks:** Tight memory/layout coupling; thread-state misuse or mis-sized context arrays can cause hard-to-debug corruption.
- **Study notes:** Understand `prob_ctx`/`prob` and contextual caches (`above_*`, `left_*`) to reason about decode correctness and tile parallelism.

## `sources/multimedia/ffmpeg/libavcodec/vp9dsp.c`
- **Purpose:** Top-level VP9 DSP initializer and shared subpel filter coefficient storage.
- **Important symbols/config:**
  - `ff_vp9_subpel_filters[3][16][8]` for regular/sharp/smooth 8-tap interpolation.
  - `ff_vp9dsp_init()` dispatches by `bpp` then overrides with arch-specific optimized init.
- **Dependencies:** `vp9dsp.h`, architecture config macros, assert/util headers.
- **Integration role:** Installs function pointers used by prediction, MC, transforms, and loopfilter.
- **Risks:** Wrong init path (bit depth/arch/bitexact) can produce subtle numerical mismatches.
- **Study notes:** Validate initialization precedence (generic first, arch override second) when auditing platform differences.

## `sources/multimedia/ffmpeg/libavcodec/vp9dsp.h`
- **Purpose:** VP9 DSP interface contract (function pointer tables + init declarations).
- **Important symbols/config:**
  - `VP9DSPContext` tables: `intra_pred`, `itxfm_add`, loopfilter funcs, `mc`, `smc`.
  - `vp9_mc_func` and `vp9_scaled_mc_func` signatures define call convention.
  - Exposes `ff_vp9_subpel_filters`.
- **Dependencies:** `vp9.h` enum constants (`N_TXFM_SIZES`, `N_FILTERS`, etc.).
- **Integration role:** Decouples decode logic from implementation (C vs SIMD, bit depth variants).
- **Risks:** Function pointer dimensionality/index semantics are easy to misuse.
- **Study notes:** Keep mapping docs near call sites; most bugs here are index-order errors, not algorithm math.

## `sources/multimedia/ffmpeg/libavcodec/vp9dsp_10bpp.c`
- **Purpose:** Build-time instantiation unit for 10-bit DSP via template inclusion.
- **Important symbols/config:** `#define BIT_DEPTH 10`, `#define dctint int64_t`, includes `vp9dsp_template.c`.
- **Dependencies:** Template file and macros from included bit-depth infra.
- **Integration role:** Produces 10-bit C fallback implementations and init symbols.
- **Risks:** Template/macro changes can break one depth silently if not cross-tested.
- **Study notes:** Compare generated symbol set against 8/12-bit variants after template edits.

## `sources/multimedia/ffmpeg/libavcodec/vp9dsp_12bpp.c`
- **Purpose:** 12-bit template instantiation wrapper.
- **Important symbols/config:** `BIT_DEPTH 12`, `dctint int64_t`.
- **Dependencies:** Same template path as other bit-depth wrappers.
- **Integration role:** Provides 12-bit C fallback/dispatch targets.
- **Risks:** 12-bit path has special reuse of 10-bit init in template; this coupling is easy to miss.
- **Study notes:** Audit conditional sections marked `BIT_DEPTH == 12` for behavioral differences from 8/10-bit.

## `sources/multimedia/ffmpeg/libavcodec/vp9dsp_8bpp.c`
- **Purpose:** 8-bit template instantiation wrapper.
- **Important symbols/config:** `BIT_DEPTH 8`, `dctint int`.
- **Dependencies:** `vp9dsp_template.c`.
- **Integration role:** Baseline VP9 DSP C implementation for common 8-bit decode.
- **Risks:** Using narrower `dctint` than high-bit-depth variants means arithmetic assumptions must remain safe for 8-bit path.
- **Study notes:** If transform math changes, re-check overflow behavior across bit depths.

## `sources/multimedia/ffmpeg/libavcodec/vp9dsp_template.c`
- **Purpose:** Main macro-templated DSP implementation body for intra prediction, inverse transforms, loop filtering, MC, and scaled MC across bit depths.
- **Important symbols/config:**
  - Intra predictors: `vert_*`, `hor_*`, `tm_*`, directional predictors, DC family.
  - Inverse transforms: `idct*`, `iadst*`, `iwht*` wrappers and `itxfm_add` binding.
  - Loopfilter core: `loop_filter()` and size/mix wrappers.
  - MC core: copy/avg, 8-tap, bilinear, scaled variants; installs `mc`/`smc`.
  - Init entry: `FUNC(ff_vp9dsp_init)`.
- **Dependencies:** `bit_depth_template.c`, `vp9dsp.h`, `ff_vp9_subpel_filters`, many FFmpeg utility macros.
- **Integration role:** C-reference/fallback implementation and baseline for SIMD parity.
- **Risks:** Very macro-heavy; small edits can impact many generated functions; bit-depth conditionals create non-obvious behavior splits.
- **Study notes:** Trace generated init wiring first, then validate hot kernels (itxfm/mc/filter) with bitexact tests.

## `sources/multimedia/ffmpeg/libavcodec/vp9lpf.c`
- **Purpose:** Superblock-level VP9 loopfilter orchestration over Y/UV planes using precomputed masks and levels.
- **Important symbols/config:**
  - Core walkers: `filter_plane_cols()` and `filter_plane_rows()`.
  - Entry: `ff_vp9_loopfilter_sb()`.
  - Uses `filter_lut` (`mblim_lut`, `lim_lut`) and `lflvl->mask/level` to choose filter width/type.
- **Dependencies:** `vp9dec.h` (`VP9Context`, `VP9Filter`, DSP callbacks), frame buffers from `AVFrame`.
- **Integration role:** Bridges decoded per-block filter metadata to DSP edge filters in rasterized superblock order.
- **Risks:** Dense bitmask logic and chroma subsampling branches (`ss_h/ss_v`) are error-prone; off-by-one bugs can cause visible artifacts.
- **Study notes:** When debugging artifacts, inspect mask construction upstream plus exact `loop_filter_*` variant selected here.

## `sources/multimedia/ffmpeg/libavcodec/vp9mvs.c`
- **Purpose:** Motion vector candidate derivation, MV entropy decoding, and final MV fill for inter blocks.
- **Important symbols/config:**
  - Candidate search: `find_ref_mvs()` with neighborhood offsets per block size.
  - MV component parser: `read_mv_component()` using VP9 MV trees/probs.
  - Final API: `ff_vp9_fill_mv()`.
  - Uses `ff_vp9_mv_*_tree` from `vp9data.c`.
- **Dependencies:** Range coder (`vpx_rac`/`vp89_rac`), decoder context/state, progress sync for reference-frame MV access.
- **Integration role:** Supplies per-block/inter-subblock motion vectors feeding inter prediction/reconstruction.
- **Risks:** Complex candidate fallback and sign-bias scaling; file contains explicit `BUG` comments mirroring libvpx quirks, so behavior includes compatibility edge cases.
- **Study notes:** Preserve bitstream compatibility over “cleanups”; verify with conformance vectors before changing candidate order or high-precision rounding paths.


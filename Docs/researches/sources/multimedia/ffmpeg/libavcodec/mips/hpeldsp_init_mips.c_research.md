# Research: sources/multimedia/ffmpeg/libavcodec/mips/hpeldsp_init_mips.c

Source group: `group-023449-ddb577274d02`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/ffmpeg/libavcodec/mips/hevcpred_msa.c`

- **Purpose**
  - MIPS MSA-optimized HEVC intra prediction implementation for 4x4/8x8/16x16/32x32 blocks: planar, DC, and angular modes, plus boundary-neighbor preparation for decoding paths.

- **Important symbols / configuration**
  - `intra_pred_angle_up[]`, `intra_pred_angle_low[]`: HEVC angular mode slope tables.
  - `HEVC_PRED_PLANAR_16x2`: core macro used to vectorize planar prediction math for 16-wide slices.
  - Exported dispatch targets: `ff_hevc_intra_pred_planar_*_msa`, `ff_hevc_intra_pred_dc_msa`, `ff_pred_intra_pred_angular_*_msa`.
  - Full context-driven entry points: `ff_intra_pred_8_16x16_msa`, `ff_intra_pred_8_32x32_msa` (neighbor availability, constrained intra handling, optional smoothing, then final mode dispatch).

- **Dependencies**
  - HEVC decoder state/types from `libavcodec/hevc/dec.h` (`HEVCLocalContext`, `HEVCContext`, `HEVCSPS`, `HEVCPPS`, neighbor flags, `tab_mvf`, intra mode enums).
  - MSA vector macro layer in `libavutil/mips/generic_macros_msa.h`.
  - Local MIPS prediction declarations via `hevcpred_mips.h`.

- **Integration role**
  - Provides architecture-specific fast path backing `s->hpc.pred_planar[]`, `s->hpc.pred_dc`, `s->hpc.pred_angular[]`.
  - Couples low-level SIMD kernels with high-level HEVC neighbor-availability and constrained-intra logic in decode reconstruction.

- **Risks**
  - Very high complexity and macro density: correctness/regression risk is concentrated in boundary handling and mode-specific arithmetic.
  - Strong assumptions on block sizes (`4/8/16/32`) and `h`/`mode` domains; unsupported values can silently skip work in some paths.
  - In the shown excerpt, `ff_intra_pred_8_32x32_msa` references `pps` without it being in the function signature; this is either a local excerpt mismatch or a real compile-time issue.

- **Study notes**
  - Read in layers: (1) tiny block kernels, (2) angular upper/lower generators, (3) neighbor construction/smoothing pipeline, (4) final switch dispatch.
  - Cross-check with scalar HEVC intra reference behavior for constrained-intra and smoothing thresholds.

---

## `sources/multimedia/ffmpeg/libavcodec/mips/hpeldsp_init_mips.c`

- **Purpose**
  - Runtime function-table initializer for half-pel DSP (`HpelDSPContext`) on MIPS, selecting MMI and/or MSA implementations by CPU flags.

- **Important symbols / configuration**
  - `ff_hpeldsp_init_mips(HpelDSPContext *c, int flags)`.
  - Feature gates: `have_mmi(cpu_flags)`, `have_msa(cpu_flags)`.
  - Populates `put_pixels_tab`, `put_no_rnd_pixels_tab`, `avg_pixels_tab` for widths 16/8/4 and interpolation variants (base/x2/y2/xy2).

- **Dependencies**
  - CPU feature detection: `libavutil/mips/cpu.h`.
  - API struct: `../hpeldsp.h`.
  - MIPS symbol declarations: `hpeldsp_mips.h`.

- **Integration role**
  - Binding layer between generic codec motion-compensation code and architecture-specific kernels.

- **Risks**
  - `flags` parameter is currently unused.
  - Ordering matters: MSA assignments happen after MMI and override overlapping slots.

- **Study notes**
  - Compare table coverage carefully: MSA path intentionally omits `put_pixels_tab[2][0]` assignment here.

---

## `sources/multimedia/ffmpeg/libavcodec/mips/hpeldsp_mips.h`

- **Purpose**
  - Declaration hub for MIPS HpelDSP routines (MMI + MSA variants), including copy/avg/no-round and l2 helper interfaces.

- **Important symbols / configuration**
  - Public function prototypes grouped by width (16/8/4) and interpolation type (`_x2`, `_y2`, `_xy2`).
  - MMI l2 blend helpers (`ff_put_pixels*_l2_8_mmi`, `ff_avg_pixels*_l2_8_mmi`, `ff_put_no_rnd_pixels*_l2_8_mmi`).

- **Dependencies**
  - Includes `libavcodec/bit_depth_template.c` and standard FFmpeg integer/ptrdiff types from transitive headers.

- **Integration role**
  - Shared contract between init code and concrete implementation units (`hpeldsp_mmi.c`, `hpeldsp_msa.c`).

- **Risks**
  - Header includes a `.c` template file; unusual include style can increase coupling and include-order sensitivity.

- **Study notes**
  - Use this file as the symbol map when tracing which table entries in `ff_hpeldsp_init_mips` are expected to exist.

---

## `sources/multimedia/ffmpeg/libavcodec/mips/hpeldsp_mmi.c`

- **Purpose**
  - Loongson MMI implementation of half-pel pixel ops: put/avg/no-round and x2/y2/xy2 interpolation for 4/8/16 widths.

- **Important symbols / configuration**
  - Core primitives: `ff_put_pixels{4,8,16}_8_mmi`, `ff_avg_pixels{4,8,16}_8_mmi`.
  - Two-source linear blend helpers (`*_l2_8_mmi`) used by x2/y2 wrappers.
  - No-round variants use XOR trick around `pavgb` (`ff_put_no_rnd_pixels8_l2_8_mmi`).
  - `xy2` paths include MMI asm (`ff_put_pixels8_xy2_8_mmi`) and C fallbacks; several places marked `/* FIXME HIGH BIT DEPTH */`.

- **Dependencies**
  - `mmiutils.h` macros and register helper macros.
  - `constants.h` (e.g., `rnd_avg32`).
  - Byte-read helpers/macros like `AV_RN32`.

- **Integration role**
  - Supplies the MMI function set referenced from `hpeldsp_init_mips.c`.

- **Risks**
  - Many routines assume specific `h` parity/chunking (`i += 2`, blocks of 4 rows); odd/unexpected heights may be unsafe if called incorrectly.
  - `FIXME HIGH BIT DEPTH` indicates 8-bit-specific logic in several `xy2` routines.

- **Study notes**
  - Trace wrapper chains (`*_x2/_y2/_xy2`) to see reuse of l2 cores and where explicit C arithmetic paths diverge from SIMD paths.

---

## `sources/multimedia/ffmpeg/libavcodec/mips/hpeldsp_msa.c`

- **Purpose**
  - MSA SIMD implementation of HpelDSP copy, bilinear interpolation (horizontal/vertical/hv), no-round variants, and avg-with-destination variants.

- **Important symbols / configuration**
  - Internal kernels split by direction and width: `common_hz_*`, `common_vt_*`, `common_hv_*`.
  - Separate no-round kernels (`*_no_rnd_*`) and “and_aver_dst” kernels for avg paths.
  - Exported API functions: `ff_put_pixels*_*_msa`, `ff_put_no_rnd_pixels*_*_msa`, `ff_avg_pixels*_*_msa`.

- **Dependencies**
  - `generic_macros_msa.h` for load/store/pack/average helpers.
  - Declarations from `hpeldsp_mips.h`.

- **Integration role**
  - MSA backend selected by `ff_hpeldsp_init_mips`; used in motion-compensated prediction paths.

- **Risks**
  - Multiple functions dispatch only for specific heights (`h==16/8/4` etc.); unsupported heights result in no processing in these wrappers.
  - Heavy macro abstraction complicates debugging and static reasoning about lane order/packing.

- **Study notes**
  - Start by mapping exported functions to one internal kernel each; then inspect only that kernel’s width/height assumptions.

---

## `sources/multimedia/ffmpeg/libavcodec/mips/idctdsp_init_mips.c`

- **Purpose**
  - Runtime initializer for `IDCTDSPContext` on MIPS, selecting MMI/MSA IDCT and clamp/add helpers based on CPU and codec settings.

- **Important symbols / configuration**
  - `ff_idctdsp_init_mips(...)`.
  - Capability checks on `avctx`: `lowres`, `bits_per_raw_sample`, `idct_algo`.
  - Installs `idct_put`, `idct_add`, `idct`, `perm_type`, and pixel clamp/add callbacks.

- **Dependencies**
  - CPU feature checks (`have_mmi`, `have_msa`).
  - Declarations from `idctdsp_mips.h` and `xvididct_mips.h`.

- **Integration role**
  - Chooses fast IDCT + pixel combine implementations used during block reconstruction.

- **Risks**
  - MMI path allows `FF_IDCT_SIMPLE` and `FF_IDCT_AUTO`; MSA path only `FF_IDCT_AUTO`, so behavior can differ by architecture for explicit algo selection.
  - `high_bit_depth` parameter is unused here.

- **Study notes**
  - Validate final function pointer state under mixed CPU-feature environments (both MMI and MSA available).

---

## `sources/multimedia/ffmpeg/libavcodec/mips/idctdsp_mips.h`

- **Purpose**
  - Prototype header for MIPS IDCTDSP routines (MMI + MSA): clamp/put/add pixel helpers and simple IDCT entry points.

- **Important symbols / configuration**
  - MSA exports: `ff_put_pixels_clamped_msa`, `ff_add_pixels_clamped_msa`, `ff_simple_idct*_msa`.
  - MMI exports: `ff_put_pixels_clamped_mmi`, `ff_add_pixels_clamped_mmi`, `ff_simple_idct_8_mmi` family.

- **Dependencies**
  - Includes `../mpegvideo.h` for shared codec types/macros.

- **Integration role**
  - Interface used by `idctdsp_init_mips.c` and implementation files.

- **Risks**
  - None obvious beyond normal ABI coupling; function signatures are straightforward.

- **Study notes**
  - Use as checklist when verifying init assignment completeness and symbol linkage.

---

## `sources/multimedia/ffmpeg/libavcodec/mips/idctdsp_mmi.c`

- **Purpose**
  - Loongson MMI implementations for post-IDCT pixel operations: clamp store, signed clamp store (+128 bias), and add-to-destination with saturation.

- **Important symbols / configuration**
  - `ff_put_pixels_clamped_mmi`, `ff_put_signed_pixels_clamped_mmi`, `ff_add_pixels_clamped_mmi`.
  - Uses packed MMI ops (`packushb`, `packsshb`, `paddh`, etc.) and constant `ff_pb_80`.

- **Dependencies**
  - `constants.h` for SIMD constants.
  - `mmiutils.h` macro layer.
  - Prototypes from `idctdsp_mips.h`.

- **Integration role**
  - Installed by `ff_idctdsp_init_mips` when MMI is available; used by MPEG-family block reconstruction paths.

- **Risks**
  - Inline asm is tightly tuned to fixed 8x8 block layout; misuse with different sizes is unsafe.
  - Pointer arithmetic in asm is hard to audit; correctness relies on exact ABI/macro behavior.

- **Study notes**
  - Compare with scalar clamp/add semantics to verify signed bias and saturation order.

---

## `sources/multimedia/ffmpeg/libavcodec/mips/idctdsp_msa.c`

- **Purpose**
  - MSA implementations of the same pixel post-processing helpers as MMI: clamped store, signed clamped store, and saturating add-to-destination.

- **Important symbols / configuration**
  - Internal static kernels: `put_pixels_clamped_msa`, `put_signed_pixels_clamped_msa`, `add_pixels_clamped_msa`.
  - Public wrappers: `ff_put_pixels_clamped_msa`, `ff_put_signed_pixels_clamped_msa`, `ff_add_pixels_clamped_msa`.

- **Dependencies**
  - `generic_macros_msa.h` for vector load/store/clip/unpack macros.
  - Declarations from `idctdsp_mips.h`.

- **Integration role**
  - Selected in `ff_idctdsp_init_mips` for MSA-capable CPUs as part of IDCT output handling.

- **Risks**
  - Assumes fixed 8x8 block stride/layout; no runtime shape validation.
  - Saturation behavior depends on correct clipping macros and lane packing order.

- **Study notes**
  - Good entry file for understanding MSA style in this tree: compact, macro-driven, and mostly free of inline assembly syntax complexity.


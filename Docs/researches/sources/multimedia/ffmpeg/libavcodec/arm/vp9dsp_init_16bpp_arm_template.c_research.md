# Research: sources/multimedia/ffmpeg/libavcodec/arm/vp9dsp_init_16bpp_arm_template.c

Source group: `group-023422-f17102c7018d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/ffmpeg/libavcodec/arm/vp8dsp_neon.S`

- **Purpose**: ARM NEON fast paths for VP8 decode-side DSP: inverse transforms (IDCT/WHT), loop filtering (luma/chroma, vertical/horizontal, inner/simple variants), pixel copy/put, and subpel/bilinear motion compensation.
- **Important symbols/config**
  - Transform/add: `ff_vp8_luma_dc_wht_neon`, `ff_vp8_idct_add_neon`, `ff_vp8_idct_dc_add*_neon`.
  - Loop filter core macro: `vp8_loop_filter` with flags `inner` and `simple`; expanded by `vp8_v_loop_filter16`, `vp8_h_loop_filter16`, `vp8_*8uv`.
  - MC kernels: `ff_put_vp8_epel*_*_neon`, `ff_put_vp8_bilin*_*_neon`.
  - Constant table: `subpel_filters`.
- **Dependencies**: `libavutil/arm/asm.S`, local `neon.S`, and FFmpeg ARM ABI/caller conventions.
- **Integration role**: Provides exported symbols wired by VP8 DSP init code on NEON-capable ARM targets; performance-critical decode primitives.
- **Risks**
  - Heavy macro/meta-assembly; small edits can silently break register/stack assumptions.
  - Many stack-offset argument reads (`[sp,#..]`), sensitive to prologue changes.
  - Filter kernels rely on exact saturation/rounding behavior; correctness regressions are easy.
- **Study notes**
  - Read by subsystem: transforms → loop filters → MC.
  - Track register contracts in comments before touching macros.
  - Validate with bit-exact decode tests across edge `eob`, stride, and boundary cases.

---

## `sources/multimedia/ffmpeg/libavcodec/arm/vp9dsp_init.h`

- **Purpose**: Declares ARM init entry points for VP9 high bit-depth DSP contexts.
- **Important symbols/config**: `ff_vp9dsp_init_10bpp_arm`, `ff_vp9dsp_init_12bpp_arm`.
- **Dependencies**: `libavcodec/vp9dsp.h` (`VP9DSPContext` definition).
- **Integration role**: Shared header between generic ARM init and per-bitdepth init compilation units.
- **Risks**: Minimal; signature drift would break linking.
- **Study notes**: Keep prototypes aligned with template-generated implementations.

---

## `sources/multimedia/ffmpeg/libavcodec/arm/vp9dsp_init_10bpp_arm.c`

- **Purpose**: Instantiates 10-bit ARM VP9 DSP init via template include.
- **Important symbols/config**: `#define BPP 10`, `#define INIT_FUNC ff_vp9dsp_init_10bpp_arm`.
- **Dependencies**: `vp9dsp_init_16bpp_arm_template.c`.
- **Integration role**: Produces 10bpp-specific symbol set and function-pointer wiring.
- **Risks**: Template coupling; changes in template macros impact generated behavior.
- **Study notes**: Treat as build-time specialization wrapper, not logic-bearing file.

---

## `sources/multimedia/ffmpeg/libavcodec/arm/vp9dsp_init_12bpp_arm.c`

- **Purpose**: Instantiates 12-bit ARM VP9 DSP init via template include.
- **Important symbols/config**: `#define BPP 12`, `#define INIT_FUNC ff_vp9dsp_init_12bpp_arm`.
- **Dependencies**: `vp9dsp_init_16bpp_arm_template.c`.
- **Integration role**: Generates 12bpp init and table wiring.
- **Risks**: Same template-coupling risk as 10bpp wrapper.
- **Study notes**: Any behavior differences vs 10bpp come from `BPP`-dependent template paths.

---

## `sources/multimedia/ffmpeg/libavcodec/arm/vp9dsp_init_16bpp_arm_template.c`

- **Purpose**: Shared initializer template for VP9 ARM high-bitdepth (10/12) DSP function tables.
- **Important symbols/config**
  - Macro-driven declaration/registration for MC: `decl_mc_funcs`, `define_8tap_2d_fn`, `vp9dsp_mc_init_arm`.
  - Transform registration: `vp9dsp_itxfm_init_arm`, `init_itxfm`, `init_idct`.
  - Loopfilter registration: `vp9dsp_loopfilter_init_arm`, `init_lpf_funcs_*`.
  - Final entry: `INIT_FUNC(VP9DSPContext *dsp)`.
- **Dependencies**
  - CPU feature gating: `av_get_cpu_flags`, `have_neon`.
  - VP9 enums/arrays in `VP9DSPContext` (`mc`, `itxfm_add`, `loop_filter_*`).
  - External NEON symbols from assembly objects.
- **Integration role**: Central mapping layer connecting codec-level tables to NEON kernels for each BPP specialization.
- **Risks**
  - Complex macro indirection can hide wrong index/filter/direction mapping.
  - Temporary buffer sizing in 2D filter wrappers must stay consistent with kernel assumptions.
  - Silent runtime fallback if symbol names mismatch registration macros.
- **Study notes**
  - Verify table dimensions and index semantics (`idx1/idx2`, `mx/my`, filter enums).
  - Compare with 8-bit init file to understand divergence points.
  - Good target for unit tests validating non-null pointers per mode/BPP.

---

## `sources/multimedia/ffmpeg/libavcodec/arm/vp9dsp_init_arm.c`

- **Purpose**: ARM VP9 DSP init for 8bpp plus dispatcher to 10/12bpp init functions.
- **Important symbols/config**
  - Entry: `ff_vp9dsp_init_arm(VP9DSPContext *dsp, int bpp)`.
  - 8bpp table setup: `vp9dsp_mc_init_arm`, `vp9dsp_itxfm_init_arm`, `vp9dsp_loopfilter_init_arm`.
  - Mixed-width loopfilter glue for 8bpp: `loop_filter_{h,v}_{48,84,88}_16_neon` via `lf_mix_fn`.
- **Dependencies**
  - `vp9dsp_init.h` for high-bitdepth init calls.
  - NEON capability check.
  - External asm symbols (`ff_vp9_*_neon`).
- **Integration role**: Primary ARM-side frontend that selects proper implementation set by bit depth.
- **Risks**
  - BPP dispatch must remain exact; unsupported bpp intentionally returns without init.
  - Function-pointer table assignments are verbose and easy to mis-index.
- **Study notes**
  - Read alongside the 16bpp template to track naming and pointer-layout consistency.
  - Mixed loopfilter helpers are pure composition of 8-wide kernels.

---

## `sources/multimedia/ffmpeg/libavcodec/arm/vp9itxfm_16bpp_neon.S`

- **Purpose**: NEON inverse transform + add kernels for VP9 10/12bpp (`4x4`, `8x8`, `16x16`, `32x32`; `idct`, `iadst`, `iwht` combos), including eob-optimized partial paths.
- **Important symbols/config**
  - Coefficient tables: `itxfm4_coeffs`, `iadst8_coeffs`, `idct_coeffs`, `iadst16_coeffs`.
  - Macro algebra core: `mbutterfly*`, `dmbutterfly*`, transpose helpers.
  - Public exports: `ff_vp9_*_add_10_neon`, `ff_vp9_*_add_12_neon`.
  - Partial-transform thresholds: `min_eob_idct_idct_16`, `min_eob_idct_idct_32`.
  - Clamping uses bitdepth masks loaded into `r8/r9`.
- **Dependencies**: `asm.S`, `neon.S`, function-pointer wiring from high-bpp init template.
- **Integration role**: Compute-heavy decode stage adding residual transforms into 16-bit pixel buffers.
- **Risks**
  - Extremely high register pressure and stack alignment choreography.
  - Multiple specialized paths (`dc`, `quarter`, `half`) keyed by `eob`; threshold bugs can cause artifacts.
  - Bitdepth clamp correctness is critical for overflow/saturation behavior.
- **Study notes**
  - Follow one size (e.g., `8x8`) end-to-end first: pass1 → transpose/temp → pass2/add.
  - Validate `eob` branch cutoffs against VP9 spec/reference behavior.

---

## `sources/multimedia/ffmpeg/libavcodec/arm/vp9itxfm_neon.S`

- **Purpose**: 8bpp NEON VP9 inverse transform/add kernels, parallel in structure to 16bpp file but operating on 8-bit destination paths.
- **Important symbols/config**
  - Similar coefficient tables and butterfly/transpose macro families.
  - Exports: `ff_vp9_*_add_neon` variants for `4x4/8x8/16x16/32x32`.
  - Partial IDCT optimization via `min_eob_idct_idct_{16,32}`.
- **Dependencies**: `asm.S`, `neon.S`, 8bpp init wiring in `vp9dsp_init_arm.c`.
- **Integration role**: Default VP9 transform backend on ARM NEON for 8-bit streams.
- **Risks**
  - Similar macro complexity risks as 16bpp version.
  - 8-bit add/writeback saturation paths differ; regressions may not reproduce in high-bpp tests.
- **Study notes**
  - Compare with 16bpp version to isolate datatype/rounding differences.
  - Pay attention to load/store shapes (`vld1.8`/`vaddw.u8`/`vqmovun.s16`).

---

## `sources/multimedia/ffmpeg/libavcodec/arm/vp9lpf_16bpp_neon.S`

- **Purpose**: High-bitdepth (10/12) VP9 loop filter NEON kernels (horizontal/vertical, widths 4/8/16 and mixed modes).
- **Important symbols/config**
  - Core filter macros: `loop_filter_q` (vectorized), `loop_filter` (d-register path), plus transpose helpers.
  - BPP wrapper generators: `bpp_frontend*`, `bpp_frontend_mix2` (scales thresholds and sets per-bpp params).
  - Exported APIs match init template expectations: `ff_vp9_loop_filter_*_*_*_{10,12}_neon`.
- **Dependencies**: `asm.S`; called via high-bpp `vp9dsp_loopfilter_init_arm`.
- **Integration role**: Deblocking stage for 10/12bpp VP9 decode, including mixed-edge-width handling.
- **Risks**
  - Multi-exit control flow (`7f/8f/9f`) tied to condition masks is fragile.
  - Wrapper bit-depth scaling (`E/I/H` shifts, saturation params) must align with core math.
  - Transpose/writeback paths differ by orientation and width, easy to mis-store.
- **Study notes**
  - Start with `vp9_loop_filter_v_4_8_16_neon` as minimal path, then expand to 8/16 and mix2 wrappers.
  - Verify mask logic (`fm`, `flat8in`, `flat8out`) against VP9 loop filter rules.


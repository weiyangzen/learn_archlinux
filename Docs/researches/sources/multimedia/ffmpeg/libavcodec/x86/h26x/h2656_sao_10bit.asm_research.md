# Research: sources/multimedia/ffmpeg/libavcodec/x86/h26x/h2656_sao_10bit.asm

Source group: `group-023483-94777704ebd5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/ffmpeg/libavcodec/x86/h26x/h2656_inter.asm`

- **Purpose**: x86 SIMD (SSE4/AVX2) motion-compensation kernels for HEVC/VVC luma/chroma interpolation, generating `put_*` (to `int16_t`) and `put_uni_*` (final pixel output) variants for 4-tap/8-tap, H/V/HV, multiple widths, and 8/10/12-bit paths.
- **Important symbols/configuration**:
  - Coefficient/scale constants: `scale_8/10/12`, `max_pixels_*`, `pw_*`, `pb_0`.
  - Core macro families: `MC_*_LOAD`, `MC_*_FILTER`, `MC_*_COMPUTE`, `UNI_COMPUTE`, `PEL_*STORE*`, `LOOP_END`.
  - Codegen entry macros: `PUT_PIXELS`, `PUT_4TAP`, `PUT_4TAP_HV`, `PUT_8TAP`, `PUT_8TAP_HV`, then `H2656PUT_*`.
  - ISA dispatch at assemble-time: `INIT_XMM sse4`, `INIT_YMM avx2`, gated by `ARCH_X86_64` and `HAVE_AVX2_EXTERNAL`.
- **Dependencies**:
  - `libavutil/x86/x86util.asm` for register/macro framework (`cglobal`, `mova`, `CLIPW`, `SWAP`, etc.).
  - External constant tables via `cextern`.
- **Integration role**: low-level implementation layer for function symbols declared in `h2656dsp.h`; wrapper C code (`h2656dsp.c`) composes narrow kernels into larger widths.
- **Risks**:
  - High macro complexity and many `%if cpuflag(...)` paths make regression/debugging hard.
  - Width/bitdepth-specific store macros are correctness-critical; off-by-lane issues are easy to introduce.
  - HV staged pipelines rely on careful register lifetime/ordering (`m8..m15` sliding window).
- **Study notes**:
  - Start from one flow (`PUT_4TAP_HV`) and trace load → horizontal filter → vertical combine → store.
  - Compare 8-bit (`pmaddubsw`) vs >8-bit (`pmaddwd` + shifts + clip) arithmetic paths.
  - Check generated symbol matrix at file end to understand which widths are native vs wrapper-composed.

## `sources/multimedia/ffmpeg/libavcodec/x86/h26x/h2656_sao.asm`

- **Purpose**: SIMD SAO (Sample Adaptive Offset) for **8-bit** HEVC/VVC: band filter and edge filter.
- **Important symbols/configuration**:
  - LUT/data: `pb_edge_shuffle`, `pb_eo`, `pb_1`, `pb_2`.
  - Band macros: `H2656_SAO_BAND_FILTER_INIT`, `..._COMPUTE`, `H2656_SAO_BAND_FILTER`.
  - Edge macros: `H2656_SAO_EDGE_FILTER_INIT`, `..._COMPUTE`, `H2656_SAO_EDGE_FILTER`.
  - Uses `EDGE_SRCSTRIDE = 2 * MAX_PB_SIZE + PADDING_SIZE` for padded edge source traversal.
- **Dependencies**:
  - `x86util.asm` macro framework and ISA setup (`INIT_XMM/INIT_YMM` transitions in mixed-width cases).
- **Integration role**: provides width-specialized `*_sao_band_filter_*_8` and `*_sao_edge_filter_*_8` symbols used by codec DSP init.
- **Risks**:
  - Edge-mode indexing depends on `pb_eo`; wrong `eo` handling would corrupt neighbor addressing.
  - Mixed XMM/YMM switching inside width-tail handling is subtle and fragile.
  - Assumes padded source layout for edge filtering.
- **Study notes**:
  - Band path classifies by shifted sample class and conditionally adds one of four offsets.
  - Edge path computes sign-like relation to two neighbors, maps class through shuffled offsets, applies saturating byte math.

## `sources/multimedia/ffmpeg/libavcodec/x86/h26x/h2656_sao_10bit.asm`

- **Purpose**: SIMD SAO for **10/12-bit** HEVC/VVC, parallel to 8-bit SAO but using word-domain arithmetic and clipping.
- **Important symbols/configuration**:
  - Masks/constants: `pw_mask10`, `pw_mask12`, `pw_m2`, plus external `pw_m1`, `pw_1`, `pw_2`.
  - Band init parameterized by depth: `H2656_SAO_BAND_FILTER_INIT %depth`.
  - Edge uses `PMINUW` macro with SSE4 fast path and fallback emulation when needed.
  - Final clamp via `CLIPW ... [pw_mask%depth]`.
- **Dependencies**:
  - `x86util.asm` and same `pb_eo` directional mapping scheme as 8-bit file.
- **Integration role**: exports `*_sao_band_filter_*_{10,12}` and `*_sao_edge_filter_*_{10,12}` kernels for high-bitdepth decode/post-filter.
- **Risks**:
  - Depth-dependent shifts (`%2-5`) and masks are easy places for precision/overflow mistakes.
  - 32-bit arch macro remapping (`m8..m12` aliases) increases maintenance burden.
  - Stride math differs from 8-bit (`>>1` word indexing then doubled for byte addressing in x86_64 path).
- **Study notes**:
  - Compare directly with 8-bit SAO file to isolate only data-width changes.
  - Validate class-to-offset mapping (`-2..2`) and clip mask application for both 10 and 12-bit paths.

## `sources/multimedia/ffmpeg/libavcodec/x86/h26x/h2656dsp.c`

- **Purpose**: C wrapper generators that replicate narrow SIMD kernels across wider block widths by looping over horizontal chunks.
- **Important symbols/configuration**:
  - Generators: `mc_rep_func`, `mc_rep_uni_func`, `mc_rep_funcs`.
  - Width/bitdepth matrices: `MC_REP_FUNCS_SSE4`, `MC_REP_FUNCS_AVX2`, `MC_REP_FUNCS_AVX2_NO8`.
  - Conditional compilation: `ARCH_X86_64`, `HAVE_SSE4_EXTERNAL`, `HAVE_AVX2_EXTERNAL`.
- **Dependencies**:
  - Relies on asm-exported symbols from `h2656_inter.asm` via `h2656dsp.h` prototypes.
- **Integration role**: bridges between codec-facing “wide” MC API and fixed-width asm kernels (e.g., call 16-wide SSE4 repeatedly for 64/128 widths).
- **Risks**:
  - Incorrect `step` or byte-stride formula (`(bitd + 7)/8`) would misaddress planes.
  - Coverage asymmetry is intentional (e.g., specific `8tap_hv` entries) but easy to break during refactor.
- **Study notes**:
  - Read with `h2656dsp.h` to confirm every generated wrapper has a declared callee symbol.
  - Good file for understanding why asm only implements selected base widths.

## `sources/multimedia/ffmpeg/libavcodec/x86/h26x/h2656dsp.h`

- **Purpose**: prototype matrix for all x86 HEVC/VVC MC entry points (`put_*` and `put_uni_*`) across tap type, width, bitdepth, and ISA.
- **Important symbols/configuration**:
  - Prototype template: `H2656_PEL_PROTOTYPE`.
  - Expansion groups: `H2656_MC_8TAP_PROTOTYPES`, `H2656_MC_4TAP_PROTOTYPES`, SSE4 and AVX2 sets.
  - Includes x86 config/cpu headers for build gating.
- **Dependencies**:
  - Must stay aligned with asm-exported symbol names and C wrapper-generated names.
- **Integration role**: compile-time contract binding codec DSP init/callers to concrete SIMD implementations.
- **Risks**:
  - Large macro-generated declaration sets can drift from actual symbol availability.
  - Naming consistency (`fname##W_bitd_opt`) is critical; one mismatch causes link/runtime dispatch failures.
- **Study notes**:
  - Treat as the authoritative symbol inventory for this h26x x86 DSP slice.
  - Cross-check with bottom-of-asm macro instantiations to verify full coverage.


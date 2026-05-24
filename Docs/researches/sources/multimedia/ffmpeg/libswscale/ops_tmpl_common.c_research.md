# Research: sources/multimedia/ffmpeg/libswscale/ops_tmpl_common.c

Source group: `group-023611-4484adb3d6d8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/ffmpeg/libswscale/ops_optimizer.c`

- **Purpose:** Optimizes `SwsOpList` graphs (operation chains) by removing no-ops, fusing compatible ops, commuting reorder-safe ops, and splitting around filters for multi-pass execution.
- **Important symbols/configuration:** `ff_sws_op_list_optimize`, `ff_sws_solve_shuffle`, `ff_sws_op_list_subpass`; helpers `op_commute_clear/swizzle/filter`, `extract_scalar`, `extract_constant_rows`, `extract_swizzle`, `exact_log2_q`; pervasive use of `SWS_OP_*`, `SWS_COMP_*`, rational math (`AVRational`).
- **Dependencies:** Internal graph/types from `ops.h`/`ops_internal.h`; `libavutil` (`av_assert*`, `av_reduce`, `av_cmp_q`, `av_bswap*`); refcount helpers (`av_refstruct_ref`) for filter kernels.
- **Integration role:** Sits between op-graph construction and backend execution. It canonicalizes op lists so templated backends (`ops_tmpl_*`) can match efficient entries and reduces runtime work.
- **Risks:** Many transformations rely on exactness/overflow assumptions (e.g., integer bounds in merged scales, byte-swap rational representability, exact dither checks). `goto retry` rewrite loop is powerful but complex; regression risk is semantic drift for corner formats/channels.
- **Study notes:** Trace in three phases: (1) filter push-up, (2) in-place simplification/fusion, (3) preferred reordering. Then review `ff_sws_solve_shuffle` as a constrained fast-path detector and `ff_sws_op_list_subpass` as filter-induced graph partitioning.

## `sources/multimedia/ffmpeg/libswscale/ops_tmpl_common.c`

- **Purpose:** Shared template body for per-bit-depth op backends; defines common op kernels and plumbing reused by int/float template instantiations.
- **Important symbols/configuration:** `DECL_PATTERN/DECL_READ/DECL_SETUP/DECL_ENTRY` macro ecosystem; wrapped ops for convert/clear/min/max/scale/filter; `fn(process)` execution loop over blocks (`SWS_BLOCK_SIZE`).
- **Dependencies:** `ops_backend.h` macro contract; setup hooks like `ff_sws_setup_clear/clamp/scale`; filter structures (`SwsFilterWeights`) and alloc/ref helpers.
- **Integration role:** Provides most generic operation implementations and registration metadata, consumed by `ops_tmpl_int.c` and `ops_tmpl_float.c` to build concrete `SwsOpTable`s.
- **Risks:** Heavy macro metaprogramming reduces readability/debuggability; correctness depends on compile-time constants (`BIT_DEPTH`, component masks) and careful pointer bump logic in read ops.
- **Study notes:** Start with `fn(process)` to understand runtime control flow, then map each `DECL_ENTRY` to corresponding optimizer-emitted `SWS_OP_*`.

## `sources/multimedia/ffmpeg/libswscale/ops_tmpl_float.c`

- **Purpose:** Float (`SWS_PIXEL_F32`) specialization of op backend, including float dithering and affine linear transforms.
- **Important symbols/configuration:** `BIT_DEPTH=32`, `IS_FLOAT=1`; `setup_dither` + `ditherN` entries (`N=0..8`); `setup_linear` + `linear_mask` variants (`WRAP_LINEAR(...)`); `op_table_float`.
- **Dependencies:** `ops_tmpl_common.c` inclusion for shared ops/filter/read pipeline; `av_q2pixel` conversion from rationals.
- **Integration role:** Supplies float execution kernels selected when graph type is float/intermediate-float (especially around filter/linear ops).
- **Risks:** Dither matrix allocation/padding and per-channel offsets must stay aligned with optimizer decisions; linear-mask specializations are fast but mask mismatch would miss optimized entries.
- **Study notes:** Compare declared linear masks with optimizer reductions in `ops_optimizer.c` (`extract_scalar/extract_swizzle`) to see how high-level algebra maps to concrete kernels.

## `sources/multimedia/ffmpeg/libswscale/ops_tmpl_int.c`

- **Purpose:** Integer backend specialization for 8/16/32-bit unsigned pixels, including packed/planar read-write, pack/unpack, shifts, byte-swap, conversion, and swizzle fast paths.
- **Important symbols/configuration:** `BIT_DEPTH` branches set `PIXEL_TYPE`, `inter_t`, `SWAP_BYTES`; wrappers `WRAP_READ/WRAP_WRITE`; bit/nibble IO (8-bit only); `pack/unpack` pattern families; `convert_float`; swizzle permutations + luma expansion; `op_table_int`.
- **Dependencies:** `ops_tmpl_common.c` shared ops and filter entries; `ff_sws_setup_shift`; endian helpers (`av_bswap*`).
- **Integration role:** Main backend for integer pipelines and format shuffles; op table enumerates legal op signatures the optimizer can target.
- **Risks:** Bitfield pack/unpack assumes pattern correctness and bounded bit widths; numerous compile-time conditionals can hide dead paths until specific build configs exercise them.
- **Study notes:** Read table bottom-up: entries effectively define backend capability surface; then inspect matching optimizer transforms (e.g., scale→shift, swizzle commuting).

## `sources/multimedia/ffmpeg/libswscale/options.c`

- **Purpose:** Declares libswscale runtime options (`AVOption`) and exports `AVClass` metadata for option parsing/introspection.
- **Important symbols/configuration:** `swscale_options[]`; option groups for `sws_flags`, scaler/scaler_sub, dimensions/formats/ranges, chroma positions, dithering, alpha blending, threads, intent; `ff_sws_context_class`, `sws_get_class`.
- **Dependencies:** `libavutil/opt.h`, `SwsContext`/`SwsInternal` layout (`OFFSET(...)`), public constants from `swscale.h`.
- **Integration role:** User/API-facing configuration bridge; values are consumed throughout swscale setup/planning/execution.
- **Risks:** Backward compatibility pressure: aliases and overlapping legacy/new knobs must remain stable; invalid combinations are not prevented here, only described.
- **Study notes:** Treat this as authoritative option schema; cross-check where each field in `SwsContext` is read to understand effect paths.

## `sources/multimedia/ffmpeg/libswscale/output.c`

- **Purpose:** Core C implementations for writing scaled/converted internal data into many destination pixel formats (planar, semi-planar, packed RGB/YUV, high bit depth, float, mono) plus dispatcher initialization.
- **Important symbols/configuration:** Large family of `yuv2*_*_c(_template)` converters; dither tables (`ff_dither_*`); macro-generated wrappers (`YUV2RGBWRAPPER`, `YUV2PACKED16WRAPPER`, etc.); dispatcher `ff_sws_init_output_funcs`.
- **Dependencies:** `SwsInternal` coefficients/tables (`yuv2rgb_*`, LUTs), pixfmt descriptors/helpers (`av_pix_fmt_desc_get`, `isBE`, `isNBPS`, `isSemiPlanarYUV`), clipping/endian write macros.
- **Integration role:** Final output stage in classic swscale pipeline; selected function pointers determine exact destination write behavior based on format/flags/alpha/dither settings.
- **Risks:** Very high complexity and duplication; many subtle rounding/shift/endian/dither branches. Easy to introduce format-specific regressions, especially in high-bit-depth and full-chroma paths.
- **Study notes:** Focus first on `ff_sws_init_output_funcs` decision tree (what gets selected), then inspect one representative family (`yuv2rgb_*`, `yuv2plane*`, `yuv2ayuv*`) rather than reading linearly.

## `sources/multimedia/ffmpeg/libswscale/rgb2rgb.c`

- **Purpose:** RGB↔RGB and packed YUV byte-layout conversion layer; defines global function pointers and C fallback implementations, with architecture-specific init hooks.
- **Important symbols/configuration:** Global function pointer API (`rgb32tobgr24`, `shuffle_bytes_*`, `yv12toyuy2`, etc.); init `ff_sws_rgb2rgb_init`; concrete converters (`rgb32to24`, `rgb24to32`, `rgb16/15/...`); macro-generated 48/64-bit and X2RGB10 converters.
- **Dependencies:** `rgb2rgb_template.c` for plain C baseline; arch init functions (`*_init_x86/aarch64/riscv/loongarch`); endian helpers.
- **Integration role:** Low-level format conversion utilities used by swscale and possibly other paths requiring channel packing/reordering without full rescale.
- **Risks:** Global mutable function pointers require proper one-time init ordering; endian-sensitive codepaths and bit expansion logic are easy to get subtly wrong.
- **Study notes:** Distinguish two layers: pointer-dispatch surface vs. actual fallback conversion code; verify where init is called before use in pipeline setup.


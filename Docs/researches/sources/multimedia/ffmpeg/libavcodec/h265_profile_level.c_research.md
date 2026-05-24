# Research: sources/multimedia/ffmpeg/libavcodec/h265_profile_level.c

Source group: `group-023339-016afe52b904`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/ffmpeg/libavcodec/h264dec.c`
- **Purpose:** Main H.264 decoder control plane: init/teardown, NAL parsing, slice scheduling, frame output/reordering, flush behavior, and codec registration.
- **Important symbols/config:** `h264_decode_init/end/flush/frame`, `decode_nal_units`, `get_last_needed_nal`, `ff_h264_alloc_tables`/`ff_h264_free_tables`, `ff_h264_flush_change`, `ff_h264_decoder`, AVOptions (`enable_er`, `is_avc`, `nal_length_size`, `skip_gray`, `noref_gray`).
- **Dependencies:** H.264 PS/SEI parsers, `h2645_packet_split`, slice decode executor, thread API, hwaccel callbacks, error resilience (`ERContext`), frame/side-data APIs.
- **Integration role:** Orchestrates all lower-level modules (prediction/IDCT/QPEL/filtering via slice decode path), coordinates frame threading and hardware decode hooks, exposes final `FFCodec`.
- **Risks:** Highly stateful transitions (`first_field`, delayed pics, `setup_finished`), unsafe ER+slice-thread combo (explicit warning), interlaced ER FIXME path, AVC/Annex-B autodetect heuristics, heavy reliance on correct cleanup on partial failures.
- **Study notes:** Trace a packet through `h264_decode_frame -> decode_nal_units -> queue/execute slices -> field_end/finalize_frame`; separately map IDR/flush/reset behavior and delayed output ordering.

## FILE: `sources/multimedia/ffmpeg/libavcodec/h264dec.h`
- **Purpose:** Core decoder internal contract: data structures, compile-time mode macros, and cross-module function declarations.
- **Important symbols/config:** `H264Context`, `H264SliceContext`, `H264Picture`, `H264Ref`; interlace macros (`FIELD_PICTURE`, `MB_MBAFF`), limits (`H264_MAX_PICTURE_COUNT`, `MAX_SLICES`, `FMO`).
- **Dependencies:** CABAC, PS/SEI parsing, DSP/pred/qpel contexts, threadframe/refstruct pools, error resilience.
- **Integration role:** Shared state layout used by all H.264 decode modules; function prototypes define module boundaries (slice queue, ref management, MB decode, filter, thread-context updates).
- **Risks:** Large mutable structs with many coupled fields; compile-time macro behavior (interlace/FMO) can change semantics globally; fixed-size arrays can be pressure points with unusual streams.
- **Study notes:** Build a field-lifecycle map (allocated pool-backed buffers vs per-slice caches vs per-picture refs) before changing behavior.

## FILE: `sources/multimedia/ffmpeg/libavcodec/h264dsp.c`
- **Purpose:** Initializes `H264DSPContext` function pointers for transforms, weighting, and deblocking per bit depth/chroma format, then applies arch-specific overrides.
- **Important symbols/config:** `ff_h264dsp_init`, macros `SET_PIXSIZE_FUNCS`, `H264_DSP`, `startcode_find_candidate`.
- **Dependencies:** `h264dsp_template.c`, `h264addpx_template.c`, `h264idct` entry points, architecture init functions.
- **Integration role:** Dispatch layer between generic decoder logic and optimized/C pixel kernels.
- **Risks:** Wrong bit-depth/chroma dispatch gives silent visual corruption; fallback/default path assumes <=8-bit unless explicit cases.
- **Study notes:** Validate table population for each bit-depth/chroma combination before touching call sites.

## FILE: `sources/multimedia/ffmpeg/libavcodec/h264dsp.h`
- **Purpose:** Declares DSP function pointer types/context and init APIs.
- **Important symbols/config:** `H264DSPContext` tables for weighted MC, loop filters, IDCT/add paths, bypass-transform adders, startcode scan callback.
- **Dependencies:** Standard integer types; arch-specific init declarations.
- **Integration role:** Stable ABI-like internal interface used by decoder hot paths.
- **Risks:** Alignment assumptions in comments are contractual for SIMD paths; mismatch can crash or miscompute.
- **Study notes:** Keep this header synchronized with template/asm implementations to avoid uninitialized function slots.

## FILE: `sources/multimedia/ffmpeg/libavcodec/h264dsp_template.c`
- **Purpose:** Generic C implementations (templated by `BIT_DEPTH`) of weighted prediction and deblocking filters.
- **Important symbols/config:** `H264_WEIGHT(...)` generators, luma/chroma loop filter families (`*_intra`, `*_mbaff`, `*_422` variants), clipping/scaling via `av_clip_pixel`.
- **Dependencies:** `bit_depth_template.c`, math/clip macros.
- **Integration role:** Baseline correctness implementation and fallback when no SIMD override is available.
- **Risks:** Arithmetic scaling depends on bit-depth shifts; subtle off-by-one/rounding behavior can diverge from spec or SIMD equivalents.
- **Study notes:** Compare one filter path (e.g., `h264_h_loop_filter_luma_mbaff`) against spec equations and SIMD implementations when debugging artifacts.

## FILE: `sources/multimedia/ffmpeg/libavcodec/h264idct.c`
- **Purpose:** Instantiates IDCT/dequant template implementations for supported bit depths.
- **Important symbols/config:** Repeated `#define BIT_DEPTH ... #include "h264idct_template.c"`.
- **Dependencies:** `h264idct_template.c`.
- **Integration role:** Translation unit generator; no runtime logic beyond symbol emission.
- **Risks:** Template inclusion order/defines must stay consistent with header prototypes.
- **Study notes:** Changes generally belong in template, not here.

## FILE: `sources/multimedia/ffmpeg/libavcodec/h264idct.h`
- **Purpose:** Declares bit-depth-specific IDCT/dequant APIs used by DSP init and decode paths.
- **Important symbols/config:** `H264_IDCT` and `H264_IDCT2` macro-generated prototypes.
- **Dependencies:** `<stdint.h>`.
- **Integration role:** Contracts between generated C/asm IDCT code and dispatcher (`h264dsp`).
- **Risks:** Prototype drift breaks linker or causes calling-convention issues in optimized code.
- **Study notes:** Confirm every declared symbol is provided for each depth variant.

## FILE: `sources/multimedia/ffmpeg/libavcodec/h264idct_template.c`
- **Purpose:** Implements inverse transforms, DC-only fast paths, block-add helpers, and DC dequant-IDCT for luma/chroma.
- **Important symbols/config:** `ff_h264_idct_add`, `ff_h264_idct8_add`, `*_dc_add`, `ff_h264_idct_add16*`, `ff_h264_luma_dc_dequant_idct`, `ff_h264_chroma*_dc_dequant_idct`, `scan8`-indexed nnz decisions.
- **Dependencies:** `bit_depth_template.c`, `h264_parse.h` (`scan8`), clipping/math helpers.
- **Integration role:** Core residual reconstruction stage used after prediction.
- **Risks:** Integer precision and shift rounding are critical; incorrect `nnzc`/DC fast-path branching can create block artifacts; aggressive `memset(block,0)` is required for correctness/perf assumptions.
- **Study notes:** For visual bugs, isolate whether error starts in DC-only or full-IDCT path by forcing one mode.

## FILE: `sources/multimedia/ffmpeg/libavcodec/h264pred.c`
- **Purpose:** Initializes intra prediction function tables across bit depths and codec-specific variants (H.264/SVQ3/RV40/VP7/VP8).
- **Important symbols/config:** `ff_h264_pred_init`, `H264_PRED(...)` macro, special predictors (`*_rv40_*`, `*_vp8_*`, `pred4x4_127/129_dc`).
- **Dependencies:** `h264pred_template.c`, `codec_id.h`, arch-specific init overrides.
- **Integration role:** Dispatch layer selecting predictor kernels based on codec and chroma format.
- **Risks:** Mixed codec-specific behavior in one table makes regressions easy when refactoring; conditional assignment order matters.
- **Study notes:** When adding/changing prediction modes, audit both base table fill and per-codec override blocks.

## FILE: `sources/multimedia/ffmpeg/libavcodec/h264pred.h`
- **Purpose:** Declares prediction mode indices, sentinel values, prediction context, and init APIs.
- **Important symbols/config:** mode enums/macros (`VERT_PRED`, `DC_128_PRED`, VP8/RV40-specific slots), `PART_NOT_AVAILABLE`, `H264PredContext` function pointer arrays.
- **Dependencies:** std types.
- **Integration role:** Shared indexing contract between parser/MB decode logic and prediction implementations.
- **Risks:** Index constants are protocol between many files; renumbering breaks silent behavior.
- **Study notes:** Treat mode indices as ABI-like internal constants.

## FILE: `sources/multimedia/ffmpeg/libavcodec/h264pred_template.c`
- **Purpose:** Implements bit-depth-templated intra prediction kernels (4x4/8x8/16x16), edge-filtered 8x8l predictors, and “add” variants for lossless residual paths.
- **Important symbols/config:** large family of `pred*` functions, edge-load macros (`PREDICT_8x8_LOAD_*`), plane predictors, “mad cow” compatibility predictors, `*_filter_add`/`*_horizontal_add`/`*_vertical_add`.
- **Dependencies:** `bit_depth_template.c`, read/write macros, clipping/math helpers.
- **Integration role:** Hot-path pixel prediction backend used by MB decode.
- **Risks:** Heavy macro/meta programming with edge-availability flags is error-prone; wrong edge handling causes directional artifacts at block boundaries.
- **Study notes:** Debugging strategy: verify edge sample derivation first, then predictor formula, then residual add path.

## FILE: `sources/multimedia/ffmpeg/libavcodec/h264qpel.c`
- **Purpose:** Initializes quarter-pel MC function tables for put/avg and block sizes 16/8/4 across bit depths; applies arch overrides.
- **Important symbols/config:** `ff_h264qpel_init`, `SET_QPEL`, `dspfunc2`, `pixeltmp` width choice (`int16_t` for <=10-bit, `int32_t` for higher).
- **Dependencies:** `h264qpel_template.c`, arch init hooks.
- **Integration role:** Motion compensation dispatch for sub-pixel interpolation.
- **Risks:** Bit-depth mismatch in temp precision can overflow/interpolate incorrectly; function-table completeness is critical.
- **Study notes:** Check all 16 subpel positions per block size are assigned in both put and avg tables.

## FILE: `sources/multimedia/ffmpeg/libavcodec/h264qpel.h`
- **Purpose:** Declares qpel context and initialization APIs.
- **Important symbols/config:** `H264QpelContext` with `put_h264_qpel_pixels_tab[3][16]` and `avg_h264_qpel_pixels_tab[3][16]`.
- **Dependencies:** `qpeldsp.h` (`qpel_mc_func`).
- **Integration role:** Interface consumed by H.264 MC logic.
- **Risks:** Table index semantics (size slot + 16 subpel modes) must stay aligned with callers.
- **Study notes:** Keep table layout documentation handy when touching MC call sites.

## FILE: `sources/multimedia/ffmpeg/libavcodec/h264qpel_template.c`
- **Purpose:** Implements templated qpel interpolation kernels: lowpass filters, HV combinations, and generated MC entry points for each fractional offset.
- **Important symbols/config:** macro generators `H264_LOWPASS` and `H264_MC`; ops `op_put/op_avg` and second-stage `op2_*`; block copy helpers (`copy_block2/4/8/16`).
- **Dependencies:** `bit_depth_template.c`, `hpel_template.c`, `pel_template.c`, clip/readwrite helpers.
- **Integration role:** Core sub-pixel MC math used by `h264qpel.c` dispatch tables.
- **Risks:** Large stack temporaries (`full`, `half`, `tmp`) in many paths; precision/rounding differs between first and second pass; macro complexity makes auditing difficult.
- **Study notes:** Map each `mcXY` to spec sampling position to avoid confusion during bug triage.

## FILE: `sources/multimedia/ffmpeg/libavcodec/h265_profile_level.c`
- **Purpose:** HEVC profile/level descriptor tables plus utilities to identify profile from PTL and infer minimal compliant level from stream parameters.
- **Important symbols/config:** `h265_levels[]`, `h265_profiles[]`, `ff_h265_get_profile`, `ff_h265_guess_level`; `check_flag` macro logic and bitrate/DPB/tile/slice checks.
- **Dependencies:** `h265_profile_level.h`, `FF_ARRAY_ELEMS`, `FFMIN`.
- **Integration role:** Validation/metadata helper for HEVC tooling (not H.264 decode path), likely used by parsers/encoders/mux side decisions.
- **Risks:** Table correctness is everything; `width*height` and squared checks can overflow if inputs are unbounded ints; unknown params allowed as zero may under-constrain inference.
- **Study notes:** Verify behavior with tier/high-throughput and lower-bit-rate combinations; add tests around boundary values of each level descriptor.

## FILE: `sources/multimedia/ffmpeg/libavcodec/h265_profile_level.h`
- **Purpose:** Defines HEVC profile/level descriptor structs and public helper APIs.
- **Important symbols/config:** `H265LevelDescriptor`, `H265ProfileDescriptor`, APIs `ff_h265_get_profile` and `ff_h265_guess_level`.
- **Dependencies:** `cbs_h265.h` (`H265RawProfileTierLevel`), stdint.
- **Integration role:** Shared type/API boundary for HEVC profile/level inference module.
- **Risks:** Struct field semantics directly mirror spec tables; accidental field reordering/type changes can break table initialization assumptions.
- **Study notes:** Keep comments synchronized with H.265 Annex A table mapping when updating descriptors.


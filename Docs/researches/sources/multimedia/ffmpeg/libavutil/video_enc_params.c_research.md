# Research: sources/multimedia/ffmpeg/libavutil/video_enc_params.c

Source group: `group-023592-080196fff859`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/ffmpeg/libavutil/tx.c`
- **Purpose**: Core transform dispatcher/lifecycle for libavutil TX. Builds maps/permutations, selects best codelet by type/flags/CPU, initializes subtransform tree, and exposes `av_tx_init`/`av_tx_uninit`.
- **Important symbols/config**: `ff_tx_init_subtx`, `ff_tx_decompose_length`, `ff_tx_gen_*map*` helpers, `split_radix_permutation`, `FFTXCodelet` matching/priority (`get_codelet_prio`), `codelet_list[]`, `cpu_slow_penalties`, null codelet for length 1.
- **Dependencies**: `tx_priv.h` (types/flags/codelet ABI), `cpu.h` (`av_get_cpu_flags`), `intmath.h` (`av_gcd`, `ff_ctz`), alloc/log/sort helpers (`mem.h`, `qsort.h`, `bprint.h`).
- **Integration role**: Central policy layer between public `tx.h` API and typed implementations in `tx_template.c`/arch codelets; enforces map direction and transform capability constraints.
- **Risks**: Map generation and inversion correctness is critical; `mulinv` is brute-force (fine for small factors, poor scaling); many mode/flag interactions can fail with `ENOSYS`/`EINVAL`; recursion in split-radix/parity generators depends on valid power-of-two assumptions.
- **Study notes**: Trace `av_tx_init -> ff_tx_init_subtx -> codelet init`; compare `check_cd_factors` vs `ff_tx_decompose_length` logic; inspect map-direction conversion path (`gather`/`scatter`) for subtle permutation bugs.

### `sources/multimedia/ffmpeg/libavutil/tx.h`
- **Purpose**: Public TX API contract.
- **Important symbols/config**: `enum AVTXType` (FFT/MDCT/RDFT/DCT/DCT-I/DST-I for float/double/int32), `av_tx_fn`, `enum AVTXFlags` (`INPLACE`, `UNALIGNED`, `FULL_IMDCT`, half-complex RDFT modes), `av_tx_init`, `av_tx_uninit`.
- **Dependencies**: Standard integer/size headers; opaque `AVTXContext`.
- **Integration role**: Stable user-facing entrypoint used by codecs/filters needing generic transforms.
- **Risks**: Stride semantics differ by transform/direction; API notes indicate overwrite behavior for some transforms; misuse of scale type (float vs double) can silently misconfigure output.
- **Study notes**: Keep per-transform stride/normalization rules handy; map API flags to internal codelet flags in `tx_priv.h`.

### `sources/multimedia/ffmpeg/libavutil/tx_double.c`
- **Purpose**: Instantiates templated TX implementation for double precision.
- **Important symbols/config**: `#define TX_DOUBLE`, includes `tx_priv.h` + `tx_template.c`.
- **Dependencies**: Template/macro system in `tx_priv.h`.
- **Integration role**: Produces double codelet list and functions compiled from shared template.
- **Risks**: Macro-driven compilation means subtle macro breakage affects all typed builds.
- **Study notes**: Read alongside `tx_float.c`/`tx_int32.c` to understand type specialization pattern.

### `sources/multimedia/ffmpeg/libavutil/tx_float.c`
- **Purpose**: Float specialization unit for TX template.
- **Important symbols/config**: `#define TX_FLOAT`.
- **Dependencies**: same template pipeline as above.
- **Integration role**: Main C float codelet provider referenced from `tx.c` `codelet_list`.
- **Risks**: Shared template changes can regress many transforms at once.
- **Study notes**: This is usually the baseline behavior before ISA-specific overrides.

### `sources/multimedia/ffmpeg/libavutil/tx_int32.c`
- **Purpose**: Fixed-point int32 specialization unit.
- **Important symbols/config**: `#define TX_INT32`.
- **Dependencies**: int32 math macros/rounding in `tx_priv.h`.
- **Integration role**: Provides fixed-point codelets for constrained/bit-exact-ish paths.
- **Risks**: Saturation/rounding and intermediate-width math correctness are high-risk.
- **Study notes**: Validate with int32-specific `CMUL`, `RESCALE`, `FOLD`, and signed/unsigned handling in template.

### `sources/multimedia/ffmpeg/libavutil/tx_priv.h`
- **Purpose**: Internal TX ABI/macros shared by dispatcher and template/arch codelets.
- **Important symbols/config**: type-switch macros (`TX_FLOAT`/`TX_DOUBLE`/`TX_INT32`), arithmetic macros, `FFTXCodelet`, `AVTXContext` layout, internal flags (`FF_TX_*`), map direction/options, factor/decomposition limits, init/map helper declarations, codelet list externs.
- **Dependencies**: `tx.h`, threading, memory internals, common macros.
- **Integration role**: Defines contract codelets must satisfy so `ff_tx_init_subtx` can pick and wire them.
- **Risks**: `AVTXContext` field order is assembly-sensitive; changing limits/flags impacts selection behavior globally.
- **Study notes**: Treat as canonical internal spec; understand `flags + factors + map_dir` semantics before editing template/ASM codelets.

### `sources/multimedia/ffmpeg/libavutil/tx_template.c`
- **Purpose**: Shared implementation template generating typed FFT/MDCT/RDFT/DCT/DST codelets, twiddle tables, and registration list.
- **Important symbols/config**: table init (`ff_tx_init_tabs`), small-factor kernels (`fft3/5/7/9/15`), split-radix kernels/codelets, generic FFT wrappers (in-place/out-of-place/PFA/naive), MDCT (regular/PFA/full inverse), RDFT (r2c/c2r/half-complex), DCT-II/III, DCT-I, DST-I, `TX_NAME(ff_tx_codelet_list)`.
- **Dependencies**: `tx_priv.h` math macros and context contract, `ff_thread_once` for lazy twiddle init.
- **Integration role**: Supplies most C fallback implementations; architecture-specific codelets compete via priority/CPU flags.
- **Risks**: Complex index/map math (PFA, MDCT folding, RDFT packing) is bug-prone; int32 path has many manual rounding operations; performance highly sensitive to map direction and preshuffle strategy.
- **Study notes**: Start with codelet init functions (`*_init`) to understand memory/map setup, then runtime `*_fwd/*_inv`; review `ff_tx_fft_pfa_init` and compound mapping path as key composition logic.

### `sources/multimedia/ffmpeg/libavutil/utils.c`
- **Purpose**: Small generic utility helpers for media/picture type strings, FOURCC formatting, time base, and optional legacy helpers.
- **Important symbols/config**: `av_get_media_type_string`, `av_get_picture_type_char`, `av_fourcc_make_string`, `av_get_time_base_q`, optional `av_int_list_length_for_size`, optional `av_assert0_fpu`.
- **Dependencies**: config feature guards (`FF_API_*`, `HAVE_MMX_INLINE`), `avassert`.
- **Integration role**: Common lightweight utilities used across libav*.
- **Risks**: `av_fourcc_make_string` depends on caller buffer size expectation (`AV_FOURCC_MAX_STRING_SIZE`).
- **Study notes**: Mostly stable/low-complexity; pay attention to deprecation-guarded APIs.

### `sources/multimedia/ffmpeg/libavutil/uuid.c`
- **Purpose**: UUID parse/serialize utilities (opaque 16-byte handling).
- **Important symbols/config**: `av_uuid_parse`, `av_uuid_parse_range`, `av_uuid_unparse`, `av_uuid_urn_parse`, internal `xdigit_to_int`.
- **Dependencies**: `uuid.h`, `error.h` for `AVERROR(EINVAL)`, `avstring.h` (`av_tolower`, `av_stristr`).
- **Integration role**: Shared parsing layer for demuxers/metadata paths needing UUID text/binary conversion.
- **Risks**: Strict length checks; no validation of hyphen positions beyond fixed skips in parse loop.
- **Study notes**: Parsing is intentionally format-specific and case-insensitive; treats UUID bytes as opaque (no version/variant interpretation).

### `sources/multimedia/ffmpeg/libavutil/uuid.h`
- **Purpose**: Public UUID API and print macros.
- **Important symbols/config**: `AVUUID` type, `AV_PRI_UUID`, `AV_PRI_URN_UUID`, `AV_UUID_ARG`, parse/unparse declarations, inline `equal/copy/nil`.
- **Dependencies**: stdint/string.
- **Integration role**: ABI-safe helper header for consistent UUID formatting and handling.
- **Risks**: Caller must provide correct output buffer size for `av_uuid_unparse` (37 chars).
- **Study notes**: Prefer macros for logging to avoid manual formatting mistakes.

### `sources/multimedia/ffmpeg/libavutil/version.c`
- **Purpose**: Runtime version/config/license reporting for libavutil.
- **Important symbols/config**: `av_util_ffversion`, `av_version_info`, `avutil_version`, `avutil_configuration`, `avutil_license`, compile-time `static_assert` enum ordering invariants.
- **Dependencies**: generated/build macros (`FFMPEG_VERSION`, `FFMPEG_CONFIGURATION`, `FFMPEG_LICENSE`), `version.h`.
- **Integration role**: Diagnostics and compatibility checks for applications linking libavutil.
- **Risks**: Enum-order static assertions intentionally fail build if ABI-sensitive enums are inserted mid-list.
- **Study notes**: Keep in sync with release/versioning scripts and generated `ffversion.h`.

### `sources/multimedia/ffmpeg/libavutil/version.h`
- **Purpose**: Version macros and deprecation guard definitions.
- **Important symbols/config**: `AV_VERSION_*` helpers, `LIBAVUTIL_VERSION_{MAJOR,MINOR,MICRO}`, `LIBAVUTIL_IDENT`, `FF_API_*` guard macros.
- **Dependencies**: `macros.h`.
- **Integration role**: Compile-time feature gating and version checks across FFmpeg codebase and external users.
- **Risks**: Guard toggles at major bumps can remove APIs; downstream code must track these macros.
- **Study notes**: Understand FFmpeg’s MICRO>=100 convention and release branch/version bump policy documented in comments.

### `sources/multimedia/ffmpeg/libavutil/version_major.h`
- **Purpose**: Build-system placeholder.
- **Important symbols/config**: intentionally empty header.
- **Dependencies**: make dependency chain (`ffbuild/libversion.sh` note).
- **Integration role**: Not installed/publicly meaningful; supports internal build rules.
- **Risks**: None functional, but deleting can break build scripts.
- **Study notes**: Leave untouched unless build tooling changes.

### `sources/multimedia/ffmpeg/libavutil/video_enc_params.c`
- **Purpose**: Allocation/attachment helpers for per-frame/per-block encoding-parameter side data.
- **Important symbols/config**: `av_video_enc_params_alloc`, `av_video_enc_params_create_side_data`; computes `blocks_offset` via test struct/`offsetof`.
- **Dependencies**: buffer/frame side-data APIs (`av_buffer_create`, `av_frame_new_side_data_from_buf`), `mem.h`.
- **Integration role**: Enables encoders or analysis paths to export quantization/block metadata in `AVFrame`.
- **Risks**: Size overflow handled; lifetime tied to side-data buffer ownership; `out_size` optional behavior must be respected.
- **Study notes**: Pattern mirrors other extensible side-data structs: header + flexible block region with explicit offset/stride.

### `sources/multimedia/ffmpeg/libavutil/video_enc_params.h`
- **Purpose**: Public structs/API for video encoding parameter side data.
- **Important symbols/config**: `AVVideoEncParamsType` (VP9/H264/MPEG2 semantics), `AVVideoEncParams`, `AVVideoBlockParams`, inline accessor `av_video_enc_params_block`, alloc/create declarations.
- **Dependencies**: `frame.h`, `avassert.h`.
- **Integration role**: ABI surface for passing frame/block quantizer metadata through FFmpeg pipelines.
- **Risks**: `block_size` allows ABI evolution; consumers must not assume `sizeof(AVVideoBlockParams)` hardcoded in serialized data.
- **Study notes**: Per-codec quantizer interpretation differs; comments define how to reconstruct final per-block QP.

### `sources/multimedia/ffmpeg/libavutil/video_hint.c`
- **Purpose**: Allocation/attachment helpers for rectangle-based frame change hints side data.
- **Important symbols/config**: `av_video_hint_alloc`, `av_video_hint_create_side_data`; computes `rect_offset` and allocates packed header+rect array.
- **Dependencies**: frame/buffer/memory helpers.
- **Integration role**: Creates `AV_FRAME_DATA_VIDEO_HINT` side data payload for encoder hinting.
- **Risks**: `out_size` is unconditionally written (`*out_size = 0`), so caller must pass non-NULL pointer.
- **Study notes**: Same memory-layout idiom as `video_enc_params`; side-data ownership transferred via buffer ref.

### `sources/multimedia/ffmpeg/libavutil/video_hint.h`
- **Purpose**: Public API/types for rectangular video-change hints.
- **Important symbols/config**: `AVVideoRect`, `AVVideoHintType` (`CONSTANT` vs `CHANGED` semantics), `AVVideoHint` with offset/size metadata, inline accessors `av_video_hint_rects`/`av_video_hint_get_rect`, alloc/create declarations.
- **Dependencies**: `frame.h`, `avassert.h`.
- **Integration role**: Contract for producers/consumers of hint side data used to optimize block encoding decisions.
- **Risks**: Accessors do not bounds-check index; callers must validate `idx < nb_rects`.
- **Study notes**: Type semantics invert default interpretation (rectangles indicate unchanged vs changed regions), so consumer logic must branch on `type`.


# Research: sources/multimedia/ffmpeg/libavutil/float_scalarproduct.c

Source group: `group-023583-3069b0fa6649`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/ffmpeg/libavutil/dict.h`
- **Purpose:** Public key/value dictionary API (`AVDictionary`), explicitly marked deprecated for performance/scalability.
- **Important symbols/config:** `AVDictionaryEntry`, flags like `AV_DICT_MATCH_CASE`, `AV_DICT_IGNORE_SUFFIX`, `AV_DICT_DONT_STRDUP_*`, `AV_DICT_MULTIKEY`, `AV_DICT_DEDUP`; APIs `av_dict_set/get/iterate/count/free/parse_string/copy/get_string`.
- **Dependencies:** `<stdint.h>` only at header level; relies on libavutil allocation/error behavior in implementation.
- **Integration role:** Common metadata container across FFmpeg APIs (frames, codecs, side-data metadata), with ownership/duplication controls via flags.
- **Risks:** API invalidates previously returned entries after mutation; ownership flags can cause double-free/use-after-free if caller memory model is wrong; poor performance on large dictionaries.
- **Study notes:** For new internal code, prefer tree-based containers (as noted in docs) when scale matters.

## `sources/multimedia/ffmpeg/libavutil/display.c`
- **Purpose:** Utilities for 3x3 display transformation matrices (rotation extraction, rotation generation, flips).
- **Important symbols/config:** `CONV_FP`/`CONV_DB` fixed-point conversion macros; `av_display_rotation_get/set`, `av_display_matrix_flip`.
- **Dependencies:** `display.h`, math functions (`hypot`, `atan2`, `cos`, `sin`), `M_PI`.
- **Integration role:** Interprets/creates `AV_FRAME_DATA_DISPLAYMATRIX`-compatible transforms for correct video presentation orientation.
- **Risks:** Singular matrix returns `NAN`; fixed-point conversion truncation can accumulate rounding error; sign convention is easy to misread (clockwise set uses negated angle).
- **Study notes:** Matrix elements use mixed fixed-point formats (16.16 and 2.30 per header docs).

## `sources/multimedia/ffmpeg/libavutil/display.h`
- **Purpose:** Public API and mathematical contract for display transform matrices.
- **Important symbols/config:** Defines matrix layout and mapping equations; declares `av_display_rotation_get/set`, `av_display_matrix_flip`.
- **Dependencies:** `<stdint.h>`.
- **Integration role:** Canonical interface for container/display metadata consumers and producers.
- **Risks:** Misinterpreting row/column conventions or fixed-point format leads to incorrect orientation/scaling.
- **Study notes:** Return from `av_display_rotation_get` is counterclockwise degrees in `[-180,180]` and should typically be rounded by callers.

## `sources/multimedia/ffmpeg/libavutil/dovi_meta.c`
- **Purpose:** Allocation/helpers for Dolby Vision metadata structs and extension-level lookup.
- **Important symbols/config:** `av_dovi_alloc`, `av_dovi_metadata_alloc`, internal packed wrapper `AVDOVIMetadataInternal`, `av_dovi_find_level`.
- **Dependencies:** `dovi_meta.h`, `mem.h`, `offsetof`.
- **Integration role:** Produces ABI-stable public handle (`AVDOVIMetadata`) with internal offsets to embedded sub-structs.
- **Risks:** Offset-based access assumes allocation via provided APIs; external stack/static allocation breaks invariants.
- **Study notes:** `av_dovi_find_level` returns first matching block only; multiple same-level blocks possible by spec/comments.

## `sources/multimedia/ffmpeg/libavutil/dovi_meta.h`
- **Purpose:** Public Dolby Vision config and parsed metadata model (decoder config, RPU mapping/color metadata, DM extension blocks).
- **Important symbols/config:** Large set of structs (`AVDOVIDecoderConfigurationRecord`, `AVDOVIRpuDataHeader`, `AVDOVIDataMapping`, `AVDOVIColorMetadata`, `AVDOVIDmData`, `AVDOVIMetadata`), enums for compression/mapping/NLQ, `AV_DOVI_MAX_EXT_BLOCKS`, inline offset accessors.
- **Dependencies:** `rational.h`, `csp.h`, fixed-width types.
- **Integration role:** Side-data payload contract for `AV_FRAME_DATA_DOVI_METADATA`; bridges parser/decoder output to downstream processing.
- **Risks:** Many fields are spec-constrained but not runtime-validated here; ABI note means callers must not depend on `sizeof` of most structs.
- **Study notes:** Accessors (`av_dovi_get_*`) are pointer arithmetic over offsets, enabling internal layout evolution without ABI break.

## `sources/multimedia/ffmpeg/libavutil/downmix_info.c`
- **Purpose:** Get-or-create helper for frame downmix side data.
- **Important symbols/config:** `av_downmix_info_update_side_data`.
- **Dependencies:** `downmix_info.h`, `frame.h`.
- **Integration role:** Decoder/filter code uses this to populate `AV_FRAME_DATA_DOWNMIX_INFO` consistently.
- **Risks:** Side-data allocation failure returns `NULL`; created struct is zero-initialized, so caller must fill meaningful defaults when needed.
- **Study notes:** Thin utility; correctness depends on caller’s interpretation of scale fields.

## `sources/multimedia/ffmpeg/libavutil/downmix_info.h`
- **Purpose:** Public audio downmix metadata schema.
- **Important symbols/config:** `enum AVDownmixType`, `AVDownmixInfo`, update helper declaration.
- **Dependencies:** `frame.h`.
- **Integration role:** Carries bitstream-derived preferred downmix strategy and gain factors across pipeline.
- **Risks:** Gains are absolute scale factors; misuse as dB or mixing with incompatible channel layouts can produce loudness errors.
- **Study notes:** `AV_DOWNMIX_TYPE_NB` is non-ABI sentinel, not a usable type.

## `sources/multimedia/ffmpeg/libavutil/dynarray.h`
- **Purpose:** Macro for amortized O(1) dynamic array append with growth-by-powers-of-two.
- **Important symbols/config:** `FF_DYNARRAY_ADD(...)` macro with success/failure statement hooks.
- **Dependencies:** `log.h`, `mem.h`, caller-provided lvalues and max-size constants.
- **Integration role:** Low-level utility used across codepaths needing manual dynamic lists without bespoke container types.
- **Risks:** Macro side effects if arguments have expressions; caller must ensure thread safety and correct `av_size_max/av_elt_size`.
- **Study notes:** On failure, original array/size remain unchanged by design.

## `sources/multimedia/ffmpeg/libavutil/emms.h`
- **Purpose:** x86 MMX/FPU state cleanup and assertions.
- **Important symbols/config:** `emms_c()`, `ff_assert0_fpu()`, `ff_assert1_fpu()`, compile-time branches for MMX support.
- **Dependencies:** `config.h`, `attributes.h`, `cpu.h` (conditionally), `log.h`, inline asm/intrinsics.
- **Integration role:** Prevents FP state corruption when mixing MMX DSP and floating-point/libc math.
- **Risks:** Missing `emms_c` around MMX-heavy paths can trigger subtle FP bugs/crashes; assertion only active per build/assert level.
- **Study notes:** Non-x86 or no-MMX builds reduce to no-op macros.

## `sources/multimedia/ffmpeg/libavutil/encryption_info.c`
- **Purpose:** Allocate/clone/free and serialize/deserialize encryption side data for samples and init-data records.
- **Important symbols/config:** `AVEncryptionInfo` and `AVEncryptionInitInfo` helpers; wire-format constants `FF_ENCRYPTION_INFO_EXTRA`, `FF_ENCRYPTION_INIT_INFO_EXTRA`; big-endian read/write via `AV_RB32/AV_WB32`.
- **Dependencies:** `encryption_info.h`, `mem.h`, `intreadwrite.h`, `string.h`.
- **Integration role:** Converts between in-memory structs and packet/frame side-data byte blobs for DRM-encrypted streams.
- **Risks:** Complex size arithmetic; code includes overflow checks but callers must still pass sane pointers/sizes; linked-list `next` ownership in init-info requires full recursive free.
- **Study notes:** `av_encryption_info_get_side_data` returns deep copy; not a view into side-data buffer.

## `sources/multimedia/ffmpeg/libavutil/encryption_info.h`
- **Purpose:** Public data model and API for per-sample encryption and key-system init data.
- **Important symbols/config:** `AVSubsampleEncryptionInfo`, `AVEncryptionInfo`, `AVEncryptionInitInfo`; alloc/free/get/add APIs.
- **Dependencies:** `<stdint.h>`, `<stddef.h>`.
- **Integration role:** Shared contract between demuxers, decoders, muxers, and applications handling encrypted media.
- **Risks:** Struct sizes not ABI-fixed; external code must use allocators and avoid embedding assumptions.
- **Study notes:** Supports pattern encryption fields (`crypt_byte_block`, `skip_byte_block`) and chained init-info entries (`next`).

## `sources/multimedia/ffmpeg/libavutil/error.c`
- **Purpose:** Maps FFmpeg/internal/POSIX error codes to human-readable strings.
- **Important symbols/config:** `AVERROR_LIST`, `STRERROR_LIST`, compact `error_stringtable`, lookup table `error_entries`, `av_strerror`.
- **Dependencies:** `config.h`, `avstring.h`, `error.h`, `macros.h`, libc `strerror_r` fallback behavior.
- **Integration role:** Core diagnostics path for logs and API error presentation.
- **Risks:** Platform differences in `strerror_r`; unknown codes fall back to generic text.
- **Study notes:** Includes combined `AVERROR_INPUT_AND_OUTPUT_CHANGED` alias message.

## `sources/multimedia/ffmpeg/libavutil/error.h`
- **Purpose:** Public error code definitions and formatting helpers.
- **Important symbols/config:** `AVERROR/AVUNERROR`, `FFERRTAG`, many `AVERROR_*` constants, `AV_ERROR_MAX_STRING_SIZE`, `av_err2str`.
- **Dependencies:** `errno.h`, `macros.h`.
- **Integration role:** Standard negative-return error contract across libav* APIs.
- **Risks:** `av_err2str` returns temporary compound literal buffer; safe only as immediate function argument.
- **Study notes:** Handles platforms where errno constants may already be negative.

## `sources/multimedia/ffmpeg/libavutil/eval.c`
- **Purpose:** Expression parser/evaluator used by filters/options for runtime arithmetic logic.
- **Important symbols/config:** `Parser`, AST node `AVExpr`, recursive descent parse (`parse_expr` family), evaluator `eval_expr`, built-ins (`sin`, `if`, `st/ld`, `random`, `taylor`, `root`, etc.), `MAX_DEPTH` and stack guard.
- **Dependencies:** Broad libavutil set (`ffmath`, `sfc64`, `reverse`, `time`, `avstring`, `log`, `mem`, etc.) + libc math.
- **Integration role:** Enables user expression strings with variables/constants/custom callbacks in many FFmpeg subsystems.
- **Risks:** Potentially expensive or non-terminating expressions (`while`, heavy `root/taylor` loops); NaN propagation and numeric edge cases; depth guards mitigate stack abuse.
- **Study notes:** `av_strtod` supports SI/binary suffixes and `dB` parsing; parser strips whitespace before parse.

## `sources/multimedia/ffmpeg/libavutil/eval.h`
- **Purpose:** Public API for expression parse/eval lifecycle.
- **Important symbols/config:** `AVExpr` opaque type; `av_expr_parse`, `av_expr_eval`, `av_expr_parse_and_eval`, counters for vars/functions, `av_strtod`.
- **Dependencies:** none beyond basic C headers via included files.
- **Integration role:** Stable interface for callers needing reusable parsed expressions.
- **Risks:** Caller must free `AVExpr`; mismatched `const_names/const_values` or function tables can cause undefined expression semantics.
- **Study notes:** One-shot `parse_and_eval` is convenience but slower than parse-once/eval-many.

## `sources/multimedia/ffmpeg/libavutil/executor.c`
- **Purpose:** Small task executor with optional worker threads and priority/ready callbacks.
- **Important symbols/config:** `AVExecutor`, `AVTask`, `AVTaskCallbacks`, linked-list task queue, `run_one_task`, worker loop, recursion guard for single-thread mode.
- **Dependencies:** `config.h`, `mem.h`, `thread.h`, `executor.h`; pthread wrappers or no-thread stubs via `HAVE_THREADS`.
- **Integration role:** Internal parallel work scheduling primitive for components that can expose readiness and priority logic.
- **Risks:** No explicit fairness guarantees (single linked list, priority insertion); callback contracts must be thread-safe with shared `user_data`; wakeups via `av_executor_execute(..., NULL)` are subtle.
- **Study notes:** In non-threaded mode, executor drains all ready tasks synchronously.

## `sources/multimedia/ffmpeg/libavutil/executor.h`
- **Purpose:** Public/internal-facing API contract for executor tasks and callbacks.
- **Important symbols/config:** `AVTask` node shape (`next`), `AVTaskCallbacks` (`priority_higher`, `ready`, `run`, `local_context_size`), alloc/free/execute APIs.
- **Dependencies:** minimal.
- **Integration role:** Defines pluggable scheduling semantics; executor itself is generic.
- **Risks:** Task memory lifetime is caller-managed; incorrect `next` handling or callback reentrancy can corrupt queue state.
- **Study notes:** `thread_count=0` explicitly selects caller-thread execution.

## `sources/multimedia/ffmpeg/libavutil/ffmath.h`
- **Purpose:** Inline fast-math helpers for exp10 and approximate power.
- **Important symbols/config:** `ff_exp10`, `ff_exp10f`, `ff_fast_powf`.
- **Dependencies:** `attributes.h`, `libm.h`.
- **Integration role:** Shared performance-oriented math utility for parsing and DSP-adjacent code.
- **Risks:** Not fully IEEE/correctly-rounded; `ff_fast_powf` assumes `x > 0`.
- **Study notes:** Speed-focused approximations are documented with accuracy caveats.

## `sources/multimedia/ffmpeg/libavutil/fifo.c`
- **Purpose:** Generic circular FIFO with element-size abstraction and optional auto-growth.
- **Important symbols/config:** `AVFifo` internals (`offset_r/w`, `is_empty`, `auto_grow_limit`), core APIs for alloc/grow/read/write/peek/drain/reset/free, callback-based I/O path.
- **Dependencies:** `avassert.h`, `error.h`, `fifo.h`, `macros.h`, `mem.h`, `string.h`.
- **Integration role:** Reusable buffering primitive for audio/video/network intermediate queues.
- **Risks:** Not thread-safe by itself; caller must respect element counts and `drain` preconditions (asserts); auto-grow limit defaults to 1MB-equivalent elements.
- **Study notes:** Handles ring-wrap expansion by relocating wrapped prefix segment during grow.

## `sources/multimedia/ffmpeg/libavutil/fifo.h`
- **Purpose:** Public FIFO API and callback contract.
- **Important symbols/config:** `AVFifo`, `AVFifoCB`, `AV_FIFO_FLAG_AUTO_GROW`, full read/write/peek/drain lifecycle functions.
- **Dependencies:** `<stddef.h>`.
- **Integration role:** Exposes generic bounded/unbounded buffering behavior with explicit element semantics.
- **Risks:** Element-based API can be misused if caller confuses bytes vs elements.
- **Study notes:** `*_to_cb` paths support streaming without temporary user buffers.

## `sources/multimedia/ffmpeg/libavutil/file.c`
- **Purpose:** File mapping/reading utility with platform-specific mmap/MapView fallback.
- **Important symbols/config:** `av_file_map`, `av_file_unmap`, `FileLogContext` for contextual logging.
- **Dependencies:** `config.h`, `error.h`, `file_open.h`, `internal.h`, `log.h`, `mem.h`, OS headers (`mmap`, Win32 mapping APIs, `stat`, `open`).
- **Integration role:** Common utility for loading full files safely into memory for parsers/config readers.
- **Risks:** Non-mmap fallback path does not check short `read()` explicitly; very large file size rejected if beyond `SIZE_MAX`.
- **Study notes:** Zero-length files are treated as success with `bufptr=NULL,size=0`.

## `sources/multimedia/ffmpeg/libavutil/file.h`
- **Purpose:** Public declarations for file map/unmap helpers.
- **Important symbols/config:** `av_file_map`, `av_file_unmap`, `av_warn_unused_result`.
- **Dependencies:** `attributes.h`, basic integer/size headers.
- **Integration role:** Stable utility API for other libav* modules/app code.
- **Risks:** Caller must unmap with exact size and pointer from `av_file_map`.
- **Study notes:** API abstracts mapped-vs-copied implementation detail.

## `sources/multimedia/ffmpeg/libavutil/file_open.c`
- **Purpose:** UTF-8-safe/open wrappers, tempfile creation, and UTF-8 `fopen` abstraction.
- **Important symbols/config:** `avpriv_open`, Win32 UTF-16 conversion path (`win32_open`), `avpriv_tempfile`, `avpriv_fopen_utf8`.
- **Dependencies:** `config.h`, `avutil.h`, `file_open.h`, `mem.h`, OS headers, `wchar_filename.h` on Windows.
- **Integration role:** Centralized safe file descriptor opening (CLOEXEC/NOINHERIT) and cross-platform filename handling.
- **Risks:** Tempfile path preference (`/tmp` then local) may vary by platform permissions; mode parsing in `avpriv_fopen_utf8` is strict.
- **Study notes:** CLOEXEC is attempted both via open flags and `fcntl` fallback.

## `sources/multimedia/ffmpeg/libavutil/file_open.h`
- **Purpose:** Declarations/macros for internal file-opening wrappers.
- **Important symbols/config:** `avpriv_open`, `avpriv_fopen_utf8`, `avpriv_tempfile`; msvcrt rename macros.
- **Dependencies:** `config.h`, `attributes.h`, `<stdio.h>`.
- **Integration role:** Internal portability layer used by utilities needing robust open/temp behavior.
- **Risks:** Variadic `avpriv_open` requires correct mode argument when `O_CREAT` is used.
- **Study notes:** Tempfile API returns fd plus allocated filename via out-param.

## `sources/multimedia/ffmpeg/libavutil/film_grain_params.c`
- **Purpose:** Allocate/create/select film-grain side data entries for frames.
- **Important symbols/config:** `av_film_grain_params_alloc`, `av_film_grain_params_create_side_data`, `av_film_grain_params_select`.
- **Dependencies:** `film_grain_params.h`, `mem.h`, `pixdesc.h`.
- **Integration role:** Enables multi-candidate film grain metadata on frames and picks best fit by format/resolution/colorspace.
- **Risks:** Selection policy is heuristic (best width/height match); caller must still handle codec-specific adaptation (notably H.274 chroma behavior).
- **Study notes:** AV1 requires exact chroma subsampling match; H.274 allows adapting from higher to lower chroma resolution.

## `sources/multimedia/ffmpeg/libavutil/film_grain_params.h`
- **Purpose:** Public schema for codec-specific film grain synthesis parameters (AV1/AOM and H.274).
- **Important symbols/config:** `AVFilmGrainParamsType`, `AVFilmGrainAOMParams`, `AVFilmGrainH274Params`, envelope `AVFilmGrainParams`, alloc/create/select APIs.
- **Dependencies:** `frame.h`.
- **Integration role:** Side-data payload for `AV_FRAME_DATA_FILM_GRAIN_PARAMS`.
- **Risks:** Large arrays and spec-sensitive fields; invalid combinations can lead to incorrect synthesis quality/artifacts.
- **Study notes:** Struct is extensible and not ABI-size-stable; use provided alloc helpers.

## `sources/multimedia/ffmpeg/libavutil/fixed_dsp.c`
- **Purpose:** Reference C implementations for fixed-point DSP vector primitives plus arch init overrides.
- **Important symbols/config:** `vector_fmul*`, `scalarproduct_fixed_c`, `butterflies_fixed_c`, allocator `avpriv_alloc_fixed_dsp`.
- **Dependencies:** `common.h`, `fixed_dsp.h`, `mem.h`; arch init hooks for RISC-V/x86.
- **Integration role:** Backend for fixed-point audio transforms (MDCT/windowing/multiply-accumulate) where deterministic integer math is needed.
- **Risks:** Assumes caller respects alignment/length constraints documented in header; overflow/rounding semantics are intentional Q31 behavior.
- **Study notes:** Function table defaults to C then may be replaced by SIMD implementations.

## `sources/multimedia/ffmpeg/libavutil/fixed_dsp.h`
- **Purpose:** API for fixed-point DSP context and operations.
- **Important symbols/config:** `AVFixedDSPContext` function pointers, `avpriv_alloc_fixed_dsp`, arch init declarations, inline `fixed_sqrt`.
- **Dependencies:** `attributes.h`, `libavcodec/mathops.h`, `<stdint.h>`.
- **Integration role:** Abstraction layer permitting per-arch optimized kernels under common call sites.
- **Risks:** `fixed_sqrt` and vector ops expect normalized/scaled fixed-point conventions; misuse gives severe numeric distortion.
- **Study notes:** Header documents strict alignment and multiple-of-N length requirements for each op.

## `sources/multimedia/ffmpeg/libavutil/float2half.c`
- **Purpose:** Initializes lookup tables for float32-to-float16 conversion when fast native float16 is unavailable.
- **Important symbols/config:** `ff_init_float2half_tables`, branch by `HAVE_FAST_FLOAT16`.
- **Dependencies:** `float2half.h`.
- **Integration role:** Startup helper for efficient bulk float conversion in software fallback mode.
- **Risks:** Table-driven conversion is deterministic but still precision-losing by IEEE-754 half limits.
- **Study notes:** Handles exponent regions separately: zero/denorm/normal/inf-nan.

## `sources/multimedia/ffmpeg/libavutil/float2half.h`
- **Purpose:** Float32 bit-pattern to float16 conversion API and table container.
- **Important symbols/config:** `Float2HalfTables`, inline `float2half(uint32_t f, const Float2HalfTables *t)`.
- **Dependencies:** `intfloat.h`, `config.h`, `<stdint.h>`.
- **Integration role:** Used by codepaths needing portable half conversion independent of compiler/hardware support.
- **Risks:** Caller must initialize tables before use when `!HAVE_FAST_FLOAT16`.
- **Study notes:** Fast path uses `_Float16` reinterpretation; fallback uses exponent-indexed tables.

## `sources/multimedia/ffmpeg/libavutil/float_dsp.c`
- **Purpose:** Reference C implementations for float/double DSP kernels and context allocation with arch overrides.
- **Important symbols/config:** vector multiply/mac/scalar/window/butterflies/scalarproduct functions; `avpriv_float_dsp_alloc`.
- **Dependencies:** `config.h`, `attributes.h`, `float_dsp.h`, `mem.h`; per-arch init hooks.
- **Integration role:** Core math backend for many codecs/filters using float-domain block operations.
- **Risks:** Precision differences across C vs SIMD backends may affect bit-exact expectations unless guarded by `bit_exact/strict` policies.
- **Study notes:** Function table includes both float and double paths.

## `sources/multimedia/ffmpeg/libavutil/float_dsp.h`
- **Purpose:** Public/internal interface for float DSP function table.
- **Important symbols/config:** `AVFloatDSPContext` operations, scalarproduct declarations, arch init declarations, allocator.
- **Dependencies:** `<stddef.h>`.
- **Integration role:** Encapsulates optimized math kernels behind stable callback signatures.
- **Risks:** Header-imposed alignment/length constraints are not runtime-enforced in all callers.
- **Study notes:** Separate ops for float and double allow precision/perf tradeoffs.

## `sources/multimedia/ffmpeg/libavutil/float_scalarproduct.c`
- **Purpose:** C scalar product implementation for float vectors.
- **Important symbols/config:** `ff_scalarproduct_float_c`.
- **Dependencies:** `float_dsp.h`.
- **Integration role:** Baseline implementation assigned into `AVFloatDSPContext` and used when no optimized variant replaces it.
- **Risks:** Straight accumulation order may have larger floating-point error vs compensated summation.
- **Study notes:** Minimal, hot-path-friendly loop.

## `sources/multimedia/ffmpeg/libavutil/frame.c`
- **Purpose:** Full lifecycle and data-management implementation for `AVFrame` (allocation, refs, buffers, copy, writability, side data, cropping).
- **Important symbols/config:** `get_frame_defaults`, `av_frame_alloc/free/ref/unref/clone/replace/move_ref`, `av_frame_get_buffer` (video/audio paths), `frame_copy_props`, side-data creation/get/removal, `av_frame_apply_cropping`.
- **Dependencies:** Broad libavutil core (`buffer`, `dict`, `imgutils`, `samplefmt`, `side_data`, `hwcontext`, `channel_layout`, `refstruct`, etc.).
- **Integration role:** Central data container implementation shared by decoding, filtering, encoding, and hardware frame flows.
- **Risks:** Many ownership invariants; incorrect preconditions (e.g., calling `av_frame_ref` on non-clean dst, mismatched layouts in copy) lead to errors/leaks; cropping alignment logic is subtle.
- **Study notes:** Supports both refcounted and non-refcounted sources; non-refcounted refs trigger deep data copy.

## `sources/multimedia/ffmpeg/libavutil/frame.h`
- **Purpose:** Public `AVFrame` API/ABI contract, side-data type registry, and manipulation utilities.
- **Important symbols/config:** `enum AVFrameSideDataType` (extensive), `AVFrameSideData`, `AVSideDataDescriptor`, `AVRegionOfInterest`, `AVFrame` struct fields, frame/side-data/cropping APIs and flags.
- **Dependencies:** `buffer.h`, `channel_layout.h`, `dict.h`, `rational.h`, `samplefmt.h`, `pixfmt.h`, `version.h`.
- **Integration role:** Foundational inter-module data model for raw audio/video and auxiliary metadata.
- **Risks:** Huge API surface with many field-level contracts; direct field misuse can violate buffer ownership/alignment invariants.
- **Study notes:** Docs clearly separate data-copy vs props-copy semantics and warn about refcounted buffer behavior.

## `sources/multimedia/ffmpeg/libavutil/getenv_utf8.h`
- **Purpose:** Cross-platform UTF-8-safe environment variable helpers.
- **Important symbols/config:** `getenv_utf8`, `freeenv_utf8`, `getenv_dup`; Windows wide-char conversion path under `HAVE_GETENV && _WIN32`.
- **Dependencies:** `config.h`, `mem.h`, `wchar_filename.h` (Windows), `<stdlib.h>`.
- **Integration role:** Normalizes environment variable retrieval for UTF-8 correctness in Windows builds.
- **Risks:** On non-Windows, `getenv_utf8` returns raw `getenv` pointer (non-owned); on Windows returns allocated UTF-8 buffer that must be freed with `freeenv_utf8`.
- **Study notes:** No CP_ACP fallback by design on Windows to avoid returning non-UTF-8 text.


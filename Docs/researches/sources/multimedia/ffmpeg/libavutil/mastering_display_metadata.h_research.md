# Research: sources/multimedia/ffmpeg/libavutil/mastering_display_metadata.h

Source group: `group-023588-eae6a07136aa`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/ffmpeg/libavutil/iamf.h`
- **Purpose**: Public IAMF API surface for libavutil: parameter definitions, audio elements, and mix presentations aligned to IAMF spec sections 3.6/3.7/3.8.
- **Important symbols/config**: `AVIAMFParamDefinition` (+ subblock types `AVIAMFMixGain`/`AVIAMFDemixingInfo`/`AVIAMFReconGain`), `AVIAMFAudioElement`/`AVIAMFLayer`, `AVIAMFMixPresentation`/`AVIAMFSubmix*`, enums for animation, ambisonics, headphones, layout types, and allocation/free helpers.
- **Dependencies**: `AVClass`, `AVChannelLayout`, `AVDictionary`, `AVRational`, `av_assert0`; consumers must honor field constraints documented in comments.
- **Integration role**: Defines ownership/lifecycle APIs (`*_alloc`, `*_add_*`, `*_free`) and typed parameter subblock access (`av_iamf_param_definition_get_subblock`).
- **Risks/study notes**: Many structs explicitly “not part of public ABI size”; external code must avoid stack-allocating by size assumptions and must follow semantic constraints (duration/rate nonzero, type-matching between parameter definitions and usage).

### FILE: `sources/multimedia/ffmpeg/libavutil/imgutils.c`
- **Purpose**: Core image buffer utilities: line size computation, plane sizing, pointer layout, allocation, copy, serialization to/from contiguous buffers, and fill (color/black).
- **Important symbols/config**: `av_image_fill_linesizes`, `av_image_fill_plane_sizes`, `av_image_alloc`, `av_image_copy*`, `av_image_get_buffer_size`, `av_image_copy_to_buffer`, `av_image_fill_color`, `av_image_fill_black`; checks for `AV_PIX_FMT_FLAG_HWACCEL`, `PAL`, `BITSTREAM`, chroma subsampling.
- **Dependencies**: Pixel format descriptors (`av_pix_fmt_desc_get`), math helpers (`FFALIGN`, `AV_CEIL_RSHIFT`), memory utilities, logging, optional x86 optimized copy (`ff_image_copy_plane_uc_from_x86`).
- **Integration role**: Shared low-level utility layer used broadly by codecs/filters/demux paths for safe image layout and movement.
- **Risks/study notes**: Overflow/size guarding is extensive but callers still must pass valid dimensions/alignments; palette formats require minimum alignment 4; some functions return required size when data pointer is NULL (important call pattern).

### FILE: `sources/multimedia/ffmpeg/libavutil/imgutils.h`
- **Purpose**: Public API declaration for image utility operations implemented in `imgutils.c`.
- **Important symbols/config**: Full API for sizing, allocation, copy, validation (`av_image_check_size*`, `av_image_check_sar`), and fills (`av_image_fill_black`, `av_image_fill_color`).
- **Dependencies**: `pixdesc.h`, `pixfmt.h`, `rational.h`; API is pixel-format driven.
- **Integration role**: Stable contract for all libav* users manipulating raw image planes.
- **Risks/study notes**: API mixes `int` and `ptrdiff_t` linesizes depending on function; callers must respect this and format-specific constraints (subsampled planes, alignment, padding).

### FILE: `sources/multimedia/ffmpeg/libavutil/imgutils_internal.h`
- **Purpose**: Internal-only image utility declarations not meant as public API.
- **Important symbols/config**: `avpriv_set_systematic_pal2` and x86 uc-memory copy hook `ff_image_copy_plane_uc_from_x86`.
- **Dependencies**: pixel format enums and architecture-specific implementations.
- **Integration role**: Bridges `imgutils.c` to private helpers/optimized backends.
- **Risks/study notes**: Internal ABI can change; external consumers should not include/use this header.

### FILE: `sources/multimedia/ffmpeg/libavutil/integer.c`
- **Purpose**: Arbitrary-precision integer arithmetic on fixed-width limb arrays (`AVInteger`).
- **Important symbols/config**: add/sub/mul/div/mod/shift/compare/log2 and conversions (`av_int2i`, `av_i2int`); base-2^16 limb math.
- **Dependencies**: `intmath` (`av_log2_16bit`), assertions.
- **Integration role**: Fallback/reference big-integer routines; referenced in math code as optional path.
- **Risks/study notes**: Signedness handling is subtle (top limb treated with `int16_t` in comparisons/mod path); truncation behavior on `av_i2int` is explicit for >64-bit values.

### FILE: `sources/multimedia/ffmpeg/libavutil/integer.h`
- **Purpose**: Public declarations for `AVInteger` arbitrary-precision type and operations.
- **Important symbols/config**: `AV_INTEGER_SIZE` (8 limbs), `AVInteger` struct, arithmetic/conversion APIs.
- **Dependencies**: `attributes.h` for `av_const`.
- **Integration role**: Exposes deterministic integer ops where native 64-bit may be insufficient.
- **Risks/study notes**: Documentation says `av_log2_i` returns 0 for all-zero, but implementation returns `-1`; worth checking for doc/code drift when relying on zero-case semantics.

### FILE: `sources/multimedia/ffmpeg/libavutil/internal.h`
- **Purpose**: Central internal utility header for libavutil build/runtime internals.
- **Important symbols/config**: debug/trace macros, deprecation-warning pragmas, typed alloc helpers, `NULL_IF_CONFIG_SMALL`, `SUINT`/`SUINT32` overflow-debug switch, `avpriv_mirror`.
- **Dependencies**: `config.h`, platform/compiler feature macros.
- **Integration role**: Shared internal behavior toggles and helper macros across many libavutil compilation units.
- **Risks/study notes**: Not public API; behavior depends heavily on compile-time configuration (`DEBUG`, `TRACE`, `CHECKED`, shared build flags).

### FILE: `sources/multimedia/ffmpeg/libavutil/intfloat.h`
- **Purpose**: Bit reinterpretation helpers between integers and float/double.
- **Important symbols/config**: unions `av_intfloat32/64` and inline converters (`av_int2float`, `av_float2int`, etc.).
- **Dependencies**: standard integer types and attributes.
- **Integration role**: Used by portability math layer and numeric bit-tests (NaN/Inf handling).
- **Risks/study notes**: Assumes IEEE-like binary layout for practical correctness of special-value manipulation.

### FILE: `sources/multimedia/ffmpeg/libavutil/intmath.c`
- **Purpose**: Out-of-line wrappers for log2 helpers.
- **Important symbols/config**: `av_log2`, `av_log2_16bit` delegating to `ff_log2`/`ff_log2_16bit`.
- **Dependencies**: `intmath.h` and `common.h` macro/prototype coordination.
- **Integration role**: Provides exported functions when macros are undefined for prototype emission.
- **Risks/study notes**: Minimal logic; mostly linkage/ABI glue.

### FILE: `sources/multimedia/ffmpeg/libavutil/intmath.h`
- **Purpose**: Integer math primitives/macros with architecture/builtin specialization and generic fallbacks.
- **Important symbols/config**: `ff_log2*`, `ff_ctz*`, `ff_clz`, `av_log2` macro aliasing, De Bruijn fallback tables.
- **Dependencies**: `config.h`, optional arch headers (`arm/riscv/x86`), `ff_log2_tab`.
- **Integration role**: Foundational bit-twiddling layer used by math, codec primitives, and utilities.
- **Risks/study notes**: Some operations undefined for zero input (`ff_ctz` docs note this); callers must respect preconditions.

### FILE: `sources/multimedia/ffmpeg/libavutil/intreadwrite.h`
- **Purpose**: Cross-platform endian-aware read/write/copy/swap/zero macros for aligned and unaligned integer access.
- **Important symbols/config**: `AV_R[BLN]{8..64}`, `AV_W...`, `AV_COPY*`, `AV_SWAP*`, `AV_ZERO*`, arch-specific overrides and generic fallbacks.
- **Dependencies**: build config (`AV_HAVE_BIGENDIAN`, unaligned access flags), `bswap.h`, optional arch headers.
- **Integration role**: Core binary parsing/writing substrate across FFmpeg.
- **Risks/study notes**: Correctness and performance depend on using aligned variants only with proper alignment; misuse may crash or degrade severely on strict-alignment platforms.

### FILE: `sources/multimedia/ffmpeg/libavutil/lfg.c`
- **Purpose**: Initialization and helper routines for Lagged Fibonacci RNG and Gaussian output.
- **Important symbols/config**: `av_lfg_init` (seed via MD5 expansion), `av_lfg_init_from_data` (CRC-segment seed), `av_bmg_get` (Box-Muller normal pair).
- **Dependencies**: `md5`, `crc`, `intreadwrite`, `math`.
- **Integration role**: Supplements inline generators in header with deterministic seeding and distribution transforms.
- **Risks/study notes**: Not cryptographic RNG; `av_lfg_init_from_data` checks overflow for huge lengths and returns `AVERROR(EINVAL)`.

### FILE: `sources/multimedia/ffmpeg/libavutil/lfg.h`
- **Purpose**: Public ALFG/MLFG PRNG API and inline next-value generators.
- **Important symbols/config**: `AVLFG` state (fixed `sizeof` expectation), `av_lfg_get`, `av_mlfg_get`, init functions, Gaussian helper declaration.
- **Dependencies**: none beyond stdint.
- **Integration role**: Fast pseudo-random source for internal algorithms/tests/non-crypto uses.
- **Risks/study notes**: Explicitly suggests simple LCG may be faster for some use cases; state layout content may change except size guarantee.

### FILE: `sources/multimedia/ffmpeg/libavutil/libavutil.v`
- **Purpose**: Linker version script controlling symbol visibility.
- **Important symbols/config**: Exports `av*` globally; everything else local.
- **Dependencies**: toolchain linker support for version scripts.
- **Integration role**: Enforces public ABI boundary and hides internal symbols.
- **Risks/study notes**: Over-broad `av*` pattern means naming discipline is critical to avoid accidental ABI exports.

### FILE: `sources/multimedia/ffmpeg/libavutil/libm.h`
- **Purpose**: Portable replacement/wrapper layer for missing libm functions/macros.
- **Important symbols/config**: fallback defs for `atanf`, `powf`, `cbrt/f`, `copysign`, `erf`, `isinf/isnan/isfinite`, `hypot`, rounding/truncation helpers, `exp2/log2` substitutions.
- **Dependencies**: `config.h` feature probes, `intfloat.h`, `mathematics.h`, optional MIPS inline-asm math.
- **Integration role**: Normalizes math availability across diverse compilers/platform libs.
- **Risks/study notes**: Fallback implementations may differ subtly in edge-case behavior/performance from native libc/libm; note custom `erf` approximation and special-value handling.

### FILE: `sources/multimedia/ffmpeg/libavutil/lls.c`
- **Purpose**: Linear least-squares model training/solving/evaluation implementation.
- **Important symbols/config**: covariance update, Cholesky-like solve in `avpriv_solve_lls`, prediction via scalar product, architecture init hooks.
- **Dependencies**: `float_dsp` (`ff_scalarproduct_double_c`), `math.h`, optional x86/riscv optimizations.
- **Integration role**: Numeric modeling primitive used in codecs/tools needing adaptive LPC/linear predictors.
- **Risks/study notes**: Numerical stability gated by `threshold` and `min_order`; requires initialized/aligned data assumptions from header contract.

### FILE: `sources/multimedia/ffmpeg/libavutil/lls.h`
- **Purpose**: Internal model struct/API for least squares.
- **Important symbols/config**: `LLSModel` with aligned covariance/coeff buffers, function pointers (`update_lls`, `evaluate_lls`), `MAX_VARS` limits.
- **Dependencies**: `mem_internal.h` alignment macros.
- **Integration role**: Defines state consumed by `lls.c` and arch-specific accelerators.
- **Risks/study notes**: Marked with FIXME about direct access; API is effectively semi-internal and sensitive to alignment/padding requirements.

### FILE: `sources/multimedia/ffmpeg/libavutil/log.c`
- **Purpose**: Full logging backend: formatting, coloring, callbacks, level/flags, repeated-line suppression, thread safety.
- **Important symbols/config**: atomics for level/flags/callback, `av_log_default_callback`, prefix/time/level formatting flags, color maps by log/category, mutex-protected output.
- **Dependencies**: `AVClass` metadata, `thread.h` mutex/once, `bprint`, `time`, platform console APIs, optional valgrind backtrace.
- **Integration role**: Central diagnostics pipeline for all FFmpeg components.
- **Risks/study notes**: Callback must be thread-safe; repeated-message suppression depends on using `av_log` consistently (mixed `printf` can produce odd output ordering).

### FILE: `sources/multimedia/ffmpeg/libavutil/log.h`
- **Purpose**: Public logging API and class metadata definition.
- **Important symbols/config**: `AVClass` struct, category enums, log levels/constants, flags (`AV_LOG_SKIP_REPEATED`, `PRINT_LEVEL/TIME/DATETIME`), callback APIs.
- **Dependencies**: `attributes.h`, `version.h`.
- **Integration role**: Standard interface for component-scoped logging and AVOptions-aware class metadata.
- **Risks/study notes**: `AVClass` is version-extended; code must check version/offset validity before dereferencing optional fields (as `log.c` does).

### FILE: `sources/multimedia/ffmpeg/libavutil/log2_tab.c`
- **Purpose**: Static lookup table for 8-bit floor(log2) values.
- **Important symbols/config**: `ff_log2_tab[256]`.
- **Dependencies**: used by intmath fallbacks.
- **Integration role**: Speeds generic bit-length calculations without intrinsics.
- **Risks/study notes**: Low risk; foundational constant data.

### FILE: `sources/multimedia/ffmpeg/libavutil/lzo.c`
- **Purpose**: LZO 1x decompressor implementation with bounds/error tracking.
- **Important symbols/config**: `av_lzo1x_decode`, internal `LZOContext`, error flags accumulation, padded fast-path macros (`INBUF_PADDED`, `OUTBUF_PADDED`), back-reference copy via `av_memcpy_backptr`.
- **Dependencies**: `intreadwrite`, memory helpers, `lzo.h` error codes.
- **Integration role**: Utility decompression backend for formats/codecs embedding LZO1x payloads.
- **Risks/study notes**: Caller must provide required input/output padding as documented; function returns bitwise error flags and also updates remaining lengths (non-obvious API behavior).

### FILE: `sources/multimedia/ffmpeg/libavutil/lzo.h`
- **Purpose**: Public API and constants for LZO1x decoding.
- **Important symbols/config**: error flags, padding constants, `av_lzo1x_decode`.
- **Dependencies**: stdint only.
- **Integration role**: Contract for using FFmpeg’s built-in LZO decompressor.
- **Risks/study notes**: API mutates `*outlen/*inlen` to bytes left, not bytes consumed/produced directly; callers must account for that.

### FILE: `sources/multimedia/ffmpeg/libavutil/macos_kperf.c`
- **Purpose**: macOS private kperf/kpc performance counter bridge (cycle count focused).
- **Important symbols/config**: dynamic symbol loading from private framework, one-time init via `ff_thread_once`, counter class masks, `ff_kperf_cycles`.
- **Dependencies**: `dlfcn`, private `/System/Library/PrivateFrameworks/kperf...`, thread once, assertions.
- **Integration role**: Optional platform-specific microbenchmark/profiling support.
- **Risks/study notes**: Uses private API and asserts root-required setup paths; unsuitable for general portable/runtime-safe use without guardrails.

### FILE: `sources/multimedia/ffmpeg/libavutil/macos_kperf.h`
- **Purpose**: Declarations for macOS kperf helper functions.
- **Important symbols/config**: `ff_kperf_init`, `ff_kperf_cycles`.
- **Dependencies**: stdint.
- **Integration role**: Minimal interface consumed by macOS-specific profiling call sites.
- **Risks/study notes**: Internal/private-facing; behavior depends on platform privileges and private framework availability.

### FILE: `sources/multimedia/ffmpeg/libavutil/macros.h`
- **Purpose**: General-purpose preprocessor macros used project-wide.
- **Important symbols/config**: endian selector `AV_NE`, min/max/swap, array length, tag constructors (`MKTAG`), stringify/join, pragma helper, alignment macro `FFALIGN`.
- **Dependencies**: `avconfig.h` for endianness.
- **Integration role**: ubiquitous utility macro base across libav* code.
- **Risks/study notes**: Most macros evaluate args multiple times; avoid side effects in arguments.

### FILE: `sources/multimedia/ffmpeg/libavutil/mastering_display_metadata.c`
- **Purpose**: Allocation and side-data attachment helpers for HDR mastering/content-light metadata.
- **Important symbols/config**: default initializer (`0/1` rationals), alloc APIs, `av_frame_new_side_data` creation helpers.
- **Dependencies**: frame side-data API, memory allocators.
- **Integration role**: Simplifies safe metadata object creation for encoders/filters/demux workflows.
- **Risks/study notes**: Defaults set numeric fields but validity flags (`has_primaries`, `has_luminance`) still caller-driven.

### FILE: `sources/multimedia/ffmpeg/libavutil/mastering_display_metadata.h`
- **Purpose**: Public structs/APIs for SMPTE 2086 and CTA-861.3 metadata payloads.
- **Important symbols/config**: `AVMasteringDisplayMetadata`, `AVContentLightMetadata`, alloc and frame-side-data helper APIs.
- **Dependencies**: `frame.h`, `rational.h`.
- **Integration role**: Standard metadata payload definitions used in frame/packet side data.
- **Risks/study notes**: Struct sizes not ABI-stable by policy note; allocate via provided functions.

### FILE: `sources/multimedia/ffmpeg/libavutil/mathematics.c`
- **Purpose**: Core integer/rational math utilities for timestamps/scaling and special functions.
- **Important symbols/config**: `av_gcd`, `av_rescale*`, `av_compare_ts`, `av_rescale_delta`, `av_add_stable`, `av_bessel_i0`; robust overflow-aware arithmetic paths.
- **Dependencies**: `intmath`, `common`, assertions; optional big-int reference path (disabled by `#if 1`).
- **Integration role**: Fundamental timing math backbone for mux/demux/codec scheduling and DSP-related math.
- **Risks/study notes**: Functions return sentinel `INT64_MIN` on invalid/overflow cases; callers must treat this as error, especially around rescaling and rounding-mode combinations.

### FILE: `sources/multimedia/ffmpeg/libavutil/mathematics.h`
- **Purpose**: Public math API and constants for rescaling, rounding, timestamp compare, and utilities.
- **Important symbols/config**: `AVRounding` enum (+ `AV_ROUND_PASS_MINMAX`), numeric constants fallback defines, function declarations.
- **Dependencies**: `rational.h`, `intfloat.h`.
- **Integration role**: Public contract for safe timestamp/base conversion in FFmpeg ecosystem.
- **Risks/study notes**: `av_compare_ts` warns undefined behavior if values fall outside convertible `int64_t` range.

### FILE: `sources/multimedia/ffmpeg/libavutil/md5.c`
- **Purpose**: MD5 hash implementation (context, incremental update, finalization, one-shot sum).
- **Important symbols/config**: `AVMD5` state, RFC1321-style rounds/constants/macros, unaligned-input handling branch, little-endian output writing.
- **Dependencies**: `intreadwrite`, byte-swap, memory helpers.
- **Integration role**: Hash primitive used for checksums, deterministic seeding (e.g., `lfg.c`), and tooling.
- **Risks/study notes**: MD5 is cryptographically broken; appropriate for integrity/non-security uses only.

### FILE: `sources/multimedia/ffmpeg/libavutil/md5.h`
- **Purpose**: Public MD5 API declaration.
- **Important symbols/config**: opaque `AVMD5`, `av_md5_size`, alloc/init/update/final/sum APIs.
- **Dependencies**: std types, attributes.
- **Integration role**: Stable incremental hash interface.
- **Risks/study notes**: `av_md5_init` expects buffer of size `av_md5_size` if not allocated via helper.

### FILE: `sources/multimedia/ffmpeg/libavutil/mem.c`
- **Purpose**: Central memory management implementation for libavutil (aligned alloc, realloc variants, dynarray helpers, back-reference copy, fast growth allocators).
- **Important symbols/config**: `av_malloc/z/calloc/realloc*`, `av_free/p`, `av_fast_realloc/malloc`, `av_dynarray*`, `av_memcpy_backptr`, global `max_alloc_size`, SIMD alignment selection.
- **Dependencies**: platform alloc APIs (`posix_memalign`, `_aligned_malloc`, `memalign`), atomics, macros, `intreadwrite`.
- **Integration role**: Foundation allocator layer used across FFmpeg; enforces alignment and overflow checks.
- **Risks/study notes**: `av_realloc` does not guarantee same alignment guarantees as `av_malloc`; `av_fast_realloc` keeps old buffer on failure while `av_fast_malloc` frees old buffer on failure (important semantic difference).

### FILE: `sources/multimedia/ffmpeg/libavutil/mem.h`
- **Purpose**: Public memory API contract and detailed usage guidance.
- **Important symbols/config**: allocator/free/realloc family, dynarray APIs, `av_memcpy_backptr`, `av_size_mult`, `av_max_alloc`, function attributes (`av_malloc_attrib`, `av_alloc_size`).
- **Dependencies**: attributes and std types.
- **Integration role**: Standardized cross-platform memory API for all FFmpeg modules/users.
- **Risks/study notes**: Docs highlight nuanced behavior differences between realloc helpers; misuse can cause leaks or alignment assumptions bugs.

### FILE: `sources/multimedia/ffmpeg/libavutil/mem_internal.h`
- **Purpose**: Internal alignment and local-buffer declaration macros.
- **Important symbols/config**: `DECLARE_ALIGNED*`, `DECLARE_ASM_*`, `LOCAL_ALIGNED*`, `ALIGN_32/64` based on SIMD config.
- **Dependencies**: compiler/platform feature handling via `config.h`.
- **Integration role**: Provides portable aligned storage declarations for C and inline asm paths.
- **Risks/study notes**: Macro-heavy; misuse (wrong alignment macro for target use) can break SIMD/asm assumptions.

### FILE: `sources/multimedia/ffmpeg/libavutil/motion_vector.h`
- **Purpose**: Public struct definition for exported motion vector side-data entries.
- **Important symbols/config**: `AVMotionVector` fields for source direction, block size, source/dest coordinates, vector components, scale.
- **Dependencies**: stdint.
- **Integration role**: Shared representation for motion-vector introspection and analysis tooling.
- **Risks/study notes**: Coordinates may be outside frame area by design; consumers must bounds-check before spatial use.

### FILE: `sources/multimedia/ffmpeg/libavutil/murmur3.c`
- **Purpose**: MurmurHash3 x64 128-bit implementation (incremental).
- **Important symbols/config**: state struct with tail buffer, seeded and default init, block/tail processing, finalization (`fmix`), 16-byte output.
- **Dependencies**: `intreadwrite`, memory helpers.
- **Integration role**: Fast non-cryptographic hash utility for indexing/fingerprinting tasks.
- **Risks/study notes**: Non-cryptographic; hash comparability depends on consistent seed selection between runs/components.

### FILE: `sources/multimedia/ffmpeg/libavutil/murmur3.h`
- **Purpose**: Public API for MurmurHash3 incremental hashing.
- **Important symbols/config**: opaque `AVMurMur3`, init seeded/unseeded, update, final.
- **Dependencies**: std types.
- **Integration role**: Exposes x64-128 Murmur3 variant as reusable libavutil hash primitive.
- **Risks/study notes**: Documentation clarifies variant choice and seed importance; consumers needing stable cross-system comparisons should pin seed.

### FILE: `sources/multimedia/ffmpeg/libavutil/objc.h`
- **Purpose**: Tiny Objective-C helper for safe release-and-null pattern.
- **Important symbols/config**: inline `ff_objc_release(NSObject **obj)`.
- **Dependencies**: Foundation framework.
- **Integration role**: Utility for ObjC-bridged codepaths to avoid dangling pointers.
- **Risks/study notes**: Requires Objective-C compilation context; not usable from pure C translation units without ObjC support.


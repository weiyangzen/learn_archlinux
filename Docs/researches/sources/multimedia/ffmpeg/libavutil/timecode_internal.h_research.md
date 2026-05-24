# Research: sources/multimedia/ffmpeg/libavutil/timecode_internal.h

Source group: `group-023591-d97fbc787774`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/ffmpeg/libavutil/ripemd.c`
- **Purpose:** Implements RIPEMD-128/160/256/320 hashing internals (context lifecycle, block transforms, update/finalize).
- **Important symbols/config:** `AVRIPEMD`, `av_ripemd_size`, `av_ripemd_alloc/init/update/final`; transform functions (`ripemd128_transform`, `ripemd160_transform`, `ripemd256_transform`, `ripemd320_transform`); `CONFIG_SMALL` switches looped vs macro-unrolled rounds.
- **Dependencies:** `config.h`, `intreadwrite.h` (`AV_RL32`, `AV_WL32`), `bswap.h` (`av_le2ne64`), `error.h`, `mem.h`.
- **Integration role:** Shared libavutil hash primitive used by callers via opaque `struct AVRIPEMD` in public header.
- **Risks:** Heavy macro logic is error-prone to modify; bit-length counter is 64-bit and silently wraps for huge streams; RIPEMD family is legacy for security-critical use.

### `sources/multimedia/ffmpeg/libavutil/ripemd.h`
- **Purpose:** Public API for RIPEMD hashing.
- **Important symbols/config:** `av_ripemd_size`, opaque `struct AVRIPEMD`, `av_ripemd_alloc/init/update/final` with supported digest sizes 128/160/256/320.
- **Dependencies:** `stddef.h`, `stdint.h`, `attributes.h`.
- **Integration role:** Stable ABI boundary for RIPEMD users without exposing internal state layout.
- **Risks:** Header comment return wording (`-1 otherwise`) is less precise than implementation (`AVERROR(EINVAL)`).

### `sources/multimedia/ffmpeg/libavutil/samplefmt.c`
- **Purpose:** Audio sample-format metadata helpers and buffer/plane allocation/copy/silence utilities.
- **Important symbols/config:** `sample_fmt_info[]` table, format conversion helpers (`av_get_*sample_fmt*`), `av_samples_get_buffer_size`, `av_samples_fill_arrays`, `av_samples_alloc*`, `av_samples_copy`, `av_samples_set_silence`.
- **Dependencies:** `samplefmt.h`, `macros.h` (`FFALIGN`), `mem.h`, `error.h`, libc `memcpy/memmove/memset/snprintf`.
- **Integration role:** Core helper layer for codecs/filters/resamplers handling planar vs packed audio storage.
- **Risks:** Integer-overflow checks are careful but callers must pass valid channel/sample counts; `audio_data` array sizing responsibility remains with caller in `av_samples_fill_arrays`.

### `sources/multimedia/ffmpeg/libavutil/samplefmt.h`
- **Purpose:** Declares audio sample-format enum and manipulation APIs.
- **Important symbols/config:** `enum AVSampleFormat`, conversion/query helpers, allocation/fill/copy/silence APIs.
- **Dependencies:** `stdint.h`.
- **Integration role:** Common contract for audio buffer layout across libavutil/libavcodec/libavfilter.
- **Risks:** `AV_SAMPLE_FMT_NB` is not for dynamic-link ABI logic (explicit warning in docs).

### `sources/multimedia/ffmpeg/libavutil/sfc64.h`
- **Purpose:** Header-only SFC64 64-bit PRNG (forward, reverse, init).
- **Important symbols/config:** `FFSFC64`, `ff_sfc64_get`, `ff_sfc64_reverse_get`, `ff_sfc64_init(rounds)`.
- **Dependencies:** `inttypes.h`.
- **Integration role:** Lightweight deterministic RNG utility usable without extra C unit.
- **Risks:** Not cryptographically secure; reverse stepping can expose sequence structure; seed quality and warmup rounds matter.

### `sources/multimedia/ffmpeg/libavutil/sha.c`
- **Purpose:** Implements SHA-1, SHA-224, SHA-256.
- **Important symbols/config:** `AVSHA`, `av_sha_size`, `av_sha_alloc/init/update/final`; `sha1_transform`, `sha256_transform`; `CONFIG_SMALL` chooses compact loops vs unrolled macros.
- **Dependencies:** `config.h`, `intreadwrite.h` (`AV_RB32`, `AV_WB32`), `bswap.h` (`av_be2ne64`), `mem.h`, `error.h`.
- **Integration role:** Hash primitive backend used through opaque API.
- **Risks:** SHA-1 remains available (legacy/insecure for collision resistance); macro-heavy code is fragile for refactors.

### `sources/multimedia/ffmpeg/libavutil/sha.h`
- **Purpose:** Public API for SHA-1/224/256.
- **Important symbols/config:** `av_sha_size`, opaque `AVSHA`, `av_sha_alloc/init/update/final`.
- **Dependencies:** `stddef.h`, `stdint.h`, `attributes.h`.
- **Integration role:** ABI-safe hashing interface for external users.
- **Risks:** Docs mention `-1` on failure while implementation returns `AVERROR`.

### `sources/multimedia/ffmpeg/libavutil/sha512.c`
- **Purpose:** Implements SHA-512 family variants: SHA-512/224, SHA-512/256, SHA-384, SHA-512.
- **Important symbols/config:** `AVSHA512`, `av_sha512_size`, `av_sha512_alloc/init/update/final`; `sha512_transform`; `K512[80]`; `CONFIG_SMALL` path.
- **Dependencies:** `config.h`, `intreadwrite.h` (`AV_RB64`, `AV_WB64`), `bswap.h`, `mem.h`, `error.h`.
- **Integration role:** 64-bit SHA-2 backend for libavutil hash APIs.
- **Risks:** Finalization uses a 64-bit bitcount low half (`i` high half fixed 0), so ultra-large-message (>2^64 bits) handling is limited.

### `sources/multimedia/ffmpeg/libavutil/sha512.h`
- **Purpose:** Public API for SHA-512 family.
- **Important symbols/config:** `av_sha512_size`, opaque `AVSHA512`, init/update/final for 224/256/384/512-bit digests.
- **Dependencies:** `stddef.h`, `stdint.h`, `attributes.h`.
- **Integration role:** Exposes SHA-512 variants with stable struct opacity.
- **Risks:** Same return-doc precision mismatch as other hash headers.

### `sources/multimedia/ffmpeg/libavutil/side_data.c`
- **Purpose:** Manages `AVFrameSideData` descriptors and mutable side-data arrays (add/remove/clone/free).
- **Important symbols/config:** `sd_props[]` descriptor table with `AV_SIDE_DATA_PROP_*`; APIs `av_frame_side_data_desc/name/remove/remove_by_props/free/new/add/clone/get_c`; internal helpers for replacement and entry removal.
- **Dependencies:** `buffer.h`, `dict.h`, `frame.h`, `mem.h`, `common.h`, `avassert.h`.
- **Integration role:** Central side-data ownership/reference logic for frame metadata throughout FFmpeg.
- **Risks:** Removal uses swap-with-last (order not preserved); pointer math with `nb_sd`/realloc requires careful caller discipline; replace semantics depend on flags (`UNIQUE`, `REPLACE`, `NEW_REF`).

### `sources/multimedia/ffmpeg/libavutil/side_data.h`
- **Purpose:** Internal declaration for `ff_frame_side_data_add_from_buf`.
- **Important symbols/config:** Single helper prototype for attaching side data from `AVBufferRef`.
- **Dependencies:** `buffer.h`, `frame.h`.
- **Integration role:** Internal bridge used by frame-side-data machinery.
- **Risks:** Internal-only helper; misuse bypassing public flag logic may create inconsistent behavior.

### `sources/multimedia/ffmpeg/libavutil/slicethread.c`
- **Purpose:** Slice/job parallel execution framework with worker threads and job stealing via atomics.
- **Important symbols/config:** `AVSliceThread`, `WorkerContext`, `avpriv_slicethread_create/execute/free`; `run_jobs`; `MAX_AUTO_THREADS=16`; threadless fallback (`ENOSYS`) when no thread backend.
- **Dependencies:** `thread.h` (pthread wrappers), `cpu.h` (`av_cpu_count`), `stdatomic.h`, `mem.h`, `avassert.h`.
- **Integration role:** Internal parallelism utility for codecs/filters splitting work into independent jobs.
- **Risks:** Caller must ensure `worker_func` thread safety and deterministic shared-state handling; signaling protocol (`done`/conds) is subtle.

### `sources/multimedia/ffmpeg/libavutil/slicethread.h`
- **Purpose:** Internal API for slice thread context lifecycle and execution.
- **Important symbols/config:** opaque `AVSliceThread`, create/execute/free functions and callback signatures.
- **Dependencies:** none beyond standard C headers transitively.
- **Integration role:** Contract used by internal users needing portable threaded job dispatch.
- **Risks:** `nb_jobs > 0` required; incorrect callback assumptions can deadlock or race.

### `sources/multimedia/ffmpeg/libavutil/softfloat.h`
- **Purpose:** Fixed-point-like software floating arithmetic (`SoftFloat`) and trig/sqrt helpers via lookup tables.
- **Important symbols/config:** `SoftFloat` (`mant`, `exp`), constants (`MIN_EXP`, `MAX_EXP`, `ONE_BITS`, preset values), ops (`av_mul_sf`, `av_div_sf`, `av_add_sf`, `av_sub_sf`, comparisons, int conversions, `av_sqrt_sf`, `av_sincos_sf`).
- **Dependencies:** `common.h`, `avassert.h`, `softfloat_tables.h`.
- **Integration role:** Deterministic math fallback/utility where native floating behavior or speed characteristics are undesirable.
- **Risks:** Limited range/precision; asserts and `abort()` on invalid sqrt input; normalization assumptions are easy to break if extending.

### `sources/multimedia/ffmpeg/libavutil/softfloat_ieee754.h`
- **Purpose:** Alternate soft-float model approximating IEEE754 single-precision field semantics.
- **Important symbols/config:** `SoftFloat_IEEE754` (`sign`, `mant`, `exp`), normalization, int/bit conversion, mul/div, equality compare.
- **Dependencies:** `stdint.h`.
- **Integration role:** Small header-only utility for bit-level float-style manipulations.
- **Risks:** Minimal handling of NaN/Inf/subnormal edge semantics; `av_bits2sf_ieee754` exponent cast to `int8_t` is intentionally narrow.

### `sources/multimedia/ffmpeg/libavutil/softfloat_tables.h`
- **Purpose:** Lookup tables for softfloat sqrt/sincos approximations.
- **Important symbols/config:** `av_sqrttbl_sf`, `av_sqr_exp_multbl_sf`, `av_costbl_*_sf`, `av_sintbl_*_sf`.
- **Dependencies:** `stdint.h`.
- **Integration role:** Data backend for `softfloat.h` performance/precision tradeoff.
- **Risks:** Generated constants are opaque; accidental edits can silently degrade numerical accuracy.

### `sources/multimedia/ffmpeg/libavutil/spherical.c`
- **Purpose:** Utility functions for spherical video mapping metadata allocation/conversion/name mapping.
- **Important symbols/config:** `av_spherical_alloc`, `av_spherical_tile_bounds`, `av_spherical_projection_name`, `av_spherical_from_name`; projection name table.
- **Dependencies:** `avstring.h`, `macros.h`, `mem.h`, `spherical.h`.
- **Integration role:** Helpers for spherical side data parsing and display metadata handling.
- **Risks:** Bounds math assumes valid 0.32 bound fields; potential overflow avoided with 64-bit intermediates but caller-provided values still need sanity.

### `sources/multimedia/ffmpeg/libavutil/spherical.h`
- **Purpose:** Public spherical video mapping types and APIs.
- **Important symbols/config:** `enum AVSphericalProjection`, `AVSphericalMapping` fields (orientation, bounds, padding), allocation and conversion/name APIs.
- **Dependencies:** `stddef.h`, `stdint.h`.
- **Integration role:** Common metadata schema for 360/VR projection interpretation.
- **Risks:** Bounding fields valid only for tiled equirectangular projection; callers must respect per-projection field applicability.

### `sources/multimedia/ffmpeg/libavutil/stereo3d.c`
- **Purpose:** Stereo3D metadata allocation/defaults and enum-string conversions.
- **Important symbols/config:** `av_stereo3d_alloc/_size`, `av_stereo3d_create_side_data`, `av_stereo3d_type/view/primary_eye_name` and reverse lookup functions.
- **Dependencies:** `frame.h`, `macros.h`, `mem.h`, `stereo3d.h`, `string.h`.
- **Integration role:** Bridges user-facing names and `AVStereo3D` side-data structures on `AVFrame`.
- **Risks:** Name lookup is exact `strcmp`; unknown values map to `"unknown"`/`-1`.

### `sources/multimedia/ffmpeg/libavutil/stereo3d.h`
- **Purpose:** Public stereoscopic layout metadata definitions and helper API declarations.
- **Important symbols/config:** `enum AVStereo3DType/View/PrimaryEye`, `AV_STEREO3D_FLAG_INVERT`, `AVStereo3D` struct fields (view packing, baseline, disparity, FoV), allocation/name APIs.
- **Dependencies:** `stdint.h`, `frame.h`.
- **Integration role:** Standard codec-independent 3D packing metadata contract.
- **Risks:** Some fields are optional semantic metadata (zero means unset); consumer interpretation varies.

### `sources/multimedia/ffmpeg/libavutil/tablegen.h`
- **Purpose:** Build-time compatibility wrappers for math functions missing on some hosts.
- **Important symbols/config:** redefines `cbrt`, `rint`, `llrint`, `lrint` to fallback implementations.
- **Dependencies:** `math.h`.
- **Integration role:** Included by table-generation tools/scripts, not runtime multimedia hot paths.
- **Risks:** Fallbacks prefer portability over strict libm semantics/perf.

### `sources/multimedia/ffmpeg/libavutil/tdrdi.c`
- **Purpose:** Allocates variable-sized `AV3DReferenceDisplaysInfo` with in-struct display entries.
- **Important symbols/config:** `av_tdrdi_alloc`, computed `entries_offset` via `offsetof(TestStruct, b)`, overflow-checked total size math.
- **Dependencies:** `mem.h`, `tdrdi.h`, std `offsetof`.
- **Integration role:** Constructor for 3D reference display side-data payloads.
- **Risks:** Caller must honor `num_ref_displays` limits and use accessor for entries to avoid ABI-layout assumptions.

### `sources/multimedia/ffmpeg/libavutil/tdrdi.h`
- **Purpose:** Public definitions for 3D Reference Displays Information metadata.
- **Important symbols/config:** `AV3DReferenceDisplaysInfo`, `AV3DReferenceDisplay`, `AV_TDRDI_MAX_NUM_REF_DISPLAY`, inline accessor `av_tdrdi_get_display`, allocator declaration.
- **Dependencies:** `stddef.h`, `stdint.h`, `libavutil/avassert.h`.
- **Integration role:** Encodes H.265-style display/viewing-distance reference metadata for side data.
- **Risks:** `entry_size`/`entries_offset` are ABI-flex fields; direct array indexing without accessor is unsafe.

### `sources/multimedia/ffmpeg/libavutil/tea.c`
- **Purpose:** TEA block cipher implementation with ECB and CBC (via IV) paths.
- **Important symbols/config:** `AVTEA` (`key[16]`, `rounds`), `av_tea_alloc`, `av_tea_size`, `av_tea_init`, `av_tea_crypt`; internal `tea_crypt_ecb`.
- **Dependencies:** `intreadwrite.h`, `mem.h`, `tea.h`.
- **Integration role:** Lightweight crypto primitive used by codecs/protocol tools needing TEA compatibility.
- **Risks:** TEA is cryptographically weak by modern standards; `rounds` not validated to standard value; CBC handled manually.

### `sources/multimedia/ffmpeg/libavutil/tea.h`
- **Purpose:** Public API for TEA encryption/decryption context.
- **Important symbols/config:** `av_tea_size`, opaque `AVTEA`, alloc/init/crypt declarations.
- **Dependencies:** `stdint.h`.
- **Integration role:** External/internal consumers use this API for TEA operations.
- **Risks:** API allows arbitrary rounds and ECB mode; secure usage requires caller discipline.

### `sources/multimedia/ffmpeg/libavutil/thread.h`
- **Purpose:** Optional-threading abstraction/shim for FFmpeg internals across pthread/w32/os2/no-thread builds.
- **Important symbols/config:** type aliases (`AVMutex`, `AVCond`, `AVOnce`), wrapper macros (`ff_mutex_*`, `ff_cond_*`, `ff_thread_once`), strict pthread assert wrappers under high `ASSERT_LEVEL`, `ff_thread_setname`.
- **Dependencies:** `config.h`, platform thread headers, `error.h`, optionally `log.h`/`macros.h`.
- **Integration role:** Lets code compile/run with or without thread support and across OS backends.
- **Risks:** API is intentionally limited (not generic abstraction); behavior differs in no-thread mode (stubs always succeed).

### `sources/multimedia/ffmpeg/libavutil/threadmessage.c`
- **Purpose:** Bounded thread-safe message queue built on `AVFifo` + mutex/cond synchronization.
- **Important symbols/config:** `AVThreadMessageQueue` internals (`err_send/err_recv`, `free_func`, `elsize`), alloc/free/send/recv/set_err/flush/nb_elems.
- **Dependencies:** `fifo.h`, `thread.h`, `error.h`, `mem.h`.
- **Integration role:** Inter-thread communication primitive for producer/consumer pipelines in threaded builds.
- **Risks:** Requires thread support (`ENOSYS` otherwise); queue shutdown depends on correct `set_err_*` usage to unblock waiters.

### `sources/multimedia/ffmpeg/libavutil/threadmessage.h`
- **Purpose:** Public declarations for thread message queue API.
- **Important symbols/config:** opaque `AVThreadMessageQueue`, `AV_THREAD_MESSAGE_NONBLOCK`, alloc/free/send/recv/error/flush/size APIs.
- **Dependencies:** none significant.
- **Integration role:** Standard libavutil queue contract for threaded message passing.
- **Risks:** Caller must ensure queue lifetime outlives active users.

### `sources/multimedia/ffmpeg/libavutil/time.c`
- **Purpose:** Cross-platform time retrieval (`wall`, `relative`) and microsecond sleep.
- **Important symbols/config:** `av_gettime`, `av_gettime_relative`, `av_gettime_relative_is_monotonic`, `av_usleep`; compile-time feature branching (`HAVE_GETTIMEOFDAY`, `CLOCK_MONOTONIC`, Windows APIs).
- **Dependencies:** `config.h`, platform time headers, `error.h`.
- **Integration role:** Base timing utilities used across mux/demux/sync/retry logic.
- **Risks:** Relative fallback adds constant offset to wall-clock (not truly monotonic); `av_usleep` precision platform-dependent.

### `sources/multimedia/ffmpeg/libavutil/time.h`
- **Purpose:** Public API for timing/sleep utilities.
- **Important symbols/config:** declarations for `av_gettime*` and `av_usleep`.
- **Dependencies:** `stdint.h`.
- **Integration role:** Consistent timing interface for FFmpeg components and external callers.
- **Risks:** Monotonic guarantee is conditional (explicit helper provided).

### `sources/multimedia/ffmpeg/libavutil/time_internal.h`
- **Purpose:** Internal compatibility wrappers for `gmtime_r`/`localtime_r` when unavailable.
- **Important symbols/config:** `ff_gmtime_r`, `ff_localtime_r` macros redefining `gmtime_r`/`localtime_r`.
- **Dependencies:** `time.h`, `config.h`.
- **Integration role:** Thread-safe-ish API normalization for code expecting `_r` functions.
- **Risks:** Fallback copies from non-thread-safe `gmtime/localtime` results, so true thread safety depends on platform behavior.

### `sources/multimedia/ffmpeg/libavutil/timecode.c`
- **Purpose:** SMPTE/MPEG timecode conversion, formatting, validation, and initialization helpers.
- **Important symbols/config:** drop-frame adjustment (`av_timecode_adjust_ntsc_framenum2`), SMPTE encode/decode helpers, string formatters, parsers, fps checks, init-from-components/string.
- **Dependencies:** `timecode.h`, `timecode_internal.h`, `common.h`, `error.h`, `log.h`.
- **Integration role:** Shared logic for metadata generation/parsing in codecs, muxers, and tools.
- **Risks:** Drop-frame logic only valid for multiples of 29.97-based rates; nonstandard fps accepted with warning; parsing tolerant of `;`/`.` as drop-frame markers.

### `sources/multimedia/ffmpeg/libavutil/timecode.h`
- **Purpose:** Public timecode types, flags, and API declarations.
- **Important symbols/config:** `AVTimecode`, `AVTimecodeFlag`, constants and conversion/init helpers.
- **Dependencies:** `stdint.h`, `rational.h`.
- **Integration role:** External/internal contract for handling SMPTE-style frame timecodes.
- **Risks:** Caller must keep `fps`/`rate` consistent through init APIs (not manual struct editing).

### `sources/multimedia/ffmpeg/libavutil/timecode_internal.c`
- **Purpose:** Internal decoder from SMPTE packed bits to components.
- **Important symbols/config:** `bcd2uint`, `ff_timecode_set_smpte`.
- **Dependencies:** `timecode_internal.h`.
- **Integration role:** Backend utility used by public string conversion helpers.
- **Risks:** Invalid BCD digits collapse to `0` per nibble conversion routine; caller should treat suspicious values accordingly.

### `sources/multimedia/ffmpeg/libavutil/timecode_internal.h`
- **Purpose:** Internal declaration for SMPTE decode helper.
- **Important symbols/config:** `ff_timecode_set_smpte` prototype.
- **Dependencies:** `stdint.h`, `rational.h`.
- **Integration role:** Shared internal interface between timecode C units.
- **Risks:** Internal-only; not ABI-stable for third-party direct use.

### `sources/multimedia/ffmpeg/libavutil/timer.h`
- **Purpose:** High-precision profiling macros and platform-specific cycle/time readers.
- **Important symbols/config:** `START_TIMER`, `STOP_TIMER(id)`, `TIMER_REPORT`; backend selection (`CONFIG_LINUX_PERF`, `CONFIG_MACOS_KPERF`, `AV_READ_TIME`, arch timer headers).
- **Dependencies:** `config.h`, platform perf/time headers, `common.h`, `log.h`.
- **Integration role:** Diagnostic/performance instrumentation used in development/testing.
- **Risks:** Macro-based static accumulators are per-callsite and non-thread-isolated; not for production metrics correctness.

### `sources/multimedia/ffmpeg/libavutil/timestamp.c`
- **Purpose:** Converts timestamps to human-readable seconds with adaptive precision.
- **Important symbols/config:** `av_ts_make_time_string2`; handles `AV_NOPTS_VALUE`; trims trailing zeros.
- **Dependencies:** `timestamp.h` (and its transitive math/rational helpers).
- **Integration role:** Logging/debug output formatting for timestamps.
- **Risks:** Trimming logic is delicate; precision depends on value magnitude and may vary across inputs.

### `sources/multimedia/ffmpeg/libavutil/timestamp.h`
- **Purpose:** Public timestamp-to-string helpers and convenience macros.
- **Important symbols/config:** `AV_TS_MAX_STRING_SIZE`, `av_ts_make_string`, `av_ts_make_time_string2`, `av_ts2str`, `av_ts2timestr`.
- **Dependencies:** `avutil.h`.
- **Integration role:** Standardized timestamp text formatting in logs and diagnostics.
- **Risks:** Convenience macros return temporary buffer pointers intended only as immediate call arguments.

### `sources/multimedia/ffmpeg/libavutil/tree.c`
- **Purpose:** Balanced binary tree container operations (find/insert-remove/enumerate/destroy).
- **Important symbols/config:** internal `AVTreeNode {child[2], elem, state}`, `av_tree_node_size`, `av_tree_find`, `av_tree_insert`, `av_tree_destroy`, `av_tree_enumerate`.
- **Dependencies:** `tree.h`, `mem.h`, `error.h`, `log.h`.
- **Integration role:** Generic low-overhead ordered container for internal indexing tasks.
- **Risks:** Caller-managed node pool via `next` is subtle; tree ordering correctness depends entirely on comparator consistency.

### `sources/multimedia/ffmpeg/libavutil/tree.h`
- **Purpose:** Public API for generic balanced tree container.
- **Important symbols/config:** opaque `AVTreeNode`, `av_tree_node_alloc`, find/insert/destroy/enumerate contracts, comparator semantics.
- **Dependencies:** `attributes.h`.
- **Integration role:** Reusable ordered set/map-like primitive without full STL-style overhead.
- **Risks:** API is powerful but easy to misuse (especially insert/remove via `next` node management).

### `sources/multimedia/ffmpeg/libavutil/twofish.c`
- **Purpose:** Twofish block cipher implementation with key schedule, ECB/CBC encrypt/decrypt.
- **Important symbols/config:** `AVTWOFISH` (`K`, `S`, `ksize`, precomputed `MDS*` tables), `av_twofish_alloc`, `av_twofish_size`, `av_twofish_init`, `av_twofish_crypt`; core helpers (`tf_h`, `tf_RS`, `precomputeMDS`, round functions).
- **Dependencies:** `twofish.h`, `intreadwrite.h`, `mem.h`, `error.h`.
- **Integration role:** Crypto primitive for components needing Twofish compatibility.
- **Risks:** Complex math/tables make maintenance difficult; `key_bits` handling pads nonstandard lengths and returns `1` (not hard failure), so callers must check return code meaning.

### `sources/multimedia/ffmpeg/libavutil/twofish.h`
- **Purpose:** Public API for Twofish cipher context.
- **Important symbols/config:** `av_twofish_size`, opaque `AVTWOFISH`, alloc/init/crypt declarations and key-size behavior.
- **Dependencies:** `stdint.h`.
- **Integration role:** Exposes Twofish operations to internal/external callers through libavutil.
- **Risks:** API permits ECB mode (`iv=NULL`) and permissive key-size padding; secure usage requires careful caller policy.


# Research: sources/base-system/zstd/programs/fileio_asyncio.c

Source group: `group-009602-55bc260ade92`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/zstd/programs/fileio.c`
- **Purpose:** Main CLI file I/O engine for zstd: open/validate src/dst, run compress/decompress/list flows, manage dictionaries, progress display, signal handlers, and per-file/multi-file orchestration.
- **Important symbols/config:** `FIO_prefs_t` setters, `FIO_ctx_t` state, `FIO_createCResources()` / `FIO_createDResources()`, `FIO_compress*Frame()` / `FIO_decompress*Frame()`, `FIO_multiFilesConcatWarning()`, `FIO_determineCompressedName()` / `FIO_determineDstName()`, `FIO_addAbortHandler()`. Heavy feature gating with `ZSTD_NOCOMPRESS`, `ZSTD_NODECOMPRESS`, `ZSTD_*COMPRESS/DECOMPRESS`, `ZSTD_MULTITHREAD`.
- **Dependencies:** `platform.h`, `util.h`, `timefn.h`, `fileio_asyncio.h`, `fileio_common.h`, libzstd APIs, optional zlib/lzma/lz4 APIs.
- **Integration role:** Core bridge between CLI option parsing (elsewhere) and codec backends; central place where policy decisions (overwrite, sparse, rm, mem limit, pass-through, dict mmap) become runtime behavior.
- **Risks:** Large monolithic module; many globals/statics (`g_display_prefs`, static filename buffers) are not re-entrant; signal handlers call non-async-signal-safe routines (`remove`, `DISPLAY`, `exit`); sparse-write logic duplicated with async module can drift; multiple `EXM_THROW()` hard exits reduce recoverability/testing granularity.
- **Study notes:** Track lifecycle edges (`*_srcFile` -> `*_dstFile` -> internal worker) and resource handoff (dict buffers, read/write pools, handler install/clear) to understand failure cleanup correctness.

## `sources/base-system/zstd/programs/fileio.h`
- **Purpose:** Public API for program-level file I/O operations and preference/context mutation.
- **Important symbols/config:** `stdinmark/stdoutmark/nulmark`, extension constants (`.zst/.gz/.xz/.lz4` variants), factory/free APIs, single/multi-file compress/decompress/list entrypoints, parameter setters.
- **Dependencies:** `fileio_types.h`, `util.h`, static-link zstd types.
- **Integration role:** Contract consumed by CLI front-end and other program modules; hides internal implementation details from `fileio.c`.
- **Risks:** Broad mutable setter surface allows invalid combinations unless callers follow ordering/constraints.
- **Study notes:** Use this header as the map of stable entrypoints; most behavior details live in `fileio.c`.

## `sources/base-system/zstd/programs/fileio_asyncio.c`
- **Purpose:** Implements async-capable read/write pools with bounded job buffers, optional background thread pools, and sparse-aware writes.
- **Important symbols/config:** `AIO_supported()`, generic `AIO_IOPool_*`, writer APIs (`AIO_WritePool_*`), reader APIs (`AIO_ReadPool_*`), `MAX_IO_JOBS`, ordered read completion via `offset`/`waitingOnOffset`.
- **Dependencies:** `fileio_asyncio.h`, `fileio_common.h`, zstd thread/pool abstractions (`POOL_*`, `ZSTD_pthread_*`), stdio.
- **Integration role:** Used by decompression path and shared I/O paths to overlap compute with disk I/O where available; gracefully falls back to sync execution.
- **Risks:** Concurrency correctness depends on strict mutex/condition discipline; assertions enforce invariants but disappear in release builds; sparse state (`storedSkips`) is shared writer state and must be synchronized via join boundaries.
- **Study notes:** Reader pipeline is “prefetch + ordered consume” rather than true random completion usage; useful baseline if swapping backend to io_uring later.

## `sources/base-system/zstd/programs/fileio_asyncio.h`
- **Purpose:** Declares async I/O pool data structures and APIs.
- **Important symbols/config:** `IOPoolCtx_t`, `ReadPoolCtx_t`, `WritePoolCtx_t`, `IOJob_t`, `MAX_IO_JOBS`.
- **Dependencies:** `fileio_types.h`, `pool.h`, `threading.h`, `platform.h`, `util.h`.
- **Integration role:** Shared interface between `fileio.c` and async implementation; defines ownership/lifecycle expectations for jobs and file handles.
- **Risks:** Exposes internal-ish structs publicly, increasing coupling and making ABI-sensitive refactors harder.
- **Study notes:** Comments encode critical usage contracts (set `usedBufferSize` before enqueue, release acquired jobs, close/reset sequencing).

## `sources/base-system/zstd/programs/fileio_common.h`
- **Purpose:** Shared macros/utilities for file I/O code: size macros, display/progress, error handling, and large-file seek wrappers.
- **Important symbols/config:** `DISPLAY*` macros, `EXM_THROW`, `CHECK/CHECK_V`, `READY_FOR_UPDATE` throttling (`REFRESH_RATE`), `LONG_SEEK/LONG_TELL` platform selection.
- **Dependencies:** `fileio_types.h`, `platform.h`, `timefn.h`, zstd error helpers.
- **Integration role:** Common behavioral substrate used throughout `fileio.c` and `fileio_asyncio.c`.
- **Risks:** Macro-heavy style can hide control flow (`EXM_THROW` exits process); global display state introduces implicit coupling.
- **Study notes:** Understanding `DISPLAYLEVEL` + progress gating is essential for interpreting noisy/quiet CLI behavior.

## `sources/base-system/zstd/programs/fileio_types.h`
- **Purpose:** Defines configuration and shared structs for file I/O subsystem.
- **Important symbols/config:** `FIO_display_prefs_t`, `FIO_progressSetting_e`, `FIO_compressionType_t`, `FIO_prefs_t`, `FIO_Dict_t`, `FIO_dictBufferType_t`.
- **Dependencies:** zstd public headers for parameter enums/types.
- **Integration role:** Canonical type layer bridging CLI options, compression/decompression setup, async I/O behavior, and dictionary loading strategy.
- **Risks:** Single mutable prefs struct is wide and mixed-concern (algorithm + I/O + resources), increasing chance of incompatible state combos.
- **Study notes:** `passThrough`, `mmapDict`, `patchFromMode`, and `memLimit` are high-impact fields that alter safety/perf semantics.

## `sources/base-system/zstd/programs/lorem.c`
- **Purpose:** Deterministic-ish lorem ipsum generator used to produce compressible synthetic text payloads.
- **Important symbols/config:** `kWords`, weighted distribution (`kWeights`, `g_distrib`), PRNG `LOREM_rand()`, generators (`generateSentence/Paragraph/FirstSentence`), exported `LOREM_genBlock()` / `LOREM_genBuffer()`.
- **Dependencies:** `lorem.h`, libc (`assert`, `string`).
- **Integration role:** Test/benchmark helper for text-like compression scenarios in program tooling.
- **Risks:** Global mutable state (`g_ptr`, `g_nbChars`, `g_randRoot`, distribution cache) is explicitly non-concurrent; distribution array has fixed max and relies on assertion bounds.
- **Study notes:** Output quality intentionally favors realistic redundancy, not linguistic correctness or cryptographic randomness.

## `sources/base-system/zstd/programs/lorem.h`
- **Purpose:** Public API for lorem generator.
- **Important symbols/config:** `LOREM_genBuffer()` full-fill API; `LOREM_genBlock()` configurable first-sentence/fill controls.
- **Dependencies:** `stddef.h`.
- **Integration role:** Minimal interface used by callers needing reproducible compressible text blocks.
- **Risks:** API is simple but implementation is not thread-safe.
- **Study notes:** `seed` controls repeatability; `fill=0` gives one-paragraph mode.

## `sources/base-system/zstd/programs/platform.h`
- **Purpose:** Cross-platform compatibility layer: compiler quirks, 64-bit/LFS detection, POSIX capability detection, console/binary mode helpers, and feature toggles.
- **Important symbols/config:** `__64BIT__`, `_FILE_OFFSET_BITS`, `PLATFORM_POSIX_VERSION`, `IS_CONSOLE`, `SET_BINARY_MODE`, `SET_SPARSE_FILE_MODE`, `ZSTD_SPARSE_DEFAULT`, `ZSTD_*_SUPPORT`.
- **Dependencies:** platform libc/OS headers (`unistd.h`, `windows.h`, etc.).
- **Integration role:** Foundational portability header used across program sources to normalize behavior.
- **Risks:** Preprocessor complexity is high; subtle macro environment differences can change behavior at compile time.
- **Study notes:** This file explains many downstream `#if` branches in file I/O and timing code.

## `sources/base-system/zstd/programs/timefn.c`
- **Purpose:** Provides portable high-resolution monotonic timing and span helpers for progress/benchmark logic.
- **Important symbols/config:** `UTIL_getTime()` platform-specific implementations (Windows QPC, macOS mach time, POSIX `clock_gettime`, C11 `timespec_get`, C90 fallback), span helpers, `UTIL_support_MT_measurements()`.
- **Dependencies:** `timefn.h`, `platform.h`, OS time headers.
- **Integration role:** Used by progress throttling and runtime reporting (`fileio_common.h`, `fileio.c`).
- **Risks:** Fallback `clock()` path is weak for multi-threaded measurement; code aborts on timer init failures.
- **Study notes:** `UTIL_time_t` values are only meaningful as differences, not wall-clock timestamps.

## `sources/base-system/zstd/programs/timefn.h`
- **Purpose:** Declares time abstraction types and timing utility APIs.
- **Important symbols/config:** `PTime`, `UTIL_time_t`, `UTIL_TIME_INITIALIZER`, `SEC_TO_MICRO`, span/query function prototypes.
- **Dependencies:** stdint/inttypes selection by platform/compiler.
- **Integration role:** Shared contract for timing consumers across CLI program modules.
- **Risks:** Type-size assumptions depend on compiler support for 64-bit integer types.
- **Study notes:** Header clearly documents the monotonic-delta usage model; callers should avoid treating values as absolute time.


# Research: sources/base-system/zstd/contrib/pzstd/SkippableFrame.cpp

Source group: `group-009569-227f24ff22b1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/zstd/contrib/pzstd/.gitignore`
- **Purpose:** Ignores the built `pzstd` executable in this directory.
- **Important symbols/config:** Single entry `pzstd`.
- **Dependencies:** None.
- **Integration role:** Keeps local builds from polluting git status.
- **Risks:** Narrow ignore scope; other artifacts (`*.o`, test binaries) are handled by `make clean`, not gitignore.
- **Study notes:** Compare with repo-level ignore rules to ensure consistent artifact handling.

### `sources/base-system/zstd/contrib/pzstd/BUCK`
- **Purpose:** Buck build graph for `pzstd` libraries, binary, options parser, and bundled gtest target.
- **Important symbols/config:** Targets `libpzstd`, `options`, `pzstd`, `gtest`; `visibility=['PUBLIC']`; explicit deps on `//lib:zstd`, `//lib:mem`, and contrib utils.
- **Dependencies:** Internal zstd libs/program utilities; optional `googletest` sources vendored under this tree.
- **Integration role:** Enables building pzstd with Buck independently of Makefile flow.
- **Risks:** `gtest` target assumes `make googletest` has already cloned sources; missing checkout breaks Buck tests.
- **Study notes:** Map Buck target names to test targets elsewhere to confirm CI uses same dependency edges.

### `sources/base-system/zstd/contrib/pzstd/ErrorHolder.h`
- **Purpose:** Shared, lightweight error latch for pipeline-wide graceful shutdown.
- **Important symbols/config:** `ErrorHolder::setError`, `hasError`, `check`, `getError`; atomic `error_` gate ensures first error wins.
- **Dependencies:** `<atomic>`, `<string>`, assertions; no external project deps.
- **Integration role:** Central error propagation primitive used across worker threads and I/O/control path.
- **Risks:** `message_` is non-atomic; correctness relies on usage discipline (single-writer-after-first-error, coordinated reads). Destructor asserts no uncleared error, which can trip in abnormal teardown.
- **Study notes:** Verify all call sites clear/read errors on completion paths to satisfy destructor invariant.

### `sources/base-system/zstd/contrib/pzstd/Logging.h`
- **Purpose:** Thread-safe logging with level filtering and periodic progress updates.
- **Important symbols/config:** Levels `kLogError..kLogVerbose`; `Logger::operator()`, `update()`, `clear()`; refresh throttle default `150ms`.
- **Dependencies:** `<cstdio>`, `<mutex>`, `<chrono>`.
- **Integration role:** SharedState logger used by compression/decompression pipeline and CLI UX.
- **Risks:** No explicit `fflush`; progress output uses `\r` and fixed-width clear (`79` chars), which may render oddly on some terminals.
- **Study notes:** Check whether stderr/stdout buffering behavior is acceptable in non-interactive runs.

### `sources/base-system/zstd/contrib/pzstd/Makefile`
- **Purpose:** Primary non-Buck build/test/install orchestration for pzstd and its tests.
- **Important symbols/config:** Build variants (`debug`, `asan`, `tsan`, `ubsan`, `all32`), test targets (`tests`, `check`, `roundtrip`), dependency generation (`-MMD -MP`), auto-clone/build `googletest`.
- **Dependencies:** zstd static lib (`../../lib/libzstd.a`), program utils objects (`../../programs/*.o`), optional external tools (`cmake`, `git`).
- **Integration role:** Developer workflow entrypoint; compiles binary and test executables across sanitizer/arch modes.
- **Risks:** Network-dependent `make googletest`; reproducibility tied to HEAD clone; threading/link flags can vary by platform toolchain.
- **Study notes:** Confirm whether project CI pins googletest revision elsewhere to avoid drift.

### `sources/base-system/zstd/contrib/pzstd/Options.cpp`
- **Purpose:** CLI parsing/validation and runtime option normalization.
- **Important symbols/config:** `Options::parse`, `getOutputFile`, `defaultNumThreads`, `--ultra`, `-p`, `-d`, `-c`, `--rm`, recursive mode via `UTIL_HAS_CREATEFILELIST`; default compression level `3`.
- **Dependencies:** zstd API (`ZSTD_maxCLevel`, version string), program `util.h` globals (`g_utilDisplayLevel`, filesystem helpers), contrib scope guard.
- **Integration role:** Converts argv into validated `Options` used by `pzstdMain`; enforces safety checks around console/stdin/stdout and multi-file output constraints.
- **Risks:** Uses global `g_utilDisplayLevel` side effect; rejects unsupported zstd flags explicitly; behavior depends on platform macros and deprecated APIs.
- **Study notes:** Trace option parity vs upstream `zstd` CLI to document intentional incompatibilities (dict/benchmark flags unsupported).

### `sources/base-system/zstd/contrib/pzstd/Options.h`
- **Purpose:** Defines runtime config model and zstd parameter derivation.
- **Important symbols/config:** `struct Options`, `Status` enum, `WriteMode`, `determineParameters()`; sets `checksumFlag` and optionally caps `windowLog`.
- **Dependencies:** `zstd.h` with `ZSTD_STATIC_LINKING_ONLY` and deprecation-warning suppression.
- **Integration role:** Contract between CLI parser and pipeline executor; central source for thread count/compression/decompression behavior.
- **Risks:** Deprecated/internal zstd APIs are intentionally used; future zstd API changes could break compile/runtime semantics.
- **Study notes:** `maxWindowLog` default (`23`) materially impacts frame sizing and memory behavior downstream.

### `sources/base-system/zstd/contrib/pzstd/Pzstd.cpp`
- **Purpose:** Core parallel (de)compression engine, file I/O orchestration, queue/thread scheduling, frame splitting/joining.
- **Important symbols/config:** `pzstdMain`, `handleOneInput`, `asyncCompressChunks`, `asyncDecompressFrames`, `writeFile`, `compress`, `decompress`, `calculateStep`, `SkippableFrame` usage.
- **Dependencies:** zstd streaming APIs, contrib utils (`Buffer`, `Range`, `ThreadPool`, `WorkQueue`, `ResourcePool`, `FileSystem`, `ScopeGuard`), stdio/filesystem.
- **Integration role:** Executes `Options` against each input file, coordinating reader + worker pool + ordered writer with shared error signaling.
- **Risks:**  
  - Custom skippable-frame metadata limits per-frame size to 32-bit.  
  - `calculateStep()` ignores file size/thread count and assumes `windowLog <= 23` (assert).  
  - Interactive overwrite prompt blocks non-batch workflows unless forced.  
  - Fallback decompression path becomes effectively serial for non-pzstd frame layout.
- **Study notes:** Good candidate for profiling memory/backpressure behavior (`WorkQueue` max sizes, per-frame buffer sizing) under large inputs.

### `sources/base-system/zstd/contrib/pzstd/Pzstd.h`
- **Purpose:** Public interface and shared state wiring for pzstd pipeline.
- **Important symbols/config:** `SharedState` (logger, error holder, `ResourcePool<ZSTD_CStream/DStream>`), declarations for async chunk/frame and writer functions.
- **Dependencies:** pzstd helpers + zstd static-linking-only API.
- **Integration role:** Defines lifecycle boundaries: options-derived stream initialization and reusable context pooling across worker jobs.
- **Risks:** Resource pools capture `this`; destructor order is explicitly managed, but misuse could introduce lifetime hazards if extended.
- **Study notes:** `SharedState` neatly separates compress vs decompress pool creation, simplifying mode-specific initialization.

### `sources/base-system/zstd/contrib/pzstd/README.md`
- **Purpose:** User-facing overview, CLI usage, benchmark context, and test setup.
- **Important symbols/config:** Describes `-p` threading model, skippable 12-byte per-frame header, dictionary unsupported, test workflow (`make googletest`, `make tests && make check`).
- **Dependencies:** Mentions external `googletest`; references benchmark corpus and images.
- **Integration role:** Documentation bridge between zstd-compatible CLI expectations and pzstd-specific parallel format details.
- **Risks:** Benchmark claims are hardware/time-specific and may be stale; docs may lag behavior if code evolved.
- **Study notes:** Cross-check README claims against current option parser for any drift (especially supported/unsupported flags).

### `sources/base-system/zstd/contrib/pzstd/SkippableFrame.cpp`
- **Purpose:** Implements serialization/deserialization of pzstd’s custom zstd-skippable metadata header.
- **Important symbols/config:** `SkippableFrame(size)`, `tryRead(ByteRange)`; LE encoding via `MEM_writeLE32`/`MEM_readLE32`.
- **Dependencies:** zstd `mem.h` helpers and range abstraction.
- **Integration role:** Enables decompressor to discover next frame size and parallelize frame decoding.
- **Risks:** Strict format check; any corruption or non-pzstd stream causes fallback path elsewhere.
- **Study notes:** The parser intentionally returns `0` on mismatch, used as control signal (not just hard error).

### `sources/base-system/zstd/contrib/pzstd/SkippableFrame.h`
- **Purpose:** Declares fixed-format, 12-byte skippable frame wrapper.
- **Important symbols/config:** `kSize=12`, magic `0x184D2A50`, payload-size field `kFrameContentsSize=4`, `frameSize()` accessor.
- **Dependencies:** `utils/Range.h`, standard fixed-size containers/types.
- **Integration role:** Protocol definition for inter-frame metadata written before each compressed frame.
- **Risks:** `frameSize` stored in 32-bit field; incompatible with oversized single-frame payloads.
- **Study notes:** Header comments accurately explain wire layout and its parallel-seek intent.

### `sources/base-system/zstd/contrib/pzstd/main.cpp`
- **Purpose:** Thin CLI entrypoint.
- **Important symbols/config:** Builds `Options`, handles `Status::{Failure,Message,Success}`, then calls `pzstdMain`.
- **Dependencies:** `Options`, `Pzstd`, `ErrorHolder` headers.
- **Integration role:** Keeps process-level exit semantics separate from pipeline internals.
- **Risks:** None significant; behavior is entirely delegated.
- **Study notes:** Good boundary for future integration tests validating exit codes for parse/message/error scenarios.


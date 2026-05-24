# Research: sources/base-system/zstd/programs/benchzstd.c

Source group: `group-009601-1565f7099613`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/zstd/programs/.gitignore`
- **Purpose:** Keeps generated CLI artifacts, test outputs, fuzzing outputs, and platform-specific binaries out of version control.
- **Important patterns:** Ignores many local build variants (`zstd`, `zstd-small`, `zstd-dll`, arch-specific names), object/profiler files (`*.o`, `default.profraw`), benchmark byproducts (`dictionary`, `grillResults.txt`, `*.zst`, `tmp*`), and Windows batch files except `windres/generate_res.bat`.
- **Integration role:** Supports iterative local building/testing of `programs/` without polluting commits.
- **Risks:** Broad globs (`tmp*`, `_*`, `*.zst`) can hide accidentally important local files during debugging.
- **Study notes:** The explicit un-ignore for `windres/generate_res.bat` signals Windows resource generation is expected to be committed while other `.bat` files are disposable.

## `sources/base-system/zstd/programs/BUCK`
- **Purpose:** Buck build definition for `programs/` CLI binary and helper libraries.
- **Important symbols/configuration:**  
  - `cxx_binary(name='zstd')` compiles almost all `*.c` in directory (excluding `datagen.c`), links internal zstd libs and helper libs.  
  - Feature flags added via `preprocessor_flags` for gzip/lzma/lz4 support.  
  - Separate `cxx_library` targets for `datagen` and `util`.
- **Dependencies:** Internal Buck targets `//lib:zstd`, `//lib:zdict`, `//lib:mem`, `//lib:xxhash` and system libs `-lz -llzma -llz4`.
- **Integration role:** Alternative to Make-based builds, likely for Meta/Buck-centric environments.
- **Risks:** `-DZSTD_LZMADECOMPRES` and `-DZSTD_LZ4DECOMPRES` appear misspelled vs Makefile/README (`...DECOMPRESS`), which could silently disable decompression-related feature guards in Buck builds.
- **Study notes:** Compare Buck and Make feature macro sets for parity before relying on benchmark/format coverage across build systems.

## `sources/base-system/zstd/programs/Makefile`
- **Purpose:** Primary build/install orchestration for zstd CLI variants, docs, and platform-specific packaging.
- **Important symbols/configuration:**  
  - Auto-detects optional deps: `HAVE_THREAD`, `HAVE_ZLIB`, `HAVE_LZMA`, `HAVE_LZ4`.  
  - Core targets: `zstd`, `zstd-small`, `zstd-compress`, `zstd-decompress`, `zstd-nolegacy`, `zstd-dictBuilder`, `zstd-pgo`, `zstd-dll`.  
  - Uses `BUILD_DIR` + hash-based caching path (`obj/$(HASH_DIR)`) and dependency auto-generation (`-MMD -MP`).  
  - Install/uninstall targets follow GNU/BSD path conventions.
- **Dependencies:** Includes `../lib/libzstd.mk` for source lists and common flags; relies on toolchain/system libs and `ronn` for manpage generation.
- **Integration role:** Canonical local/distribution build path; controls feature matrix and output variants used by README behavior.
- **Risks:**  
  - Feature auto-detection can produce inconsistent binaries across machines unless forced (`HAVE_*` variables).  
  - PGO target runs benchmark commands on produced binary; environment-sensitive and can fail in constrained CI.  
  - `clean` removes broad artifacts; safe but destructive to local profiling outputs.
- **Study notes:** For reproducible packaging, pin `HAVE_*`, `ZSTD_LEGACY_SUPPORT`, and potentially disable detection-based variability.

## `sources/base-system/zstd/programs/README.md`
- **Purpose:** Operator-facing documentation for CLI variants, build-time toggles, runtime behavior, and benchmarking/training usage.
- **Important symbols/configuration:** Documents `HAVE_THREAD`, `HAVE_ZLIB`, `HAVE_LZMA`, `HAVE_LZ4`, `ZSTD_LEGACY_SUPPORT`, `ZSTD_NOBENCH`, `ZSTD_NODICT`, `ZSTD_NOCOMPRESS`, `ZSTD_NODECOMPRESS`, `BACKTRACE`, env vars `ZSTD_CLEVEL` and `ZSTD_NBTHREADS`.
- **Dependencies:** Reflects Makefile feature gating and CLI option surface exposed by `zstdcli`.
- **Integration role:** Behavioral contract for users and packagers; explains symlink-based mode switching (`gzip`, `xz`, `zstdcat`, etc.).
- **Risks:** Minor drift possibility vs current code (example: `zstd_nolegacy` in doc vs `zstd-nolegacy` target in Makefile).
- **Study notes:** Use this as intent/spec; validate specifics against Makefile and `zstdcli` when implementing changes.

## `sources/base-system/zstd/programs/benchfn.c`
- **Purpose:** Generic timing engine for benchmarking arbitrary block-based functions with error-aware outcomes.
- **Important symbols/configuration:**  
  - Variant outcome API: `BMK_runOutcome_t`, `BMK_isSuccessful_runOutcome`, `BMK_extract_runTime`, `BMK_extract_errorResult`.  
  - Timed state machine: `BMK_timedFnState_t`, `BMK_benchTimedFn`, loop auto-scaling via `nbLoops`.  
  - Safety macros: `CONTROL` (abort-on-contract violation), `RETURN_QUIET_ERROR`.
- **Dependencies:** `timefn.h` timing primitives; function pointers/types from `benchfn.h`.
- **Integration role:** Shared micro-benchmark substrate consumed by zstd-specific benchmarking (`benchzstd.c`).
- **Risks:**  
  - Contract violations abort process (not recoverable error path).  
  - Loop-growth strategy multiplies by 10 for short runs; can overshoot for very fast functions.  
  - `sumOfReturn` only aggregated on first loop by design; correct for consistency checks but easy to misread.
- **Study notes:** Understand distinction between “measurement loops” and “semantic result capture”; only first pass validates errors and block result outputs.

## `sources/base-system/zstd/programs/benchfn.h`
- **Purpose:** Public interface for generic benchmark execution and timed benchmark sessions.
- **Important symbols/configuration:**  
  - Core structs: `BMK_runTime_t`, opaque-style `BMK_runOutcome_t`, `BMK_benchParams_t`.  
  - Function pointer contracts: `BMK_benchFn_t`, `BMK_initFn_t`, `BMK_errorFn_t`.  
  - Timed benchmarking API plus static-shell allocation helper (`BMK_timedFnState_shell`, `BMK_TIMEDFNSTATE_SIZE`).
- **Dependencies:** Standard `size_t`; linked implementation in `benchfn.c`.
- **Integration role:** Decouples benchmarking framework from zstd-specific compressor/decompressor logic.
- **Risks:** API is easy to misuse if callers bypass success checks before `BMK_extract_*` (will `abort()`).
- **Study notes:** `BMK_benchParams_t` requires coherent parallel arrays; correctness depends on caller-provided block metadata.

## `sources/base-system/zstd/programs/benchzstd.c`
- **Purpose:** zstd-specific benchmark implementation (files, synthetic data, memory-to-memory), using `benchfn` timing core.
- **Important symbols/configuration:**  
  - Advanced knobs through `BMK_advancedParams_t` (workers, LDM params, row match finder, chunking, modes).  
  - Context init paths: `BMK_initCCtx`, `BMK_initDCtx` and wrappers for timed runs.  
  - Core benchmark path: `BMK_benchMemAdvancedNoAlloc` with compress/decompress loops, speed reporting, CRC verification.
- **Dependencies:** zstd API (`zstd.h`, `zstd_errors.h`), xxhash, datagen/lorem generators, util/time/platform helpers, benchfn engine.
- **Integration role:** Backend for CLI benchmarking flags (`-b`, `-e`, etc.) and synthetic/per-file performance workflows.
- **Risks:**  
  - Mixed responsibilities (allocation, IO, timing, display, verification) make this module high-complexity.  
  - Decode-only mode relies on frame content-size discoverability (`ZSTD_findDecompressedSize`), failing on unknown-size streams.  
  - Large memory allocations and chunk metadata arrays can fail on constrained systems.
- **Study notes:** Track mode-specific paths (`BMK_both`, `BMK_decodeOnly`, `BMK_compressOnly`) and where c/d contexts are reset each run for fairness.

## `sources/base-system/zstd/programs/benchzstd.h`
- **Purpose:** Public API/types for zstd benchmarking module.
- **Important symbols/configuration:**  
  - Result variant pattern (`VARIANT_ERROR_RESULT`, `BMK_benchOutcome_t`).  
  - `BMK_benchResult_t` fields: compressed size, compression/decompression speed, memory estimate.  
  - `BMK_advancedParams_t` for extended benchmark behavior.
- **Dependencies:** Requires static-linking-only zstd declarations for compression-parameter types.
- **Integration role:** Used by CLI/frontends (e.g., `zstdcli`, param-grill tooling) to invoke standard and advanced benches.
- **Risks:** Comment on `mode` values appears mismatched with enum names (`decodeOnly=1`, `compressOnly=2`), a potential source of caller confusion.
- **Study notes:** Prefer enum constants over numeric literals when integrating to avoid mode inversion bugs.

## `sources/base-system/zstd/programs/datagen.c`
- **Purpose:** Deterministic synthetic data generator with tunable match/literal distributions for compression testing.
- **Important symbols/configuration:**  
  - PRNG utilities (`RDG_rand`, `RDG_randLength`, `RDG_rand15Bits`).  
  - Literal distribution table (`LTSIZE=8192`) built by `RDG_fillLiteralDistrib`.  
  - Main generators: `RDG_genBuffer` (in-memory) and `RDG_genStdout` (streamed output).
- **Dependencies:** `platform.h` for binary stdout mode, basic libc IO/memory, common `mem.h` integer types.
- **Integration role:** Feeds benchmark and test tooling with repeatable corpora of controlled compressibility.
- **Risks:**  
  - Floating-point comparisons against `<=0.0` and `>=1.0` steer special cases; callers should pass sane ranges.  
  - Intentional behavior around sparse content and overlap-copy logic is subtle; easy to break during refactors.
- **Study notes:** Seed + probabilities define reproducible datasets, critical for benchmark comparability across versions.

## `sources/base-system/zstd/programs/datagen.h`
- **Purpose:** Public declarations for synthetic data generation functions.
- **Important symbols/configuration:** `RDG_genStdout`, `RDG_genBuffer` with parameters `(size, matchProba, litProba, seed)`.
- **Dependencies:** C/C++ compatibility wrapper (`extern "C"`).
- **Integration role:** Interface consumed by benchmark and potentially test tools without exposing generator internals.
- **Risks:** Header docs are concise; probability range expectations are documented but not runtime-clamped aggressively in API boundary.
- **Study notes:** Use `litProba==0.0` defaulting behavior intentionally when modeling common synthetic distributions.

## `sources/base-system/zstd/programs/dibio.c`
- **Purpose:** Dictionary-builder IO/training pipeline: load sample files, size planning, optional chunking/shuffling, call zdict training APIs, save dictionary.
- **Important symbols/configuration:**  
  - Sampling limits: `SAMPLESIZE_MAX` (128 KB), `MAX_SAMPLES_SIZE` (2 GB).  
  - Memory heuristics: `MEMMULT`, `COVER_MEMMULT`, `FASTCOVER_MEMMULT`, `DiB_findMaxMem`.  
  - Core entry: `DiB_trainFromFiles(...)` supports legacy, cover, fastCover, and optimize flows.
- **Dependencies:** util/time/platform helpers, zdict APIs (`ZDICT_*`), common debug/mem, libc file IO.
- **Integration role:** Implements CLI dictionary training mode (`--train*`) backend for selecting and preprocessing training corpus.
- **Risks:**  
  - Uses `exit()` via `EXM_THROW`, so many failures are process-terminating rather than recoverable errors.  
  - Memory heuristics are coarse; may under/over-fit actual allocator behavior.  
  - File shuffling mutates filename table order in-place; callers must not assume original ordering preserved.
- **Study notes:** Important control points are sample-count thresholds (`<5` hard fail), per-sample truncation behavior, and chunking impact on dictionary quality.

## `sources/base-system/zstd/programs/dibio.h`
- **Purpose:** Public API declaration for training dictionary from files.
- **Important symbols/configuration:** `DiB_trainFromFiles(...)` with optional parameter families (`legacy`, `cover`, `fastCover`), optimization flag, and memory limit.
- **Dependencies:** `zdict.h` static-linking-only parameter types.
- **Integration role:** Narrow interface between CLI argument handling and training implementation in `dibio.c`.
- **Risks:** Header explicitly states single-threaded console-oriented behavior with `exit()`/stderr side effects, limiting reuse in library-style callers.
- **Study notes:** Caller should provide exactly one params-family pointer path consistent with desired algorithm; mixed usage relies on `dibio.c` branch order.


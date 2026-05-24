# Research: sources/base-system/zstd/tests/test_process_substitution.bash

Source group: `group-009607-c7d3bfbaa1ae`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/zstd/tests/invalidDictionaries.c`
- **Purpose:** Negative test ensuring malformed dictionary bytes are rejected by both compression and decompression dictionary constructors.
- **Key symbols/config:** `invalidRepCode` blob, `dictionary` struct, `dictionaries[]` sentinel list, `ZSTD_createCDict(..., 1)` and `ZSTD_createDDict(...)`.
- **Dependencies:** `zstd.h`, std `size_t`.
- **Integration role:** Fast regression guard for dictionary parser validation.
- **Risks:** Very narrow corpus (single invalid sample), so parser edge coverage is limited.
- **Study notes:** Exit codes distinguish failure mode (`1` for unexpected CDict success, `2` for DDict success).

## `sources/base-system/zstd/tests/largeDictionary.c`
- **Purpose:** Stress streaming compression/decompression over very large total input (~11 GiB in this run pattern) with large window settings.
- **Key symbols/config:** `compress()` wraps `ZSTD_compressStream2` + immediate `ZSTD_decompressStream` round-trip; params include `windowLog=31`, `nbWorkers=1`, `overlapLog=9`, `strategy=ZSTD_btopt`.
- **Dependencies:** `datagen.h`, `mem.h`, `zstd.h` (static-linking-only APIs), stdlib/stdio/stdint.
- **Integration role:** Catches stability/runtime issues in extreme-window streaming and threaded param paths.
- **Risks:** High memory/runtime cost (multi-GB allocations); verifies decode completion/errors but does not byte-compare round-tripped payload.
- **Study notes:** Uses `ZSTD_d_windowLogMax=31` to allow decoding those large-window frames.

## `sources/base-system/zstd/tests/legacy.c`
- **Purpose:** Validates modern API can decode hard-coded frames produced by legacy zstd versions.
- **Key symbols/config:** `testSimpleAPI()`, `testStreamingAPI()`, `testFrameDecoding()`, embedded `COMPRESSED` frames and `EXPECTED` plaintext.
- **Dependencies:** `zstd.h`, `zstd_errors.h`, stdlib/string/stdio.
- **Integration role:** Backward-compatibility regression test for legacy frame support and frame-boundary parsing.
- **Risks:** Build without legacy support causes expected failure path; corpus is fixed and finite.
- **Study notes:** Explicitly checks `ZSTD_error_prefix_unknown` to hint missing legacy support.

## `sources/base-system/zstd/tests/libzstd_builds.sh`
- **Purpose:** Verifies `libzstd` build-time feature flags include/exclude expected object files and security properties.
- **Key symbols/config:** Feature env vars (`ZSTD_LIB_COMPRESSION`, `..._DECOMPRESSION`, `..._DEPRECATED`, `..._DICTBUILDER`, `ZSTD_LEGACY_SUPPORT`), `nm` symbol/object checks, `readelf` GNU_STACK check.
- **Dependencies:** `make`, `nm`, `grep`, `readelf`, shell.
- **Integration role:** CI guard for modular library build variants and non-exec stack policy.
- **Risks:** Toolchain/platform differences in `nm`/`readelf` output can cause brittle failures.
- **Study notes:** `mustBeAbsent()` includes a deliberate echo workaround comment for shell behavior.

## `sources/base-system/zstd/tests/longmatch.c`
- **Purpose:** Stress test aimed at triggering long-match related crashes/segfaults during streaming compression.
- **Key symbols/config:** `windowLog=18`, `chainLog=13`, `hashLog=14`, `strategy=ZSTD_fast`; compresses randomized blocks until `toCompress = 1<<33`.
- **Dependencies:** `mem.h`, `zstd.h`, stdlib/stdio/stdint.
- **Integration role:** Stability fuzzer-style regression for long-match handling under sustained streaming.
- **Risks:** Very long runtime; no decompression or content verification; random-driven coverage is non-deterministic.
- **Study notes:** Data layout intentionally creates repeated boundary pattern (`match` prefix/suffix) to encourage long matches.

## `sources/base-system/zstd/tests/loremOut.c`
- **Purpose:** Streams generated lorem-style compressible text to `stdout` up to arbitrary 64-bit sizes.
- **Key symbols/config:** `LOREM_genOut(size, seed)`, fixed `LOREM_BLOCKSIZE`, `SET_BINARY_MODE(stdout)`, per-paragraph generation via `LOREM_genBlock`.
- **Dependencies:** `lorem.h`, `platform.h`, stdio/assert.
- **Integration role:** Utility generator used by tests/tools needing deterministic compressible streaming input.
- **Risks:** `fwrite()` return value isn’t checked (comment acknowledges this).
- **Study notes:** Output intentionally differs from `LOREM_genBuffer()` beyond first paragraph.

## `sources/base-system/zstd/tests/loremOut.h`
- **Purpose:** Declares the lorem streaming generator API.
- **Key symbols/config:** `void LOREM_genOut(unsigned long long size, unsigned seed);`
- **Dependencies:** none beyond C headers in consumers.
- **Integration role:** Interface boundary for lorem output utility.
- **Risks:** None in header; behavior risks live in implementation.
- **Study notes:** Semantics are stdout side effects, not returned buffers.

## `sources/base-system/zstd/tests/paramgrill.c`
- **Purpose:** Large standalone benchmark/optimizer for zstd compression parameters and cLevel table exploration.
- **Key symbols/config:** Parameter model (`paramValues_t`, `NUM_PARAMS`), mapping helpers (`rangeMap`, `invRangeMap`), hill-climbing optimizer (`climbOnce`, `optimizeForSize`), memoization tables, benchmarking path via `BMK_benchMemInvertible`.
- **Dependencies:** internal bench/util stack (`benchfn.h`, `benchzstd.h`, `timefn.h`, `util.h`, `zstd_internal.h`, etc.), `zstd.h`, `xxhash`.
- **Integration role:** Offline tuning tool for compression parameter discovery and proposing level tables.
- **Risks:** Complex global mutable state, long runtime/memory use, many heuristics and thresholds; internal-header coupling (`zstd_internal.h`) increases fragility.
- **Study notes:** Supports two primary modes: single-run (`--zstd`) and optimizer (`--optimize=...`), with optional dictionary-aware search.

## `sources/base-system/zstd/tests/playTests.sh`
- **Purpose:** Comprehensive end-to-end CLI test suite covering core behavior, edge cases, formats, dictionaries, mt, permissions, timestamps, and large-data paths.
- **Key symbols/config:** Helpers (`roundTripTest`, `fileRoundTripTest`, `die`, `assert*`), environment-driven paths (`ZSTD_BIN`, `DATAGEN_BIN`, `EXE_PREFIX`), optional heavy path via `--test-large-data`.
- **Dependencies:** shell utilities (`diff`, `md5sum`/`md5`, `stat`, `dd`, `tar`, optional `gzip/xz/lz4`, etc.), `zstd` and test binaries.
- **Integration role:** Primary integration regression harness for CLI-level compatibility and behavior.
- **Risks:** Very long and platform-sensitive; optional sudo/device tests are invasive; broad `tmp*` cleanup assumes safe working directory.
- **Study notes:** Explicitly handles OS-specific command differences and feature-detection branches.

## `sources/base-system/zstd/tests/poolTests.c`
- **Purpose:** Unit/integration tests for thread pool behavior: ordering, deadlock avoidance, resize downscaling, and completion guarantees on shutdown.
- **Key symbols/config:** `POOL_create/add/free/resize`, test cases `testOrder`, `testWait`, `testThreadReduction`, `testAbruptEnding`.
- **Dependencies:** `pool.h`, `threading.h`, `util.h`, `timefn.h`, pthread wrappers.
- **Integration role:** Concurrency correctness guard for shared thread-pool primitive used elsewhere.
- **Risks:** Concurrency tests can be timing-sensitive; queue/thread interactions may behave differently across platforms.
- **Study notes:** Uses condition variables to assert max concurrent workers after `POOL_resize()`.

## `sources/base-system/zstd/tests/rateLimiter.py`
- **Purpose:** Simple stdin→stdout throughput limiter (MB/s), intended as lightweight `pv` replacement in tests.
- **Key symbols/config:** `rate = float(argv[1]) * MB`, per-iteration `to_read = min(rate * dt, 1MB)`, no catch-up behavior.
- **Dependencies:** Python `sys`, `time`.
- **Integration role:** Test utility for controlled streaming rates.
- **Risks:** No arg validation; coarse timing and Python scheduler jitter; silently swallows `KeyboardInterrupt`/`BrokenPipeError`.
- **Study notes:** Explicitly designed to avoid backlog catch-up after blocking periods.

## `sources/base-system/zstd/tests/roundTripCrash.c`
- **Purpose:** File-based round-trip validator that intentionally crashes/aborts on corruption for fuzzing workflows.
- **Key symbols/config:** `roundTripTest`, `cctxParamRoundTripTest` (`nbWorkers=2`, `overlapLog=5`), `crash()` behavior gated by `FUZZING_BUILD_MODE_UNSAFE_FOR_PRODUCTION`.
- **Dependencies:** `zstd.h`, `xxhash.h`, filesystem `stat`, stdio/stdlib/string.
- **Integration role:** Differential corruption detector usable in fuzz harnesses and manual regression checks.
- **Risks:** Intentional crash semantics; single-call stream compression path in cctx-params mode is specialized and not general streaming logic.
- **Study notes:** Compression level derived from XXH32 of first up-to-128 bytes to vary workload deterministically.

## `sources/base-system/zstd/tests/seqgen.c`
- **Purpose:** Stateful synthetic sequence generator for targeted match-length/literal-length/offset behaviors, with running XXH64 digest.
- **Key symbols/config:** `SEQ_stream`, `SEQ_gen_matchLength`, `SEQ_gen_litLength`, `SEQ_gen_offset`, `SEQ_gen()`, `SEQ_digest()`, `kMatchBytes=128`.
- **Dependencies:** `seqgen.h`, `mem.h`, `xxhash`.
- **Integration role:** Test data primitive for compression-sequence-focused benchmarking and regression tests.
- **Risks:** Caller must repeatedly invoke with same `(type,value)` until completion (`0`), else state correctness breaks.
- **Study notes:** Uses state machines that support partial buffer fills and resumable generation.

## `sources/base-system/zstd/tests/seqgen.h`
- **Purpose:** Public interface for sequence generator utility.
- **Key symbols/config:** `SEQ_gen_type`, `SEQ_stream`, `SEQ_outBuffer`, `SEQ_initStream`, `SEQ_gen`, `SEQ_digest`.
- **Dependencies:** `xxhash.h`, stddef.
- **Integration role:** Shared contract for tests needing reproducible sequence-shaped inputs.
- **Risks:** API exposes mutable state machine; misuse is easy without respecting call contract.
- **Study notes:** Header documents accuracy caveat for very small target values.

## `sources/base-system/zstd/tests/test-license.py`
- **Purpose:** Repository policy checker for required copyright/license header text.
- **Key symbols/config:** directory/suffix allowlists, `MAX_BYTES/MAX_LINES`, `COPYRIGHT_EXCEPTIONS`, `LICENSE_EXCEPTIONS`, validators `valid_copyright` / `valid_license`.
- **Dependencies:** Python stdlib (`glob`, `os`, `re`, `sys`).
- **Integration role:** Compliance gate in CI/pre-submit workflows.
- **Risks:** Text-pattern strictness can yield false negatives for benign formatting differences.
- **Study notes:** Scans only first 10KB / 50 lines by design for performance and consistency.

## `sources/base-system/zstd/tests/test-variants.sh`
- **Purpose:** Verifies behavior/symbol surface of multiple prebuilt binary variants (`zstd-*`) with feature subsets.
- **Key symbols/config:** Symbol checks via `nm|grep` (`compress/decompress/dict/legacy/cli extras`), help-option checks, round-trip smoke tests.
- **Dependencies:** shell, `nm`, `grep`, binaries in `../programs`.
- **Integration role:** Ensures variant build profiles actually strip intended functionality.
- **Risks:** Symbol-based assertions may fail on stripped binaries or toolchain output differences.
- **Study notes:** Distinguishes “feature absent by symbols” and “feature absent by CLI exposure”.

## `sources/base-system/zstd/tests/test-zstd-versions.py`
- **Purpose:** Cross-version interoperability harness: build many zstd tags, compress/decompress matrix (with and without dictionaries), and verify correctness.
- **Key symbols/config:** tag discovery (`git tag -l v[0-9].[0-9].[0-9]`), per-tag build, legacy support flags, dictionary creation and fallback, duplicate compressed-file pruning.
- **Dependencies:** Python stdlib + external `git`, `make`, compiler toolchain.
- **Integration role:** Strong backward/forward compatibility validation across historical releases and current head.
- **Risks:** Heavy, network/toolchain dependent, long runtime; tag comparisons are string-based (not semantic-version parser).
- **Study notes:** Special-cases older versions (e.g., `v0.5.0` dict builder behavior, legacy-support quirks).

## `sources/base-system/zstd/tests/test_process_substitution.bash`
- **Purpose:** Verifies `--filelist` works with Bash process substitution sources (`<(...)`).
- **Key symbols/config:** tests with `find`, `echo`, `cat`, extracted-content verification, optional empty-list edge case.
- **Dependencies:** Bash (not POSIX sh), `find`, `grep`, functional `zstd`.
- **Integration role:** Regression test for shell-integration behavior around pseudo-file inputs.
- **Risks:** Bash-specific syntax; may not run under `/bin/sh` or minimal environments.
- **Study notes:** Cleans up temp tree and supports overriding tested executable path via first argument.


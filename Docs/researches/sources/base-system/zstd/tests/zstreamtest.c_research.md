# Research: sources/base-system/zstd/tests/zstreamtest.c

Source group: `group-009608-8a325e42bc07`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/zstd/tests/zstreamtest.c`

**Purpose**
- End-to-end stress/regression test driver for Zstd streaming compression/decompression APIs.
- Combines deterministic unit tests (`basicUnitTests`) with randomized fuzz loops (`fuzzerTests`, `fuzzerTests_newAPI`).
- Validates API behavior, parameter persistence/reset semantics, dictionary/prefix handling, error codes, memory sizing APIs, and tricky historical bug cases.

**Important Symbols / Configuration**
- Random/fuzz core:
  - `FUZ_rand`, `FUZ_randomLength`, `FUZ_randomClampedLength` drive reproducible pseudo-random scenarios from seed.
  - `CHECK`, `CHECK_Z`, `CHECK_RET`, `CHECK_RET_Z` unify failure handling and diagnostics.
- Test phases:
  - `basicUnitTests(...)`: very large catalog of specific behaviors and regressions.
  - `fuzzerTests(...)`: legacy/simple streaming API fuzz.
  - `fuzzerTests_newAPI(...)`: newer `compressStream2`/CCtx params/opaque-API fuzz path.
- Key helpers:
  - `FUZ_createDictionary` / `FUZ_freeDictionary` for training and lifecycle.
  - `SEQ_roundTrip` / `SEQ_generateRoundTrip` for sequence-level round-trip validation.
  - `getCCtxParams` / `badParameters` to verify CCtx parameter stability across operations.
- Runtime controls (CLI):
  - `-i` iterations, `-T` timed run, `-s` seed, `-t` start test, `-P` compressibility, `--newapi`, `--big-tests`, `--no-big-tests`, verbosity `-v/-q`.

**Dependencies**
- Zstd core/public+advanced APIs: `zstd.h`, `zstd_errors.h`, `zdict.h`.
- Test infra/utilities: `datagen.h`, `seqgen.h`, `external_matchfinder.h`, `mem.h`, `util.h`, `timefn.h`.
- Hashing/checking: `xxhash.h`.
- Uses static-linking-only sections (`ZSTD_STATIC_LINKING_ONLY`, `XXH_STATIC_LINKING_ONLY`) and tests deprecated APIs (`ZSTD_DISABLE_DEPRECATE_WARNINGS`).

**Integration Role**
- Acts as a repository-level compatibility and regression gate for streaming semantics.
- Exercises both single-shot and streaming APIs, plus compatibility bridges (`compressStream`, `compressStream2`, `init*Stream*`, dictionary/dictID paths, stable buffers, external sequence producer).
- Helps detect behavior drift in parameter interactions (window/log/block size limits, pledged src size, multithreading, long-distance matching, sequence validation).

**Key Risk Areas Covered by Tests**
- Dictionary lifecycle correctness across resets (`session_only` vs `session_and_parameters`), `DDict`/prefix persistence rules.
- Error-path correctness (`srcSize_wrong`, `dstSize_tooSmall`, `stabilityCondition_notRespected`, unsupported parameter combos).
- Memory sizing and buffer-allocation behavior (`ZSTD_sizeof_*`, `ZSTD_estimate*`, stable in/out buffer effects).
- Streaming forward progress guarantees and no-progress failure behavior.
- Sequence producer integration/fallback behavior, including static CCtx cases.
- Edge regressions: small sequence sections, wildcopy overwrite scenario, raw block streaming, legacy invalid frame header rejection.

**Notable Risks / Maintenance Concerns**
- Very broad file scope: high coupling, hard to isolate failures quickly.
- Heavy reliance on pseudo-random exploration can make failures seed-dependent and expensive to reproduce without captured seed/test index.
- Some checks are assert-like invariants on implementation details (context sizes, deterministic output across parameter permutations) that may require updates when internals evolve.
- Uses many advanced/internal-ish knobs; API evolution can produce brittle compile/runtime failures if options are renamed or semantics shift.

**Study Notes**
- Read this file as three layers: helpers/macros, `basicUnitTests`, fuzzers (`fuzzerTests*`).
- For debugging failures, first capture `(seed, testNb, line)` emitted by `CHECK`.
- Focus on reset semantics matrix (`reset_session_only`, `reset_session_and_parameters`, `init/resetDStream`) since many regressions cluster there.
- External sequence producer tests are a compact map of expected outcomes for fallback/validation/error-code behavior.


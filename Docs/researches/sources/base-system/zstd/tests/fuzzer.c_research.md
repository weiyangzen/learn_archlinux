# Research: sources/base-system/zstd/tests/fuzzer.c

Source group: `group-009606-cf076a14b605`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/zstd/tests/fuzzer.c`

### Purpose
Comprehensive **zstd correctness/regression stress harness** combining:
- deterministic unit/regression tests (`basicUnitTests`, `longUnitTests`)
- randomized fuzz-style API tests (`fuzzerTests`)
- optional allocator-behavior tests (`FUZ_mallocTests`, macOS-specific instrumentation)

It validates compression/decompression behavior across simple, streaming, dictionary, multithread, static-context, sequence, and edge/error paths.

### Important symbols and configuration
- Defaults:
  - `FUZ_compressibility_default = 50`
  - `nbTestsDefault = 30000`
- Logging:
  - `g_displayLevel`, `DISPLAYLEVEL`, `DISPLAYUPDATE`
- Validation helpers:
  - `CHECK`, `CHECK_Z`, `CHECK_EQ`, `CHECK_LT` (redefined later to include seed/test context in fuzzer loop)
- Random/data helpers:
  - `FUZ_rand`, `FUZ_randomLength`, `RDG_genBuffer`, `XXH64`
- Major test entrypoints:
  - `basicUnitTests()`: very broad API + regression set
  - `longUnitTests()`: slower/index/ldm/attachment stress
  - `fuzzerTests()`: randomized compress/decompress roundtrips and failure-mode checks
- CLI parsing in `main()`:
  - `-i`, `-T`, `-s`, `-t`, `-P`, `-v`, `-q`, `-p`, `-h`
  - `--memtest[=N]`, `--no-big-tests`, `--long-tests`, `--no-long-tests`
- Compile-time gates:
  - `__APPLE__ && __MACH__` for malloc accounting
  - `ZSTD_MULTITHREAD` for thread-pool/MT tests

### Dependencies
- Public zstd APIs (`zstd.h`, `zdict.h`, `zstd_errors.h`)
- Internal/private zstd headers (`zstd_internal.h`, `compress/zstd_compress_internal.h`, `compress/hist.h`, `fse.h`, `mem.h`)
- Test utilities (`datagen.h`, `timefn.h`, `threading.h`, `debug.h`)
- Hashing (`xxhash.h`)

### Integration role
Acts as a **central native test executable** for zstd source validation.  
It combines API contract tests + historical bug regressions + randomized stress to catch behavior/compatibility regressions before release or package integration.

### Risks / maintenance hotspots
- Heavy reliance on internal headers/private symbols increases breakage risk during refactors.
- Many tests are runtime-heavy and some are intentionally long; CI/runtime budget can be impacted.
- Uses `assert()` aggressively (`#undef NDEBUG`), so failures abort immediately and may reduce diagnostic continuity.
- Platform-specific malloc tests only run on macOS; memory diagnostics coverage differs by platform.
- Test expectations include exact-size/hashing checks in some paths; implementation changes may require careful golden/threshold updates.

### Study notes
- Read in this order for orientation:
  1. `main()` argument handling and mode selection
  2. `basicUnitTests()` structure (broad API matrix)
  3. `fuzzerTests()` randomized loop and failure injection
  4. `longUnitTests()` for overflow/index and long-distance matching scenarios
- Pay attention to dictionary state-transition tests (`refPrefix`/`loadDictionary`/`refCDict`) and sequence APIs (`ZSTD_generateSequences`, `ZSTD_compressSequences*`)—these are dense but encode many subtle invariants.


# Research: sources/base-system/zstd/zlibWrapper/examples/example_original.c

Source group: `group-009634-85950f5425e5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/zstd/zlibWrapper/examples/example.c`
- **Purpose**: Wrapper-adapted zlib API demo that exercises core paths: `compress/uncompress`, `gz*` I/O, streaming `deflate/inflate`, level switches, sync recovery, and dictionary workflows.
- **Important symbols/config**: `CHECK_ERR`; sample payloads `hello`, `dictionary`; `dictId`; test functions (`test_*`); wrapper gates `ZWRAP_isUsingZSTDcompression()`, `zstdVersion()`.
- **Dependencies**: `zstd_zlibwrapper.h`, stdio/stdlib/string; optional compile switches (`Z_SOLO`, `NO_GZCOMPRESS`, platform file suffix macros).
- **Integration role**: Compatibility test/example for code expecting zlib interfaces while routed through zlibWrapper.
- **Notable wrapper deltas vs original**:
  - include switched to wrapper header.
  - `hello`/dictionary content changed to more repetitive strings.
  - `test_flush()` and `test_sync()` are skipped when ZSTD mode is active.
  - `test_sync()` expects `Z_STREAM_END` here (original expected `Z_DATA_ERROR` after checksum damage).
- **Risks**: Behavior divergence from canonical zlib example can hide incompatibilities; conditional skip means sync/flush coverage is absent in ZSTD mode.

### FILE: `sources/base-system/zstd/zlibWrapper/examples/example_original.c`
- **Purpose**: Canonical zlib usage example and broad API sanity test.
- **Important symbols/config**: Same `CHECK_ERR`, `hello`, `dictionary`, `dictId`, `test_*`, `main`.
- **Dependencies**: `zlib.h` + libc; optional macros (`Z_SOLO`, `NO_GZCOMPRESS`, platform suffix handling).
- **Integration role**: Baseline reference to compare wrapper behavior and API expectations.
- **Risks**: Old-style C patterns and limited diagnostics; designed as sample code, not hardened production test harness.
- **Study notes**: Best file for identifying intentional wrapper behavior changes by direct diff with `example.c`.

### FILE: `sources/base-system/zstd/zlibWrapper/examples/fitblk.c`
- **Purpose**: Wrapper-adapted utility to estimate/compress input so final stream fits a target byte budget using a three-pass recompression strategy.
- **Important symbols/config**: `RAWLEN=4096`, `EXCESS=256`, `MARGIN=8`; helpers `partcompress()`, `recompress()`, `quit()`; debug macro `LOG_FITBLK`.
- **Dependencies**: `zstd_zlibwrapper.h`, stdio/stdlib/assert.
- **Integration role**: Demonstrates wrapper behavior under iterative deflate/inflate resets and tight output-size constraints.
- **Notable wrapper deltas vs original**:
  - include switched to wrapper header.
  - output writes to `stdout` are disabled (both early-return and final path).
  - additional version/info prints and optional zstd-version print.
  - `partcompress()` uses `Z_SYNC_FLUSH` loop policy instead of original `Z_NO_FLUSH`.
- **Risks**: Disabling writes changes tool from producer to dry-run/diagnostic; `Z_SYNC_FLUSH` may alter compression characteristics and can undermine assumptions behind the original sizing heuristic.

### FILE: `sources/base-system/zstd/zlibWrapper/examples/fitblk_original.c`
- **Purpose**: Original Mark Adler example for fitting compressed output to a requested size.
- **Important symbols/config**: Same sizing constants and three-pass logic; writes final stream to `stdout`.
- **Dependencies**: `zlib.h`, stdio/stdlib/assert.
- **Integration role**: Algorithmic baseline for validating wrapper port correctness.
- **Risks**: Heuristic constants (`EXCESS`, `MARGIN`) are empirical and data-dependent; still example-grade error handling.
- **Study notes**: Key baseline for measuring whether wrapper-induced flush/IO changes preserve intended “fit block” guarantees.

### FILE: `sources/base-system/zstd/zlibWrapper/examples/minigzip.c`
- **Purpose**: Minimal gzip-like CLI (`gzip`/`gunzip`/`zcat` behavior) built on zlib APIs, adapted to wrapper header.
- **Important symbols/config**: `BUFLEN`, `GZ_SUFFIX`, `SET_BINARY_MODE`; CLI flags `-c -d -f -h -r -1..-9`; optional `USE_MMAP`; `Z_SOLO` fallback implements simplified `gz*` on top of `deflate/inflate`.
- **Dependencies**: `zstd_zlibwrapper.h`, libc stdio/string/stdlib, platform-specific headers, optional mmap APIs.
- **Integration role**: End-to-end CLI example validating gz file read/write paths through wrapper, including platform and mode handling.
- **Risks**: Explicitly limited error handling; many platform conditionals; `Z_SOLO` fallback `gzread` is byte-at-a-time and not feature-complete/performance-oriented.
- **Study notes**: Useful for wrapper API compatibility at application level, not for production gzip parity.

### FILE: `sources/base-system/zstd/zlibWrapper/examples/zwrapbench.c`
- **Purpose**: Benchmark harness comparing zstd native APIs, zlib APIs, and zlibWrapper modes (zlib backend vs zstd backend; with/without context reuse; dict/no-dict).
- **Important symbols/config**:
  - `BMK_compressor` enum (`BMK_ZSTD`, `BMK_ZSTD_STREAM`, `BMK_ZLIB`, `BMK_ZWRAP_*`, reuse variants).
  - Core runner `BMK_benchMem()` with timed compression/decompression loops, CRC check via `XXH64`.
  - Tunables: `NBLOOPS`, `TIMELOOP_MICROSEC`, `ACTIVEPERIOD_MICROSEC`, `COOLPERIOD_SEC`, block size and iteration setters.
  - Wrapper controls: `ZWRAP_useZSTDcompression()`, `ZWRAP_setDecompressionType()`, `ZWRAP_deflateReset_keepDict()`, `ZWRAP_inflateReset_keepDict()`.
- **Dependencies**: internal utilities (`util.h`, `timefn.h`, `mem.h`, `datagen.h`, `xxhash.h`), `zstd.h`, wrapper header.
- **Integration role**: Primary performance/regression tool for wrapper behavior, dictionary handling, and throughput/ratio tradeoff comparisons.
- **Risks**: Global wrapper mode switches imply non-thread-safe benchmarking assumptions; logic relies on many reset/dictionary edge paths; benchmark code is complex and easy to skew with small control-flow changes.
- **Study notes**: Start from `BMK_benchCLevel()` to understand test matrix, then dive into `BMK_benchMem()` branches per compressor enum.


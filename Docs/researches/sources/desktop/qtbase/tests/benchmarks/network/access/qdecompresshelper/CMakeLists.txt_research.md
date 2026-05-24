# Research: sources/desktop/qtbase/tests/benchmarks/network/access/qdecompresshelper/CMakeLists.txt

Source group: `group-016990-5e8aa84e59e3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/benchmarks/network/access/qdecompresshelper/50mb.txt.br`

- **Purpose**: Brotli-compressed benchmark fixture used by `tst_QDecompressHelper` for decompression throughput testing.
- **Important symbols/configuration**: No source symbols; selected at runtime by `encoding="br"` in test data.
- **Dependencies**: Requires Qt build with `QT_CONFIG(brotli)` enabled for the row to be added.
- **Integration role**: Input payload for the `QBENCHMARK` loop in `main.cpp`; expected decompressed size is validated against `50 * 1024 * 1024`.
- **Risks**: Binary fixture integrity is critical; any corruption changes benchmark validity. Large binary test assets can increase repo/storage and CI checkout cost.
- **Study notes**: Content is binary and not human-readable in this view; behavior must be inferred from filename, test wiring, and size assertion.

## FILE: `sources/desktop/qtbase/tests/benchmarks/network/access/qdecompresshelper/50mb.txt.gz`

- **Purpose**: Gzip-compressed benchmark fixture for decompression performance.
- **Important symbols/configuration**: No code symbols; used when `QT_NO_COMPRESS` is not defined (`encoding="gzip"`).
- **Dependencies**: Qt compression support (`#ifndef QT_NO_COMPRESS` path in test data setup).
- **Integration role**: Read fully via `QFile::readAll()`, fed into `QDecompressHelper`, and benchmarked for decode/read throughput.
- **Risks**: If fixture contents or compression level change, benchmark comparability across revisions may degrade. Full-file read can mask stream/chunking behavior performance.
- **Study notes**: Dump shows gzip header and long compressed data; direct semantic inspection is not practical from this binary view.

## FILE: `sources/desktop/qtbase/tests/benchmarks/network/access/qdecompresshelper/50mb.txt.zst`

- **Purpose**: Zstandard-compressed benchmark fixture for decompression testing.
- **Important symbols/configuration**: No source symbols; tied to `encoding="zstd"`.
- **Dependencies**: Requires Qt built with `QT_CONFIG(zstd)`.
- **Integration role**: Provides alternate codec workload for the same benchmark code path, enabling codec-to-codec throughput comparison under identical harness logic.
- **Risks**: Conditional compilation means coverage varies by build configuration; missing zstd support silently reduces benchmark matrix.
- **Study notes**: Binary-only payload; expected output size is validated externally by test assertion, not by fixture metadata here.

## FILE: `sources/desktop/qtbase/tests/benchmarks/network/access/qdecompresshelper/CMakeLists.txt`

- **Purpose**: Declares the benchmark target `tst_bench_qdecompresshelper`.
- **Important symbols/configuration**:
  - `qt_internal_add_benchmark(...)`
  - `SOURCES main.cpp`
  - `DEFINES SRC_DIR=${CMAKE_CURRENT_SOURCE_DIR}` (used to locate fixture files at runtime)
  - `LIBRARIES Qt::NetworkPrivate Qt::Test`
- **Dependencies**: Qt internal benchmark infrastructure, Qt Test framework, and Qt Network private API.
- **Integration role**: Build-system entry point that wires test code and runtime fixture path into Qt’s benchmark test suite.
- **Risks**: Reliance on `Qt::NetworkPrivate` means private API coupling; internal API changes can break benchmark build.
- **Study notes**: `SRC_DIR` define is central for portability of fixture file lookup in out-of-tree builds.

## FILE: `sources/desktop/qtbase/tests/benchmarks/network/access/qdecompresshelper/main.cpp`

- **Purpose**: Implements a Qt benchmark test for `QDecompressHelper` across supported content-encodings.
- **Important symbols/configuration**:
  - Test class: `tst_QDecompressHelper` with slots `decompress_data()` and `decompress()`.
  - Data rows conditionally added for `"gzip"`, `"br"`, `"zstd"`.
  - Uses `QDecompressHelper::setEncoding`, `setDecompressedSafetyCheckThreshold(-1)`, `isValid`, `feed`, `hasData`, `read`.
  - Benchmark macro: `QBENCHMARK`.
  - Correctness check: `QCOMPARE(bytes, 50 * 1024 * 1024)`.
- **Dependencies**:
  - `QtNetwork/private/qdecompresshelper_p.h` (private, non-stable API).
  - Qt Test (`QTest`, `QBENCHMARK`, `QFETCH`, `QTEST_MAIN`).
  - Codec availability gated by compile-time macros.
- **Integration role**: Executes in Qt benchmark harness; measures decompression throughput while asserting exact decompressed byte count for fixture correctness.
- **Risks**:
  - Uses private header/API (`_p.h`), so refactors in Qt internals can break the benchmark.
  - Disables decompressed safety threshold (`-1`), suitable for controlled benchmark data but risky pattern outside tests.
  - `file.readAll()` benchmarks whole-buffer decode, not incremental network-like streaming.
  - If no codec support is built, benchmark skips entirely (`QSKIP`), reducing signal in minimal builds.
- **Study notes**:
  - Benchmark re-seeks file each iteration and rebuilds helper instance, so setup costs are included.
  - Output buffer is fixed at 64 KiB; read loop behavior is deterministic and focused on helper decode path rather than I/O throughput.


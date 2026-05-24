# Research: sources/desktop/qtbase/tests/benchmarks/corelib/tools/qcryptographichash/tst_bench_qcryptographichash.cpp

Source group: `group-016937-8c980fe88e7a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## [sources/desktop/qtbase/tests/benchmarks/corelib/tools/qcryptographichash/CMakeLists.txt](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/benchmarks/corelib/tools/qcryptographichash/CMakeLists.txt)

- **Purpose:** Declares a single Qt benchmark binary `tst_bench_qcryptographichash`.
- **Important symbols/configuration:** Uses `qt_internal_add_benchmark(...)` with source `tst_bench_qcryptographichash.cpp`; links only `Qt::Test`.
- **Dependencies:** Qt internal CMake API + `Qt::Test` module.
- **Integration role:** Build-system entrypoint for the benchmark under `qtbase/tests/benchmarks/corelib/tools`, so CI/local benchmark runs can include cryptographic hash performance tests.
- **Risks:** Very low in this file; mostly tied to Qt internal macro availability and benchmark infra conventions.
- **Study notes:** Start here to confirm target wiring and linked modules before diving into benchmark code behavior.

## [sources/desktop/qtbase/tests/benchmarks/corelib/tools/qcryptographichash/tst_bench_qcryptographichash.cpp](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/benchmarks/corelib/tools/qcryptographichash/tst_bench_qcryptographichash.cpp)

- **Purpose:** Microbenchmark suite for `QCryptographicHash` and `QMessageAuthenticationCode` (HMAC), comparing one-shot hashing vs incremental APIs and key-setting overhead.
- **Important symbols/configuration:**
- `tst_QCryptographicHash` test object with Qt benchmark slots (`hash`, `addData`, `addDataChunked`, `hmac_hash`, `hmac_addData`, `hmac_setKey`).
- `MaxBlockSize = 65536`; test data seeded from `/dev/urandom` (Unix) or `QRandomGenerator`.
- `for_each_algorithm(...)` enumerates `QCryptographicHash::Algorithm` via `QMetaEnum`.
- `SKIP_IF_NOT_SUPPORTED(algo)` gates unsupported algorithms using `QCryptographicHash::supportsAlgorithm`.
- Data-driven rows cover sizes `{0,1,64,65,512,4095,4096,4097,65536}`.
- `hmacKey()` returns static 277-byte deterministic key; `hmac_setKey` benchmarks varying key lengths.
- **Dependencies:**
- Qt Core/Test classes: `QByteArray`, `QCryptographicHash`, `QFile`, `QMetaEnum`, `QMessageAuthenticationCode`, `QRandomGenerator`, `QTest`.
- Qt private helper include: `qxpfunctional.h` (`qxp::function_ref`).
- STL: `<numeric>` (`std::iota`).
- **Integration role:** Performance regression coverage for hashing/HMAC paths in Qt Core; useful for algorithm/backend support matrix and API-level overhead comparison.
- **Risks:**
- `Q_ASSERT(datasizes[i] < MaxBlockSize)` conflicts with included value `65536`; this asserts in debug for the last row even though buffer size matches. Likely unintended `<` vs `<=`.
- Algorithm enumeration relies on `QMetaEnum` iteration until `-1`; behavior assumes enum metadata shape remains compatible.
- Benchmarks include skip paths for unsupported algorithms, so result sets vary by build/config/platform.
- **Study notes:**
- Compare `hash()` vs `addData()` to isolate object lifecycle/reset overhead.
- `addDataChunked()` (64-byte chunks) is useful for streaming workloads and block-boundary effects.
- HMAC tests separate one-shot, incremental, and key setup costs; good baseline when tuning provider/backend implementations.


# Research: sources/desktop/qtbase/tests/auto/corelib/tools/qcryptographichash/tst_qcryptographichash_bigdata.cpp

Source group: `group-016046-99337b6bd6eb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/auto/corelib/tools/qcryptographichash/.gitignore`
- Purpose: Ignore local test binary `tst_qcryptographichash` in this test directory.
- Important symbols/configuration: Single ignore entry; no pattern wildcards.
- Dependencies: Git ignore behavior only.
- Integration role: Keeps build artifacts out of version control for this specific test target.
- Risks: Only ignores one executable name; other generated binaries (for example `tst_qcryptographichash_bigdata`) are not listed here and may rely on higher-level ignore rules.
- Study notes: This file reflects a per-test local hygiene rule rather than functional test logic.

### FILE: `sources/desktop/qtbase/tests/auto/corelib/tools/qcryptographichash/CMakeLists.txt`
- Purpose: Define and register two Qt autotests for `QCryptographicHash` (regular and big-data variants), and include shared test data.
- Important symbols/configuration:
  - Standalone test bootstrap via `Qt6BuildInternals` when not building inside full Qt.
  - `file(GLOB_RECURSE ... data/*)` collects test assets.
  - `qt_internal_add_test(tst_qcryptographichash ...)`
  - `qt_internal_add_test(tst_qcryptographichash_bigdata ...)`
  - ASan-specific timeout extension for `tst_qcryptographichash` with `QTEST_FUNCTION_TIMEOUT=900000`.
- Dependencies: CMake >= 3.16 (standalone path), Qt internal CMake functions, data files under `data/`.
- Integration role: Build-system entry point connecting source tests to Qt’s test runner and packaging test data.
- Risks:
  - Recursive globbing can hide missing/renamed data issues until runtime.
  - Extended timeout is only set for one target; big-data test timing is managed in code instead.
- Study notes: The split into normal vs big-data executable is intentional for runtime/resource isolation.

### FILE: `sources/desktop/qtbase/tests/auto/corelib/tools/qcryptographichash/tst_qcryptographichash.cpp`
- Purpose: Functional correctness suite for `QCryptographicHash` API behavior across algorithms, data ingestion paths, and object semantics.
- Important symbols/configuration:
  - Test class `tst_QCryptographicHash` with Qt Test slots for incremental hashing, static hashing, known vectors (SHA1/SHA3/Keccak/BLAKE2), file hashing, `hashLength`, null `QByteArrayView`, move/swap behavior.
  - `all_methods()` uses `QMetaEnum::fromType<QCryptographicHash::Algorithm>()` to enumerate algorithms dynamically.
  - Uses `QCryptographicHash::hashInto` and checks too-small buffer returns null.
  - Uses `QCryptographicHash::supportsAlgorithm()` guard for portable behavior.
- Dependencies:
  - Qt Core/Test: `QCryptographicHash`, `QByteArrayView`, `QSpan`, `QMetaEnum`, `QFile`, `QFINDTESTDATA`, `QTest`.
  - External test data files under `data/*.md5`.
- Integration role: Core API regression protection for hash outputs and API contracts (result stability, reset behavior, enum handling, move/swap state transfer).
- Risks:
  - Heavy reliance on hard-coded vectors; if algorithm definitions or backend policy change, failures will be broad.
  - `all_methods()` relies on enum sentinel behavior (`value == -1` termination); safe in Qt meta-enum model but tightly coupled to reflection representation.
  - Row tag typo `skeccak_512_pangram` is cosmetic but can confuse test report filtering.
- Study notes:
  - Distinguishes SHA3 vs Keccak vectors explicitly, which is critical because padding/domain separation differs.
  - `hashLength()` test documents special-case expectation: `NumAlgorithms` returns 0 even though hashing with it is UB.
  - File test verifies failure mode when hashing from a non-open `QFile` before testing success path.

### FILE: `sources/desktop/qtbase/tests/auto/corelib/tools/qcryptographichash/tst_qcryptographichash_bigdata.cpp`
- Purpose: Stress and boundary tests for very large inputs (>4 GiB) and a specific Keccak overflow-prone path.
- Important symbols/configuration:
  - `ensureLargeData()` allocates `4*GiB + 1` buffer on 64-bit only, sets trailing byte marker.
  - `moreThan4GiBOfData_data()` conditionally selects algorithms based on CI/ASan runtime constraints.
  - `moreThan4GiBOfData()` compares single-shot vs chunked hashing equivalence, including threaded execution overlap.
  - `keccakBufferOverflow()` targets large-slice handling around `INT_MAX/4` for `Keccak_224`; assertion is “no crash”.
- Dependencies:
  - Qt: `QCryptographicHash`, `QElapsedTimer`, `QTest`, `QMetaEnum`, `qScopeGuard`.
  - C++ stdlib: `std::vector<char>`, `std::thread`, `std::bad_alloc`.
  - Runtime environment flag `QTEST_ENVIRONMENT` (CI detection heuristic).
- Integration role: Guards against integer-size/streaming bugs that normal-size tests cannot expose; especially important for 64-bit and long-running/hash-state codepaths.
- Risks:
  - Very high memory requirement can skip coverage on constrained machines.
  - CI gating intentionally omits slower algorithms, leaving some large-data paths mostly manual.
  - “Didn’t crash” style assertion in overflow test is useful for safety but weak on output correctness.
- Study notes:
  - This file is performance-aware test engineering: selective algorithm coverage based on expected runtime, plus ASan/CI heuristics.
  - Thread use here does not test thread-safety of one hash instance; it only overlaps independent work while comparing deterministic equivalence.


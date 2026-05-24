# Research: sources/desktop/qtbase/tests/auto/corelib/tools/qmessageauthenticationcode/tst_qmessageauthenticationcode.cpp

Source group: `group-016063-a258be44f35c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/auto/corelib/tools/qmessageauthenticationcode/.gitignore`

**Purpose**
- Ignores the built test binary `tst_qmessageauthenticationcode` in this test directory.

**Important symbols/configuration**
- Single ignore entry: `tst_qmessageauthenticationcode`.

**Dependencies**
- Implicitly depends on local build workflows that emit the test executable in-source or in this directory.

**Integration role**
- Keeps VCS clean during local/manual test builds for this Qt auto-test target.

**Risks**
- If build output name changes, stale binaries may stop being ignored.
- Minimal scope; low risk of over-ignoring.

**Study notes**
- Confirms expected test target name aligns with CMake target.

---

### FILE: `sources/desktop/qtbase/tests/auto/corelib/tools/qmessageauthenticationcode/CMakeLists.txt`

**Purpose**
- Defines build configuration for the `tst_qmessageauthenticationcode` auto-test.

**Important symbols/configuration**
- Conditional standalone setup:
  - `if(NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT)` then sets `cmake_minimum_required(3.16)`, `project(...)`, and `find_package(Qt6BuildInternals ... STANDALONE_TEST)`.
- Test registration:
  - `qt_internal_add_test(tst_qmessageauthenticationcode SOURCES tst_qmessageauthenticationcode.cpp)`.

**Dependencies**
- Qt internal CMake API (`qt_internal_add_test`).
- `Qt6BuildInternals` package for standalone test builds.
- Source file: `tst_qmessageauthenticationcode.cpp`.

**Integration role**
- Bridges this unit test into Qt’s test infrastructure in both in-tree and standalone modes.

**Risks**
- Uses internal Qt CMake APIs; portability outside Qt build ecosystem is limited.
- Missing/changed `Qt6BuildInternals` components would break standalone configuration.

**Study notes**
- Standard Qt test CMake pattern; no custom compile defs/options here.

---

### FILE: `sources/desktop/qtbase/tests/auto/corelib/tools/qmessageauthenticationcode/tst_qmessageauthenticationcode.cpp`

**Purpose**
- Validates `QMessageAuthenticationCode` behavior across algorithms, input modes, object lifecycle operations, and known HMAC vectors.

**Important symbols/configuration**
- Test class: `tst_QMessageAuthenticationCode : QObject`.
- Data-driven test slots:
  - `repeated_setKey_data/repeated_setKey`
  - `result_data/result`
  - `result_incremental_data/result_incremental`
  - `addData_overloads_data/addData_overloads`
  - `move`, `swap`
- `Q_DECLARE_METATYPE(QCryptographicHash::Algorithm)` for QTest data transport.
- Algorithm enumeration via `QMetaEnum::fromType<A>()`.
- Runtime guard: `QCryptographicHash::supportsAlgorithm(algo)` with `QSKIP`.
- Verification paths:
  - Instance API (`addData`, `resultView`)
  - Static API (`QMessageAuthenticationCode::hash`)
- Known vectors include empty/keyed cases and RFC-2104 MD5 examples.
- Entry point: `QTEST_MAIN(...)`.

**Dependencies**
- QtCore/QtTest components:
  - `QCryptographicHash`, `QMessageAuthenticationCode`, `QBuffer`, `QIODevice`, `QMetaEnum`, `QByteArrayView`, QTest macros.
- No external/non-Qt libraries directly referenced in file.

**Integration role**
- Corelib regression/behavioral safety net for HMAC implementation semantics:
  - key reset semantics (`setKey` should reset state),
  - incremental vs one-shot equivalence,
  - overload consistency (`const char*`, `QIODevice`),
  - move/swap state correctness.

**Risks**
- Coverage is partial by design:
  - RFC vectors shown are MD5-only subset; broader algorithm RFC conformance not exhaustive here.
  - No explicit negative-path tests for failing `QIODevice` reads.
  - No stress/performance or very large streaming input checks.
- Enum iteration depends on sentinel `-1` behavior from `QMetaEnum::value(i)`; standard in Qt but somewhat implicit.
- `resultView()` lifetime semantics are exercised only in immediate-compare patterns, not long-lived view usage.

**Study notes**
- Good reference for expected API semantics of `QMessageAuthenticationCode` object reuse and move/swap behavior.
- Confirms intended parity between mutable-instance computation and static helper `hash`.
- Useful template for adding new algorithm vectors or edge-case streaming tests (e.g., chunked random splits, device errors).


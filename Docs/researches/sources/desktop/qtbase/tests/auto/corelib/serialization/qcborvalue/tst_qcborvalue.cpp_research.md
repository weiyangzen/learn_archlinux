# Research: sources/desktop/qtbase/tests/auto/corelib/serialization/qcborvalue/tst_qcborvalue.cpp

Source group: `group-015364-6dc29b50a083`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/corelib/serialization/qcborvalue/CMakeLists.txt`

- **Purpose**: Defines the `tst_qcborvalue` auto-test target for Qt Core CBOR value behavior.
- **Important configuration**:
  - Conditional standalone bootstrap (`cmake_minimum_required`, `project`, `find_package(Qt6BuildInternals ... STANDALONE_TEST)`) when not building inside full Qt.
  - `qt_internal_add_test(tst_qcborvalue ...)` with source `tst_qcborvalue.cpp`.
  - Extra include paths into TinyCBOR source/test parser data.
  - `NO_BATCH` enabled (comment references `QTBUG-121815`).
  - `QTEST_THROW_ON_FAIL` and `QTEST_THROW_ON_SKIP` forced via compile definitions.
  - Links to private APIs: `Qt::CorePrivate`, `Qt::TestPrivate`.
- **Dependencies**: Qt internal test infrastructure + private Qt modules + TinyCBOR bundled test data headers/sources.
- **Integration role**: Build glue that wires a large conformance/regression test into QtBase CI and standalone test runs.
- **Risks**:
  - Private API linkage can break with internal refactors.
  - Relative include paths to 3rdparty test data are brittle to tree layout changes.
  - `NO_BATCH` can reduce CI throughput.

## FILE: `sources/desktop/qtbase/tests/auto/corelib/serialization/qcborvalue/tst_qcborvalue.cpp`

- **Purpose**: Comprehensive behavioral/regression test suite for `QCborValue`, `QCborArray`, `QCborMap`, refs (`QCborValueRef`, `QCborValueConstRef`), CBOR encode/decode, ordering, formatting, and validation boundaries.
- **Important symbols/configuration**:
  - `tst_QCborValue` test class with many `private slots` grouped by feature area.
  - `basics_data()` is a core data provider reused by multiple tests.
  - Helper encoding utilities in `SimpleEncodeToCbor` + `encode(...)` to build binary CBOR vectors.
  - External validation vectors: `#include "data.cpp"` (TinyCBOR parser corpus) and `#include "../cborlargedatavalidation.cpp"`.
  - Compile-time/feature guards: `QTEST_THROW_ON_FAIL` required; CBOR writer tests behind `QT_CONFIG(cborstreamwriter)`; some version/platform gates (e.g., WASM skip, C++ ranges checks).
  - Uses Qt test macros heavily (`QCOMPARE`, `QVERIFY`, `QT_TEST_*_OPS`, `QTest::addRow`).
- **Dependencies**:
  - Qt Core CBOR APIs (`qcborvalue`, stream reader/writer), date/time, URL, regex, UUID, endian helpers.
  - Qt Test + private comparison helpers.
  - TinyCBOR bundled datasets for parser validation parity.
- **Integration role**: Acts as a central quality net for CBOR semantics in Qt Core (type conversion rules, canonical ordering assumptions, deep nesting protection, serialization round-trips, and diagnostics/debug output contracts).
- **Risks**:
  - Very large monolithic test file increases maintenance cost and review difficulty.
  - Some assertions depend on nuanced CBOR canonical ordering and conversion behavior; internal representation changes can cause broad failures.
  - Uses dynamic values (`currentDateTimeUtc`, random UUID) in data setup; currently handled safely but can complicate debugging if behavior changes.
  - Includes private headers and internal behavior expectations, so refactors may require synchronized test updates.
- **Study notes**:
  - Start with `basics_data` + `basicTypeCheck` to understand type model expectations.
  - Then read encode/decode paths: `addCommonCborData`, `toCbor*`, `fromCbor*`, `validation*`.
  - For tricky semantics, focus on `sorting_data`, `mapComplexKeys`, `*_MutateWithCopies`, and recursion/huge-data validation tests.



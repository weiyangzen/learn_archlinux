# Research: sources/desktop/qtbase/tests/auto/corelib/serialization/qcborstreamreader/tst_qcborstreamreader.cpp

Source group: `group-015362-41e492d3c0a9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/corelib/serialization/qcborstreamreader/CMakeLists.txt`

- **Purpose**
  - Declares and wires the `tst_qcborstreamreader` auto test target for `QCborStreamReader`.

- **Important symbols/configuration**
  - Conditional standalone setup:
    - If not building inside Qt (`NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT`), it sets `cmake_minimum_required(3.16)`, defines project, and finds `Qt6BuildInternals` with `STANDALONE_TEST`.
  - `qt_internal_add_test(tst_qcborstreamreader ...)`:
    - `SOURCES`: `tst_qcborstreamreader.cpp`
    - `INCLUDE_DIRECTORIES`: TinyCBOR `src` + `tests` folders (for reused parser fixtures)
    - `NO_BATCH` with note `QTBUG-121815`
    - `DEFINES`: `QTEST_THROW_ON_FAIL`, `QTEST_THROW_ON_SKIP`
    - `LIBRARIES`: `Qt::CorePrivate`

- **Dependencies**
  - Qt internal test infra (`qt_internal_add_test`)
  - Qt Core private API
  - TinyCBOR test/source tree via include paths

- **Integration role**
  - Makes this test usable both in-tree and standalone, while sharing TinyCBOR fixture data used by the C++ test.

- **Risks**
  - Depends on private Qt API and internal TinyCBOR paths; refactors in either can break build.
  - `NO_BATCH` indicates known instability/runner sensitivity (tracked by QTBUG-121815).

- **Study notes**
  - The compile-time `QTEST_THROW_ON_*` requirement is enforced in the test source, so dropping these defines will hard-fail compilation.

---

## FILE: `sources/desktop/qtbase/tests/auto/corelib/serialization/qcborstreamreader/tst_qcborstreamreader.cpp`

- **Purpose**
  - Comprehensive behavioral and regression test suite for `QCborStreamReader`, including parsing correctness, stream/device behavior, validation errors, incremental data feeding, and recursion limits.

- **Important symbols/configuration**
  - Test class: `tst_QCborStreamReader` with broad slot coverage:
    - Basics/lifecycle: `basics`, `clear`
    - Type/value decoding: `integers`, `fixed`, `strings`, `tags`, `emptyContainers`
    - Containers: `arrays`, `maps`, `undefLengthArrays`, `undefLengthMaps`
    - Iteration and validation: `next`, `validation`, `hugeDeviceValidation`, `recursionLimit`
    - Incremental/streaming behavior: `addData_singleElement`, `addData_complex`, `duplicatedData`, `extraData`
  - Data axis:
    - `initTestCase_data()` sets global `useDevice` mode (`QByteArray` vs `QBuffer/QIODevice`), then most tests run in both modes.
  - Fixture imports:
    - `#include "parser/data.cpp"` (TinyCBOR parser fixtures/helpers like `addFixedData`, `addStringsData`, etc.)
    - `#include "../cborlargedatavalidation.cpp"` (large/invalid payload validation helpers)
  - Parsing helpers:
    - `parseOne`, `parse`, `parseNonRecursive`, `checkContainer`, string/fp formatting helpers.
  - Guardrails:
    - Compile-time check for `QTEST_THROW_ON_FAIL`.
    - `Recursions = 3` used to verify `next(maxRecursion)` and `QCborError::NestingTooDeep`.

- **Dependencies**
  - Qt Core CBOR APIs (`<QtCore/qcborstream.h>`)
  - Qt Test (`QTest`, test data system, assertions, `QTEST_MAIN`)
  - `QBuffer`/`QIODevice` for device-backed parse mode
  - TinyCBOR fixture code and shared large-data validation helper

- **Integration role**
  - Serves as a core serialization conformance/regression suite for `QCborStreamReader`.
  - Verifies parity across memory-backed and device-backed inputs.
  - Exercises both recursive and non-recursive consumption patterns, plus incremental data arrival (`addData`/`reparse`) expected in streaming scenarios.

- **Risks**
  - High coupling to external fixture code (`parser/data.cpp`), expected-string formatting conventions, and helper semantics.
  - Some tests are resource-sensitive and conditionally skipped (ASAN/WASM) due to huge allocations; coverage differs by platform/sanitizer.
  - Helper-generated textual representations are strict; small formatting changes can cause brittle failures.
  - Includes behavior checks tied to previously known parser bugs (`extraData` stress pattern).

- **Study notes**
  - Good entry points for understanding reader state machine:
    - `basics()` for initial invariants and error state.
    - `strings()` for chunked/unchunked string APIs and UTF-8 pathways.
    - `addData_complex()` + `parseNonRecursive()` for incremental parsing patterns.
    - `validation()` and `hugeDeviceValidation()` for error propagation expectations.
  - Test design intentionally validates both API results and offset/device position accounting (`currentOffset`, `QIODevice::pos`).


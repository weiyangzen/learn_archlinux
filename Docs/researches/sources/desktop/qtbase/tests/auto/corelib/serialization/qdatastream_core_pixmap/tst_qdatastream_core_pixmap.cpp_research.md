# Research: sources/desktop/qtbase/tests/auto/corelib/serialization/qdatastream_core_pixmap/tst_qdatastream_core_pixmap.cpp

Source group: `group-015367-06961f78d228`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/tests/auto/corelib/serialization/qdatastream_core_pixmap/CMakeLists.txt`

- **Purpose**
  - Declares and wires the `tst_qdatastream_core_pixmap` auto-test target in Qt’s test build system.

- **Important symbols / configuration**
  - Guarded standalone setup:
    - `if(NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT)` then sets `cmake_minimum_required(3.16)`, `project(...)`, and `find_package(Qt6BuildInternals ... STANDALONE_TEST)`.
  - Test registration:
    - `qt_internal_add_test(tst_qdatastream_core_pixmap ...)`
    - Source: `tst_qdatastream_core_pixmap.cpp`
    - Link dependency: `Qt::Gui`

- **Dependencies**
  - Build-time: Qt internal CMake API (`qt_internal_add_test`), optionally `Qt6BuildInternals`.
  - Link-time: `Qt::Gui` (required for `QPixmap`/`QImage` types used by the test).

- **Integration role**
  - Integrates this test into QtBase’s `corelib/serialization` auto-test suite while still allowing standalone test builds.

- **Risks / caveats**
  - Uses Qt internal build macros; portability outside Qt’s build environment is limited.
  - GUI module linkage for a “corelib” test may be surprising but is necessary for pixmap serialization behavior coverage.

- **Study notes**
  - This file is minimal and mostly a harness; behavior of interest is in the `.cpp` test logic.


## `sources/desktop/qtbase/tests/auto/corelib/serialization/qdatastream_core_pixmap/tst_qdatastream_core_pixmap.cpp`

- **Purpose**
  - Verifies `QDataStream` deserialization behavior when a serialized `QVariantMap` contains a `QPixmap` but no `QGuiApplication` exists (headless test context).

- **Important symbols / test logic**
  - Test class: `tst_QDataStreamPixmap : QObject`
  - Slot under test: `stream_with_pixmap()`
  - Static payload: base64-encoded `QByteArray` representing a `QVariantMap` with keys:
    - `"z"` -> `"there"`
    - `"p"` -> `QPixmap` (3x3 red PNG-backed pixmap)
    - `"a"` -> `"hello"`
  - `QImage dummy;` forces QtGui codepath availability/loading.
  - Expected warning:
    - `QTest::ignoreMessage(QtWarningMsg, "QPixmap::fromImageInPlace: QPixmap cannot be created without a QGuiApplication");`
  - Deserialization:
    - `QDataStream d(ba); d.setVersion(QDataStream::Qt_5_12); d >> map;`
  - Assertions:
    - `map["a"] == "hello"`
    - `map["p"]` converts to null `QPixmap()` in guiless mode
    - `map["z"] == "there"`
  - Entry macro: `QTEST_GUILESS_MAIN(...)`

- **Dependencies**
  - Qt Test framework (`QTest`, `QCOMPARE`, `ignoreMessage`).
  - Qt GUI types (`QPixmap`, `QImage`) despite guiless runner.
  - Qt Core serialization/value system (`QDataStream`, `QVariantMap`).

- **Integration role**
  - Regression/compat test for cross-module serialization edge case: core serialization reading GUI type data in non-GUI process.
  - Confirms deterministic fallback (null pixmap + warning) rather than crash/failure.

- **Risks / caveats**
  - Fragile warning-string match: exact text changes could break test even if behavior is correct.
  - Version pin (`Qt_5_12`) intentionally locks stream format expectation; behavior may differ with other stream versions.
  - Encoded fixture is opaque; hard to audit without decoding.

- **Study notes**
  - Key design intent: preserve map integrity and string fields while safely degrading GUI object reconstruction in headless environments.
  - Good example of testing “expected warning + graceful fallback” rather than strict silent success.


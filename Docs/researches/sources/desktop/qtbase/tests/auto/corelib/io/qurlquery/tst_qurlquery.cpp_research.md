# Research: sources/desktop/qtbase/tests/auto/corelib/io/qurlquery/tst_qurlquery.cpp

Source group: `group-015241-1cc56ab15e60`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/corelib/io/qurlquery/CMakeLists.txt`

- **Purpose**: Declares and wires the `tst_qurlquery` autotest target for Qt’s `QUrlQuery` corelib test suite.
- **Important configuration/symbols**:
  - Conditional standalone bootstrap: `if(NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT)` sets `cmake_minimum_required(3.16)`, `project(...)`, and `find_package(Qt6BuildInternals ... STANDALONE_TEST)`.
  - Test target creation: `qt_internal_add_test(tst_qurlquery ...)`.
  - Source list: `tst_qurlquery.cpp`.
  - Linked private libs: `Qt::CorePrivate`, `Qt::TestPrivate`.
- **Dependencies**: Qt internal CMake API (`qt_internal_add_test`) and Qt private test/core internals.
- **Integration role**: Build-system entrypoint that ensures this test can run both inside qtbase and in standalone test builds.
- **Risks**:
  - Uses private Qt targets; API/ABI or build macro changes can break test build.
  - Conditional bootstrap logic is easy to misconfigure in external/standalone environments.
- **Study notes**:
  - This file is minimal but important for understanding test portability across Qt build modes.
  - Any migration to public APIs would likely require replacing private link targets and internal add-test macro usage.

---

## FILE: `sources/desktop/qtbase/tests/auto/corelib/io/qurlquery/tst_qurlquery.cpp`

- **Purpose**: Comprehensive behavioral test suite for `QUrlQuery`: construction, equality, mutation, parsing, reconstruction, encoding modes, delimiter customization, and legacy compatibility expectations.
- **Important symbols/configuration**:
  - Test class: `tst_QUrlQuery` with many `private Q_SLOTS` test cases.
  - Data-driven tests via `QTest::addColumn` + `QTest::newRow` (`*_data` + test method pattern).
  - Custom helpers/types:
    - `using QueryItemPair = std::pair<QString, QString>;`
    - `using QueryItems = QList<QueryItemPair>;`
    - `Q_DECLARE_METATYPE(QueryItems)` and `qRegisterMetaType<QueryItems>()`.
    - `COMPARE_ITEMS` macro + custom `compare(...)` printer for readable failures.
  - Encoding behavior exercised with `QUrl::ComponentFormattingOptions` (`PrettyDecoded`, `FullyEncoded`, `DecodeReserved`, `EncodeReserved`).
  - Entry macro: `QTEST_APPLESS_MAIN(tst_QUrlQuery)`.
- **Dependencies**:
  - Qt Test framework (`QTest`, `QTestPrivate`, comparison helpers).
  - `QtCore/QUrlQuery` runtime behavior.
  - Qt string literal helpers (`Qt::StringLiterals`).
- **Integration role**:
  - Validates contract of `QUrlQuery` used broadly by URL handling in Qt Core.
  - Guards regressions in percent-encoding normalization, repeated keys, null vs empty semantics, move/copy behavior, and alternate delimiter handling.
  - Includes “old_*” tests imported from older `tst_qurl.cpp`, preserving legacy expectations where still meaningful.
- **Risks / subtle points**:
  - Distinguishes **null** vs **empty but non-null** values (`QString(0, Qt::Uninitialized)`), which is easy to regress.
  - Encoding expectations include normalization of hex case and treatment of malformed `%` sequences; behavior changes can cascade.
  - `+` is explicitly not treated as space in query items here; incorrect assumptions in consumers can conflict.
  - Equality includes delimiter configuration (`differentPairDelimiters`), so semantic equality is not just item-list equality.
  - Some legacy behavior explicitly marked undefined/disabled (`#if 0` blocks), signaling historical incompatibilities.
- **Study notes**:
  - Start with lifecycle tests (`constructing`, `addRemove`, `multiAddRemove`) to understand baseline semantics.
  - Then read encoding matrix tests (`encodedSetQueryItems_data`) to capture exact transformation rules.
  - `differentDelimiters()` is key for non-default parser/serializer behavior and escaping interactions.
  - The custom compare formatter is useful as a pattern for improving diagnostics in other Qt tests.


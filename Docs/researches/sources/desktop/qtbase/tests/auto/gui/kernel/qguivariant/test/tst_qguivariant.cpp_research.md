# Research: sources/desktop/qtbase/tests/auto/gui/kernel/qguivariant/test/tst_qguivariant.cpp

Source group: `group-016205-45bd2aa7d77a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/auto/gui/kernel/qguivariant/test/CMakeLists.txt`

- **Purpose**: Defines the `tst_qguivariant` Qt autotest target and wires test source plus embedded test data.
- **Important symbols/configuration**:
  - Standalone guard: `if(NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT)` sets up a local project and requires `Qt6BuildInternals` with `STANDALONE_TEST`.
  - Test data discovery: `file(GLOB_RECURSE ... "data/*")` collects resource files relative to the test dir.
  - Test target: `qt_internal_add_test(tst_qguivariant ...)` with `SOURCES tst_qguivariant.cpp`, extra include path `../../../../other/qvariant_common`, `LIBRARIES Qt::Gui`, `TESTDATA`, and `BUILTIN_TESTDATA`.
- **Dependencies**:
  - Qt internal build macros (`qt_internal_add_test`), Qt GUI module, and shared variant test helper headers from `qvariant_common`.
- **Integration role**:
  - Build-system entrypoint that makes this test runnable in both in-tree Qt builds and standalone test builds.
  - Ensures binary test resources (under `data/`) are available at runtime via Qt’s test-data/resource mechanism.
- **Risks**:
  - `GLOB_RECURSE` can silently include unintended files or miss expected behavior if file layout assumptions change.
  - Relative include path to `qvariant_common` is brittle to directory refactors.
- **Study notes**:
  - If adding serialization/back-compat cases, place fixtures under `data/` so this CMake wiring auto-includes them.
  - Check whether new test dependencies belong in `Qt::Gui` only, or need additional module linkage.

---

### FILE: `sources/desktop/qtbase/tests/auto/gui/kernel/qguivariant/test/tst_qguivariant.cpp`

- **Purpose**: Regression/behavior test suite for `QVariant` interactions with GUI meta-types (conversion, casting, serialization, debug output, and legacy stream compatibility).
- **Important symbols/configuration**:
  - Test class: `tst_QGuiVariant` with many `private slots` executed by Qt Test.
  - Data-driven test APIs: `*_data()` + `QFETCH` + `QTest::newRow`.
  - Shared macros from `tst_qvariant_common.h`: `TST_QVARIANT_CANCONVERT_*` and `MessageHandler` usage.
  - Meta-type APIs used heavily: `QMetaType`, `QVariant(QMetaType)`, `qvariant_cast`, `convert`, `canConvert`.
  - Compatibility controls: `QDataStream::setVersion(Qt_4_8 / Qt_4_9)` and golden bytes/file checks.
  - Platform/feature conditionals: `#ifndef QT_NO_CURSOR`, `#ifndef Q_OS_APPLE`.
- **Dependencies**:
  - Qt Test (`QTest`), Qt Core variant/meta-type/streaming, and many Qt GUI value types (`QColor`, `QPixmap`, `QTransform`, vectors, quaternion, etc.).
  - Resource fixture `:/data/qpolygonf.bin` (from test data) for legacy stream read verification.
- **Integration role**:
  - Validates that GUI types remain correctly registered and convertible through `QVariant`.
  - Guards ABI/data-compat behavior for serialized variants across old Qt stream versions.
  - Acts as a safety net for meta-type construction/destruction behavior and debug-stream formatting for GUI type IDs.
- **Risks**:
  - Conversion truth table in `canConvert_data()` is manually encoded and can drift from actual conversion policy changes.
  - String-format expectations (`QFont::toString`, key sequence text) can be locale/platform/version sensitive.
  - Exact byte-level Qt4 stream assertions are intentionally strict and may fail with any serialization-format change.
  - Invalid-type constructor tests depend on warning message patterns (`ignoreMessage` regex), which are fragile to wording changes.
- **Study notes**:
  - Good map of GUI `QVariant` contracts: start with `canConvert_data`, `to*` tests, then serialization tests.
  - Legacy compatibility focus is concentrated in `writeToReadFromOldDataStream()` and `qt4QPolygonFDataStream()`.
  - If adding a new GUI meta-type, likely touch `implicitConstruction`, conversion matrix rows, and stream/debug coverage.


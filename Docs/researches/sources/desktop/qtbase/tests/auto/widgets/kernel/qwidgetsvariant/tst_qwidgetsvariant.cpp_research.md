# Research: sources/desktop/qtbase/tests/auto/widgets/kernel/qwidgetsvariant/tst_qwidgetsvariant.cpp

Source group: `group-016774-116424cd232b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/auto/widgets/kernel/qwidgetsvariant/CMakeLists.txt`
- **Purpose:** Defines the `tst_qwidgetsvariant` auto-test target for Qt Widgets `QVariant` behavior.
- **Important configuration/symbols:**
  - Conditional standalone bootstrap:
    - If not in full Qt build (`NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT`), sets `cmake_minimum_required(3.16)`, creates project, and requires `Qt6BuildInternals` with `STANDALONE_TEST`.
  - `qt_internal_add_test(tst_qwidgetsvariant ...)` registers the test.
  - Includes shared test helpers via `INCLUDE_DIRECTORIES ../../../other/qvariant_common`.
  - Links `Qt::Gui` and `Qt::Widgets`.
- **Dependencies:** Qt internal test infra (`qt_internal_add_test`), Qt6 build internals for standalone mode, shared `qvariant_common` helper headers.
- **Integration role:** Connects this test into QtBase’s `tests/auto/widgets/kernel` suite with both in-tree and standalone build compatibility.
- **Risks/study notes:** Relative include path to shared helpers is brittle if directory structure changes; verify helper macro/header compatibility when upgrading test infra.

### `sources/desktop/qtbase/tests/auto/widgets/kernel/qwidgetsvariant/qwidgetsvariant.qrc`
- **Purpose:** Declares embedded resource entries under a default `<qresource>`.
- **Important symbols/configuration:**
  - Contains two resource paths: `stream/qt4.9/` and `stream/qt5.0/`.
- **Dependencies:** Qt resource system (`RCC`).
- **Integration role:** Intended to make versioned stream-related test assets available via Qt resources.
- **Risks/study notes:** In the provided CMake snippet, this `.qrc` is not explicitly listed in test sources; check whether `qt_internal_add_test` auto-discovers it or if this is legacy/unwired data.

### `sources/desktop/qtbase/tests/auto/widgets/kernel/qwidgetsvariant/tst_qwidgetsvariant.cpp`
- **Purpose:** Validates `QVariant` behavior for Widgets-related metatypes and pointer conversions.
- **Important symbols/configuration:**
  - Test class: `tst_QWidgetsVariant` with slots for:
    - Invalid metatype construction (`constructor_invalid*`)
    - Conversion matrix (`canConvert*`) via shared macros from `tst_qvariant_common.h`
    - `QDataStream` roundtrip for `QSizePolicy`
    - `qvariant_cast`/`canConvert`/`convert` for `QObject*` and `QWidget*`
    - Derived pointer casting (`CustomQWidget`)
    - Debug stream checks across metatype IDs after `LastGuiType`
    - Exit-time static `QVariant` crash regression check
    - Implicit construction compile-time coverage for widgets classes
  - Uses `Q_OBJECT`, `QTEST_MAIN`, and generated MOC include.
- **Dependencies:** `QTest`, `QVariant`, `QMetaType`, `QDataStream`, `QWidget`, `QSizePolicy`, and shared helper utilities (`MessageHandler`, conversion table macros) from `tst_qvariant_common.h`.
- **Integration role:** Regression and compatibility coverage for Widgets metatype registration, conversion semantics, streaming, and debug output in Qt’s variant system.
- **Risks/study notes:**
  - The test mutates `QVariant` metatype during `convert(...)`; assertions rely on post-conversion type IDs, so behavior changes in conversion rules can cause broad failures.
  - `qvariant_cast_QObject()` deletes the casted pointer, relying on ownership from test data setup; safe here but easy to misuse if future rows pass non-owned pointers.
  - `canConvert_data()` currently exercises a narrow Widgets case (`QSizePolicy`); coverage expansion may be needed if new Widgets metatypes are added.


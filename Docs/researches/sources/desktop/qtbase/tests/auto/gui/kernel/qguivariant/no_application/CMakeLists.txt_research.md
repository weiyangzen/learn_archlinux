# Research: sources/desktop/qtbase/tests/auto/gui/kernel/qguivariant/no_application/CMakeLists.txt

Source group: `group-016204-cfdaf4ff5156`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/auto/gui/kernel/qguivariant/no_application/CMakeLists.txt`

**Purpose**
- Defines a Qt autotest target `tst_gui_variant_no_application` for validating GUI-related `QVariant` behavior without creating a `QGuiApplication`.

**Important symbols / configuration**
- Conditional standalone setup:
  - `if(NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT)` enables local project bootstrap when run outside normal Qt superbuild.
  - `find_package(Qt6BuildInternals REQUIRED COMPONENTS STANDALONE_TEST)` pulls Qt test infra helpers.
- Test target declaration:
  - `qt_internal_add_test(tst_gui_variant_no_application ...)`
  - `SOURCES main.cpp`
  - `LIBRARIES Qt::Gui`

**Dependencies**
- CMake >= 3.16 in standalone mode.
- Qt build internals macros (`qt_internal_add_test`).
- `Qt::Gui` module link dependency (needed for `QColor` meta/conversion support).

**Integration role**
- Part of `qtbase` GUI kernel tests; this case isolates app-less execution path and ensures variant conversion code is safe in minimal runtime context.

**Risks**
- Uses internal Qt CMake API (`qt_internal_add_test`), so it is tightly coupled to Qt’s own build system conventions.
- If module linkage changes (e.g., missing `Qt::Gui`), test may compile but fail to resolve type conversion behavior.

**Study notes**
- Good reference pattern for Qt app-less tests that still require GUI types.
- The standalone guard pattern is common in Qt tests for dual in-tree/out-of-tree execution.

---

### FILE: `sources/desktop/qtbase/tests/auto/gui/kernel/qguivariant/no_application/main.cpp`

**Purpose**
- Verifies that `qvariant_cast<QColor>` from a `QString` value works correctly **without** any `Q(Core|Gui)Application` instance.

**Important symbols / configuration**
- Test class: `tst_QGuiVariantNoApplication : QObject`
- Slot under test: `variantWithoutApplication()`
- Core assertion:
  - `QVariant v = QString("red");`
  - `QCOMPARE(qvariant_cast<QColor>(v), QColor(Qt::red));`
- Harness macro: `QTEST_APPLESS_MAIN(...)` explicitly runs test without application object.
- `#include "main.moc"` enables moc-generated meta-object code for `Q_OBJECT`.

**Dependencies**
- `QTest` framework (`QCOMPARE`, test runner macros).
- `QVariant`, `QString`, `QColor` conversion machinery from QtCore/QtGui integration.
- Qt meta-object compiler due to `Q_OBJECT`.

**Integration role**
- Regression/safety test for type-conversion paths in GUI variant handling under no-application conditions; protects against accidental hidden dependency on app initialization.

**Risks**
- Narrow coverage: tests one named color string (`"red"`) only; does not cover invalid names, locale effects, or other color formats.
- If implicit conversion rules change, this test may fail even when behavior is intentionally updated.

**Study notes**
- `QTEST_APPLESS_MAIN` is the key signal: this test targets static/global conversion behavior, not event-loop/app lifecycle behavior.
- Demonstrates that some `Qt::Gui` type conversions are designed to be application-independent.


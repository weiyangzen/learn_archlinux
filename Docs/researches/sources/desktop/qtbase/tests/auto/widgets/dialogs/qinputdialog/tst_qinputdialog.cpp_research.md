# Research: sources/desktop/qtbase/tests/auto/widgets/dialogs/qinputdialog/tst_qinputdialog.cpp

Source group: `group-016706-13bca405b3b7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/auto/widgets/dialogs/qinputdialog/.gitignore`
- **Purpose**: Ignores the built test executable `tst_qinputdialog` in this test directory.
- **Important symbols/config**: Single ignore entry: `tst_qinputdialog`.
- **Dependencies**: Depends on local build output naming convention matching target name.
- **Integration role**: Keeps Qt test build artifacts out of source control for this specific auto-test.
- **Risks**: If build systems emit differently named binaries (suffixes, platform variants), additional ignore rules may be needed.
- **Study notes**: Confirms target naming alignment with CMake test target in the same folder.

### `sources/desktop/qtbase/tests/auto/widgets/dialogs/qinputdialog/CMakeLists.txt`
- **Purpose**: Defines and wires the `tst_qinputdialog` Qt widget dialog auto-test.
- **Important symbols/configuration**:
  - Standalone guard: `if(NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT)` bootstraps minimal project and finds `Qt6BuildInternals` with `STANDALONE_TEST`.
  - Test target: `qt_internal_add_test(tst_qinputdialog ...)`.
  - Sources: `tst_qinputdialog.cpp`.
  - Linked libs: `Qt::Gui`, `Qt::WidgetsPrivate`.
- **Dependencies**: Qt test infrastructure (`qt_internal_add_test`), Qt GUI module, and private widgets APIs.
- **Integration role**: Registers this test into QtBase’s auto-test suite while also allowing standalone execution in non-superbuild contexts.
- **Risks**: Reliance on `Qt::WidgetsPrivate` increases coupling to internal APIs and potential breakage across private refactors.
- **Study notes**: Private linkage is consistent with test behavior that exercises dialog internals and edge-case behaviors.

### `sources/desktop/qtbase/tests/auto/widgets/dialogs/qinputdialog/tst_qinputdialog.cpp`
- **Purpose**: Comprehensive regression/behavior test suite for static `QInputDialog` helpers (`getInt`, `getDouble`, `getText`, `getItem`) plus specific bug regressions and input behavior.
- **Important symbols/configuration**:
  - Test class: `tst_QInputDialog : QObject` with data-driven slots (`*_data`) and test slots.
  - Timer-driven interaction: `timerEvent()` locates active dialog, runs `testFunc`, then closes via `dialog->done(doneCode)` so blocking static API calls return.
  - Helper templates/functions:
    - `testGetNumeric<SpinBoxType, ValueType>()`
    - `testInvalidateAndRestore()`
    - `testTypingValue()` overloads for spin boxes and line edit
    - `stripFraction()` / `normalizeNumericString()` for locale-tolerant numeric text comparison.
  - Regression tests:
    - `taskQTBUG_54693_crashWhenParentIsDeletedWhileDialogIsOpen()`
    - `task255502getDouble()`
    - `task256299_getTextReturnNullStringOnRejected()`
  - Other coverage:
    - `inputMethodHintsOfChildWidget()`
    - `setDoubleStep()` (verifies `doubleStep` behavior and rounded outcomes).
  - Entry point: `QTEST_MAIN(tst_QInputDialog)`.
- **Dependencies**:
  - Qt Test framework (`QTest`, data-driven APIs, `QVERIFY/QCOMPARE`).
  - Widgets: `QInputDialog`, `QSpinBox`, `QDoubleSpinBox`, `QLineEdit`, `QComboBox`, `QDialogButtonBox`.
  - Event/timing: `QTimer`, `timerEvent`.
  - Private header: `<QtWidgets/private/qdialog_p.h>`.
- **Integration role**: Acts as guardrail for dialog UX/validation semantics, return-value contracts, parent-lifetime safety, locale-sensitive formatting, and past bug fixes in Qt widgets.
- **Risks**:
  - UI-event simulation sensitivity (key-click assumptions via `toLatin1`, comments already flag uncertainty).
  - Locale/format tolerance may still miss non-trivial locale edge cases beyond decimal separator/zeros.
  - Platform conditional skip for macOS 10.12 indicates historical flakiness/hang risk in old environments.
  - Use of internals/private headers can require maintenance when Qt internals shift.
- **Study notes**:
  - The timer pattern is central: it enables testing modal static APIs without deadlocking the test flow.
  - Return-value expectations differ by API on rejection/destruction (`QString` may become null; numeric APIs return initial value with `ok=false`).
  - `setDoubleStep` highlights practical rounding behavior tied to decimals and stepping, useful for understanding spinbox quantization effects.


# Research: sources/desktop/qtbase/tests/auto/widgets/widgets/qspinbox/tst_qspinbox.cpp

Source group: `group-016831-116e50964186`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/widgets/widgets/qspinbox/.gitignore`
**Purpose**
- Ignores the built test executable `tst_qspinbox` in this test directory.

**Important symbols/config**
- Single ignore entry: `tst_qspinbox`.

**Dependencies**
- Indirectly tied to the build system output naming from CMake/Qt test macros.

**Integration role**
- Keeps generated local build artifacts out of source control for this specific autotest.

**Risks**
- If executable name changes, ignore rule may become stale and binaries could appear as untracked files.

**Study notes**
- Minimal, but useful for understanding expected test binary naming in this subtree.

---

## FILE: `sources/desktop/qtbase/tests/auto/widgets/widgets/qspinbox/CMakeLists.txt`
**Purpose**
- Defines and wires the `tst_qspinbox` Qt autotest target.

**Important symbols/config**
- Standalone-test guard:
  - `if(NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT) ... find_package(Qt6BuildInternals ... STANDALONE_TEST)`
- Test target:
  - `qt_internal_add_test(tst_qspinbox ...)`
- Sources:
  - `tst_qspinbox.cpp`
- Linked libs:
  - `Qt::Gui`, `Qt::Widgets`, `Qt::WidgetsPrivate`

**Dependencies**
- Qt build internals and Qt Widgets test infrastructure.
- Private widget internals via `Qt::WidgetsPrivate` (test reaches non-public behavior edges).

**Integration role**
- Registers this directory as an executable test in Qt’s `qtbase` test suite, runnable in both in-tree and standalone contexts.

**Risks**
- Reliance on private library target can break with internal refactors.
- Build behavior differs depending on standalone vs in-tree flags.

**Study notes**
- Good example of canonical Qt internal test CMake pattern for dual-mode (standalone/in-tree) support.

---

## FILE: `sources/desktop/qtbase/tests/auto/widgets/widgets/qspinbox/tst_qspinbox.cpp`
**Purpose**
- Comprehensive behavior/regression test suite for `QSpinBox` (and some `QDoubleSpinBox` checks), focused on value handling, text parsing/formatting, input events, locale behavior, and style-hint-driven stepping behavior.

**Important symbols/config**
- Test class: `tst_QSpinBox` with many data-driven slots (`*_data` + test function pairs).
- Helper subclasses:
  - `SpinBox`: exposes/proxies protected APIs (`textFromValue`, `validate`, `valueFromText`, `initStyleOption`, `lineEdit`).
  - `PressAndHoldStyle`, `StepModifierStyle`, `SelectAllOnStepStyle`: custom `QProxyStyle` overrides for style hints (`SH_SpinBox_ClickAutoRepeatRate`, `...Threshold`, `...StepModifier`, `...SelectOnStep`).
  - `ReadOnlyChangeTracker`, `sizeHint_SpinBox`: instrumentation for events and sizeHint calls.
- Meta declarations:
  - `Q_DECLARE_METATYPE(QLocale::Language)`, `Q_DECLARE_METATYPE(QLocale::Country)`.
- Conditional compilation:
  - `#if QT_CONFIG(shortcut)` (`undoRedo`)
  - `#if QT_CONFIG(wheelevent)` (`wheelEvents`)
  - `#if QT_CONFIG(cursor)` in `init()`
  - Platform branches for macOS key/wheel behavior.
- Entry point:
  - `QTEST_MAIN(tst_QSpinBox)` + moc include.

**Dependencies**
- Qt Test (`QTest`, `QSignalSpy`, `QTRY_*`), Qt Widgets (`QSpinBox`, `QStyle`, `QProxyStyle`, layout/widgets), locale/validator types.
- Private API include: `QtWidgets/private/qapplication_p.h` for `QApplicationPrivate::setActiveWindow`.
- Event simulation and GUI focus/window activation behavior.

**Integration role**
- Acts as regression safety net for widget input semantics and long-standing bug fixes (e.g., comments referencing QTBUG/task IDs).
- Verifies interactions between UI style hints and spinbox stepping across keyboard, mouse click, wheel, and press-and-hold paths.

**Risks**
- GUI timing/focus sensitivity (`qWaitForWindowActive`, `QTRY_VERIFY`) can produce flaky CI on headless/slow environments.
- Uses private API and style-hint internals, increasing fragility across internal Qt changes.
- Locale-dependent assertions can be brittle if locale defaults or separator behavior change.
- Platform-specific branches (macOS) increase matrix complexity.

**Study notes**
- High-value areas to review first:
  - `wheelEvents_*`, `stepModifier*`, `adaptiveDecimalStep`, `valueFromTextAndValidate`, `interpretOnLosingFocus`.
- This file doubles as behavior documentation for subtle `QSpinBox` contracts: wrapping, keyboard tracking, special value text, group separators, and input method hints.



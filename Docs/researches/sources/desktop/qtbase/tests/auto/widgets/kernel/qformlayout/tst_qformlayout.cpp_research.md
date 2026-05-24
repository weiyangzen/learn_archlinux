# Research: sources/desktop/qtbase/tests/auto/widgets/kernel/qformlayout/tst_qformlayout.cpp

Source group: `group-016760-4ff4fe8e2af2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/tests/auto/widgets/kernel/qformlayout/.gitignore`
- **Purpose**: Ignores the local test binary/artifact `tst_qformlayout`.
- **Important symbols/configuration**: Single entry `tst_qformlayout`; keeps build outputs out of source control for this test directory.
- **Dependencies**: None at code level.
- **Integration role**: Works with the local build flow for Qt autotests so generated executable names do not pollute git status.
- **Risks**: If build output names change (platform/toolchain suffixes), new artifacts may become unignored.
- **Study notes**: Compare with sibling test directories for consistent ignore patterns across `qtbase/tests/auto`.

## `sources/desktop/qtbase/tests/auto/widgets/kernel/qformlayout/CMakeLists.txt`
- **Purpose**: Defines and wires the `tst_qformlayout` autotest target.
- **Important symbols/configuration**:
  - Standalone guard:
    - `if(NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT)`
    - sets `cmake_minimum_required(3.16)`, `project(...)`, and `find_package(Qt6BuildInternals ... STANDALONE_TEST)`.
  - Test target:
    - `qt_internal_add_test(tst_qformlayout ...)`
    - source: `tst_qformlayout.cpp`
    - linked libs: `Qt::Gui`, `Qt::TestPrivate`, `Qt::Widgets`, `Qt::WidgetsPrivate`.
- **Dependencies**: Qt internal test infrastructure plus Widgets/Gui and private test/widget APIs.
- **Integration role**: Registers this test into Qt’s internal test build graph; supports both in-tree Qt build and standalone test execution.
- **Risks**: Reliance on private libs (`Qt::TestPrivate`, `Qt::WidgetsPrivate`) makes this unsuitable as public API usage and sensitive to internal refactors.
- **Study notes**: Useful reference for how Qt internal widget tests are declared with `qt_internal_add_test`.

## `sources/desktop/qtbase/tests/auto/widgets/kernel/qformlayout/tst_qformlayout.cpp`
- **Purpose**: Comprehensive behavioral regression suite for `QFormLayout` covering row management, geometry/layout behavior, style-driven defaults, visibility semantics, ownership/lifetime, and known bug regressions.
- **Important symbols/configuration**:
  - `tst_QFormLayout` test class with many `private slots` as test cases.
  - `invalidRole` sentinel (`QFormLayout::ItemRole(3)`) for “not found” checks.
  - `QFormLayoutTakeRowResultHolder`: RAII helper that safely disposes `TakeRowResult` items by reinserting into a temporary layout.
  - Style test doubles:
    - `CustomLayoutStyle` (overrides spacing pixel metrics).
    - `DummyMacStyle`, `DummyQtopiaStyle` (override `styleHint` values for form alignment/wrap/growth behavior).
  - Conditional coverage via `#if QT_CONFIG(shortcut)` for buddy/accelerator behavior.
  - Regression-focused tests:
    - `taskQTBUG_27420_takeAtShouldUnparentLayout`
    - `taskQTBUG_40609_addingWidgetToItsOwnLayout`
    - `taskQTBUG_40609_addingLayoutToItself`
    - `hiddenRowAndStretch` (mentions QTBUG-109237).
- **Dependencies**:
  - Public Qt Widgets/Test APIs (`QFormLayout`, `QLabel`, `QLineEdit`, `QTest`, etc.).
  - Private headers: `private/qdialog_p.h`, `QtTest/private/qtesthelpers_p.h`.
  - Runtime UI behavior checks use widget showing/exposure (`qWaitForWindowExposed`, geometry/focus assertions).
- **Integration role**:
  - Validates `QFormLayout` contract across API entry points (`addRow`, `insertRow`, `setWidget`, `setLayout`, `removeRow`, `takeRow`, `replaceWidget`, visibility and focus behavior).
  - Guards against regressions in internal ownership semantics and warning/error handling.
- **Risks**:
  - GUI timing/flakiness risk from exposure/geometry/focus-dependent assertions.
  - Platform/style variance risk; mitigated partly with dummy styles but still partly environment-sensitive.
  - Uses private Qt headers/APIs, so internal changes may break tests independent of public behavior.
  - Some test slots are placeholders (`setRowWrapPolicy`, `setLabelAlignment`, `setFormAlignment`, certain insertRow variants), indicating coverage gaps.
- **Study notes**:
  - Strong file to learn expected edge-case semantics of `QFormLayout` (null rows, invalid indices, spanning rows, hidden rows, ownership after `takeRow`/`takeAt`).
  - The warning-matching tests (`QTest::ignoreMessage`) document intended diagnostics and are a good map of misuse handling.
  - `hideShowRow()` is especially informative for row visibility rules vs individual widget visibility and focus transitions.


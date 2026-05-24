# Research: sources/desktop/qtbase/tests/auto/widgets/kernel/qaction/tst_qaction.cpp

Source group: `group-016752-dd26a1a01128`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/auto/widgets/kernel/qaction/CMakeLists.txt`

- **Purpose**: Defines the `tst_qaction` auto test target for Qt Widgets kernel `QAction` behavior.
- **Important configuration/symbols**:
  - Conditional standalone setup:
    - `if(NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT)` then sets `cmake_minimum_required(3.16)`, `project(...)`, and `find_package(Qt6BuildInternals ... STANDALONE_TEST)`.
  - Test target:
    - `qt_internal_add_test(tst_qaction ...)` with source `tst_qaction.cpp`.
  - Linked libs include public + private Qt modules:
    - `Qt::CorePrivate`, `Qt::Gui`, `Qt::GuiPrivate`, `Qt::Widgets`, `Qt::WidgetsPrivate`.
- **Dependencies**: Requires Qt test infrastructure and private Qt internals, so this is tightly coupled to qtbase internals rather than public-only API.
- **Integration role**: Registers this test in Qt’s internal test suite; supports both in-tree Qt builds and standalone test builds.
- **Risks**:
  - Private library linkage can break with internal refactors.
  - Build path branching may hide environment-specific failures if one mode is less exercised.
- **Study notes**:
  - This file is minimal orchestration; behavior coverage lives entirely in `tst_qaction.cpp`.
  - Presence of private libs indicates tests validate platform/shortcut internals, not just public contract.

---

### FILE: `sources/desktop/qtbase/tests/auto/widgets/kernel/qaction/tst_qaction.cpp`

- **Purpose**: Regression and behavior tests for `QAction`/`QActionGroup` in widget contexts, especially action events, shortcut routing, visibility/enabled semantics, modality blocking, and platform edge cases.
- **Important symbols/configuration**:
  - Test class: `tst_QAction : QObject` with slots used by Qt Test (`init`, `cleanup`, multiple test cases).
  - Helper widgets:
    - `MyWidget` overrides `actionEvent` to capture `QEvent::ActionAdded/Changed/Removed`.
    - `ShortcutOverrideWidget` counts `QEvent::ShortcutOverride`.
  - State capture fields:
    - `m_lastEventType`, `m_lastAction`, plus `m_keyboardScheme` initialized from `QGuiApplicationPrivate::platformTheme()->themeHint(...)`.
  - Conditional compilation:
    - Many tests gated by `#if QT_CONFIG(shortcut)`.
  - Platform capability checks/skips:
    - Wayland skip in `repeat()` and `shortcutFromKeyEvent()`.
    - `QPlatformIntegration::WindowActivation` capability checked in modality/menu-related tests.
- **Dependencies**:
  - Qt test stack: `QTest`, `QSignalSpy`, `QTEST_MAIN`.
  - Widgets stack: `QAction`, `QActionGroup`, `QMenu`, `QMenuBar`, `QToolBar`, `QMainWindow`, `QDialog`.
  - Private APIs:
    - `QGuiApplicationPrivate`, `QApplicationPrivate`, `QPlatformTheme`, `QPlatformIntegration`.
- **Integration role**:
  - Validates key behavior contracts used across widgets:
    - Action lifecycle events on widgets.
    - Shortcut triggering/autorepeat/unregistration on action destruction.
    - Visibility/enabled interaction and shortcut eligibility.
    - Trigger propagation correctness in `QActionGroup`.
    - Modal dialogs blocking shortcut dispatch.
    - Menu action visibility/enabled state affecting shortcut reachability.
  - Guards against specific historical regressions (comments reference QTBUG IDs).
- **Risks**:
  - UI event timing/activation dependence can be flaky across CI environments.
  - Explicit Wayland skips indicate unresolved backend divergence.
  - Heavy use of private APIs increases fragility under internal changes.
  - Shortcut tests rely on focus/active window state; environment differences may alter outcomes.
- **Study notes**:
  - `cleanup()` asserts no leaked top-level widgets, so each test must fully tear down UI objects.
  - Several tests intentionally verify “no crash” patterns after action destruction/unregistration.
  - `disableShortcutInMenuAction()` models reachability logic: same action should still trigger if reachable via another enabled/visible host widget.



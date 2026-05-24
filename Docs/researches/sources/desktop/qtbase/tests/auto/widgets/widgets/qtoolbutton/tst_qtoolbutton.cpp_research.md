# Research: sources/desktop/qtbase/tests/auto/widgets/widgets/qtoolbutton/tst_qtoolbutton.cpp

Source group: `group-016844-c10351117a92`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/desktop/qtbase/tests/auto/widgets/widgets/qtoolbutton/.gitignore](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/widgets/widgets/qtoolbutton/.gitignore)
- Purpose: Ignores the built test binary `tst_qtoolbutton` in this test directory.
- Important symbols/config: Single ignore pattern `tst_qtoolbutton`; no wildcarding.
- Dependencies: Tied to local build output naming from CMake target `tst_qtoolbutton`.
- Integration role: Keeps repo clean during local/CI builds of Qt widget tests.
- Risks: If build output name changes, ignore rule may become stale and artifacts could be committed accidentally.
- Study notes: Confirms this directory is intended to build an executable test target with that exact name.

### [sources/desktop/qtbase/tests/auto/widgets/widgets/qtoolbutton/BLACKLIST](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/widgets/widgets/qtoolbutton/BLACKLIST)
- Purpose: Marks a specific flaky/failing test on a platform.
- Important symbols/config: Section `[task176137_autoRepeatOfAction]` with `macos` entry.
- Dependencies: Consumed by Qt test infrastructure’s blacklist handling (platform-conditional suppression).
- Integration role: Prevents expected platform-specific instability from failing full test runs.
- Risks: Can hide real regressions if never revisited; scope is narrow (single test, single platform) but still technical debt.
- Study notes: Matches timing-sensitive logic in `task176137_autoRepeatOfAction()` that depends on mouse press duration and timer precision.

### [sources/desktop/qtbase/tests/auto/widgets/widgets/qtoolbutton/CMakeLists.txt](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/widgets/widgets/qtoolbutton/CMakeLists.txt)
- Purpose: Defines build logic for the `tst_qtoolbutton` auto test.
- Important symbols/config:
  - Standalone guard: `if(NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT) ...`
  - Standalone setup: `find_package(Qt6BuildInternals REQUIRED COMPONENTS STANDALONE_TEST)`
  - Test target: `qt_internal_add_test(tst_qtoolbutton ...)`
  - Linked libs: `Qt::Gui`, `Qt::Widgets`, `Qt::WidgetsPrivate`
- Dependencies: Qt internal test macros and private widgets API.
- Integration role: Bridges test source into Qt’s test runner ecosystem for both in-tree and standalone modes.
- Risks: `Qt::WidgetsPrivate` implies dependence on private API behavior; can break with internal refactors even without public API changes.
- Study notes: Single-source test target (`tst_qtoolbutton.cpp`) keeps behavioral coverage centralized.

### [sources/desktop/qtbase/tests/auto/widgets/widgets/qtoolbutton/tst_qtoolbutton.cpp](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/widgets/widgets/qtoolbutton/tst_qtoolbutton.cpp)
- Purpose: Behavioral regression/contract tests for `QToolButton` interactions with actions, menus, popup modes, and event safety.
- Important symbols/config:
  - Test class `tst_QToolButton` with slots covering API get/set, signal emission, menu behavior, sizing, sync semantics, deletion safety, and popup mode policy.
  - Helper subclass `MyToolButton` exposes `initStyleOption()` for direct option inspection.
  - `QTEST_MAIN(tst_QToolButton)` entrypoint.
  - Platform guards: Wayland skips in `triggered()` and `task176137_autoRepeatOfAction()`.
  - Timing/test primitives: `QSignalSpy`, `QTimer`, `QTRY_COMPARE`, `qWaitForWindowActive`, synthesized mouse events.
- Dependencies:
  - Public Qt modules: `QTest`, `QToolButton`, `QMenu`, `QAction`, `QStyleOptionToolButton`, `QScreen`, `QLabel`.
  - Private API: `QtWidgets/private/qapplication_p.h` and `QApplicationPrivate::setActiveWindow`.
- Integration role:
  - Verifies signal routing (`triggered`, `toggled`) between button and default action.
  - Enforces popup-mode auto-selection rules when actions gain menus before/after `setDefaultAction()`.
  - Covers historical bugs (`qtbug_26956`, `qtbug_34759`, empty menu behavior tied to QTBUG-129108).
- Risks:
  - UI-event/timer sensitivity can cause flakiness across compositors/OSes (explicit Wayland skips, macOS blacklist for auto-repeat test).
  - Use of private internals (`QApplicationPrivate`) may require maintenance when internals change.
  - Some checks are style-dependent and use relative comparisons, which can still be fragile under style/plugin variation.
- Study notes:
  - `defaultActionSynced()` is key for bidirectional state propagation expectations.
  - `popupMode()` captures nuanced precedence: implicit mode changes only when user has not explicitly set popup mode.
  - `deleteInHandler()` validates robustness against re-entrancy/lifetime hazards (object deleted during its own signal handling).


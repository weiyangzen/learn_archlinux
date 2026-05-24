# Research: sources/desktop/qtbase/tests/auto/widgets/kernel/qwidgetaction/tst_qwidgetaction.cpp

Source group: `group-016771-863ee40e3ec1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## [sources/desktop/qtbase/tests/auto/widgets/kernel/qwidgetaction/.gitignore](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/widgets/kernel/qwidgetaction/.gitignore)
- **Purpose:** Ignores the built test executable `tst_qwidgetaction` in this test directory.
- **Important symbols/config:** Single ignore entry: `tst_qwidgetaction`.
- **Dependencies:** None.
- **Integration role:** Keeps build artifacts out of version control for this specific autotest target.
- **Risks:** If build output name changes, stale artifacts may stop being ignored.
- **Study notes:** Minimal file; useful only for local build hygiene context.

## [sources/desktop/qtbase/tests/auto/widgets/kernel/qwidgetaction/CMakeLists.txt](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/widgets/kernel/qwidgetaction/CMakeLists.txt)
- **Purpose:** Defines the Qt autotest target for `QWidgetAction`.
- **Important symbols/config:**
  - Standalone guard: `if(NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT)`.
  - Standalone setup: `find_package(Qt6BuildInternals REQUIRED COMPONENTS STANDALONE_TEST)`.
  - Test target: `qt_internal_add_test(tst_qwidgetaction ...)`.
  - Source: `tst_qwidgetaction.cpp`.
  - Linked libs: `Qt::Gui`, `Qt::TestPrivate`, `Qt::Widgets`.
- **Dependencies:** Qt build internals and widget/gui/test-private modules.
- **Integration role:** Hooks this test into Qt’s internal test runner in both in-tree and standalone test builds.
- **Risks:** Use of `Qt::TestPrivate` implies dependence on private test APIs, which may be less stable than public APIs.
- **Study notes:** Confirms this test is intentionally widget-heavy and requires GUI-capable test environment.

## [sources/desktop/qtbase/tests/auto/widgets/kernel/qwidgetaction/tst_qwidgetaction.cpp](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/widgets/kernel/qwidgetaction/tst_qwidgetaction.cpp)
- **Purpose:** Regression/behavior test suite for `QWidgetAction` lifecycle, ownership, visibility, enablement, popup behavior, and crash resistance.
- **Important symbols/config:**
  - Test class: `tst_QWidgetAction` with slots `defaultWidget`, `visibilityUpdate`, `customWidget`, `keepOwnership`, `visibility`, `setEnabled`, `popup`, `releaseWidgetCrash`.
  - `initTestCase()` disables `Qt::UI_AnimateMenu` and `Qt::UI_AnimateCombo` to reduce popup/leak-check interference.
  - `cleanup()` asserts `QApplication::topLevelWidgets().isEmpty()` after each test.
  - Helper subclasses:
    - `ComboAction` overrides `createWidget()` to produce per-container `QComboBox` instances.
    - `CrashedAction` overrides `createWidget()` to exercise crash path on window teardown.
  - Async handling: `QTRY_VERIFY`, `qApp->processEvents()`, `QCoreApplication::sendPostedEvents(..., QEvent::DeferredDelete)`, `QTimer::singleShot`.
- **Dependencies:**
  - Qt test framework (`QTest`, `QTEST_MAIN`, private `qtesthelpers_p.h` with `setFrameless`).
  - Widgets stack: `QToolBar`, `QComboBox`, `QWidgetAction`, `QMenu`, `QMainWindow`, `QMenuBar`, `QLabel`.
  - Event loop timing/deferred delete semantics.
- **Integration role:** Validates `QWidgetAction` contracts against `QToolBar`/`QMenu` integration, especially around ownership transfer, parent changes, delayed show/hide, and destruction order.
- **Key risks covered:**
  - Double-parent/reparent edge cases when the same action is added to multiple toolbars.
  - Visibility sync races due to delayed toolbar layout updates.
  - Ownership leaks or premature deletes (`QPointer` checks).
  - Attribute propagation correctness (`Qt::WA_ForceDisabled` should not be incorrectly set on default widgets).
  - Historical crash-on-release path (`releaseWidgetCrash`).
- **Residual/test risks:**
  - Timing sensitivity in event-driven assertions can still be platform-dependent.
  - Comments indicate one unsupported path (“not supposed to work”) is still exercised for guard behavior.
- **Study notes:**
  - Distinguish responsibilities: `QWidgetAction` manages widget creation/ownership; `QToolBar` manages visibility sync.
  - This file is a strong reference for expected default-widget semantics when containers are added/removed/destroyed.



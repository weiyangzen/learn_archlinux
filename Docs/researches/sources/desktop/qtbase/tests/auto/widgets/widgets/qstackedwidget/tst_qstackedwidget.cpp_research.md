# Research: sources/desktop/qtbase/tests/auto/widgets/widgets/qstackedwidget/tst_qstackedwidget.cpp

Source group: `group-016834-ca3d619206f2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/auto/widgets/widgets/qstackedwidget/.gitignore`

- **Purpose**: Ignores the built test executable `tst_qstackedwidget` in this test directory.
- **Important symbols/config**: Single ignore entry: `tst_qstackedwidget`.
- **Dependencies**: None (Git metadata behavior only).
- **Integration role**: Keeps local/build artifacts out of version control for this specific auto test target.
- **Risks**: If build output name changes, ignore rule may become stale and binaries could appear as untracked files.
- **Study notes**: Minimal per-test ignore pattern (not a broad wildcard), indicating controlled artifact naming.

---

### FILE: `sources/desktop/qtbase/tests/auto/widgets/widgets/qstackedwidget/CMakeLists.txt`

- **Purpose**: Defines build configuration for the `tst_qstackedwidget` Qt widget auto-test.
- **Important symbols/config**:
  - Conditional standalone setup:
    - `if(NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT)`
    - `find_package(Qt6BuildInternals REQUIRED COMPONENTS STANDALONE_TEST)`
  - Test target:
    - `qt_internal_add_test(tst_qstackedwidget ...)`
    - Source: `tst_qstackedwidget.cpp`
    - Linked libs: `Qt::Gui`, `Qt::Widgets`, `Qt::WidgetsPrivate`
- **Dependencies**:
  - Public Qt modules: Gui, Widgets
  - Private Qt API linkage: `Qt::WidgetsPrivate` (test depends on internal behavior/contracts)
  - Qt build internals for standalone mode
- **Integration role**: Hooks this test into Qt’s internal test infrastructure and also supports out-of-tree standalone execution.
- **Risks**:
  - Private module dependency can be brittle across internal refactors.
  - Standalone-vs-in-tree branch must stay aligned with Qt build system conventions.
- **Study notes**: This is a standard Qt auto-test CMake pattern with minimal custom logic.

---

### FILE: `sources/desktop/qtbase/tests/auto/widgets/widgets/qstackedwidget/tst_qstackedwidget.cpp`

- **Purpose**: Regression and behavior tests for `QStackedWidget`, including sizing, index/widget setters, focus handling across page switches, and `widgetAdded` signal emission.
- **Important symbols/config**:
  - Test class: `tst_QStackedWidget` with slots:
    - `getSetCheck()`
    - `testMinimumSize()`
    - `dynamicPages()`
    - `widgetAdded()`
  - Helper page class: `TestPage` (creates/destroys `QLineEdit` children on show/hide; supports static/dynamic widget lifecycles)
  - Qt test macros/APIs:
    - `QTEST_MAIN`
    - `QVERIFY`, `QCOMPARE`, `QTRY_COMPARE`
    - `QSignalSpy`
    - `QSKIP` for Wayland in `dynamicPages()`
- **Dependencies**:
  - Qt Test (`QTest`)
  - Widgets stack: `QStackedWidget`, layouts, line edits, push buttons
  - Application focus APIs: `QApplication::focusWidget()`
  - Platform check via `QGuiApplication::platformName()`
- **Integration role**:
  - Guards against historical bugs (commented references: task 95319, 128939, QTBUG-18242).
  - Validates runtime behavior that spans layout sizing, focus restoration, child deletion timing, and signal payload correctness.
- **Risks**:
  - `dynamicPages()` is platform-sensitive and currently skipped on Wayland, leaving a known behavior gap there.
  - Manual heap allocations in tests (`new QWidget`, `new TestPage`) rely on parent ownership or test teardown; changes to ownership assumptions could leak/crash.
  - Disabled block in `getSetCheck()` documents unresolved semantic mismatch for null `setCurrentWidget`.
- **Study notes**:
  - Focus-restoration checks are the most integration-heavy part; they combine event loop timing, window activation, and page lifecycle.
  - `widgetAdded()` verifies index argument semantics for `addWidget` and out-of-range `insertWidget` normalization (e.g., `100` inserted at end).


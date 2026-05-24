# Research: sources/desktop/qtbase/tests/auto/widgets/widgets/qmainwindow/tst_qmainwindow.cpp

Source group: `group-016815-85bc93fbfa37`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/auto/widgets/widgets/qmainwindow/.gitignore`
- **Purpose:** Ignores the generated test executable `tst_qmainwindow`.
- **Important symbols/configuration:** Single ignore entry: `tst_qmainwindow`.
- **Dependencies:** Build output naming from Qt test target.
- **Integration role:** Keeps test build artifacts out of VCS for this test directory.
- **Risks:** If output name changes, ignore rule may go stale.
- **Study notes:** Minimal file; mainly confirms expected local binary name.

### `sources/desktop/qtbase/tests/auto/widgets/widgets/qmainwindow/BLACKLIST`
- **Purpose:** Temporarily excludes a specific test case in a specific CI environment.
- **Important symbols/configuration:** Section `[QTBUG52175_tabifiedDockWidgetActivated]` with `macos arm ci`.
- **Dependencies:** Qt test blacklist mechanism and CI platform tags.
- **Integration role:** Prevents known unstable/failing case from blocking macOS ARM CI runs.
- **Risks:** Coverage gap for `tabifiedDockWidgetActivated` on that platform; blacklist can become permanent technical debt.
- **Study notes:** Tie this entry to bug lifecycle; remove once fixed and stable.

### `sources/desktop/qtbase/tests/auto/widgets/widgets/qmainwindow/CMakeLists.txt`
- **Purpose:** Defines and wires the `tst_qmainwindow` auto test target.
- **Important symbols/configuration:** `qt_internal_add_test(tst_qmainwindow ...)` with source `tst_qmainwindow.cpp`.
- **Dependencies:** `Qt::Gui`, `Qt::Widgets`, `Qt::WidgetsPrivate`; standalone-test bootstrap via `Qt6BuildInternals` when not building inside full Qt tree.
- **Integration role:** Build-system entry point that registers this test in Qt’s test suite.
- **Risks:** Uses `Qt::WidgetsPrivate`, so internals/API shifts can break test compilation.
- **Study notes:** The standalone conditional keeps this test runnable both in-tree and standalone.

### `sources/desktop/qtbase/tests/auto/widgets/widgets/qmainwindow/tst_qmainwindow.cpp`
- **Purpose:** Comprehensive behavioral/regression test suite for `QMainWindow` layout/state machinery (toolbars, dock widgets, menu/status/central widget ownership, geometry/state restore, separator hit-testing, historical QTBUG regressions).
- **Important symbols/configuration:**
  - `tst_QMainWindow` test class with many `private slots` as test cases.
  - Serialized historical state fixtures: `restoreData41/42/43` for backward-compatibility restore validation.
  - Event-simulation helpers: `CToolBarTimer`, `CMainWindowTimer` for drag/click timing scenarios.
  - Layout helpers: `findWidgetRecursively`, `AddDockWidget`, `MoveSeparator`, `dockWidgetGeometries`, `COMPARE_DOCK_WIDGET_GEOS`.
  - Conditional blocks: `QT_BUILD_INTERNAL`, `QT_CONFIG(dockwidget)`, `QT_CONFIG(tabbar)`, `Q_OS_MACOS`, `QT_NO_CURSOR`.
- **Dependencies:**
  - Public Qt test/UI APIs: `QTest`, `QSignalSpy`, `QMainWindow`, `QDockWidget`, `QToolBar`, `QMenuBar`, `QStatusBar`, etc.
  - Private internals: `qmainwindowlayout_p.h`, `qdockarealayout_p.h`, `qtoolbarlayout_p.h`, `qtoolbarextension_p.h`.
  - Runtime assumptions around exposure/activation and style metrics.
- **Integration role:** Acts as both API contract test and white-box regression net for `QMainWindow` internals in `qtbase` widgets.
- **Risks:**
  - Timing-sensitive/flaky behavior (`qWait`, window expose waits, 150ms restored-state timeout logic).
  - Platform/style dependence (fullscreen auto-maximize, separator metric, macOS unified title/toolbar behavior).
  - Brittle checks tied to warning strings and private structures.
  - Large embedded binary state blobs are opaque and hard to maintain.
- **Study notes:**
  - Test coverage is strongest around ownership semantics, signal emission no-op behavior, and dock/toolbar topology changes.
  - Internal-only tests provide deeper guarantees but increase churn risk when layout internals evolve.
  - BLACKLISTed `QTBUG52175_tabifiedDockWidgetActivated` directly corresponds to one guarded test in this file.


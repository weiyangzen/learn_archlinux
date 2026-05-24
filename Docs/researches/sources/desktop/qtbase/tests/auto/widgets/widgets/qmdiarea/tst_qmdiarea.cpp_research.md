# Research: sources/desktop/qtbase/tests/auto/widgets/widgets/qmdiarea/tst_qmdiarea.cpp

Source group: `group-016816-7488b6e15487`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/auto/widgets/widgets/qmdiarea/.gitignore`
- **Purpose:** Ignore local build artifact for this test directory.
- **Important symbol/config:** `tst_qmdiarea` (the test executable name).
- **Integration role:** Keeps generated test binary out of version control during local/CI builds.
- **Risk/study note:** If target name changes in CMake, this ignore entry can become stale.

### `sources/desktop/qtbase/tests/auto/widgets/widgets/qmdiarea/BLACKLIST`
- **Purpose:** Platform-specific expected-failure/skip list for unstable or known-broken test cases.
- **Important entries:**
- `tileSubWindows` skipped on `centos`, `opensuse-leap`, `macos`.
- `resizeTimer`, `updateScrollBars` skipped on `macos`.
- Multiple activation/list tests skipped on `android` (`subWindowActivated`, `subWindowActivated2`, `addAndRemoveWindows`, `activateNextAndPreviousWindow`, `subWindowList`).
- Bug reference: `QTBUG-87420`.
- **Integration role:** Works with Qt test infrastructure to prevent known platform issues from failing CI signal.
- **Risk/study note:** Blacklist drift can hide regressions if entries remain after underlying bugs are fixed.

### `sources/desktop/qtbase/tests/auto/widgets/widgets/qmdiarea/CMakeLists.txt`
- **Purpose:** Define and configure `tst_qmdiarea` auto-test target.
- **Important symbols/configuration:**
- Bootstraps standalone mode with `Qt6BuildInternals` when not inside full Qt build.
- `qt_internal_add_test(tst_qmdiarea ...)` with source `tst_qmdiarea.cpp`.
- Compile defines: `QT_NO_CAST_FROM_ASCII`, `QT_NO_CAST_TO_ASCII`.
- Core link deps: `Qt::Gui`, `Qt::GuiPrivate`, `Qt::Widgets`, `Qt::WidgetsPrivate`.
- Conditional deps:
- `Qt::OpenGL` when target exists.
- `${FWSecurity}` on Apple.
- **Integration role:** Ensures test is built in both in-tree Qt builds and standalone test workflows.
- **Risk/study note:** Private module linkage (`GuiPrivate`, `WidgetsPrivate`) increases internal API coupling.

### `sources/desktop/qtbase/tests/auto/widgets/widgets/qmdiarea/tst_qmdiarea.cpp`
- **Purpose:** Comprehensive behavioral/regression test suite for `QMdiArea`/`QMdiSubWindow` (activation, ordering, tiling/cascading, tabbed mode, native windows, scrollbars, and historical bug regressions).
- **Important symbols/configuration:**
- `DefaultWindowFlags`: canonical expected flags for added subwindows.
- Helper utilities:
- `tabBetweenSubWindowsIn(...)`: simulates Ctrl/Cmd+Tab switching and validates rubber-band preview geometry.
- `tabBarShapeFrom(...)`: maps `QTabWidget` shape/position to `QTabBar::Shape`.
- `cascadedDeltaY(...)`: style-aware cascade offset computation.
- `verifyArrangement(...)`: validates tile/cascade placement against expected index order.
- Test fixture: `tst_QMdiArea` with `cleanup()` asserting no leaked top-level widgets.
- Support classes: `MyChild`, `LargeWidget`, `MySubWindow`, `EventSpy`.
- Data-driven tests: `subWindowActivated_data`, `subWindowList_data`, `resizeMaximizedChildWindows_data`, `setActivationOrder_data`, `setTabPosition_data`, `qtbug92240_title_data`.
- **Dependencies:**
- QtTest (`QTest`, `QSignalSpy`, QTRY macros).
- Qt Widgets stack (`QMdiArea`, `QMdiSubWindow`, `QMainWindow`, `QTabBar`, etc.).
- Private API: `QtWidgets/private/qapplication_p.h` (`QApplicationPrivate::setActiveWindow`), indicating internal-behavior testing.
- Optional OpenGL path for `nativeSubWindows` checks on Windows (`QOpenGLContext` type guard).
- **Integration role:**
- Validates semantics of subwindow lifecycle, activation history/stacking orders, viewport replacement, minimize/maximize behavior, tabbed-view state propagation (`tabsClosable`, `tabsMovable`, `tabPosition`, `tabShape`), and native handle propagation.
- Encodes bug regressions (`QTBUG-25298`, `QTBUG-58520`, `QTBUG-92240`, etc.) and platform-condition skips (`wayland`, `macOS`, `xcb` quirks).
- **Risks:**
- Timing-sensitive behavior (`qWait`, `processEvents`, window manager focus) can cause CI flakiness.
- Platform/style-specific assertions (title bar metrics, transient scrollbars, native windows) are brittle across WM/style backends.
- Private API usage may break with internal refactors even when public behavior is unchanged.
- **Study notes:**
- Key conceptual axes: `activationOrder` vs `subWindowList(order)` vs visual arrangement.
- Option interactions worth tracking: `DontMaximizeSubWindowOnActivation`, tabbed view mode, stays-on-top hints.
- Many tests are effectively state-machine checks (show/hide/minimize/maximize/close transitions + emitted `subWindowActivated` signal).


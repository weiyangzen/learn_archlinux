# Research: sources/desktop/qtbase/tests/auto/widgets/widgets/qtabwidget/tst_qtabwidget.cpp

Source group: `group-016837-12855d70275e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/widgets/widgets/qtabwidget/.gitignore`

- **Purpose:** Ignores the built test executable `tst_qtabwidget` in this test directory.
- **Important symbols/configuration:** Single ignore entry: `tst_qtabwidget`.
- **Dependencies:** None directly; behavior depends on Git ignore mechanics and local build output naming.
- **Integration role:** Keeps repository clean when building/running this specific Qt auto-test locally.
- **Risks:** If build artifact names change (platform/config suffixes), extra binaries may appear as untracked files.
- **Study notes:** Confirms this folder is expected to produce one primary test binary.

## FILE: `sources/desktop/qtbase/tests/auto/widgets/widgets/qtabwidget/CMakeLists.txt`

- **Purpose:** Declares and configures the `tst_qtabwidget` auto-test target.
- **Important symbols/configuration:**
- `qt_internal_add_test(tst_qtabwidget ...)` registers the test with source `tst_qtabwidget.cpp`.
- `INCLUDE_DIRECTORIES ..` enables access to neighboring test helpers/private headers if needed.
- Links `Qt::Gui`, `Qt::Widgets`, `Qt::WidgetsPrivate`.
- Conditional Windows extension links `user32`.
- Standalone-test bootstrap path guarded by `if(NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT)`.
- **Dependencies:** Qt internal CMake API, Qt Widgets module, private widget APIs, Win32 `user32` on Windows.
- **Integration role:** Connects this test into QtBase’s auto-test infrastructure and platform-specific linkage.
- **Risks:** Reliance on `Qt::WidgetsPrivate` can make tests sensitive to private API/internal refactors.
- **Study notes:** `user32` linkage aligns with Win-specific desktop visibility/paint-event behavior used in source.

## FILE: `sources/desktop/qtbase/tests/auto/widgets/widgets/qtabwidget/tst_qtabwidget.cpp`

- **Purpose:** Comprehensive behavioral regression test suite for `QTabWidget` (tab lifecycle, selection, visibility, keyboard/mouse interaction, sizing, painting, and signal semantics).
- **Important symbols/configuration:**
- `Q_CHECK_PAINTEVENTS` macro: on Windows, skips paint test when desktop is not visible.
- `QTabWidgetChild`: overrides `tabInserted`/`tabRemoved` to verify insertion/removal callbacks.
- `tst_QTabWidget` test object with many `private slots` covering API and UX interactions.
- `RemoveTabObject`: captures `count()` during `currentChanged` to verify signal-time consistency.
- `PaintCounter`: counts `paintEvent`s to detect over-repainting when switching tabs.
- `QTEST_MAIN(tst_QTabWidget)` sets up Qt Test entry point.
- **Dependencies:**
- Qt Test (`QTest`, `QSignalSpy`, key/mouse simulation, wait helpers).
- Qt Widgets (`QTabWidget`, `QTabBar`, layouts, labels, icons).
- Platform APIs (`qt_windows.h`, `SwitchDesktop`/thread desktop on Win).
- Runtime environment behavior (Wayland-specific skip in paint test).
- **Integration role:** Guards `QTabWidget` contract across public API and key user-visible behavior; validates signal emissions and geometry semantics likely relied on by downstream Qt apps.
- **Risks:**
- Timing-sensitive waits (`qWait(100/1000/2000)`) may be flaky on slow/loaded CI.
- Platform variance acknowledged (Wayland skip, macOS/Windows paint-count tolerances), but still fragile around compositor/window-manager behavior.
- Some tests use legacy `NULL` style and broad mouse-button iteration up to `Qt::MaxMouseButton`; behavior may vary with backend/input stack changes.
- Uses private module linkage indirectly via test target, increasing coupling to internal behavior.
- **Study notes:**
- Key coverage areas: invalid-argument handling, state transitions (`currentIndex/currentWidget`), visibility/enabled navigation rules, tab movement identity preservation, auto-hide size impact.
- `checkHiddenTab` and `keyboardNavigation` encode expected Ctrl+Tab traversal semantics with hidden/disabled tabs.
- `setCurrentBeforeShow` validates pre-show selection geometry across all `TabPosition` values.


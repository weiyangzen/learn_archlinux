# Research: sources/desktop/qtbase/tests/manual/widgets/styles/CMakeLists.txt

Source group: `group-017383-bfdac587eba3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/tests/manual/widgets/styles/CMakeLists.txt`
- **Purpose**: Defines a Qt-internal manual test executable `tst_manual_styles` for widget style inspection.
- **Important symbols/config**:
  - `qt_internal_add_manual_test(tst_manual_styles ...)`
  - `SOURCES main.cpp`
  - `LIBRARIES Qt::Widgets`
- **Dependencies**: Qt Widgets module only (explicitly linked).
- **Integration role**: Build-system entry for CMake-based Qt builds; wires this manual GUI test into Qt’s manual test suite.
- **Risks**:
  - If source list diverges from `styles.pro`, CMake and qmake builds may behave differently.
  - Depends on internal Qt CMake API (`qt_internal_add_manual_test`), so portability outside Qt repo is limited.
- **Study notes**:
  - This target is clearly not an automated unit test; it is intended for human visual verification across styles/platforms.

## `sources/desktop/qtbase/tests/manual/widgets/styles/main.cpp`
- **Purpose**: Manual GUI “Style Tester” that visualizes `QStyle` outputs: standard icons/pixmaps, style hints, pixel metrics, and palette colors.
- **Important symbols/config**:
  - `formatEnumValue(Enum)` strips `QDebug` enum wrapper text for readable names.
  - `StyleIconEntry`, `styleIconEntries()` enumerate and alphabetize `QStyle::StandardPixmap`.
  - Page factories:
    - `createStandardIconPage()`
    - `createStandardPixmapPage()`
    - `createHintsPage()`
    - `createMetricsPage()`
    - `createColorsPage()`
  - `MainWindow` (`Q_OBJECT`) with `updateDescription()` showing Qt version, platform, style, DPR, DPI, screen.
  - `QObject::connect(mw.windowHandle(), &QWindow::screenChanged, ...)` refreshes runtime description on screen move/change.
- **Dependencies**:
  - Qt Widgets + GUI classes: `QApplication`, `QStyle`, `QPalette`, `QWindow`, layouts, text widgets, tabs, menus.
  - MOC generation via `Q_OBJECT` and `#include "main.moc"`.
- **Integration role**:
  - Runtime inspection tool for style/plugin/platform regressions (especially visual and metric differences).
  - Useful for validating high-DPI and multi-screen behavior contextually.
- **Risks**:
  - Enum iteration assumes contiguous enum values from `0` to specific sentinel constants; future enum layout changes could omit/new values unexpectedly.
  - `mw.windowHandle()` is used after `show()`, which is typically safe, but still relies on native window creation timing.
  - Manual test only; no assertions, so regressions depend on human interpretation.
- **Study notes**:
  - Compare outputs across styles (`style()->objectName()`), platforms, and DPI settings to detect rendering/metric drift.
  - Icon page reports `availableSizes()` and rendered size; useful for diagnosing theme/icon engine issues.

## `sources/desktop/qtbase/tests/manual/widgets/styles/styles.pro`
- **Purpose**: Legacy qmake project definition for the same manual test app.
- **Important symbols/config**:
  - `TEMPLATE = app`
  - `QT = widgets`
  - `TARGET = tst_manual_styles`
  - `CONFIG += cmdline c++11`
  - `SOURCES += main.cpp`
- **Dependencies**: Qt Widgets via qmake module declaration.
- **Integration role**: Maintains qmake build path alongside CMake for compatibility in Qt development workflows.
- **Risks**:
  - Potential drift from CMake config (flags, sources, linked modules).
  - `c++11` may become stale relative to evolving Qt/toolchain defaults.
- **Study notes**:
  - Presence of both CMake and qmake files indicates transitional/dual build support; consistency checks between them are important.


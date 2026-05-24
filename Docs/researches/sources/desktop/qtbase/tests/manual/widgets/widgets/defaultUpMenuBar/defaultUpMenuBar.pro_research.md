# Research: sources/desktop/qtbase/tests/manual/widgets/widgets/defaultUpMenuBar/defaultUpMenuBar.pro

Source group: `group-017386-26ce9f894b0c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/manual/widgets/widgets/defaultUpMenuBar/CMakeLists.txt`

- **Purpose**: Defines a Qt manual test executable `defaultUpMenuBar` for widget/menu bar behavior testing.
- **Important symbols/config**:
  - `qt_internal_add_manual_test(defaultUpMenuBar ...)`
  - `GUI` target type
  - `SOURCES main.cpp`
  - `LIBRARIES Qt::Gui Qt::GuiPrivate Qt::Widgets`
- **Dependencies**:
  - Public Qt GUI/widgets modules plus `Qt::GuiPrivate` (internal/private API usage).
- **Integration role**:
  - CMake-side build entry for QtBase manual test suite under widgets/manual tests.
- **Risks**:
  - Private module linkage (`GuiPrivate`) can be fragile across internal refactors/platform changes.
- **Study notes**:
  - Compare with the `.pro` file for qmake parity; this file is the authoritative path in CMake builds.

### `sources/desktop/qtbase/tests/manual/widgets/widgets/defaultUpMenuBar/defaultUpMenuBar.pro`

- **Purpose**: qmake project definition for the same manual test app.
- **Important symbols/config**:
  - `QT += widgets gui-private`
  - `TEMPLATE = app`
  - `TARGET = defaultUpMenuBar`
  - `SOURCES += main.cpp`
- **Dependencies**:
  - `widgets` and `gui-private` mirror CMake’s `Qt::Widgets` + `Qt::GuiPrivate`.
- **Integration role**:
  - Legacy/parallel build-system support for running the manual test outside CMake flows.
- **Risks**:
  - Potential drift versus CMake file if one side changes modules/sources and the other is not updated.
- **Study notes**:
  - Useful when validating historical qmake-based test workflows in Qt repos.

### `sources/desktop/qtbase/tests/manual/widgets/widgets/defaultUpMenuBar/main.cpp`

- **Purpose**: Manual UI test to verify `QMenuBar` popup direction/layout correctness for top and bottom menu bars, especially on multi-screen setups including negative coordinates.
- **Important symbols/config**:
  - `MainWindow : QMainWindow`
  - Top menubar: `menuBar()->setNativeMenuBar(false)`
  - Bottom menubar: separate `QMenuBar`, `setDefaultUp(true)`, `setNativeMenuBar(false)`, bottom alignment in `QVBoxLayout`
  - Frameless window: `setWindowFlags(... | Qt::FramelessWindowHint)`
  - Multi-screen loop: `for (QScreen *screen : QApplication::screens())`
  - Windows-only private native hook:
    - `QNativeInterface::Private::QWindowsWindow`
    - `setHasBorderInFullScreen(true)`
- **Dependencies**:
  - Qt Widgets/Gui, QPA private headers:
    - `<QtGui/qpa/qplatformwindow.h>`
    - `<QtGui/qpa/qplatformwindow_p.h>`
  - Platform-conditional Windows private native interface.
- **Integration role**:
  - Manual regression/behavior probe for menu popup placement across display geometries and fullscreen/frameless conditions.
- **Risks**:
  - Uses private APIs/QPA internals, so behavior and compilation may change with Qt internals.
  - `windows` list is never populated; `qDeleteAll(windows)` currently does nothing (lifetime leak masked by process exit).
  - Action objects are reused across multiple `QMenu`s; ownership/association semantics can be subtle and worth checking during behavior changes.
  - Manual test only; no automated assertions.
- **Study notes**:
  - Repro guidance in header comment is key: arrange a secondary screen in negative coordinates.
  - `setNativeMenuBar(false)` forces in-window rendering, crucial for consistent cross-platform popup-direction testing.
  - `setDefaultUp(true)` on bottom menu bar is the core behavior under test (menus opening upward).


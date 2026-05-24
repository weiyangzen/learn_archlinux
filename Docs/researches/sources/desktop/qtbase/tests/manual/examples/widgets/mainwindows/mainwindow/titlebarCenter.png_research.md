# Research: sources/desktop/qtbase/tests/manual/examples/widgets/mainwindows/mainwindow/titlebarCenter.png

Source group: `group-017131-c5eab1d19a5c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/manual/examples/widgets/mainwindows/mainwindow/CMakeLists.txt`
- **Purpose:** CMake build/install recipe for the `mainwindow` Qt Widgets manual example.
- **Important symbols/config:** `qt_add_executable(mainwindow ...)`, `find_package(Qt6 ... Core Gui Widgets)`, `qt_add_resources(... PREFIX "/res")`, platform flags `WIN32_EXECUTABLE` and `MACOSX_BUNDLE`.
- **Dependencies:** Qt6 `Core`, `Gui`, `Widgets`; source files `main.cpp`, `mainwindow.*`, `toolbar.*`, `colorswatch.*`; PNG assets.
- **Integration role:** Defines runtime artifact and embeds resources so `:/res/...` loads work in `BlueTitleBar` and dock icon setup.
- **Risks:** Resource/file list must stay in sync with code and `.qrc`/qmake config; mismatch breaks runtime pixmap loading.
- **Study notes:** This project keeps both CMake and qmake metadata (`mainwindow.pro`) for parallel build-system support.

### `sources/desktop/qtbase/tests/manual/examples/widgets/mainwindows/mainwindow/colorswatch.cpp`
- **Purpose:** Implements dock-widget behavior demo (`ColorSwatch`) plus custom dock content (`ColorDock`) and custom title bar (`BlueTitleBar`).
- **Important symbols/config:** `bgColorForName`, `fgColorForName`, `ColorDock::changeSizeHints()`, `ColorSwatch` action groups for features/areas/placement/tab/split, `BlueTitleBar::updateMask()`.
- **Dependencies:** Qt Widgets stack (`QDockWidget`, `QMenu`, `QActionGroup`, dialogs/layouts/painting); external `render_qt_text()` from `main.cpp`; resources `:/res/titlebar*.png`.
- **Integration role:** Supplies per-color dock widgets used by `MainWindow::setupDockWidgets()`, including interactive context menus and title-bar feature toggles.
- **Risks:** `parentWidget()` assumptions in size-hint dialog and mask logic rely on expected widget hierarchy; custom title-bar click zones are hardcoded pixel math and sensitive to asset/layout changes.
- **Study notes:** Uses `QSignalBlocker` to avoid recursive signal effects while syncing checked states; has debug-only size hint overlay path (`DEBUG_SIZEHINTS`).

### `sources/desktop/qtbase/tests/manual/examples/widgets/mainwindows/mainwindow/colorswatch.h`
- **Purpose:** Declares `ColorSwatch` (`QDockWidget` subclass) and `BlueTitleBar` (`QWidget` subclass).
- **Important symbols/config:** Slot surface for toggling dock features, area permissions, placement, split/tab operations; `setCustomSizeHint`; `updateMask()` slot.
- **Dependencies:** `QDockWidget`, forward-declared `QAction`, `QActionGroup`, `QMenu`.
- **Integration role:** Public API consumed by `MainWindow` setup code when constructing demo dock widgets.
- **Risks:** Many UI-control slots map directly to dock behavior; behavior correctness depends on signal wiring in `.cpp`.
- **Study notes:** Header cleanly separates dock management (ColorSwatch) from visual title-bar specialization (BlueTitleBar).

### `sources/desktop/qtbase/tests/manual/examples/widgets/mainwindows/mainwindow/main.cpp`
- **Purpose:** Application entry point; draws stylized Qt glyph path (`render_qt_text`) and parses custom dock size hints from CLI.
- **Important symbols/config:** `render_qt_text(QPainter*, int, int, const QColor&)`, `parseCustomSizeHints()`, accepted arg form `-SizeHint<color> <w>x<h>`.
- **Dependencies:** `QApplication`, `QPainterPath`, `MainWindow`.
- **Integration role:** Exports `render_qt_text` used by toolbar icon generation and dock painting; instantiates `MainWindow(customSizeHints)`.
- **Risks:** CLI parser is strict and fails entire parse on unknown arg/format; help and error both go through `usage()`.
- **Study notes:** Rendering path is normalized then scaled to widget/icon size, giving consistent vector-like visuals across contexts.

### `sources/desktop/qtbase/tests/manual/examples/widgets/mainwindows/mainwindow/mainwindow.cpp`
- **Purpose:** Implements main demo window: menu bar, toolbars, dock-widget setup, layout persistence, runtime dock create/destroy, and About dialog.
- **Important symbols/config:** `setupToolBar`, `setupMenuBar`, `setupDockWidgets`, `setDockOptions`, `saveLayout`, `loadLayout`, `createDockWidget`, `destroyDockWidget`.
- **Dependencies:** `ColorSwatch`, `BlueTitleBar`, `ToolBar`, many Qt Widgets classes, `:/res/qt.png`.
- **Integration role:** Central orchestrator wiring all example components and exposing most manual test interactions.
- **Risks:** Layout save format stores geometry size in one byte (`putChar((uchar)geo_data.size())`), which can truncate for large geometry payloads; load assumes this custom format exactly.
- **Study notes:** Uses `restoreDockWidget()` path for “Restore” location to exercise dock state restoration semantics with dynamically created widgets.

### `sources/desktop/qtbase/tests/manual/examples/widgets/mainwindows/mainwindow/mainwindow.h`
- **Purpose:** Declares `MainWindow` API and state.
- **Important symbols/config:** `CustomSizeHintMap` (`QMap<QString,QSize>`), slots for layout persistence, dock options, dynamic dock lifecycle.
- **Dependencies:** `QMainWindow`, Qt containers/types, `ToolBar` forward usage.
- **Integration role:** Contract between startup (`main.cpp`) and implementation (`mainwindow.cpp`), and root container for toolbar/dock demo objects.
- **Risks:** UI-slot heavy class; action order assumptions in `setDockOptions()` are implementation-coupled.
- **Study notes:** `extraDockWidgets` + `destroyDockWidgetMenu` track dynamically added docks explicitly.

### `sources/desktop/qtbase/tests/manual/examples/widgets/mainwindows/mainwindow/mainwindow.pro`
- **Purpose:** qmake project definition for the same example app.
- **Important symbols/config:** `QT += widgets`, `HEADERS/SOURCES`, `RESOURCES += mainwindow.qrc`, install target under `$$[QT_INSTALL_EXAMPLES]/widgets/mainwindows/mainwindow`.
- **Dependencies:** Qt Widgets and listed source/resource files.
- **Integration role:** Legacy/alternate build path mirroring CMake config.
- **Risks:** Dual build files (`.pro` + CMake) can drift if one list changes and the other is not updated.
- **Study notes:** `requires(qtConfig(combobox))` gates build on combobox feature availability.

### `sources/desktop/qtbase/tests/manual/examples/widgets/mainwindows/mainwindow/mainwindow.qrc`
- **Purpose:** Qt resource collection file mapping image assets into runtime resource system.
- **Important symbols/config:** Prefix `/res`; files `qt.png`, `titlebarLeft.png`, `titlebarCenter.png`, `titlebarRight.png`.
- **Dependencies:** Consumed by code paths loading `:/res/...`.
- **Integration role:** Enables packaged assets independent of filesystem paths.
- **Risks:** Prefix/path mismatch immediately breaks pixmap loads without compile-time error.
- **Study notes:** Resource membership matches CMake `qt_add_resources` list.

### `sources/desktop/qtbase/tests/manual/examples/widgets/mainwindows/mainwindow/qt.png`
- **Purpose:** Icon asset used for alternating dock window icons.
- **Important symbols/config:** PNG binary (IHDR indicates 64x64 RGBA).
- **Dependencies:** Loaded as `QPixmap(":/res/qt.png")` in `MainWindow::setupDockWidgets`.
- **Integration role:** Visual differentiation for some dock widgets.
- **Risks:** Binary asset changes can alter UI clarity; corruption would fail runtime icon load.
- **Study notes:** No source-level semantics beyond resource usage.

### `sources/desktop/qtbase/tests/manual/examples/widgets/mainwindows/mainwindow/titlebarCenter.png`
- **Purpose:** Center strip texture for custom blue dock title bar.
- **Important symbols/config:** PNG binary (1px wide tiled/filled pattern style implied by dimensions).
- **Dependencies:** `BlueTitleBar` uses `QPixmap(":/res/titlebarCenter.png")` and fills center region.
- **Integration role:** Provides repeatable center background for title bar painting.
- **Risks:** Height/style mismatch against left/right caps would create visual seams.
- **Study notes:** Designed to be brush-filled across variable width.

### `sources/desktop/qtbase/tests/manual/examples/widgets/mainwindows/mainwindow/titlebarLeft.png`
- **Purpose:** Left cap image (and mask source) for custom title bar.
- **Important symbols/config:** PNG binary, consumed both as pixmap and mask.
- **Dependencies:** `BlueTitleBar::paintEvent()` and `BlueTitleBar::updateMask()`.
- **Integration role:** Defines rounded/ornamental left edge and contributes to window mask shape.
- **Risks:** Mask alpha/channel details directly affect hit/visible regions when `setMask()` is applied.
- **Study notes:** Asset consistency with `titlebarRight.png` is required for correct cap alignment.

### `sources/desktop/qtbase/tests/manual/examples/widgets/mainwindows/mainwindow/titlebarRight.png`
- **Purpose:** Right cap image (and mask source) for custom title bar with control button region.
- **Important symbols/config:** PNG binary (IHDR width 73, height 21 visible in header dump).
- **Dependencies:** `BlueTitleBar` painting/masking; click handling in `mouseReleaseEvent` uses fixed right-side button geometry.
- **Integration role:** Visual/control anchor for close/float/vertical-toggle pseudo-buttons.
- **Risks:** Hardcoded button offsets (`buttonRight=7`, `buttonWidth=20`) assume current artwork geometry.
- **Study notes:** Any redesign should update click-zone math and mask logic together.

### `sources/desktop/qtbase/tests/manual/examples/widgets/mainwindows/mainwindow/toolbar.cpp`
- **Purpose:** Implements interactive `ToolBar` demo with randomized actions, ordering, movable/placement constraints, and optional embedded spinbox.
- **Important symbols/config:** `genIcon(...)` (calls external `render_qt_text`), `order()`, `randomize()`, `addSpinBox()/removeSpinBox()`, area allow/place slots.
- **Dependencies:** `QToolBar`, `QMenu`, `QActionGroup`, `QRandomGenerator`, `QMainWindow`; `render_qt_text` from `main.cpp`.
- **Integration role:** `MainWindow::setupToolBar()` creates three instances and exposes each toolbar menu under “Tool bars”.
- **Risks:** `order()` relies on `findChildren<QAction*>()` ordering and membership behavior; action reordering logic can be non-obvious for future maintenance.
- **Study notes:** Constructor first creates a button menu action (“One”), then repurposes member `menu` later for toolbar context/config menu.

### `sources/desktop/qtbase/tests/manual/examples/widgets/mainwindows/mainwindow/toolbar.h`
- **Purpose:** Declares `ToolBar` class interface and control slots for toolbar behavior manipulation.
- **Important symbols/config:** Slot groups for ordering/randomization/spinbox, movable flag, allowed areas, explicit placement, and break insertion.
- **Dependencies:** `QToolBar`, forward declarations (`QAction`, `QActionGroup`, `QMenu`, `QSpinBox`).
- **Integration role:** Public contract used by `MainWindow` to instantiate toolbars and mount each `toolbarMenu()`.
- **Risks:** State fields (`spinbox`, `spinboxAction`, action groups) require consistent enable/disable transitions to avoid stale UI controls.
- **Study notes:** Mirrors `ColorSwatch` control pattern, making toolbar and dock manipulation UX structurally parallel.


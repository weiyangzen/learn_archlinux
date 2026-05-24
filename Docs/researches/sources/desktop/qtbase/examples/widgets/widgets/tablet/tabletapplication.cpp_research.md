# Research: sources/desktop/qtbase/examples/widgets/widgets/tablet/tabletapplication.cpp

Source group: `group-013720-ff551c2a0910`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/examples/widgets/widgets/tablet/CMakeLists.txt`
- **Purpose:** CMake build definition for the `qttablet` Qt Widgets example.
- **Important config/symbols:** `find_package(Qt6 ... Core Gui Widgets)`, `qt_add_executable(...)`, `qt_add_resources(...)`, `WIN32_EXECUTABLE`, `MACOSX_BUNDLE`, `qt_generate_deploy_app_script(...)`.
- **Dependencies:** Qt 6 Core/Gui/Widgets, CMake >= 3.16.
- **Integration role:** Assembles all app sources and embeds cursor PNG resources directly into the binary resource system.
- **Risks:** Resource list is duplicated here and in `images.qrc` (qmake path), which can drift.
- **Study notes:** Deployment script generation is enabled with `NO_UNSUPPORTED_PLATFORM_ERROR`, so install behavior is platform-tolerant.

### `sources/desktop/qtbase/examples/widgets/widgets/tablet/images.qrc`
- **Purpose:** Qt resource collection for cursor images.
- **Important config/symbols:** `<qresource>` entries for four `images/cursor-*.png` assets.
- **Dependencies:** Qt resource compiler (primarily in qmake flow via `tablet.pro`).
- **Integration role:** Provides `:/images/...` runtime paths used by cursor update logic.
- **Risks:** Potential divergence from CMake-managed resource list.
- **Study notes:** Path conventions match `QPixmap(":/images/...")` usage in canvas code.

### `sources/desktop/qtbase/examples/widgets/widgets/tablet/main.cpp`
- **Purpose:** Application bootstrap and wiring.
- **Important config/symbols:** `TabletApplication app`, `TabletCanvas`, `app.setCanvas(...)`, `MainWindow`.
- **Dependencies:** `mainwindow.h`, `tabletapplication.h`, `tabletcanvas.h`.
- **Integration role:** Connects custom application event handling with canvas/UI before event loop starts.
- **Risks:** Heap-allocated `TabletCanvas` has no explicit parent at creation; ownership is transferred by `setCentralWidget`.
- **Study notes:** Order matters: canvas is set on app before `exec()` so proximity events can route to canvas logic.

### `sources/desktop/qtbase/examples/widgets/widgets/tablet/mainwindow.cpp`
- **Purpose:** UI shell and menu-driven control surface for canvas behavior.
- **Important config/symbols:** `createMenus()`, non-modal `QColorDialog`, `QActionGroup` + `QAction::data()` mapped to `TabletCanvas::Valuator`, `setEventCompression`.
- **Dependencies:** Qt Widgets classes (`QMenuBar`, `QFileDialog`, `QMessageBox`, etc.) and `TabletCanvas`.
- **Integration role:** Translates user menu actions into canvas state updates (alpha/width/saturation valuators, load/save/clear).
- **Risks:** `clear()` logic is compact and easy to misread; it clears on Discard or successful Save, but not on failed Save/Cancel. Global event attribute changes are process-wide.
- **Study notes:** Uses `Qt::AA_CompressHighFrequencyEvents` in ctor and toggles `Qt::AA_CompressTabletEvents` at runtime to demonstrate event compression effects.

### `sources/desktop/qtbase/examples/widgets/widgets/tablet/mainwindow.h`
- **Purpose:** `MainWindow` class interface.
- **Important config/symbols:** Slots for brush/color/valuator/file actions; members `TabletCanvas *m_canvas`, `QColorDialog *m_colorDialog`.
- **Dependencies:** `QMainWindow`, forward-declared `QColorDialog`, `QAction`, `TabletCanvas`.
- **Integration role:** Declares action handlers consumed by menu wiring in `mainwindow.cpp`.
- **Risks:** Raw pointer members rely on Qt parent/ownership discipline.
- **Study notes:** Dialog is lazily created and reused rather than recreated per action.

### `sources/desktop/qtbase/examples/widgets/widgets/tablet/tablet.pro`
- **Purpose:** qmake project file for the same example.
- **Important config/symbols:** `QT += widgets`, `requires(qtConfig(filedialog))`, `RESOURCES += images.qrc`, `TARGET = qttablet`.
- **Dependencies:** qmake + Qt Widgets + filedialog feature.
- **Integration role:** Legacy/alternate build path parallel to CMake.
- **Risks:** Dual build-system maintenance can cause source/resource mismatch.
- **Study notes:** Explicit comment documents Windows/Wacom issue with target name `tablet.exe`.

### `sources/desktop/qtbase/examples/widgets/widgets/tablet/tabletapplication.cpp`
- **Purpose:** Overrides app-level event dispatch for tablet proximity events.
- **Important config/symbols:** `event(QEvent*)` intercepting `TabletEnterProximity` and `TabletLeaveProximity`.
- **Dependencies:** `QApplication` event system, `QTabletEvent`, `TabletCanvas`.
- **Integration role:** Routes proximity changes to canvas cursor/device update via `setTabletDevice`.
- **Risks:** No null-check before `m_canvas->setTabletDevice(...)`; assumes `setCanvas` already called.
- **Study notes:** Consumes handled proximity events (`return true`) and delegates all else to base class.

### `sources/desktop/qtbase/examples/widgets/widgets/tablet/tabletapplication.h`
- **Purpose:** Declares custom `QApplication` subclass.
- **Important config/symbols:** `bool event(QEvent*) override`, `void setCanvas(TabletCanvas*)`.
- **Dependencies:** `QApplication`, `tabletcanvas.h`.
- **Integration role:** Holds canvas pointer so app-level events can affect widget cursor state.
- **Risks:** Pointer lifetime/initialization assumptions are implicit.
- **Study notes:** Minimal wrapper; behavior is almost entirely in `event()`.

### `sources/desktop/qtbase/examples/widgets/widgets/tablet/tabletcanvas.cpp`
- **Purpose:** Core drawing engine handling tablet input, stroke rendering, and cursor updates.
- **Important config/symbols:** `tabletEvent`, `paintEvent`, `paintPixmap`, `updateBrush`, `updateCursor`, `pressureToWidth`, device-type branching (`Stylus`, `Airbrush`, etc.).
- **Dependencies:** Qt painting/input stack (`QPainter`, `QTabletEvent`, `QPointingDevice`, `QCursor`, `QPixmap/QImage`), `QtMath`.
- **Integration role:** Converts tablet dynamics (pressure/tilt/rotation/pointer type) into pen width, alpha, saturation, and rendered output on an internal pixmap.
- **Risks:** `updateBrush` captures `alpha` before alpha-channel adjustment, then `setHsv(..., alpha)` in saturation branches can overwrite the just-computed alpha; valuator interactions may be unintuitive. Unsupported device types only emit status/warning; behavior fallback may confuse users.
- **Study notes:** High-DPI aware backing store (`devicePixelRatio`), rotation-capable stylus path uses polygon stroke geometry, and resources from `:/images/...` drive cursor icons.

### `sources/desktop/qtbase/examples/widgets/widgets/tablet/tabletcanvas.h`
- **Purpose:** `TabletCanvas` widget interface/state definition.
- **Important config/symbols:** `enum Valuator` (`Pressure`, `TangentialPressure`, `Tilt`, `VTilt`, `HTilt`, `NoValuator`), setters for valuator modes, tablet/painter event overrides.
- **Dependencies:** QWidget + Qt painting/input primitives.
- **Integration role:** Central model/state holder shared by UI actions (`MainWindow`) and event dispatch (`TabletApplication`).
- **Risks:** `setTabletDevice(QTabletEvent*)` directly forwards raw pointer to cursor update path; assumes valid event lifetime at call site.
- **Study notes:** Declares `brushPattern(qreal)` but implementation is not shown in this file set; likely unused or defined elsewhere in full source tree.


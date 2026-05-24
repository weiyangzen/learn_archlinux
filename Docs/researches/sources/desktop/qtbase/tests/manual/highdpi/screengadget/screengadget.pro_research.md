# Research: sources/desktop/qtbase/tests/manual/highdpi/screengadget/screengadget.pro

Source group: `group-017195-3d41faf9c6de`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/manual/highdpi/screengadget/CMakeLists.txt`
- **Purpose:** Defines the `screengadget` manual test binary for Qt high-DPI/screen-geometry inspection.
- **Important symbols/configuration:**  
  - Conditional standalone setup: only calls `cmake_minimum_required`, `project`, and `find_package(Qt6BuildInternals COMPONENTS STANDALONE_TEST)` when not building inside full Qt.  
  - `qt_internal_add_manual_test(screengadget ...)` registers a **manual** test target (not an automated unit test).
  - Sources: `main.cpp`.
  - Linked libs: `Qt::Gui`, `Qt::Widgets`, `Qt::GuiPrivate`.
- **Dependencies:** Qt build internals + private GUI module usage (`GuiPrivate`).
- **Integration role:** Build-system entry point for running this visual diagnostic app in Qt’s manual high-DPI test suite.
- **Risks:** Reliance on private Qt internals can break across refactors/version changes; manual target means no CI assertion coverage.
- **Study notes:** Compare with `.pro` target to track qmake/CMake parity and identify drift during build-system migration.

### `sources/desktop/qtbase/tests/manual/highdpi/screengadget/main.cpp`
- **Purpose:** Interactive/manual visualizer for screen and window geometry across coordinate systems (device-independent vs native), including cursor placement behavior.
- **Important symbols/configuration:**  
  - `ScreenDisplayer` widget is core renderer/controller for geometry overlays.  
  - `paintScreensInRect(..., native)` draws screen rectangles using either `QScreen::geometry()` or `QPlatformScreen::geometry()`.  
  - `setTitle()` compares widget `pos()` with platform-window native top-left and writes both into window title.  
  - Timer-driven refresh via `QBasicTimer` (`start(60, this)`) in `showEvent`/`hideEvent`.  
  - Optional compile-time path `#define TEST_MAP_TO_NATIVE` enables `QGuiApplication::mapToNative/mapFromNative` round-trip cursor marker.  
  - `Controller` widget toggles `displayDeviceIndependentGeometry`, `displayNativeGeometry`, and debug info.
- **Dependencies:**  
  - Public Qt GUI/Widgets APIs (`QApplication`, `QScreen`, `QPainter`, `QCursor`, widgets/layouts).  
  - Private QPA APIs (`qplatformscreen.h`, `qplatformwindow.h`, `qplatformcursor.h`) through `handle()` calls.
- **Integration role:** Manual diagnostics tool in `tests/manual/highdpi`, used by developers to visually validate coordinate mapping and multi-screen behavior.
- **Risks:**  
  - Private QPA API coupling (source compatibility risk).  
  - Manual interpretation required; no pass/fail criteria encoded.  
  - Uses `QWidget::geometry()` for top-level overlays, which may differ from frame/native semantics depending on platform/window manager.  
  - `TEST_MAP_TO_NATIVE` path is disabled by default, so map conversion validation is opt-in compile-time.
- **Study notes:**  
  - Focus on differences between `screen->geometry()` and `screen->handle()->geometry()` in mixed-DPI multi-monitor setups.  
  - Validate cursor overlay behavior against actual pointer under scaling/fractional DPI.  
  - Check whether title-bar debug values match expected native/device-independent transforms per platform backend.

### `sources/desktop/qtbase/tests/manual/highdpi/screengadget/screengadget.pro`
- **Purpose:** qmake build definition for the same manual test app.
- **Important symbols/configuration:**  
  - `QT += widgets gui_private`  
  - `SOURCES += main.cpp`
- **Dependencies:** Widgets module + private GUI module (`gui_private`), matching private header usage in source.
- **Integration role:** Legacy/alternate build-system entry (qmake) for the manual screengadget test.
- **Risks:** Dual build definitions (`.pro` + `CMakeLists.txt`) can diverge over time if updated inconsistently.
- **Study notes:** Keep module/link requirements synchronized with CMake (`Qt::Widgets`, `Qt::Gui`, `Qt::GuiPrivate`) during future maintenance.


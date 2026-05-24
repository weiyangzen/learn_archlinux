# Research: sources/desktop/qtbase/tests/manual/cocoa/qt_on_cocoa/rasterwindow.cpp

Source group: `group-017068-0fa06f0c8d40`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/manual/cocoa/qt_on_cocoa/CMakeLists.txt`
- Purpose: Defines a Qt manual test binary `qt_on_cocoa` for Cocoa/Qt embedding behavior.
- Important configuration: Uses `qt_internal_add_manual_test` with `GUI`; sources are `main.mm`, `rasterwindow.cpp/.h`; links `Qt::Gui`, `Qt::Quick`, `Qt::Widgets`, and `${FWAppKit}`.
- Dependencies: Qt internal CMake macros, Cocoa AppKit framework, Qt GUI stack.
- Integration role: Build-system entry for Qt’s manual Cocoa test suite, parallel to qmake project file.
- Risks: `${FWAppKit}` must be correctly defined in the parent Qt build context; this target is manual-only (not automated verification).
- Study notes: Compare behavior/build flags with the `.pro` file to spot CMake/qmake drift.

### FILE: `sources/desktop/qtbase/tests/manual/cocoa/qt_on_cocoa/main.mm`
- Purpose: Boots a native `NSApplication`, creates an `NSWindow`, and embeds Qt `QWindow`/`QRasterWindow` content inside Cocoa views to test interop and event/render exposure.
- Important symbols: `ContentView` (`drawRect`, `cursorUpdate`), `AppDelegate` (`applicationWillFinishLaunching`, `applicationWillTerminate`), `QGuiApplication *m_app`, `QWindow *m_window`.
- Key behavior/configuration:  
  - Creates Cocoa `NSWindow` and custom `ContentView` with cursor tracking area.  
  - Creates parent `RasterWindow` and child `RasterWindow` (Qt side), sets cursors/geometry.  
  - Embeds native Cocoa `NSTextField` into Qt child via `reinterpret_cast<NSView *>(childWindow->winId())`.  
  - Adds Qt root view into Cocoa content view similarly via `winId()`.  
  - Delayed `makeKeyAndOrderFront` on main queue to test expose-notification handling.
- Dependencies: Objective-C++ (`.mm`), AppKit, GCD (`dispatch_async`), QtGui/QtWidgets.
- Integration role: Main executable entry and cross-toolkit wiring point for the manual test.
- Risks:  
  - Uses older AppKit style mask constants (`NSTitledWindowMask` etc.), potentially outdated on modern macOS SDKs.  
  - Manual memory management patterns (`autorelease`, explicit `new/delete`) can hide lifecycle edge cases.  
  - `winId()` casting to `NSView*` depends on platform/native handle assumptions.
- Study notes: This file is the key reference for Cocoa-first app lifecycle with Qt embedded windows (not Qt-first app lifecycle).

### FILE: `sources/desktop/qtbase/tests/manual/cocoa/qt_on_cocoa/qt_on_cocoa.pro`
- Purpose: qmake equivalent build definition for the same manual test app.
- Important configuration: `TEMPLATE = app`; `OBJECTIVE_SOURCES += main.mm`; includes rasterwindow sources; `LIBS += -framework AppKit`; `QT += gui widgets quick`.
- Dependencies: qmake toolchain, Qt modules (`gui`, `widgets`, `quick`), AppKit.
- Integration role: Legacy/alternate build path versus CMake in Qt test tree.
- Risks: `QT += quick` appears twice (harmless redundancy but signals config drift risk).
- Study notes: Useful for comparing module/link expectations between qmake and CMake setups.

### FILE: `sources/desktop/qtbase/tests/manual/cocoa/qt_on_cocoa/rasterwindow.cpp`
- Purpose: Implements a drawable `QRasterWindow` with backing-store rendering, mouse drawing, keyboard text input, and resize persistence.
- Important symbols/configuration:  
  - Global `colorIndexId` and `colorTable[]` assign per-window background color.  
  - `RasterWindow::initialize()` creates native window and `QBackingStore`, initializes `QImage`.  
  - Input handlers: `mousePressEvent`, `mouseMoveEvent`, `mouseReleaseEvent`, `keyPressEvent`.  
  - Render pipeline: `scheduleRender()` -> `requestUpdate()` -> `event(QEvent::UpdateRequest)` -> `render()`.  
  - `resizeEvent` expands canvas while preserving existing image content.
- Dependencies: `QBackingStore`, `QPainter`, `QImage`, Qt event system, `QRasterWindow`.
- Integration role: Core Qt-rendered surface used by `main.mm` for Cocoa embedding tests.
- Risks:  
  - No destructor shown; `m_backingStore` ownership cleanup depends on class lifecycle handling elsewhere.  
  - `create()` in `initialize()` may force native resources early; useful for test intent but can affect portability assumptions.  
  - Uses `QWindow::event(e)` instead of `QRasterWindow::event(e)` after handling update request; likely intentional but worth checking for subclass semantics.
- Study notes: Demonstrates minimal manual raster rendering loop in Qt windowing, including explicit expose/update flow.

### FILE: `sources/desktop/qtbase/tests/manual/cocoa/qt_on_cocoa/rasterwindow.h`
- Purpose: Declares `RasterWindow` test class extending `QRasterWindow`.
- Important symbols: Overridden mouse/key/expose/resize/event handlers; private `render`, `scheduleRender`, `initialize`; state fields for text, image buffer, last mouse point, color index, backing store.
- Dependencies: `QRasterWindow`, `QImage`; forward/implicit use of `QBackingStore` type pointer.
- Integration role: Public interface consumed by `main.mm`; encapsulates Qt-side drawing/event behavior.
- Risks: Header lacks include guards or `#pragma once` in the provided snippet; correctness may rely on external inclusion patterns or omitted guards.
- Study notes: Small, purpose-built class; good entry point for tracing input-to-render flow before diving into Cocoa host code.


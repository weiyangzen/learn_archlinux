# Research: sources/desktop/qtbase/tests/manual/cocoa/wheelevent/CMakeLists.txt

Source group: `group-017070-0bb37bd1eac6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/manual/cocoa/wheelevent/CMakeLists.txt`
- **Purpose**: Defines a Qt manual test executable named `wheelevent` for Cocoa-related wheel event behavior.
- **Important symbols/config**:
  - `qt_internal_add_manual_test(wheelevent ...)`
  - Sources: `main.cpp`, `window.cpp`, `window.h`
  - Modules/libs: `Qt::CorePrivate`, `Qt::Gui`, `Qt::GuiPrivate`, `Qt::Widgets`
- **Dependencies**: Uses private Qt APIs (`CorePrivate`, `GuiPrivate`), so it is tightly coupled to Qt internals and not a public API sample.
- **Integration role**: Build-system entry for CMake-based Qt test runs; pairs with `wheelevent.pro` for qmake compatibility.
- **Risks**:
  - Private module dependency can break across Qt internal changes.
  - Manual test (not automated assertions), so regressions rely on human observation.
- **Study notes**: This file signals the test is intentionally internal/manual and platform-oriented (Cocoa path under `tests/manual/cocoa`).

### `sources/desktop/qtbase/tests/manual/cocoa/wheelevent/main.cpp`
- **Purpose**: Minimal app bootstrap that launches the `Window` test surface.
- **Important symbols/config**:
  - `QGuiApplication app(argc, argv);`
  - `Window window; window.show();`
  - `return app.exec();`
- **Dependencies**: Includes `QtCore`, `QtWidgets`, and local `window.h`.
- **Integration role**: Entrypoint wiring the event loop to the custom `QWindow` test implementation.
- **Risks**:
  - Uses `QGuiApplication` while including Widgets; acceptable here but mixed stack can confuse expectations.
- **Study notes**: No CLI/options; behavior is entirely in `Window` event handlers.

### `sources/desktop/qtbase/tests/manual/cocoa/wheelevent/wheelevent.pro`
- **Purpose**: qmake build definition for the same manual test.
- **Important symbols/config**:
  - `TEMPLATE = app`
  - `HEADERS += window.h`
  - `SOURCES += window.cpp main.cpp`
  - `QT += core core-private gui gui-private widgets`
- **Dependencies**: Mirrors CMake private/public Qt module usage.
- **Integration role**: Legacy/parallel build-system support to keep the manual test buildable in qmake environments.
- **Risks**:
  - Potential drift with CMake config if one file changes and the other is not updated.
- **Study notes**: Confirms intentional private API reliance across build systems.

### `sources/desktop/qtbase/tests/manual/cocoa/wheelevent/window.cpp`
- **Purpose**: Implements an interactive `QWindow` that draws lines, text, and a scrollable grid; used to inspect wheel event behavior (especially pixel vs angle delta paths).
- **Important symbols/config**:
  - Global color cycling: `static int colorIndexId`, `colorTable[]`
  - Construction/init: `initialize()` sets geometry, size constraints, creates `QBackingStore`, initializes `m_image`
  - Input handlers:
    - Mouse draw: `mousePressEvent`, `mouseMoveEvent`, `mouseReleaseEvent`
    - Wheel logging and scroll update: `wheelEvent`
    - Keyboard text accumulation: `keyPressEvent`
  - Render scheduling: `scheduleRender()`, `timerEvent()` with `startTimer(1)` throttling/coalescing
  - Paint pipeline: `render()` uses `QBackingStore::beginPaint/endPaint/flush`
  - Resize handling: preserves old image content and accounts for `devicePixelRatio()`
- **Dependencies**:
  - Qt GUI/windowing primitives: `QWindow`, `QBackingStore`, `QPainter`, events
  - Widgets header included via `<QtWidgets>`
  - Private include: `<private/qguiapplication_p.h>` (present but not obviously used in shown code)
- **Integration role**: Core behavior file for manual validation of wheel delta semantics and rendering interactions on Cocoa.
- **Risks**:
  - Uses deprecated Qt4-style wheel APIs (`delta()`, `orientation()`) in debug/optional path; may be fragile in newer Qt versions.
  - `useQt4API` is hardcoded `false`; legacy branch is dead unless edited.
  - `scrollOffset` only updates on non-null `pixelDelta()` in active path; devices/platforms providing only `angleDelta()` may appear non-responsive.
  - Timer/event coalescing is minimal; heavy input could still stress repaint behavior.
- **Study notes**:
  - Manual test intent is visible via verbose `qDebug()` output of `delta`, `pixelDelta`, `angleDelta`.
  - Grid offset math (`% gridSpace`) makes wheel scrolling effects visually obvious.
  - High-DPI handling is partially addressed (`devicePixelRatio` in resize/image setup).

### `sources/desktop/qtbase/tests/manual/cocoa/wheelevent/window.h`
- **Purpose**: Declares `Window`, a custom `QWindow` handling input and manual rendering.
- **Important symbols/config**:
  - Constructors for parented window and explicit `QScreen`
  - Overridden handlers: mouse, wheel, key, expose, resize, timer
  - Private helpers: `render()`, `scheduleRender()`, `initialize()`
  - State fields: text buffer, backing image, last mouse position, background index, backing store pointer, render timer id, `scrollOffset`
- **Dependencies**: Publicly includes `<QWindow>` and `<QImage>`; relies on forward/included Qt event types from implementation context.
- **Integration role**: Interface contract for the manual test window logic used by `main.cpp`.
- **Risks**:
  - Raw pointer `QBackingStore *m_backingStore` without visible destructor in this header; ownership is likely parent-managed via QObject tree, but lifecycle assumptions should be verified in full class context.
- **Study notes**:
  - Class is intentionally low-level (`QWindow` + `QBackingStore`) instead of `QWidget`, useful for platform event-path testing.


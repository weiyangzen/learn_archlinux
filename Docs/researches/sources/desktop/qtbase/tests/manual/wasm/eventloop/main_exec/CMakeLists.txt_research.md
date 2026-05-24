# Research: sources/desktop/qtbase/tests/manual/wasm/eventloop/main_exec/CMakeLists.txt

Source group: `group-017347-e2690380024c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/manual/wasm/eventloop/main_exec/CMakeLists.txt`

### Purpose
Defines a **manual Qt test target** named `main_exec` for the WASM event loop area, building a GUI executable from `main.cpp`.

### Important symbols/configuration
- `qt_internal_add_manual_test(main_exec ...)`
  - Marks this as a manual test (not an automated unit test).
- `GUI`
  - Indicates GUI application setup.
- `SOURCES`
  - `main.cpp`
- `LIBRARIES`
  - `Qt::Core`
  - `Qt::Gui`

### Dependencies
- Qt internal CMake API (`qt_internal_add_manual_test`).
- Qt Core/Gui modules.

### Integration role
- Wires the manual behavior demo into QtBase’s WASM manual test suite.
- Ensures the example is built with the right module linkage for event loop behavior validation.

### Risks
- Uses internal Qt CMake function; portability outside Qt’s build system is limited.
- Manual tests can drift if not regularly exercised.

### Study notes
- This file is minimal and intentionally declarative; behavior understanding is entirely in `main.cpp`.

---

## FILE: `sources/desktop/qtbase/tests/manual/wasm/eventloop/main_exec/main.cpp`

### Purpose
Demonstrates how the standard Qt `main()`/`exec()` pattern behaves on Emscripten/WebAssembly, especially that `exec()` may not return (without asyncify), affecting cleanup/destructors.

### Important symbols/configuration
- `class ClickWindow : public QRasterWindow`
  - `paintEvent(...)`: paints blue background + instruction text.
  - `mousePressEvent(...)`: logs and calls `QGuiApplication::quit()`.
  - ctor/dtor log lifecycle messages.
- `main(int argc, char **argv)`
  - Runs a loop 5 times creating `QGuiApplication`, connecting `aboutToQuit`, showing window, then calling `app.exec()`.
  - Post-`exec()` log (`"after exit"`) is intentionally expected not to print in non-asyncify mode.
- Global lifetime probe:
  - `Global global;` with destructor warning (`"Global destructor"`) to show global teardown may not run if control never unwinds normally.

### Dependencies
- `<QtGui>` umbrella include, using:
  - `QGuiApplication`, `QCoreApplication`, `QObject::connect`
  - `QRasterWindow`, `QPaintEvent`, `QMouseEvent`, `QPainter`
  - Logging (`qDebug`, `qWarning`)
  - `QColorConstants::Svg`

### Integration role
- Manual diagnostic artifact for Qt WASM event-loop semantics.
- Helps developers verify/log lifecycle and shutdown behavior differences vs native platforms.

### Risks
- Easy misinterpretation: normal C++ teardown assumptions fail in this runtime mode.
- Repeated loop in `main()` suggests re-entry intent, but practically blocked when `exec()` doesn’t return.
- Cleanup-dependent logic after `exec()` (or in destructors) may silently never execute without asyncify.

### Study notes
- Core lesson: in WASM non-asyncify path, control returns to browser via exception-preserved stack, not normal function return.
- `aboutToQuit` can still emit, but object/global destruction and post-`exec()` code are not reliable checkpoints in this mode.


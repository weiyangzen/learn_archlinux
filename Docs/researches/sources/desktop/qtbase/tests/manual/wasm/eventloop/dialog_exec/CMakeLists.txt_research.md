# Research: sources/desktop/qtbase/tests/manual/wasm/eventloop/dialog_exec/CMakeLists.txt

Source group: `group-017345-0439cfb5d475`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/manual/wasm/eventloop/dialog_exec/CMakeLists.txt`

**Purpose**
- Declares a Qt manual test target `dialog_exec` for WASM event loop behavior around dialog `exec()`.

**Important symbols / configuration**
- `qt_internal_add_manual_test(dialog_exec ...)`: internal Qt build macro for manual (non-automated) test apps.
- `GUI`: marks it as a GUI test.
- `SOURCES`: only `main.cpp`.
- `LIBRARIES`: links `Qt::Core`, `Qt::Gui`, `Qt::Widgets`.

**Dependencies**
- Qt internal CMake infrastructure (`qt_internal_add_manual_test`).
- Widgets stack is required because test uses `QApplication` + `QMessageBox`.

**Integration role**
- Registers this example under QtBase manual WASM event loop tests.
- Serves as a focused repro/demo target for sync dialog execution in browser builds.

**Risks / caveats**
- As a manual test, behavior is validated by human observation/logs, not CI assertions.
- Internal macro usage ties it to Qt’s own build system conventions.

**Study notes**
- The minimal target definition indicates intent: isolate one behavior (`QDialog::exec()` on WASM) with no extra scaffolding.

---

## FILE: `sources/desktop/qtbase/tests/manual/wasm/eventloop/dialog_exec/main.cpp`

**Purpose**
- Demonstrates that calling modal dialog `exec()` in Qt for WebAssembly needs Asyncify support to preserve blocking-style semantics.

**Important symbols / configuration**
- `ClickWindow : QRasterWindow`: simple drawable window handling mouse clicks.
- `paintEvent(...)`: paints blue background + instruction text.
- `mousePressEvent(...)`: creates `QMessageBox`, connects `buttonClicked`, calls `messageBox.exec()`.
- Inline comment `// <-- Requires asyncify` is the key behavior marker.
- `main(...)`: standard `QApplication`, show window, run `app.exec()`.

**Dependencies**
- `<QtGui>`, `<QtWidgets>`.
- Runtime expectation: WASM build configured with Asyncify (Emscripten feature), otherwise nested/blocking exec semantics may fail or misbehave.
- Uses console logging (`qDebug`) for tracing constructor/destructor and event flow.

**Integration role**
- Manual regression/proof-of-behavior example in `tests/manual/wasm/eventloop`.
- Helps developers verify event-loop interaction between browser environment and Qt Widgets modal dialogs.

**Risks / caveats**
- Without Asyncify, `QMessageBox::exec()` may not work as expected on WASM (hang/failure/incorrect continuation).
- Manual interaction required (mouse click + console inspection), so coverage is limited and non-deterministic.
- Stack-unwinding/rewinding overhead from Asyncify can affect performance and binary size in real apps.

**Study notes**
- Good minimal trace points:
  1. Click logs “calling … exec()”.
  2. Button click callback logs selected button.
  3. Post-`exec()` log confirms continuation.
- This is a targeted behavioral probe, not a full dialog API test.


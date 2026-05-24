# Research: sources/desktop/qtbase/tests/manual/wasm/eventloop/main_noexec/CMakeLists.txt

Source group: `group-017348-2a5415b743c1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/manual/wasm/eventloop/main_noexec/CMakeLists.txt`

- **Purpose**: Declares a Qt **manual test** target named `main_noexec` for WASM event-loop behavior.
- **Important symbols/configuration**:
  - `qt_internal_add_manual_test(main_noexec ...)`
  - `GUI` marks it as a GUI test app.
  - `SOURCES main.cpp`
  - `LIBRARIES Qt::Core Qt::Gui`
- **Dependencies**: Internal Qt build macros + `Qt::Core` and `Qt::Gui`.
- **Integration role**: Registers this test under `tests/manual/wasm/eventloop/main_noexec`, so it is built/run as a developer-facing manual verification case (not an automated unit test).
- **Risks**:
  - As a manual test, behavior is observational and can regress without CI signal.
  - Tight coupling to Qt internal CMake API (`qt_internal_add_manual_test`) rather than public app-template CMake.
- **Study notes**:
  - Keep paired with `main.cpp`; this file is only wiring.
  - If porting outside Qt’s repo, replace internal macro usage with standard `add_executable` + `target_link_libraries`.

---

### `sources/desktop/qtbase/tests/manual/wasm/eventloop/main_noexec/main.cpp`

- **Purpose**: Demonstrates Qt-for-WASM lifecycle when:
  1. `QGuiApplication` is created,
  2. `exec()` is **never called**,
  3. `main()` exits while runtime/event loop continues.
- **Important symbols/configuration**:
  - `ClickWindow : QRasterWindow` with:
    - `paintEvent()` drawing background/text.
    - `mousePressEvent()` calling `QGuiApplication::quit()`.
  - `QObject::connect(app, &QCoreApplication::aboutToQuit, ...)` logs quit signal.
  - Heap allocation of `QGuiApplication` and `ClickWindow` with no delete.
  - Commented WASM requirement: behavior depends on Emscripten `EXIT_RUNTIME` **not enabled**.
  - Global object `Global global;` demonstrates global destructor not running in this flow.
- **Dependencies**:
  - `#include <QtGui>` (pulls GUI stack, painter/window/input types).
  - Runtime behavior depends on Qt WASM platform integration + Emscripten runtime policy.
- **Integration role**:
  - Manual diagnostic sample for event-loop ownership in browser/WASM mode.
  - Useful for validating shutdown semantics (`aboutToQuit`) versus process-style teardown.
- **Risks**:
  - Intentional leaks/non-destruction can be misread as production guidance.
  - Desktop-native assumptions may differ; this is WASM-specific lifecycle behavior.
  - If `EXIT_RUNTIME` or platform behavior changes, expected logs/destructor behavior changes.
- **Study notes**:
  - Validate by checking browser devtools console logs in sequence (`main` start, window ctor, click, `aboutToQuit`; missing global destructor log).
  - Compare with sibling manual tests that do call `exec()` to map lifecycle differences.



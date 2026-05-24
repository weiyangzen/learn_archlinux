# Research: sources/desktop/qtbase/tests/manual/wasm/foreignwindows/CMakeLists.txt

Source group: `group-017351-576cbb982631`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/manual/wasm/foreignwindows/CMakeLists.txt`
- **Purpose**: Registers a Qt **manual** test target named `foreignwindows` for the WASM test area.
- **Important configuration**:
  - `qt_internal_add_manual_test(foreignwindows ...)`
  - Links `Qt::Core`, `Qt::Gui`, `Qt::Widgets`
  - Single source: `main.cpp`
  - `GUI` flag indicates GUI app test behavior.
- **Dependencies**: Internal Qt build/test macros plus Qt Widgets stack.
- **Integration role**: Build-system entrypoint that makes this sample executable available in the manual test suite for browser/WASM interop behavior.
- **Risks / notes**:
  - Manual test only (not an automated assertion-based test), so regressions rely on human verification.
  - Minimal build definition; behavior is entirely in `main.cpp`.

### FILE: `sources/desktop/qtbase/tests/manual/wasm/foreignwindows/main.cpp`
- **Purpose**: Demonstrates Qt-for-WASM embedding of browser DOM/custom elements as “foreign windows” using `QWindow::fromWinId` + `QWidget::createWindowContainer`.
- **Important symbols / flow**:
  - `createInputElemet(std::string subtype)`: creates HTML `<input>` (used for `"date"` and `"color"`).
  - `EM_JS createCalendar`: creates `<calendar-date><calendar-month></calendar-month></calendar-date>` and returns `EM_VAL` handle.
  - `createCallyElemet()`: one-time script injection of `https://unpkg.com/cally` via `EM_ASM_INT`, then wraps JS handle with `val::take_ownership`.
  - `ForeginWindowContainer` (`QWidget`): places a Qt checkbox, then three embedded foreign windows (date input, color input, cally calendar).
  - `main`: starts `QApplication`, forces light color scheme, shows container, runs event loop.
- **Dependencies**:
  - Qt Widgets/GUI/Core.
  - Emscripten interop APIs (`emscripten.h`, `emscripten/val.h`, `EM_JS`, `EM_ASM_INT`).
  - Browser globals (`document`, `head`) and external CDN script (`unpkg.com`).
- **Integration role**: Manual interoperability probe for Qt WASM foreign-window plumbing and mixed Qt+DOM UI composition.
- **Risks**:
  - External module load is asynchronous; code does not wait for `script.onload` before creating/using custom element.
  - Runtime dependence on network/CDN availability and CSP policy.
  - Possible lifetime/ownership issues: `new val(...)` passed through `WId` for cally path is never explicitly freed.
  - Naming typos (`Foregin`, `Elemet`) reduce readability/searchability.
- **Study notes**:
  - Verify expected `WId` semantics for WASM in Qt (pointer-to-`val` lifetime contract).
  - Check whether custom-element upgrade timing affects rendering/interaction.
  - Useful reference for how Qt WASM maps DOM nodes into `QWindow` containers.


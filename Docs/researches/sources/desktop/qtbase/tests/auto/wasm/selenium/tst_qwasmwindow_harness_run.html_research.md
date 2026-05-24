# Research: sources/desktop/qtbase/tests/auto/wasm/selenium/tst_qwasmwindow_harness_run.html

Source group: `group-016673-9a531410db02`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/auto/wasm/selenium/CMakeLists.txt`
- **Purpose**: Defines the `tst_qwasmwindow_harness` WASM Selenium test target and prepares runtime wrapper assets/scripts.
- **Important symbols/config**:
  - `qt_internal_add_test(... MANUAL NO_BATCH NO_WASM_DEFAULT_FILES ...)`: test is manual/non-batched and opts out of default WASM file handling.
  - Links `Qt::Core`, `Qt::Gui`, `Qt::OpenGL`, `Qt::Widgets`.
  - `qt6_add_resources(... "shaders" ...)`: embeds `vshader.glsl` and `fshader.glsl`.
  - Host switch for launcher (`run.bat` on Windows, `bash run.sh` otherwise).
  - `CROSSCOMPILING_EMULATOR ""`: explicitly disables emrun.
  - Post-build copies: HTML harness, `qtwasmserver.py`, Python test runner, and both run scripts.
- **Dependencies**: Qt internal test macros, Qt6 build internals (standalone mode), Python server/test scripts, shader files.
- **Integration role**: Build-system glue between C++ harness output and Selenium runtime environment.
- **Risks**:
  - Many copied runtime artifacts; path drift can silently break test execution.
  - Manual/NO_BATCH setup may reduce CI coverage/automation.
- **Study notes**: This file is the orchestration point; when debugging “test not launching,” start here.

---

### `sources/desktop/qtbase/tests/auto/wasm/selenium/fshader.glsl`
- **Purpose**: Fragment shader sampling a texture and outputting pixel color.
- **Important symbols/config**:
  - `uniform sampler2D texture`
  - `varying vec2 v_texcoord`
  - `gl_FragColor = texture2D(texture, v_texcoord);`
- **Dependencies**: Pairs with `vshader.glsl`; loaded by `QOpenGLShaderProgram` in C++ harness.
- **Integration role**: Enables OpenGL window color rendering/readback tests.
- **Risks**: Uses legacy GLSL (`varying`, `texture2D`, `gl_FragColor`), fine for ES profile here but not modern core-profile style.
- **Study notes**: Behavior is intentionally minimal; test color is driven via 1x1 texture updates.

---

### `sources/desktop/qtbase/tests/auto/wasm/selenium/qwasmwindow.py`
- **Purpose**: Selenium/unittest end-to-end suite validating Qt for WASM windowing, focus, accessibility, parenting, input, resize/move, and rendering.
- **Important symbols/config**:
  - `WidgetTestCase`: main test class; `setUp()` launches Chrome, loads `http://localhost:8001/tst_qwasmwindow_harness_run.html`.
  - Helper abstractions: `Screen`, `Widget`, `Window`, `Direction` (`UP/RIGHT/DOWN/LEFT`), `Handle`, `Color`, `Rect`.
  - JS bridge helpers: `call_instance_function*()` invoke Emscripten-exported C++ APIs.
  - Multi-touch support via Selenium low-level pointer actions (`POINTER_TOUCH`).
  - Equality hooks: `addTypeEqualityFunc(Color/Rect, ...)`.
- **Dependencies**: Selenium WebDriver (Chrome), chromedriver env vars, JS harness (`window.instance`/`testSupport`), C++ exported `instance.*` functions.
- **Integration role**: Primary black-box verifier for WASM window manager behavior against DOM/shadow DOM and event streams.
- **Risks**:
  - `Screen.has_focus()` uses assignment (`document.activeElement = arguments[0]`) not comparison; likely false-positive focus checks.
  - Duplicate definitions of `TouchDragAction` and `perform_touch_drag_actions` indicate copy/paste drift risk.
  - Long sleeps (`time.sleep(60)`) and “manual/CI-skip” tests reduce deterministic CI performance.
  - Heavy reliance on exact DOM structure/IDs can be brittle to frontend markup changes.
- **Study notes**: Read this as a DSL around JS-exposed harness APIs; most failures map to C++ binding behavior or DOM container semantics.

---

### `sources/desktop/qtbase/tests/auto/wasm/selenium/run.bat`
- **Purpose**: Windows launcher for local Selenium run.
- **Important symbols/config**:
  - Starts `qtwasmserver.py` on port `8001` with `--cross-origin-isolation`.
  - Runs `qwasmwindow.py`, then kills server by window title.
  - Comment notes Python upper bound 3.11.
- **Dependencies**: Python, `qtwasmserver.py`, Selenium stack, Chrome/chromedriver.
- **Integration role**: Simple orchestration wrapper for manual Windows execution.
- **Risks**:
  - `taskkill` by window title can miss/overmatch processes.
  - No robust error handling if server fails to start.
- **Study notes**: Useful for reproducing Windows-only behavior quickly.

---

### `sources/desktop/qtbase/tests/auto/wasm/selenium/run.sh`
- **Purpose**: Unix launcher with Python version selection and server lifecycle cleanup.
- **Important symbols/config**:
  - Requires Python `>=3.7` for Selenium 4; probes `python3`, then `python3.7..3.11`.
  - Starts `qtwasmserver.py --cross-origin-isolation -p 8001` in background.
  - `trap ... EXIT` cleanup kills server PID.
- **Dependencies**: Bash, Python, `qtwasmserver.py`, `qwasmwindow.py`.
- **Integration role**: Preferred non-Windows execution entrypoint with minimal env validation.
- **Risks**:
  - Version probe stops at first matching executable name, not necessarily newest.
  - Suppresses server logs (`> /dev/null`), reducing diagnosability.
- **Study notes**: Good place to add diagnostics/retries if flaky startup is observed.

---

### `sources/desktop/qtbase/tests/auto/wasm/selenium/shaders.qrc`
- **Purpose**: Resource collection listing shader files.
- **Important symbols/config**:
  - Prefix `/`, files: `vshader.glsl`, `fshader.glsl`.
- **Dependencies**: Qt resource system.
- **Integration role**: Conceptually mirrors shader embedding.
- **Risks**: In this setup, CMake uses `qt6_add_resources` directly; this `.qrc` may be redundant/stale.
- **Study notes**: Verify whether build actually consumes this file before editing/removing.

---

### `sources/desktop/qtbase/tests/auto/wasm/selenium/tst_qwasmwindow_harness.cpp`
- **Purpose**: Native Qt WASM test harness exposing window/widget operations to JavaScript for Selenium-driven validation.
- **Important symbols/config**:
  - Core abstractions:
    - `TestWindowBase` interface for raster/OpenGL windows.
    - `TestWindow` (`QRasterWindow`) and `TestOpenGLWindow` (`QWindow + QOpenGLFunctions`).
    - `WidgetStorage` singleton for dialog/widget fixtures and accessibility variants.
  - OpenGL path:
    - Loads `:/vshader.glsl` and `:/fshader.glsl`.
    - Uses shared contexts and a `ContextGuard` mutex for current-context safety.
    - Maintains readback via `glReadPixels` into `m_rgba`.
  - Emscripten bridge:
    - Exported functions for screen/window info, creation, parenting, visibility, close, focus, color readback, widget actions.
    - `EMSC_BIND_FUNC` toggles async binding when `QT_CONFIG(wasm_jspi)` is enabled.
  - Serialization helpers: `toJSArray`, `toJSString`, `rectToJSObject`, `windowToJSObject`.
- **Dependencies**: Qt Core/Gui/Widgets/OpenGL, Emscripten bindings, JS harness callbacks (`window.*Callback`), shader resources.
- **Integration role**: Backend control plane used by `qwasmwindow.py` through JS `instance.*` calls.
- **Risks**:
  - Manual JS string building is fragile; title escaping is less strict than `toJSString` path.
  - `WidgetStorage` singleton lifecycle depends on explicit `clearWidgets()`.
  - `closeEvent` self-delete patterns are valid but require careful ownership assumptions.
  - Dynamic lookup by window title can collide if titles repeat.
- **Study notes**: For behavior mismatches, trace Python call -> bound function -> Qt object state -> serialized callback payload.

---

### `sources/desktop/qtbase/tests/auto/wasm/selenium/tst_qwasmwindow_harness_run.html`
- **Purpose**: Browser harness bootstrapping WASM module and installing JS test support APIs.
- **Important symbols/config**:
  - Loads `tst_qwasmwindow_harness.js`, awaits `tst_qwasmwindow_harness_entry({})`.
  - Creates `#test-sandbox` and synthetic screen containers (`test-screen-*`).
  - Defines `window.testSupport`:
    - screen initializers (fixed/relative/scroll-container),
    - `reportEvent`/`events` event sink,
    - `hitTestPoint()` using shadow DOM `elementsFromPoint`.
- **Dependencies**: Generated WASM JS loader, exported `instance.qtAddContainerElement`, DOM/shadow DOM.
- **Integration role**: Frontend adapter layer between Selenium actions and WASM window containers.
- **Risks**:
  - Tight coupling to Qt shadow DOM internals (`#qt-shadow-container`).
  - Async init race if tests start before `window.instance`/`testSupport` is ready.
- **Study notes**: If element lookup fails, inspect initialization timing and container attachment here first.

---

### `sources/desktop/qtbase/tests/auto/wasm/selenium/vshader.glsl`
- **Purpose**: Vertex shader passing through position and texture coordinates.
- **Important symbols/config**:
  - Inputs: `attribute vec4 a_position`, `attribute vec2 a_texcoord`
  - Output: `varying vec2 v_texcoord`
  - `gl_Position = a_position;`
- **Dependencies**: Paired with fragment shader and OpenGL program setup in C++.
- **Integration role**: Completes textured-triangle render path for OpenGL verification tests.
- **Risks**: Same legacy GLSL style constraints as fragment shader.
- **Study notes**: Ignores `mvp_matrix`; geometry is already in clip space for deterministic test rendering.


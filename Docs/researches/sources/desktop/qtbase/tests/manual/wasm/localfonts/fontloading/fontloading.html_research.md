# Research: sources/desktop/qtbase/tests/manual/wasm/localfonts/fontloading/fontloading.html

Source group: `group-017354-f8e41a5f8bd7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/manual/wasm/localfonts/fontloading/CMakeLists.txt`

- **Purpose:** Defines a Qt manual WASM test target named `fontloading` and ensures the HTML harness is copied into the build output.
- **Important symbols/config:**
  - `qt_internal_add_manual_test(fontloading ...)` with `GUI` and sources `main.cpp`, `fontloading.html`.
  - Links `Qt::Core`, `Qt::Gui`, `Qt::Widgets`.
  - `add_custom_target(UpdateFile_fontloading ALL ...)` copies `fontloading.html` from source to binary dir.
  - `add_dependencies(UpdateFile_fontloading fontloading)` orders copy target after app target.
- **Dependencies:** Qt internal CMake API (`qt_internal_add_manual_test`), CMake copy command, Qt Widgets stack.
- **Integration role:** Packaging glue for manual browser testing so runtime HTML sits next to generated WASM/JS artifacts.
- **Risks/notes:** Custom target is `ALL` and has broad `DEPENDS` (including `main.cpp`), so it may run more often than strictly needed; this is acceptable for manual-test workflow but not optimized.

## FILE: `sources/desktop/qtbase/tests/manual/wasm/localfonts/fontloading/fontloading.html`

- **Purpose:** Browser-side test harness for launching and controlling the Qt WASM font-loading app with Local Font Access options.
- **Important symbols/config:**
  - `updatePermissionStatus()` queries `navigator.permissions` for `"local-fonts"`.
  - `start.onclick` builds `qtLoad` config, sets `localFonts.requestPermission`, `familiesCollection`, `extraFamilies`, then starts app.
  - `loadFonts.onclick` calls `instance.qtLoadLocalFontFamilies(...)` for runtime additions.
  - Callback bridge functions for C++ -> JS: `fontFamiliesLoaded(count)`, `fontFamilyLoaded(family)`.
  - Uses precompiled module via `WebAssembly.compileStreaming(fetch('fontloading.wasm'))`.
- **Dependencies:** `qtloader.js`, generated `fontloading.js` entry glue (`window.fontloading_entry`), browser APIs (`queryLocalFonts`, Permissions API, WebAssembly), and C++-exposed methods (`deleteapp`, `qtLoadLocalFontFamilies`).
- **Integration role:** Acts as orchestration/UI layer between browser permissions + Qt loader + C++ app lifecycle.
- **Risks/notes:**
  - Duplicate `id="permission"` appears on multiple checkboxes; `getElementById("permission")` will only bind one, creating incorrect behavior.
  - `startupTime` is assigned without `let/const`, creating implicit global.
  - `families`/`fontFamilies` are accumulated but never rendered to DOM.
  - `loadFonts` has no null guard if app not started (`instance` may be unset).
  - Typo `permissonStatus` is consistent but error-prone for maintenance.

## FILE: `sources/desktop/qtbase/tests/manual/wasm/localfonts/fontloading/main.cpp`

- **Purpose:** Qt Widgets demo app that displays sample text, lists available font families, and reacts to local-font database updates in WASM.
- **Important symbols/config:**
  - `FontViewer` widget with `QTextEdit` + `QComboBox` populated from `QFontDatabase::families()`.
  - `QComboBox::currentTextChanged` updates editor font.
  - `QGuiApplication::fontDatabaseChanged` refreshes combo and reports updates to JS.
  - Global lifecycle handles: `FontViewer *g_viewer`, `QApplication *g_app`.
  - JS-callable cleanup: `deleteapp()` exported in `EMSCRIPTEN_BINDINGS(fonloading)`.
  - Startup callback via `QTimer::singleShot(0, ...)` invokes JS `fontFamiliesLoaded(...)`.
- **Dependencies:** Qt GUI/Widgets APIs, Emscripten bindings (`<emscripten/bind.h>`, `<emscripten/val.h>`), JS callbacks expected on `window`.
- **Integration role:** Native-side test subject; publishes font state to JS and receives lifecycle control from HTML harness.
- **Risks/notes:**
  - Relies on specific global JS functions (`fontFamiliesLoaded`, `fontFamilyLoaded`) existing; missing names break runtime callbacks.
  - `deleteapp()` manages heap globals manually; repeated start/stop depends on strict call order from JS.
  - Binding block name `fonloading` is misspelled; likely harmless as an internal binding namespace, but confusing for readers/search.


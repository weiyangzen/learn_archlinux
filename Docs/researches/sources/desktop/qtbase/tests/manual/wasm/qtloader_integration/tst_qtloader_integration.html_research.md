# Research: sources/desktop/qtbase/tests/manual/wasm/qtloader_integration/tst_qtloader_integration.html

Source group: `group-017362-539d3ce0f818`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/manual/wasm/qtloader_integration/CMakeLists.txt`
- **Purpose:** Defines a manual WASM integration test target `tst_qtloader_integration` and assembles required runtime artifacts into the build dir.
- **Important symbols/config:**
  - `qt_internal_add_manual_test(...)` with `GUI` and `main.cpp`.
  - Links `Qt::Core`, `Qt::Gui`, `Qt::GuiPrivate`, `Qt::Widgets`.
  - `QT_WASM_EXTRA_EXPORTED_METHODS "ENV"` enables environment-related exports for WASM runtime behavior.
  - Multiple `POST_BUILD` copy commands stage `tst_qtloader_integration.html`, `qtloader.js`, `testrunner.js`, `test_body.js`, `preload.json`.
- **Dependencies:** Qt internal CMake macros, Qt wasm platform loader (`src/plugins/platforms/wasm/qtloader.js`), shared JS test runner.
- **Integration role:** Build-system glue between C++ test binary and browser-side harness/scripts.
- **Risks:** Relative copy paths are brittle to tree/layout changes; repeated `POST_BUILD` copies can silently fail late if source files move.
- **Study notes:** This file is the contract for what must exist beside generated `.js/.wasm` for browser execution.

### `sources/desktop/qtbase/tests/manual/wasm/qtloader_integration/main.cpp`
- **Purpose:** WASM Qt test app exposing runtime/system probes and failure/exit behaviors to JS via Emscripten bindings.
- **Important symbols/config:**
  - Exit constants: `ExitValueImmediateReturn=42`, `ExitValueFromExitApp=22`.
  - Exported functions: `screenInformation`, `logicalDpi`, `preloadedFiles`, `crash`, `exitApp`, `produceOutput`, `retrieveArguments`, `getEnvironmentVariable`.
  - CLI switches in `main`: `--exit-immediately`, `--crash-immediately`, `--stack-owerflow-immediately` (typo preserved), `--no-gui`.
  - `EMSCRIPTEN_BINDINGS(qtLoaderIntegrationTest)` publishes constants/functions to JS.
- **Dependencies:** Qt Widgets app lifecycle, QPA `QPlatformScreen` for DPI, Emscripten APIs (`bind`, `val`, `emscripten_force_exit`).
- **Integration role:** Native side of qtloader integration tests; JS test harness drives this API to validate loader semantics.
- **Risks:**
  - Intentional crash/stack-overflow paths are hazardous outside test context.
  - Stringly-typed data interchange (`eval(instance[apiName]())` on JS side) is fragile.
  - Typo in flag/function naming (`owerflow`, `termniate`) can propagate confusion.
- **Study notes:** Key behavior checkpoints are exit propagation, stdout routing, argument passing, environment injection, and multi-screen container mapping.

### `sources/desktop/qtbase/tests/manual/wasm/qtloader_integration/preload.json`
- **Purpose:** Declares files to preload into the Emscripten FS for runtime verification.
- **Important symbols/config:**
  - Maps `qtloader.js` -> `/preload/qtloader.js`.
  - Maps `$QTDIR/qtlogo.svg` -> `/preload/qtlogo.svg`.
- **Dependencies:** qtloader preload support and `qtdir` resolution from JS config.
- **Integration role:** Input fixture for `preloadFiles` test validating `qt.preload` and filesystem availability.
- **Risks:** Depends on correct `$QTDIR` mapping and existence of `qtlogo.svg`; path/env mismatches will fail preload assertions.
- **Study notes:** Minimal but central to testing loader-side asset staging.

### `sources/desktop/qtbase/tests/manual/wasm/qtloader_integration/test_body.js`
- **Purpose:** End-to-end JS test suite for `qtLoad` behavior, module lifecycle, callbacks, container/screen handling, preload, and argument/env propagation.
- **Important symbols/config:**
  - Test class `QtLoaderIntegrationTests` with `beforeEach/afterEach`.
  - Uses `qtLoad(...)` with `qt.entryFunction` (`tst_qtloader_integration_entry`/`createQtAppInstance`), `containerElements`, `module`, `preload`, callbacks (`onExit`, `onAbort`, `quit`), and top-level hooks (`print`, `arguments`).
  - Helper methods: `#callTestInstanceApi` (uses `eval`), `#getScreenInformation`, `#addScreenContainer`.
  - Runner: `new TestRunner(..., { timeoutSeconds: 10 })`.
- **Dependencies:** `testrunner.js` (`Mock`, `assert`, `TestRunner`), global loader symbols from `qtloader.js`, wasm/js artifact from test target.
- **Integration role:** Primary behavioral spec for qtloader integration from browser perspective.
- **Risks:**
  - Uses `eval` to parse C++ stringified arrays.
  - Reliance on exact error message strings makes tests sensitive to wording changes.
  - Timing/network sensitivity around `compileStreaming(fetch(...))`.
  - Typo-coupled test `stackOwerflowImmediately`/`--stack-owerflow-immediately`.
- **Study notes:** Coverage is broad: config validation, multi-instance reuse of compiled module, crash/exit semantics, callback contracts, preload FS checks.

### `sources/desktop/qtbase/tests/manual/wasm/qtloader_integration/tst_qtloader_integration.html`
- **Purpose:** Minimal browser host page wiring generated app JS, qtloader, and module test script.
- **Important symbols/config:**
  - Loads `tst_qtloader_integration.js` first.
  - Loads `qtloader.js` (`defer`) and `test_body.js` as ES module (`defer`).
- **Dependencies:** Build output artifacts copied by CMake into same directory.
- **Integration role:** Entry document for manual/in-browser execution of the integration test suite.
- **Risks:** Script ordering assumptions are strict; missing copied files will hard-fail at load time.
- **Study notes:** No UI scaffolding beyond `<body>`; tests dynamically create/remove DOM containers.


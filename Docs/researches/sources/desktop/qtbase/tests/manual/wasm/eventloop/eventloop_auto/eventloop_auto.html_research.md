# Research: sources/desktop/qtbase/tests/manual/wasm/eventloop/eventloop_auto/eventloop_auto.html

Source group: `group-017346-cbb2aaf262bf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/manual/wasm/eventloop/eventloop_auto/CMakeLists.txt`
- **Purpose:** Defines a Qt WASM manual test target `eventloop_auto`, and ensures browser-side runtime assets (`eventloop_auto.html`, `qtwasmtestlib.js`) are present in the build output.
- **Important symbols/configuration:**  
  - `qt_internal_add_manual_test(eventloop_auto ...)` builds test with `main.cpp`, HTML asset, and shared wasm test lib source.  
  - Links `Qt::Core` and `Qt::CorePrivate` (private API usage is intentional in test context).  
  - `UpdateFile_eventloop_auto ALL` always participates in default build and copies HTML into binary dir.  
  - `POST_BUILD` copy pushes `qtwasmtestlib.js` into binary dir for runtime script loading.
- **Dependencies:** CMake, Qt internal test macros, `../../qtwasmtestlib/*`, Qt Core/CorePrivate.
- **Integration role:** Bridges C++ test binary generation and browser-deliverable assets required by `eventloop_auto.html`.
- **Risks:**  
  - Relative paths are brittle if directory layout changes.  
  - `CorePrivate` link means tighter coupling to Qt internals.  
  - HTML copy target depends on `main.cpp`/`CMakeLists.txt`; rebuild behavior is broader than strictly necessary.
- **Study notes:** This file is the packaging glue; runtime failures in browser often trace to missing copied JS/HTML rather than C++ logic.

### `sources/desktop/qtbase/tests/manual/wasm/eventloop/eventloop_auto/eventloop_auto.html`
- **Purpose:** Browser harness page that loads wasm test scripts and starts the test case on page load.
- **Important symbols/configuration:**  
  - Loads `qtwasmtestlib.js` then `eventloop_auto.js`.  
  - `window.onload` invokes `runTestCase(eventloop_auto_entry, logElement)`.  
  - Uses `<div id="log">` as output sink.
- **Dependencies:** Output artifacts from build (`eventloop_auto.js`) and shared test runtime (`qtwasmtestlib.js`).
- **Integration role:** Entry point for executing the compiled Qt WASM test in browser and collecting visible logs.
- **Risks:**  
  - Hardcoded script names require build output naming consistency.  
  - If JS copy steps fail, page loads but tests won’t execute.
- **Study notes:** Minimal harness; sequencing of script tags matters because `runTestCase` and `eventloop_auto_entry` must both be defined before `onload`.

### `sources/desktop/qtbase/tests/manual/wasm/eventloop/eventloop_auto/main.cpp`
- **Purpose:** Manual WASM event-loop/dispatcher validation across main thread, worker threads (when enabled), timers, posted events, and asyncify-backed blocking waits.
- **Important symbols/configuration:**  
  - `WasmEventDispatcherTest` test object with slot-like test methods used by `QtWasmTest::initTestCase`.  
  - `EventTarget`: custom `QObject` consuming `QEvent::User` to trigger callbacks and `deleteLater()`.  
  - `CompleteTestFunctionRefGuard`: thread-safe refcount guard that calls `QtWasmTest::completeTestFunction()` on final deref (multi-async completion).  
  - `TestThread` (`#if QT_CONFIG(thread)`): helper creating/starting `QThread` and wiring `started`/`finished` lambdas.
  - Asyncify gating via `qstdweb::haveAsyncify()` with explicit skip result when unavailable.
- **Dependencies:** Qt Core event/thread/timer primitives, Qt private wasm header `qstdweb_p.h`, emscripten environment, and `qtwasmtestlib` APIs (`initTestCase`, `completeTestFunction`, skip reporting).
- **Integration role:** Implements actual behavioral checks that the HTML/JS harness runs in browser; verifies event dispatch semantics under WASM constraints.
- **Risks:**  
  - Relies on timing (`timerTimeout=10ms`), which can be sensitive under browser throttling/load.  
  - Thread tests depend on web worker availability/startup; comments acknowledge browser worker limits and network fetch overhead.  
  - Uses private Qt API (`qstdweb_p.h`) and asyncify capability assumptions.  
  - `threadAsyncifyWait()` is intentionally disabled from test slots due to known emscripten `pthread_join` asyncify limitation.
- **Study notes:**  
  - Test completion is explicit and asynchronous; missing `completeTestFunction()` paths would hang.  
  - Multi-thread test orchestration is designed to avoid premature completion via refguard.  
  - `main()` is thin: shared-pointer test object + `QtWasmTest::initTestCase<QCoreApplication>` drives discovery/execution.


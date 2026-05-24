# Research: sources/desktop/qtbase/tests/manual/wasm/network/sockify_sockets_auto/sockify_sockets_auto.html

Source group: `group-017359-7ee7f140cf97`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/manual/wasm/network/sockify_sockets_auto/CMakeLists.txt`

- **Purpose**
  - Defines a Qt manual WASM network test target `sockify_sockets_auto` and ensures required runtime web assets are copied next to build outputs.

- **Important symbols/configuration**
  - `qt_internal_add_manual_test(sockify_sockets_auto ...)` with sources:
    - `main.cpp`
    - `../../qtwasmtestlib/qtwasmtestlib.cpp`
  - Links `Qt::Core` and `Qt::Network`.
  - `include_directories(../../qtwasmtestlib/)` for `qtwasmtestlib.h`.
  - Two `POST_BUILD` copy commands:
    - `sockify_sockets_auto.html` -> binary dir
    - `qtwasmtestlib.js` -> binary dir

- **Dependencies**
  - Qt build internals/macros.
  - QtWasm test support library (C++ and JS parts).
  - Runtime expects generated `sockify_sockets_auto.js` (from target) plus copied files.

- **Integration role**
  - Build-system glue between C++ test binary and browser test harness.
  - Ensures HTML + JS harness files are colocated for browser execution.

- **Risks**
  - Relative paths are brittle if directory layout changes.
  - `include_directories(...)` is global style and can unintentionally affect includes.
  - Missing copied JS/HTML causes runtime launch failures despite successful compile.

- **Study notes**
  - Manual WASM tests often require both compiled JS glue and custom harness scripts; this CMake file is the bridge.

---

### `sources/desktop/qtbase/tests/manual/wasm/network/sockify_sockets_auto/main.cpp`

- **Purpose**
  - Implements automated/manual test cases validating WASM `QTcpSocket` behavior over Sockify/WebSocket tunneling (echo, multiple messages/sockets, remote close, thread/asyncify variants).

- **Important symbols/configuration**
  - Constants:
    - `socketWait = 1000`
    - `hostName = "localhost"`
    - `port = 1515`
  - Test class `SockifySocketsTest` with slots:
    - Base: `echo`, `echoMultipleMessages`, `echoMultipleSockets`, `remoteClose`
    - Threaded (`QT_CONFIG(thread)`): `thread_echo`, `thread_remoteClose`, `thread_echoMultipleSockets`
    - Asyncify (`QT_HAVE_EMSCRIPTEN_ASYNCIFY`): `asyncify_echo`, `asyncify_remoteClose`
  - `CompleteTestFunctionRefGuard`:
    - Ref-counted completion barrier with `QMutex`; calls `QtWasmTest::completeTestFunction()` on final `deref()`.
  - `TestThread` helper:
    - Starts `QThread`, runs blocking test work on `started`, reports completion on `finished`.
  - Blocking helpers:
    - `blockingEchoTest()`, `blockingRemoteClose()` for wait-based logic.
  - Entry point:
    - `QtWasmTest::initTestCase<QCoreApplication>(...)`.

- **Dependencies**
  - `qtwasmtestlib.h` (`QtWasmTest` init/completion API).
  - Qt Core/Network (`QObject`, `QThread`, `QMutexLocker`, `QTcpSocket`).
  - Compile-time feature gates for threads and asyncify.
  - External echo server via Sockify bridge on `localhost:1515`.

- **Integration role**
  - Core behavior verification suite for Qt WASM socket stack in tunneled mode.
  - Serves both event-driven and blocking/threaded code paths to catch regressions across runtime models.

- **Risks**
  - Uses `qFatal` in callbacks/worker paths: hard-aborts test process on mismatch.
  - Some paths do not fully validate intermediate failures (`waitForConnected` ignored in `blockingRemoteClose`).
  - `echoMultipleMessages` only completes on exact byte match; no timeout/failure completion if partial/malformed stream stalls.
  - Manual memory management (`new`/`deleteLater`, heap `QByteArray`) increases leak/error risk if signals are not emitted.
  - Assumes protocol delimiter `;` and exact framing semantics from echo server.

- **Study notes**
  - Good reference for combining `QtWasmTest::completeTestFunction` with async signal-driven tests.
  - `CompleteTestFunctionRefGuard` pattern is key for multi-socket/multi-thread fan-in completion.
  - Thread tests intentionally exercise blocking APIs inside worker threads, not main event loop.

---

### `sources/desktop/qtbase/tests/manual/wasm/network/sockify_sockets_auto/sockify_sockets_auto.html`

- **Purpose**
  - Browser harness page that loads test JS, runs the WASM test case, and displays logs/instructions for required host services.

- **Important symbols/configuration**
  - Script includes:
    - `qtwasmtestlib.js`
    - `sockify_sockets_auto.js`
  - `window.onload` calls:
    - `runTestCase(sockify_sockets_auto_entry, document.getElementById("log"));`
  - Embedded setup instructions:
    - Run `echo_server` locally.
    - Run `websockify 1515 localhost:1516`.

- **Dependencies**
  - Runtime output `sockify_sockets_auto.js`.
  - Qt WASM testlib JS (`runTestCase`).
  - External host tooling: echo server + `websockify`.

- **Integration role**
  - Human-facing launcher for the manual test, connecting compiled WASM entrypoint to testlib logging UI.

- **Risks**
  - Requires manual environment setup; missing services can appear as socket failures rather than harness issues.
  - Hardcoded ports (`1515`, `1516`) may conflict locally.
  - Minimal HTML structure/error handling; failures rely on log output only.

- **Study notes**
  - Confirms this test is “auto” in execution flow but still “manual” in environment provisioning.


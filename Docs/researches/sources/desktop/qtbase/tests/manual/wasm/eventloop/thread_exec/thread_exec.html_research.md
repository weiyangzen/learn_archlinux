# Research: sources/desktop/qtbase/tests/manual/wasm/eventloop/thread_exec/thread_exec.html

Source group: `group-017350-51f25074f36d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/manual/wasm/eventloop/thread_exec/CMakeLists.txt`

**Purpose**
- Declares a Qt manual test target named `thread_exec` for WebAssembly event-loop/thread behavior.

**Important symbols / configuration**
- `qt_internal_add_manual_test(thread_exec ...)`: internal Qt test macro for non-automated/manual test binaries.
- `GUI`: marks it as a GUI app.
- `SOURCES`: only `main.cpp`.
- `LIBRARIES`: links `Qt::Core` and `Qt::Gui`.

**Dependencies**
- Qt build system internals (`qt_internal_add_manual_test`).
- Qt Core and GUI modules.

**Integration role**
- Build entry point for this manual wasm test under `qtbase/tests/manual/wasm/eventloop/thread_exec`.
- Connects test source to Qt’s manual test infrastructure.

**Risks**
- Uses internal Qt CMake API; portability outside Qt’s own superbuild is limited.
- No explicit wasm-only guard in this file; assumed by directory/test organization.

**Study notes**
- Minimal target setup; behavior is almost entirely in `main.cpp`.

---

## FILE: `sources/desktop/qtbase/tests/manual/wasm/eventloop/thread_exec/main.cpp`

**Purpose**
- Demonstrates posting events/timers to an object moved to a secondary `QThread` with its own `exec()` loop, then observing thread affinity via debug output (especially relevant to wasm event-loop behavior).

**Important symbols / configuration**
- `EventTarget : QObject`:
  - Overrides `event(QEvent*)`.
  - Handles `QEvent::User`, logs current thread, returns `true`.
- `EventPosterWindow : QRasterWindow`:
  - Paints instructional text.
  - On mouse press:
    - Logs posting thread.
    - `QGuiApplication::postEvent(m_target, new QEvent(QEvent::User))`.
    - `QTimer::singleShot(500, m_target, [] { ... })` to run callback in target thread context.
- `SecondaryThread : QThread`:
  - `run()` calls `exec()` to start thread-local event loop.
- `main()` flow:
  - Create `QGuiApplication`, `EventTarget`, and window.
  - `eventTarget.moveToThread(&thread)`.
  - `#if QT_CONFIG(thread)` starts thread, else logs warning.
  - Returns `app.exec()`.
- `#include "main.moc"` required for `Q_OBJECT` in single TU.

**Dependencies**
- `<QtGui>` umbrella include (pulls required GUI/core classes).
- Qt threading/event system (`QThread`, `QEvent`, `QTimer`, event loops).
- Debug output via `qDebug()`; expected to be inspected in browser devtools for wasm.

**Integration role**
- Core executable logic for the manual test target built by the CMake file.
- Serves as a demonstrator/regression probe for cross-thread event dispatch semantics in wasm builds.

**Risks**
- Thread support is conditional in Qt for wasm; behavior depends on multithreaded build/runtime support.
- Manual test only: no assertions, pass/fail depends on human inspection of logs.
- No thread shutdown choreography (`quit()/wait()`); relies on process teardown.
- Event ordering/timing (`singleShot(500)`) can vary across environments.

**Study notes**
- Key concept: `moveToThread` + secondary thread `exec()` enables queued event/timer handling on that thread.
- Good reference for thread-affinity observation pattern (`QThread::currentThread()` logging).
- Useful to compare behavior between threaded vs non-threaded wasm Qt configurations.

---

## FILE: `sources/desktop/qtbase/tests/manual/wasm/eventloop/thread_exec/thread_exec.html`

**Purpose**
- Placeholder HTML launcher/host file for the wasm manual test (likely used by Qt wasm test harness conventions).

**Important symbols / configuration**
- File content is empty in provided snapshot.

**Dependencies**
- None visible from content.

**Integration role**
- Likely reserved for custom page shell integration when running wasm output; currently contributes no explicit configuration.

**Risks**
- If a custom HTML host is required in some workflows, empty file may cause confusion about expected setup.
- Behavior depends on external/default wasm runner tooling since no inline config exists.

**Study notes**
- Treat as structural artifact unless other build scripts populate/use it dynamically.


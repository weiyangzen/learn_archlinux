# Research: sources/desktop/qtbase/tests/manual/wasm/eventloop/asyncify_exec/CMakeLists.txt

Source group: `group-017344-3008a5aef51b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/manual/wasm/eventloop/asyncify_exec/CMakeLists.txt`

**Purpose**
- Declares a Qt manual test target `asyncify_exec` for the WASM event loop/asyncify scenario.

**Important symbols/configuration**
- `qt_internal_add_manual_test(asyncify_exec ...)`: creates a manual (non-automated) test executable from `main.cpp`.
- `LIBRARIES Qt::Core`: links Qt Core only.
- `target_link_options(asyncify_exec PUBLIC -sASYNCIFY -Os)`:
  - `-sASYNCIFY` enables Emscripten Asyncify transformation so synchronous-looking blocking calls can yield/resume.
  - `-Os` enables size optimization, noted here as reducing binary size.

**Dependencies**
- Qt internal CMake API (`qt_internal_add_manual_test`).
- Emscripten-compatible linker/toolchain options (`-sASYNCIFY`, `-Os`).

**Integration role**
- Build-system hook that turns the runtime demo in `main.cpp` into a WASM-manual-test binary with required Asyncify behavior enabled.

**Risks**
- `PUBLIC` link options propagate to dependents if any are linked against this target (usually harmless for a manual test, but broad in scope).
- Asyncify can increase runtime overhead and may affect behavior if not intentionally constrained.

**Study notes**
- This file is the key evidence that blocking `QEventLoop::exec()` on WASM is intentionally enabled via toolchain transformation, not default runtime behavior.


### FILE: `sources/desktop/qtbase/tests/manual/wasm/eventloop/asyncify_exec/main.cpp`

**Purpose**
- Demonstrates that with Asyncify enabled, a nested/blocking `QEventLoop::exec()` can run on WASM main thread while event processing continues.

**Important symbols/configuration**
- `QCoreApplication app(argc, argv);`: base event loop host.
- Outer `QTimer::singleShot(1000, ...)`: delays test action until app loop is running.
- Inner `QEventLoop loop;` + inner `QTimer::singleShot(2000, [&loop]{ loop.quit(); })`:
  - Starts nested loop.
  - Schedules async quit after 2 seconds.
- `loop.exec();`: blocking call under test.
- Debug markers:
  - `"Calling QEventLoop::exec()"`
  - `"Calling QEventLoop::quit()"`
  - `"Returned from QEventLoop::exec()"`

**Dependencies**
- Qt Core module (`QCoreApplication`, `QTimer`, `QEventLoop`, `qDebug`).
- Asyncify-enabled WASM build (configured in CMake).

**Integration role**
- Runtime validation/demo companion to CMake setup: proves event callbacks still fire while the nested loop appears blocking.

**Risks**
- If Asyncify is missing/misconfigured, behavior may differ (e.g., blocking semantics not viable on WASM main thread).
- Manual test: no assertions/pass-fail harness; relies on timing and log observation.
- Timer-based sequencing can be sensitive to throttling/environment timing variance.

**Study notes**
- This is a minimal repro-style sample for nested event-loop behavior on WASM.
- The core observation path is log order around `loop.exec()` and scheduled `quit()`.


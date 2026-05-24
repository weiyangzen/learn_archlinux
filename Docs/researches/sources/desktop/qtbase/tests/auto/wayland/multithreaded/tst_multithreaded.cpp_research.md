# Research: sources/desktop/qtbase/tests/auto/wayland/multithreaded/tst_multithreaded.cpp

Source group: `group-016681-acba8b43fe22`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/auto/wayland/multithreaded/CMakeLists.txt`

**Purpose**
- Declares the Wayland auto-test target `tst_multithreaded` in QtBase test infrastructure.

**Important symbols/configuration**
- `qt_internal_add_test(tst_multithreaded ...)`: Qt internal CMake macro for test registration.
- `SOURCES`: only `tst_multithreaded.cpp`.
- `LIBRARIES`: links `SharedClientTest` (shared Wayland test support used by Qt’s client/compositor tests).

**Dependencies**
- Qt’s internal CMake test macros.
- `SharedClientTest` target from the surrounding test suite.

**Integration role**
- Build-system entry point that wires this test into the Wayland auto-test set; without this file, the test source is not compiled/executed in CI.

**Risks**
- Minimal by itself; primary risk is upstream rename/removal of `SharedClientTest` causing link failure.

**Study notes**
- Confirms this test is intentionally small and focused, relying on shared infrastructure rather than bespoke CMake logic.

---

### FILE: `sources/desktop/qtbase/tests/auto/wayland/multithreaded/tst_multithreaded.cpp`

**Purpose**
- Regression/behavior test for Qt Wayland client threading behavior: verifies that an external thread doing Wayland `poll()`/read cycles does not block the Qt main thread event loop.

**Important symbols/configuration**
- `ExternalWaylandReaderThread : public QThread`
  - Simulates “foreign library” Wayland reader thread.
  - Uses a private `wl_event_queue` and raw Wayland read protocol:
    - `wl_display_prepare_read_queue`
    - `wl_display_flush`
    - `poll(...)`
    - `wl_display_read_events` / `wl_display_cancel_read`
  - Exit signaling via pipe (`m_pipefd`) written in destructor with `'q'`.
- `tst_multithreaded : public QObject, private DefaultCompositor`
  - `initTestCase()`: compositor config
    - `m_config.autoConfigure = true`
    - `m_config.autoEnter = false`
  - `init()`: fetches Wayland display through `QPlatformNativeInterface::nativeResourceForWindow("display", NULL)` and starts external thread.
  - `cleanup()`: `QTRY_VERIFY2(isClean(), qPrintable(dirtyMessage()))` validates compositor/test state cleanup.
  - `mainThreadIsNotBlocked()`: measures `QTest::qWait(100)` duration and asserts `< 200ms`.
- `QCOMPOSITOR_TEST_MAIN(tst_multithreaded)`: test main/bootstrap from mock compositor framework.

**Dependencies**
- POSIX: `unistd.h`, `poll.h`, `pipe`, `read`, `write`, `close`, `poll`.
- Wayland client C API: `wayland-client-core.h`.
- Qt: `QThread`, `QGuiApplication`, `QPlatformNativeInterface`, `QElapsedTimer`, QtTest macros/utilities, compositor test macros.
- Local test infra: `mockcompositor.h`, `DefaultCompositor`, `SharedClientTest` (linked via CMake).

**Integration role**
- Tests interaction boundary between Qt’s Wayland event handling and non-Qt thread consumers of the same display FD.
- Helps catch deadlock/starvation regressions around Wayland read preparation and blocking behavior.

**Risks**
- Timing-based assertion (`< 200ms`) can be sensitive on heavily loaded/slower CI hosts.
- `Q_ASSERT` on `wl_display_prepare_read_queue(...) == 0` only active in debug builds; behavior differences possible in release test runs.
- Raw native handle acquisition via `nativeResourceForWindow("display", NULL)` assumes platform plugin/resource key stability.

**Study notes**
- The separate `wl_event_queue` with no proxies is key: it keeps the queue empty so `prepare_read_queue` should succeed reliably.
- The pipe-based wakeup is a deliberate anti-hang mechanism for stopping a blocking `poll()` loop cleanly.
- This is a narrow liveness test, not a full correctness test of cross-thread Wayland object dispatch.


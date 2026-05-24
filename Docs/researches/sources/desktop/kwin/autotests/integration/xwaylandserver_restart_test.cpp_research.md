# Research: sources/desktop/kwin/autotests/integration/xwaylandserver_restart_test.cpp

Source group: `group-010899-ab4ab4b31cde`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/kwin/autotests/integration/xwayland_selection_test.cpp`

**Purpose**
- Integration test suite for X11↔Wayland selection bridging in KWin, covering both `CLIPBOARD` and `PRIMARY` paths.
- Verifies normal transfer, empty-offer behavior, large payload (`INCR`) behavior, focus-switch race handling, and anti-snooping constraints (inactive X11 window cannot read selection).

**Important symbols / configuration**
- Helper templates/functions: `readMimeTypeData()`, `waitFuture()`, `generateText()`.
- X11 test harness types: `X11Display`, `X11Object`, `X11SelectionOwner`, `X11IncrSelectionTransaction`, `X11SelectionReader`.
- Atom handling via `atoms` globals (`clipboard`, `primary`, `targets`, `timestamp`, `incr`, `wl_selection`, `text`).
- `X11SelectionOwner::m_chunkSize = 256` drives forced incremental transfer in long-data cases.
- Test fixtures initialize 2 outputs and Wayland interfaces including `DataDeviceManager` and `WpPrimarySelectionV1`.

**Dependencies**
- KWin internals: `workspace()`, `waylandServer()`, `SeatInterface`, `X11Window`, `Test::*` harness.
- Wayland client APIs: `KWayland::Client::{DataDevice, DataSource, Pointer}` and test primary-selection wrappers.
- X11/XCB APIs: selection conversion, properties, `xcb_icccm` hints, event loop integration via `QSocketNotifier`.
- Qt concurrency/signaling: `QtConcurrent`, `QFutureWatcher`, `QSignalSpy`.

**Integration role**
- Exercises real compositor bridge behavior end-to-end rather than unit-level mocks.
- Validates activation/focus-gated data exposure policy in bridge code.
- Guards regressions in MIME announcement timing (`TARGETS` fetch-before-offer) and lifecycle transitions (selection set/clear).

**Risks / fragile points**
- Timing-sensitive async waits (`QSignalSpy::wait`, `QTRY*`) can flake under load.
- `X11SelectionReader` incremental handling depends on `INCR` protocol sequencing; subtle protocol differences could break assumptions.
- `X11Display::time()` returns `0`; tests rely on `XCB_CURRENT_TIME` semantics rather than realistic event timestamps.
- Manual event dispatch/object list mutation handling is careful but complex (`const auto objects = m_objects` copy in dispatcher).

**Study notes**
- Compare clipboard and primary-selection test pairs; structure is intentionally mirrored.
- The “switch focus before targets” cases are key for race-condition understanding in bridge setup.
- The snooping tests encode security expectations: same request yields data only when requester is active.

---

## FILE: `sources/desktop/kwin/autotests/integration/xwaylandserver_crash_test.cpp`

**Purpose**
- Verifies crash policy `Stop`: when Xwayland dies, KWin tears down X11 state and destroys all X11-managed windows (managed + override-redirect), while compositor keeps rendering.

**Important symbols / configuration**
- Config setup: `Xwayland/XwaylandCrashPolicy = "Stop"`.
- Core test method: `testCrash()`.
- Crash simulation: `xwayland->xwaylandLauncher()->process()->terminate()`.
- Validation signals: `Application::x11ConnectionChanged`, `Workspace::windowAdded`, `WorkspaceScene::frameRendered`.

**Dependencies**
- KWin internals: `kwinApp()`, `workspace()`, scene/compositor integration, Xwayland launcher process handle.
- XCB window creation paths including ICCCM hints for normal managed window.
- Qt guards: `QPointer<X11Window>` and `QTRY_VERIFY` for destruction checks.

**Integration role**
- Covers failure-mode cleanup across window tracking and global X11 connection state.
- Confirms compositor remains stable post-Xwayland crash by forcing a frame render.

**Risks / fragile points**
- Uses `terminate()` rather than hard kill; behavior can vary by shutdown timing, though test waits for connection-change signal.
- Assumes both test windows are registered via `windowAdded`; any signal-order changes could affect reliability.
- Post-crash assertions rely on eventual consistency (`QTRY_VERIFY`), potentially sensitive to slower CI environments.

**Study notes**
- Distinguishes managed (`isDecorated()`) and override-redirect window cleanup, important for full object-lifecycle coverage.
- Good reference for expected state after stop-policy crash: `x11Connection == nullptr`, `x11RootWindow == XCB_WINDOW_NONE`.

---

## FILE: `sources/desktop/kwin/autotests/integration/xwaylandserver_restart_test.cpp`

**Purpose**
- Verifies crash policy `Restart`: after Xwayland crash, KWin restarts Xwayland and accepts new X11 clients/windows.

**Important symbols / configuration**
- Config setup: `Xwayland/XwaylandCrashPolicy = "Restart"`.
- Helper: `kwin_safe_kill(QProcess *)` uses `QTimer::singleShot` to issue `kill()` while event loop spins.
- Lifecycle probes: `Xwl::Xwayland::started` and `Xwl::Xwayland::errorOccurred`.
- Triggering startup by `Test::createX11Connection()`.

**Dependencies**
- KWin Xwayland stack: `Xwl::Xwayland`, `XwaylandLauncher`, `Application`.
- XCB and ICCCM for creating/validating a post-restart X11 window.
- Scene render check via `WorkspaceScene::frameRendered`.

**Integration role**
- Ensures restart policy is functional, not just crash-detection.
- Proves end-to-end continuity: crash -> restart -> new client connect -> normal window management/rendering.

**Risks / fragile points**
- Signal-count assertions (`startedSpy.count() == 1/2`) may be brittle if startup retries or extra transitions are introduced.
- `errorOccurred` is used as “stopped” proxy; semantic changes to emitted errors could alter test intent.
- Event-loop timing around `kwin_safe_kill()` is deliberate and potentially sensitive to scheduler variance.

**Study notes**
- Complements crash-stop test; together they define expected behavior matrix for Xwayland crash policies.
- Useful reference for forcing deterministic process kill in Qt test environments.


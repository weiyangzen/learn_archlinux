# Research: sources/desktop/kwin/autotests/integration/xdgshellwindow_test.cpp

Source group: `group-010898-91bc13b42554`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/kwin/autotests/integration/xdgshellwindow_test.cpp`

- **Purpose:** Large integration suite for KWin’s `xdg-shell` window lifecycle and state transitions (map/unmap, configure/ack flow, maximize/fullscreen/minimize, popup behavior, modal behavior, geometry semantics, desktop/output reassignment edge cases).
- **Important symbols/configuration:**
  - `TestXdgShellWindow` test fixture with `initTestCase/init/cleanup`.
  - Environment setup in `init()`: two outputs `(0,0,1280x1024)` and `(1280,0,1280x1024)`, Wayland interfaces (`Seat`, `XdgDecorationV1`, `AppMenu`, `XdgDialogV1`), pointer warp, virtual desktop defaults.
  - Heavy use of `QSignalSpy` to validate protocol ordering and compositor signals.
  - Key protocol objects: `Test::XdgToplevel`, `Test::XdgPopup`, `Test::XdgSurface`, `Test::XdgPositioner`, `Test::XdgToplevelDecorationV1`.
- **Dependencies:**
  - KWin core/workspace/output/virtual desktop APIs, window model (`Window`), input stack.
  - KWayland client APIs (surface, seat, pointer, data structures, appmenu).
  - Qt test/runtime (`QTest`, `QSignalSpy`, `QProcess`, DBus).
  - Low-level UNIX pieces for freeze/kill responsiveness test (`socketpair`, `kill`, signals).
- **Integration role:**
  - Acts as behavior contract for compositor correctness under real protocol sequences, especially configure/ack/render timing.
  - Covers regressions around late initialization (state/deco after initial commit), popup reactivity/reposition ordering, CSD/SSD geometry transforms, and interaction between window state and output/desktop topology changes.
- **Risks and fragile points:**
  - Timing-sensitive waits (`wait()`, `qWait(10)`) can be flaky under load.
  - Hardcoded output sizes and assumptions about placement/activation may fail if test harness defaults change.
  - Spec-gray behavior explicitly tested (e.g., popup reposition before initial commit) could diverge across implementations.
  - Some tests rely on specific timeout heuristics (`killPingTimeout()/2`) and coarse timer fuzz.
- **Study notes:**
  - Focus first on state-machine tests: `testMapUnmap`, `testFullscreen`, `testMaximize*`, `testInteractiveMoveUnmaximize*`.
  - Then read geometry semantics group: `testXdgWindowGeometry*`, `testPointerInputTransform`.
  - Finally read policy/edge cases: modal/popup dismissal, desktop/output removal before initial commit/map, unconfigured buffer protocol errors.

## FILE: `sources/desktop/kwin/autotests/integration/xinerama_test.cpp`

- **Purpose:** Validates mapping between Xinerama screen index and KWin outputs when output priority changes under Xwayland scaling.
- **Important symbols/configuration:**
  - `XineramaTest::indexToOutput()`.
  - Outputs configured with scale `1.5`; `kwinApp()->setXwaylandScale(1.5)`.
  - `OutputConfiguration` priorities swapped and verified through `workspace()->xineramaIndexToOutput(index)`.
- **Dependencies:**
  - KWin output/workspace/output-configuration APIs.
  - X11 connection bootstrap via `Test::createX11Connection()` to ensure Xwayland path is active.
- **Integration role:**
  - Guards compatibility layer behavior for X11 clients relying on Xinerama index ordering.
- **Risks:**
  - Assumes stable output list ordering from `workspace()->outputs()`.
  - Sensitive to Xwayland startup availability in CI/runtime environment.
- **Study notes:**
  - Treat as a focused regression test for priority-driven remapping, not general multi-monitor geometry logic.

## FILE: `sources/desktop/kwin/autotests/integration/xwayland_dnd_test.cpp`

- **Purpose:** End-to-end drag-and-drop interoperability tests across X11 (XDND) and Wayland data-device paths, including cancellations and mime negotiation.
- **Important symbols/configuration:**
  - Test fixture `XwaylandDndTest` with bidirectional scenarios: `x11ToX11`, `x11ToWayland*`, `waylandToX11*`, cancellation/unaware-target cases.
  - Helper infra:
    - `X11Display` event pump and atom/mime translation.
    - `X11SelectionOwner`, `X11SelectionReader`, `X11IncrSelectionTransaction` for selection transfer (incl. INCR protocol).
    - `X11Drag` and `X11DropHandler` implementing XDND enter/position/status/drop/finish.
    - `X11Pointer` for observed X events.
  - Utility helpers: `waitTwo`/`KWAIT_TWO`, `readMimeTypeData`, `waitFuture`, `generateText`.
- **Dependencies:**
  - KWin input/seat/workspace/X11 window integration.
  - KWayland client DnD APIs (`DataDevice`, `DataSource`, `DataOffer`).
  - XCB/XFixes/ICCCM atoms and custom XDND message construction.
  - QtConcurrent/Futures for async data reads.
- **Integration role:**
  - Verifies data bridge semantics between protocol worlds, including mime offer/accept, action negotiation, pointer routing differences, and finish/cancel behavior.
  - Covers both simple payload and chunked transfer (INCR) behavior.
- **Risks and known gap:**
  - Heavily timing/event-order dependent; dual event loops (Qt + XCB) can produce flake risk.
  - There is an explicit expected failure: source-destroy monitoring gap in `destroyX11ToWaylandSource` (`QEXPECT_FAIL` notes bridge limitation).
  - Atom/mime mapping special-case (`TEXT` ↔ `text/plain`) is protocol-sensitive.
- **Study notes:**
  - Read helper classes first; they define the XDND model used by all tests.
  - Then compare the asymmetry highlighted by comments: X11 source keeps pointer events in `x11->wayland`; X11 target doesn’t get pointer stream until drop in `wayland->x11`.

## FILE: `sources/desktop/kwin/autotests/integration/xwayland_input_test.cpp`

- **Purpose:** Verifies pointer enter/leave behavior for Xwayland windows under server-side decoration (SSD) and client-side decoration (CSD) with frame extents.
- **Important symbols/configuration:**
  - `XWaylandInputTest` fixture sets two outputs and forces `QT_QPA_PLATFORM=wayland`.
  - `X11EventReaderHelper` pumps XCB events and emits simplified `entered/left`.
  - Test cases:
    - `testPointerEnterLeaveSsd()`: checks enter/leave coordinates adjusted by server-side frame margins.
    - `testPointerEventLeaveCsd()`: checks CSD extents (`NETWinInfo::setGtkFrameExtents`) and frame vs buffer geometry mapping.
  - Xwayland version guard: skips if release `< 1.18`.
- **Dependencies:**
  - KWin pointer/seat/workspace/X11 integration (`X11Window`).
  - XCB + ICCCM + NETWM metadata paths for window type/extents.
- **Integration role:**
  - Ensures coordinate transforms and focus surface behavior are correct when KWin mediates pointer events for X11 windows with different decoration ownership.
- **Risks:**
  - Requires working Xwayland and specific minimum version.
  - Uses real pointer warps and event timing; susceptible to environment jitter.
- **Study notes:**
  - Key takeaway is geometry-space conversion correctness: buffer-space events must align with frame-space pointer movement across SSD/CSD differences.


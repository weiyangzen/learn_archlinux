# Research: sources/desktop/qtbase/tests/auto/wayland/xdgshell/tst_xdgshell.cpp

Source group: `group-016696-889b70a9fe70`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/auto/wayland/xdgshell/CMakeLists.txt`
- **Purpose:** Declares the `tst_xdgshell` autotest target for QtWayland xdg-shell behavior.
- **Important symbols/configuration:** Uses `qt_internal_add_test(tst_xdgshell)` with `SOURCES tst_xdgshell.cpp` and `LIBRARIES SharedClientTest`.
- **Dependencies:** Build-time dependency on Qt’s internal test infra and the shared Wayland client test support library (`SharedClientTest`).
- **Integration role:** Wires this test into QtBase’s `tests/auto/wayland` suite so it runs as part of Wayland client regression coverage.
- **Risks:** Minimal file-level risk; main risk is indirect (if `SharedClientTest` ABI/test helpers change, this test target can break).
- **Study notes:** Start here to confirm target naming/linkage before tracing runtime behavior in `tst_xdgshell.cpp`.

### `sources/desktop/qtbase/tests/auto/wayland/xdgshell/tst_xdgshell.cpp`
- **Purpose:** End-to-end protocol/behavior test suite for QtWayland xdg-shell client logic using a mock compositor, focused on configure/ack flow, popup semantics, modality, and lifecycle edge cases.
- **Important symbols/configuration:**  
  - `class tst_xdgshell : public QObject, private DefaultCompositor` is the core fixture.  
  - `initTestCase()` sets `QT_WAYLAND_DISABLE_WINDOWDECORATION=1` for deterministic geometry/state behavior.  
  - `cleanup()` enforces compositor/client cleanup via `isClean()` / `dirtyMessage()`.  
  - Heavy use of `QCOMPOSITOR_TRY_VERIFY`, `QCOMPOSITOR_TRY_COMPARE`, `QTRY_*`, and `QSignalSpy` for async protocol assertions.  
  - Key protocol objects/helpers: `xdgSurface()`, `xdgToplevel()`, `xdgPopup()`, `pointer()`, `keyboard()`, `get<XdgWmBase>()`, `nextSerial()`.
- **Dependencies:**  
  - Qt GUI/test stack: `QObject`, `QRasterWindow`, `QWindow`, `QSignalSpy`, QTest data-driven APIs.  
  - QtWayland internals/private headers: Wayland protocol and `QWaylandWindow` private state access.  
  - Mock compositor framework (`mockcompositor.h`) that emulates server-side Wayland objects/events.
- **Integration role:** Acts as regression guardrail for QtWayland client conformance and bug fixes (e.g., popup grab sequencing, state transitions, ping/pong, min/max hints, foreign/native resource handling) under controlled compositor stimuli.
- **Risks:**  
  - Uses private QtWayland APIs; prone to breakage with internal refactors/protocol evolution.  
  - Async/event-driven tests can be timing-sensitive and flaky under slow CI/load.  
  - Behavior assumptions tied to xdg-shell semantics (e.g., configure ordering, popup grab legality) must stay aligned with compositor/mock implementation.
- **Study notes:**  
  - Best read by scenario clusters: configure handshake (`basicConfigure`, `configureSize/States/Bounds`), popup hierarchy/grabs (`popup`, `tooltip*`, `switchPopups`, `grabbingSiblingPopups`), modality/dialog, and suspend exposure behavior.  
  - Track serial lifecycle carefully (`sendCompleteConfigure` -> commit/ack assertions) to understand pass/fail conditions.  
  - Cross-reference `mockcompositor` object fields (`m_committed*`, `m_grabbed`, `m_parentXdgSurface`) to map each assertion to protocol state.


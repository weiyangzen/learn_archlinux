# Research: sources/desktop/qtbase/tests/auto/wayland/nooutput/tst_nooutput.cpp

Source group: `group-016682-9b721d66e814`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/auto/wayland/nooutput/CMakeLists.txt`

**Purpose**
- Declares a single Qt autotest target `tst_nooutput` for the Wayland `nooutput` scenario.

**Important symbols/configuration**
- `qt_internal_add_test(tst_nooutput ...)`: Qt-internal test registration macro.
- `SOURCES`: `tst_nooutput.cpp`.
- `LIBRARIES`: links `SharedClientTest` (test infrastructure shared by Wayland client tests).

**Dependencies**
- Qt’s internal CMake test macros.
- `SharedClientTest` support library.

**Integration role**
- Build-system entry point that wires this test into the `qtbase` auto-test suite under Wayland.
- Ensures the runtime test code is compiled with the shared Wayland mock-client scaffolding.

**Risks**
- If `SharedClientTest` API/ABI changes, this test can fail to build.
- Internal macro behavior changes could alter test discovery/execution semantics.

**Study notes**
- Minimal file; all behavior is in `tst_nooutput.cpp`.
- Useful as a map to test target name and linked test harness.

---

### FILE: `sources/desktop/qtbase/tests/auto/wayland/nooutput/tst_nooutput.cpp`

**Purpose**
- Verifies Wayland client/window behavior when compositor exposes **no `wl_output` objects** (no screens), specifically around exposure timing and configure flow.

**Important symbols/configuration**
- `NoOutputCompositor : DefaultCompositor`
  - Constructor calls `removeAll<Output>()` via `exec(...)` to remove outputs.
  - Sets `m_config.autoConfigure = false` to require explicit configure messages.
- `tst_nooutput : QObject, private NoOutputCompositor`
  - `cleanup()`:
    - Asserts `getAll<Output>().size() == 0`.
    - Asserts compositor state cleanliness via `isClean()/dirtyMessage()`.
  - `noScreens()`:
    - Creates/shows `QRasterWindow`.
    - Waits for `xdgToplevel()` existence.
    - Verifies visible-but-not-exposed before first `xdg_surface` configure.
    - Sends `xdg_toplevel.configure` and `xdg_surface.configure(nextSerial())`.
    - Verifies window becomes exposed afterward.
- Test entry macros:
  - `QCOMPOSITOR_TEST_MAIN(tst_nooutput)`
  - Includes generated MOC file.

**Dependencies**
- Mock compositor test framework (`mockcompositor.h`, `MockCompositor` namespace, `QCOMPOSITOR_*` macros).
- Qt GUI classes: `QScreen`, `QRasterWindow`.
- Wayland xdg-shell protocol handling exposed through test harness (`xdgToplevel()`, `xdgSurface()`).

**Integration role**
- Regression/behavioral guard for Qt Wayland client logic when no outputs are announced.
- Confirms exposure is gated by protocol configure events, not by screen presence.

**Risks**
- Asynchronous timing sensitivity (`QTRY_VERIFY`, compositor/client event loop) can cause flaky behavior under slow/loaded CI.
- Assumes test harness semantics for `exec(...)` and protocol object availability; harness changes can break expectations.
- Scenario is intentionally narrow (no outputs + manual configure), so it may not catch multi-output or dynamic output attach/remove edge cases.

**Study notes**
- Key invariant: “no outputs” must remain true through cleanup.
- Core behavioral assertion: `isVisible()` may be true before `isExposed()`, and first exposure requires configure handshake.
- Good reference test for understanding Qt Wayland window lifecycle without compositor output advertisement.


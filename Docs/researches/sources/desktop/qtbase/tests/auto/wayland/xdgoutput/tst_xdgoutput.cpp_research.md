# Research: sources/desktop/qtbase/tests/auto/wayland/xdgoutput/tst_xdgoutput.cpp

Source group: `group-016695-66c8351f033f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/auto/wayland/xdgoutput/CMakeLists.txt`

**Purpose**
- Defines the `tst_xdgoutput` Wayland auto-test target in QtBase.

**Important symbols/configuration**
- `qt_internal_add_test(tst_xdgoutput ...)` creates the test executable.
- `SOURCES`: `tst_xdgoutput.cpp`.
- `LIBRARIES`: links `SharedClientTest` (test infra shared by client/compositor tests).

**Dependencies**
- Qt internal CMake test macros.
- `SharedClientTest` support library.

**Integration role**
- Build-system entrypoint that wires this test into Qt’s automated Wayland test suite.

**Risks**
- Minimal logic here; main risk is hidden coupling to `SharedClientTest` behavior and availability.

**Study notes**
- This file confirms the test is intentionally narrow: single source file + shared harness.


### FILE: `sources/desktop/qtbase/tests/auto/wayland/xdgoutput/tst_xdgoutput.cpp`

**Purpose**
- Validates Qt Wayland client handling of `xdg-output-unstable-v1` (v3), especially logical geometry/size updates and screen assignment races.

**Important symbols/configuration**
- `XdgOutputV1Compositor : DefaultCompositor`: test compositor that registers `XdgOutputManagerV1` version `3`.
- `xdgOutput(int i=0)`: helper to fetch per-output xdg-output object.
- Test class `tst_xdgoutput : QObject, private XdgOutputV1Compositor` with slots:
  - `cleanup()`: asserts compositor/client state is reset (single default output/screen, clean state).
  - `primaryScreen()`: checks client bound manager resource version and default logical geometry; verifies primary `QScreen`.
  - `overrideGeometry()`: creates second output with custom logical geometry and verifies client-side `QScreen` geometry/size.
  - `changeGeometry()`: verifies logical size changes are not applied until `wl_output.done`.
  - `outputCreateEnterRace()`: exercises race when window surface enter/leave is coordinated with output creation/binding.
- Runtime toggles in race test:
  - `m_config.autoConfigure = true/false`
  - `m_config.autoEnter = false/true`
- Uses `QCOMPOSITOR_*` and `QTRY_*` macros for async synchronization/asserts.

**Dependencies**
- Local test harness headers: `xdgoutputv1.h`, `mockcompositor.h`.
- Qt GUI classes: `QScreen`, `QRasterWindow`, `QWindow`, `QSignalSpy`.
- Wayland server-side mock types from `MockCompositor` and `QtWaylandServer`.

**Integration role**
- Acts as protocol-correctness regression coverage between mock Wayland compositor events and Qt client screen model updates.

**Risks**
- Async/event-order sensitivity: tests rely on `QTRY_*` timing and compositor-thread direct connection sequencing.
- Race test mutates shared compositor config flags and restores them manually; failures before reset could affect subsequent tests.
- Behavior assumptions are specific to unstable-v1 protocol version 3.

**Study notes**
- Key behavioral contract under test: client should buffer `logical_size` until `done`.
- `outputCreateEnterRace()` is the most fragile/valuable case for diagnosing real-world multi-output window-screen reassignment races.



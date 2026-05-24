# Research: sources/desktop/qtbase/tests/auto/wayland/tabletv2/tst_tabletv2.cpp

Source group: `group-016692-fbb8d3a9dc1a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/wayland/tabletv2/CMakeLists.txt`

**Purpose**
Defines a single Qt auto-test target for Wayland tablet-v2 behavior.

**Important symbols/configuration**
- `qt_internal_add_test(tst_tabletv2 ...)`
- Sources: `tst_tabletv2.cpp`
- Linked helper lib: `SharedClientTest`
- Comment notes this was generated from `tabletv2.pro`.

**Dependencies**
- Qt internal test CMake macros.
- `SharedClientTest` test support library.

**Integration role**
- Wires this test into QtBase’s Wayland auto-test suite; no runtime logic, only build/test registration.

**Risks**
- Minimal; primary risk is build breakage if `SharedClientTest` or internal macro behavior changes.

**Study notes**
- This file is the entry point for building/running the test, but all protocol/event semantics are in `tst_tabletv2.cpp`.

---

## FILE: `sources/desktop/qtbase/tests/auto/wayland/tabletv2/tst_tabletv2.cpp`

**Purpose**
Implements an end-to-end protocol test for `zwp_tablet_*_v2` Wayland interfaces and validates Qt event translation (`QTabletEvent`) in a mock compositor/client setup.

**Important symbols/configuration**
- `constexpr int tabletVersion = 1` (protocol version used for bind assertions).
- Mock protocol server objects:
  - `TabletManagerV2` (`zwp_tablet_manager_v2` global)
  - `TabletSeatV2` (`zwp_tablet_seat_v2`)
  - `TabletV2`, `TabletToolV2`, `TabletPadV2`
- Lifecycle tracking containers:
  - `m_tabletsWaitingForDestroy`, `m_toolsWaitingForDestroy`, `m_padsWaitingForDestroy`
  - `TabletManagerV2::isClean()` checks these to detect leaked protocol objects/resources.
- Event capture helpers:
  - `ProximityFilter` captures `TabletEnter/LeaveProximity` globally.
  - `TabletWindow` captures per-window `tabletEvent(...)`.
- Test cases (`tst_tabletv2` slots):
  - manager bind/seat creation
  - destroy flows (tablet/tool/pad)
  - ordering edge cases (remove tablet before tool/pad)
  - proximity/move/press/release
  - tool-type -> `pointerType`/`deviceType` mapping
  - hardware serial -> `QPointingDeviceUniqueId`
  - stylus button mapping (`BTN_STYLUS`, `BTN_STYLUS2`)

**Dependencies**
- `mockcompositor.h` infrastructure (`DefaultCompositor`, `Seat`, `Surface`, `QCOMPOSITOR_*` macros).
- Generated Wayland server header: `<qwayland-server-tablet-unstable-v2.h>`.
- Qt GUI/event stack: `QRasterWindow`, `QTabletEvent`, `QPointingDevice`, `QTest`.

**Integration role**
- Acts as a contract test between Wayland tablet-v2 protocol signaling and Qt client-side tablet input semantics.
- Verifies batching behavior (`sendFrame()`), serial/time generation, and persistent state across events (pressure/rotation/tilt retained when not resent).
- Guards regression in protocol-object destruction and event mapping behavior.

**Risks / weak points visible in code**
- Explicit simplification: assumes effectively one relevant tool resource (`toolResource()` asserts single resource); comments acknowledge multi-client/multi-seat-bind cases are not fully modeled.
- Some behavior marked TODO/uncertain:
  - “send extra stuff before done?”
  - device mapping choices (e.g., `type_brush`, `type_finger`, `type_mouse`)
  - missing capability-based cases (FourDMouse/RotationStylus).
- Tests rely on async waits (`QTRY_*`, `QCOMPOSITOR_TRY_*`); timing/order issues could cause flakiness if infrastructure changes.
- Uses frame margin offsets to map compositor coordinates to window-local positions; sensitive to platform/windowing decoration behavior.

**Study notes**
- Good file to understand Qt Wayland input-test style: fake server objects emit protocol events, then assertions inspect `QTabletEvent`.
- Destruction-handling pattern is important: protocol `removed` signal and client `destroy` ack are tracked separately via waiting lists.
- `sendFrame()` is central to when queued state becomes observable in Qt events.


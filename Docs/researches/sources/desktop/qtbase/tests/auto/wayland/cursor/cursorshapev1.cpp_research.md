# Research: sources/desktop/qtbase/tests/auto/wayland/cursor/cursorshapev1.cpp

Source group: `group-016677-e833377dc24b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/auto/wayland/cursor/CMakeLists.txt`

**Purpose**
Defines the Wayland cursor auto-test target `tst_wayland_cursor`.

**Important symbols/config**
- `qt_internal_add_test(tst_wayland_cursor ...)`
- Sources: `tst_cursor.cpp`, `cursorshapev1.cpp`
- Link dependency: `SharedClientTest`

**Dependencies**
- Qt internal test infrastructure (`qt_internal_add_test`)
- Shared test utility library (`SharedClientTest`), likely providing mock compositor/client helpers used in test code.

**Integration role**
Build-system entrypoint wiring the protocol mock (`cursorshapev1.cpp`) and behavior tests (`tst_cursor.cpp`) into one executable.

**Risks**
- Missing/changed symbols in `SharedClientTest` would break link or runtime behavior.
- If protocol mock file is omitted/renamed, tests won’t validate cursor-shape-v1 path.

**Study notes**
- This file confirms test scope is intentionally narrow: one protocol mock + one test suite.


### `sources/desktop/qtbase/tests/auto/wayland/cursor/cursorshapev1.cpp`

**Purpose**
Implements a mock Wayland `wp_cursor_shape_*_v1` server-side protocol used by tests to observe cursor-shape requests from clients.

**Important symbols/config**
- `MockCompositor::CursorShapeManager`
  - Inherits/generated server class `QtWaylandServer::wp_cursor_shape_manager_v1`
  - Handles `get_pointer` and tracks created devices in `m_cursorDevices`.
- `MockCompositor::CursorShapeDevice`
  - Inherits `QtWaylandServer::wp_cursor_shape_device_v1`
  - Stores `m_currentShape`
  - Emits `setCursor(serial)` on `set_shape`.
- Resource lifecycle hooks:
  - `wp_cursor_shape_device_v1_destroy_resource` -> `delete this`
  - `wp_cursor_shape_device_v1_destroy` -> `wl_resource_destroy(...)`

**Dependencies**
- Generated Qt Wayland server protocol wrappers.
- Mock compositor types (`CoreCompositor`, `Pointer`, `Global` via header).
- Qt signal/slot runtime and Wayland C resource types (`wl_client`, `wl_resource`).

**Integration role**
Bridge between test client actions (setting cursor) and observable server-side state/signals. Enables asserting which protocol path client used (shape enum path vs legacy surface cursor path).

**Risks**
- Raw pointer ownership (`new`, self-delete) can be fragile if lifecycle assumptions change.
- `static_cast` from `uint32_t shape` to enum has no validation; invalid values would still be accepted.
- Only first device is typically inspected by tests; multi-device behavior may be under-tested.

**Study notes**
- The key observation point is `m_currentShape` + `setCursor(serial)` emission, not rendering.
- Cleanup path removes device from manager on `destroyed`, reducing stale pointers.


### `sources/desktop/qtbase/tests/auto/wayland/cursor/cursorshapev1.h`

**Purpose**
Declares mock compositor classes for cursor-shape-v1 protocol manager/device used by cursor tests.

**Important symbols/config**
- `CursorShapeManager : Global, wp_cursor_shape_manager_v1`
  - Constructor with protocol version default `1`
  - `QList<CursorShapeDevice *> m_cursorDevices`
  - Override: `wp_cursor_shape_manager_v1_get_pointer(...)`
- `CursorShapeDevice : QObject, wp_cursor_shape_device_v1`
  - State: `Pointer *m_pointer`, `shape m_currentShape = shape_default`
  - Signal: `setCursor(uint serial)`
  - Overrides: destroy/resource/set_shape handlers

**Dependencies**
- `coreprotocol.h` for mock compositor base/types.
- `<qwayland-server-cursor-shape-v1.h>` generated protocol API.
- Qt meta-object (`Q_OBJECT`, signals).

**Integration role**
Defines the protocol-facing contract that test code introspects (`m_currentShape`, signal emissions, device list).

**Risks**
- Public mutable members (`m_cursorDevices`, `m_pointer`, `m_currentShape`) simplify tests but reduce encapsulation.
- No explicit thread-safety; assumed single-threaded compositor test context.

**Study notes**
- Enum `shape` comes from generated protocol base class; test comparisons rely on these protocol-defined constants (`shape_wait`, `shape_grab`, etc.).


### `sources/desktop/qtbase/tests/auto/wayland/cursor/tst_cursor.cpp`

**Purpose**
End-to-end Qt Wayland auto-test validating client cursor behavior with `cursor-shape-v1` and fallback legacy cursor-surface path.

**Important symbols/config**
- Test class: `tst_cursor : QObject, private DefaultCompositor`
- Setup:
  - Constructor: `m_config.autoConfigure = true`, `add<CursorShapeManager>(1)`
  - `initTestCase`: `QT_WAYLAND_DISABLE_WINDOWDECORATION=1`
  - `cleanup`: `QTRY_VERIFY2(isClean(), dirtyMessage())`
- Helper: `cursorShape()` returns first device from manager.
- Test cases:
  - `setCursor()`
    - Verifies default shape on pointer enter.
    - Verifies Qt cursor type mapping (`WaitCursor` -> `shape_wait`, `BusyCursor` -> `shape_progress`).
    - Verifies `BlankCursor` and pixmap cursors use old `Pointer::setCursor` path, not shape-v1.
    - Verifies switching between protocol path and legacy path works repeatedly.
  - `overrideCursor()`
    - Multi-window enter/leave behavior (`shape_grab`, `shape_pointer`).
    - `QGuiApplication::setOverrideCursor` forces `shape_wait`.
    - `restoreOverrideCursor` reverts to current-surface shape.
- Signals watched:
  - `Pointer::setCursor` (legacy surface path)
  - `CursorShapeDevice::setCursor` (shape-v1 path)

**Dependencies**
- Mock compositor framework (`mockcompositor.h`, `DefaultCompositor`, `Pointer`, `xdgSurface`, macros).
- Qt GUI classes (`QRasterWindow`, `QCursor`, `QPixmap`, `QGuiApplication`).
- Private Wayland client internals (`wayland-wayland-client-protocol.h`, `qwaylandwindow_p.h`).
- `CursorShapeManager/Device` mock protocol implementation.

**Integration role**
Behavioral contract test for Qt Wayland cursor dispatch logic:
- when to use `wp_cursor_shape_device_v1.set_shape`
- when to fallback to legacy cursor surface protocol
- how focus transitions and override cursor affect emitted shape

**Risks**
- Uses private QtWayland headers; sensitive to internal API churn.
- Timing-sensitive async waits (`wait()`, compositor macros) can be flaky in slow/loaded CI environments.
- `cursorShape()` assumes first device index is relevant; could mask multi-pointer/device edge cases.
- Assertions are protocol-path focused; do not validate visual cursor output.

**Study notes**
- Serial validation (`sendEnter` serial equals signal arg) is a key correctness check.
- Test explicitly models protocol coexistence: shape-v1 for standard cursor enums, old path for blank/bitmap.
- `sendFrame` usage in `overrideCursor` indicates frame event ordering matters for update delivery.


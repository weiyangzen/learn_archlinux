# Research: sources/desktop/kwin/autotests/wayland/client/test_wayland_windowmanagement.cpp

Source group: `group-010914-50cb2b6ba2d4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [test_wayland_subsurface.cpp](/home/sansha/Github/learn_archlinux/sources/desktop/kwin/autotests/wayland/client/test_wayland_subsurface.cpp)
- **Purpose**: End-to-end client/server tests for Wayland subsurface semantics in KWin (creation, stacking, sync/desync commit behavior, tree mapping, hit-testing, and destruction safety).
- **Important symbols/configuration**:
  - Test fixture `TestSubSurface` with `init()/cleanup()` creating in-process `KWin::Display`, `CompositorInterface`, `SubCompositorInterface`, and KWayland client objects.
  - Heavy use of `QSignalSpy` for protocol/event ordering assertions.
  - Core APIs under test: `SubSurfaceInterface::{mode, position, mainSurface}`, `SurfaceInterface::{above, below, surfaceAt, inputSurfaceAt, isMapped}`.
  - Explicit `wl_display_flush()` + `QCoreApplication::processEvents()` used to force roundtrips.
- **Dependencies**: Qt Test + Qt event loop/threading, KWin Wayland server interfaces, KWayland client wrappers, shared-memory buffers (`ShmPool`), raw wayland-client flush.
- **Integration role**: Guards protocol-correct behavior between KWayland client library and KWin compositor internals, especially deferred state application in synchronized subsurfaces and subtree lifecycle handling.
- **Risks / fragility**:
  - Known expected failures (`QEXPECT_FAIL`) around child stacking add/remove behavior (QtWayland workaround), so some assertions document current broken/legacy behavior.
  - Timing-sensitive waits and manual event pumping can be flaky under load.
  - Destruction-order tests are crash-prevention oriented; regressions likely appear as intermittent UAF/ordering failures.
- **Study notes**:
  - Key behavior: sync mode defers child state until parent commit; desync applies immediately.
  - `testSurfaceAt()` is the best reference for geometry + input-region hit-test semantics across subsurface trees.
  - `testDestroyCommittedSubSurfaceBeforeParent()` captures a subtle “pending synchronized state + child destroyed” edge case.

### [test_wayland_surface.cpp](/home/sansha/Github/learn_archlinux/sources/desktop/kwin/autotests/wayland/client/test_wayland_surface.cpp)
- **Purpose**: Broad validation of single-surface behavior: damage, attach/unmap, frame callbacks, opaque/input regions, scale, output enter/leave, disconnect teardown, idle inhibit.
- **Important symbols/configuration**:
  - Fixture `TestWaylandSurface`; initializes `CompositorInterface` and `IdleInhibitManagerV1Interface`.
  - Tests server `SurfaceInterface` state transitions (`mapped/unmapped`, `bufferDamage`, `size`, `input`, `opaque`, `outputs`, `inhibitsIdle`).
  - Buffer correctness validated via `GraphicsBuffer` + `GraphicsBufferView` image comparisons.
  - `testDisconnect()` explicitly tears down client connection and verifies server-side cleanup.
- **Dependencies**: KWin core buffer abstractions (`graphicsbuffer*`, `Region`), KWayland client compositor/shm/output/idle-inhibit APIs, FakeOutput test utility, Wayland protocol calls (`wl_surface_frame`).
- **Integration role**: Acts as regression suite for core surface contract that many higher-level shell protocols depend on.
- **Risks / fragility**:
  - Some waits rely on event timing and multiple `processEvents()` calls.
  - Buffer release timing is asynchronous (`isReleased()` checks after extra event processing).
  - Scale/damage coordinate transforms are easy regression points (surface vs buffer space).
- **Study notes**:
  - `testDamage()` clearly documents expected conversion between surface damage and buffer damage under scaling.
  - `testAttachBuffer()` demonstrates pixel-format normalization (premultiplication expectations).
  - `testInhibit()` confirms inhibition is ref-count-like (multiple inhibitors).

### [test_wayland_windowmanagement.cpp](/home/sansha/Github/learn_archlinux/sources/desktop/kwin/autotests/wayland/client/test_wayland_windowmanagement.cpp)
- **Purpose**: Verifies Plasma window management protocol behavior across server/client wrappers (window metadata/state sync, requests, lifecycle, parent relations, show-desktop state).
- **Important symbols/configuration**:
  - Fixture `TestWindowManagement` builds `PlasmaWindowManagementInterface` + client `PlasmaWindowManagement`.
  - Uses function-pointer metatypes for table-driven request tests (`testRequests*`).
  - Initializes one server window (`setPid(1337)`) and one surface baseline in `init()`.
- **Dependencies**: KWin `plasmawindowmanagement` server API, KWayland client plasma window APIs, compositor/surface for minimized geometry mapping, Wayland plasma protocol constants/macros.
- **Integration role**: Protocol-compat and state-machine regression coverage for task manager/window control features used by Plasma shell clients.
- **Risks / fragility**:
  - Lifecycle race areas: unmapped/destroyed sequencing, active window reassignment, temporary create-then-unmap windows.
  - Client-side “semantically wrong but should not crash” paths are explicitly exercised; failures likely indicate robustness regressions.
- **Study notes**:
  - `testRequestsBoolean_data()` is effectively a map of state bits to server request signals.
  - `testCreateAfterUnmap()` captures tricky bind/order behavior for short-lived server windows.
  - `cleanup()` asserts server surface destruction via `QPointer` nulling, useful for ownership assumptions.

### [test_xdg_foreign.cpp](/home/sansha/Github/learn_archlinux/sources/desktop/kwin/autotests/wayland/client/test_xdg_foreign.cpp)
- **Purpose**: Tests xdg-foreign v2 export/import parent-child linking and cleanup correctness when either side is destroyed.
- **Important symbols/configuration**:
  - Fixture `TestForeign` with helper `doExport()` that performs full export→import→`setParentOf()` flow.
  - Server validation through `XdgForeignV2Interface::transientChanged` and `transientFor()`.
  - Client-side handles: `XdgExporter`, `XdgImporter`, `XdgExported`, `XdgImported`.
- **Dependencies**: KWin xdg-foreign-v2 server interface, KWayland xdgforeign client wrappers, compositor/surface plumbing, Qt pointer tracking (`QPointer`).
- **Integration role**: Ensures transient-parent relationships for cross-client surfaces are reliable and cleaned up safely.
- **Risks / fragility**:
  - Destruction semantics are async (`deleteLater` + waits); potential ordering flakes.
  - Invalid-handle import behavior is critical for protocol hardening (must destroy imported object, not crash).
- **Study notes**:
  - `testExportTwoTimes()` and `testImportTwoTimes()` confirm many-to-one relationship support.
  - `testDeleteExported()` validates both server transient reset and client `importedDestroyed` signal.

### [test_xdg_output.cpp](/home/sansha/Github/learn_archlinux/sources/desktop/kwin/autotests/wayland/client/test_xdg_output.cpp)
- **Purpose**: Validates xdg-output v1 metadata propagation (logical position/size, name, description) and update behavior.
- **Important symbols/configuration**:
  - Fixture sets one `FakeBackendOutput` (1920x1080@1.5 scale, position 11/12, name/model/manufacturer) and offers it via `XdgOutputManagerV1Interface`.
  - `testChanges()` binds `Output` and `XdgOutput`, then mutates backend info via `LogicalOutput::copyInfoFrom`.
- **Dependencies**: KWin output + xdgoutput server interfaces, KWayland output/xdgoutput client APIs, FakeOutput test helper.
- **Integration role**: Confirms compositor→client monitor metadata path used by shell layout and window placement logic.
- **Risks / fragility**:
  - Contains explicit expected failures noting `KWayland::Client::XdgOutput` partial-update handling issues.
  - Single-output synthetic setup may miss multi-output edge cases.
- **Study notes**:
  - Initial bind expectations are explicit (position, scaled logical size, textual metadata).
  - Current known bug scope is documented directly by `QEXPECT_FAIL` around partial updates.


# Research: sources/desktop/plasma-workspace/shell/autotests/mockserver/wlr-layer-shell-unstable-v1.xml

Source group: `group-013139-fa5005690bb7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-workspace/shell/autotests/mockserver/CMakeLists.txt`
- **Purpose:** Builds a reusable `SharedClientTest` object library for Wayland mock-server autotests.
- **Important symbols/config:** `find_package(WaylandProtocols 1.24 REQUIRED)`, `-D_GLIBCXX_USE_NANOSLEEP`, Qt 6.8+ conditional `PRIVATE_CODE`, Wayland protocol codegen (`qt6_generate_wayland_protocol_*_sources`) for core Wayland, xdg-shell/output, KDE protocols, and local `wlr-layer-shell`.
- **Dependencies:** Qt Test/Gui/WaylandClientPrivate, `Wayland::Server`, Threads, protocol XMLs from Wayland + Plasma trees.
- **Integration role:** Central build glue that ensures generated client/server protocol stubs are compiled into all mockserver tests.
- **Risks:** Version coupling (Qt6 API and protocol XML locations); private Qt APIs (`Qt::WaylandClientPrivate`) can be brittle across upgrades.
- **Study notes:** If tests fail at build-time, first verify protocol paths/macros (`PLASMA_WAYLAND_PROTOCOLS_DIR`, `WaylandProtocols_DATADIR`) and Qt version branch.

---

### `sources/desktop/plasma-workspace/shell/autotests/mockserver/corecompositor.cpp`
- **Purpose:** Implements core mock compositor lifecycle, event dispatch thread, and global object ownership.
- **Important symbols/config:** `CoreCompositor` ctor creates `wl_display`, auto socket, sets `WAYLAND_DISPLAY`; background dispatch loop sleeps 20ms then `dispatch()`.
- **Dependencies:** libwayland server APIs, Qt timing/logging/asserts, `Global` objects.
- **Integration role:** Threading and synchronization backbone used by all protocol globals (compositor, xdg-shell, seat, etc.).
- **Risks:** Concurrency hazards if caller skips lock discipline; destructor ordering relies on clean shutdown (`m_running=false`, join thread, destroy display).
- **Study notes:** `warnIfNotLockedByThread()` is a key diagnostic hook; tests should prefer `exec(...)`/`Lock` to avoid races.

---

### `sources/desktop/plasma-workspace/shell/autotests/mockserver/corecompositor.h`
- **Purpose:** Declares `CoreCompositor`, lock model, `Global` test-cleanliness contract, and helper templates.
- **Important symbols/config:**  
  - `Global::isClean()/dirtyMessage()` contract for leak/state checks.  
  - `CoreCompositor::exec(...)` lock-wrapped execution helper.  
  - Unsafe APIs (`add/remove/get/getAll/nextSerial/client`) require lock ownership.  
  - `Lock` class tracks owning thread ID.
  - Helpers: `toByteArray(...)`, `fromResource(...)`.
- **Dependencies:** QtTest/QtCore, Wayland server core types, C++ thread/mutex.
- **Integration role:** Shared utility layer all mock protocol implementations depend on.
- **Risks:** Public `m_display` and template convenience APIs make misuse easy; lock enforcement is warning/assert-based, not hard compile-time safety.
- **Study notes:** Understand lock semantics before changing protocol code; most subtle bugs here are cross-thread state access.

---

### `sources/desktop/plasma-workspace/shell/autotests/mockserver/coreprotocol.cpp`
- **Purpose:** Implements mock behavior for core Wayland objects: `wl_surface`, `wl_output`, `wl_seat` (pointer/touch/keyboard), `wl_shm`.
- **Important symbols/config:**  
  - `Surface` commit pipeline (`m_pending` -> `m_committed`, frame callback handling, role reset on unmap).  
  - `WlCompositor::isClean()` considers non-cursor surfaces dirty.  
  - `Seat::setCapabilities()` hot-plugs pointer/touch/keyboard objects, keeps old objects alive for race scenarios.  
  - Input send helpers (`sendEnter/sendButton/sendAxis/...`) generate serial/time from `CoreCompositor`.  
  - `Pointer::pointer_set_cursor()` validates serial against prior enter serials.
- **Dependencies:** `coreprotocol.h`, `datadevice.h`, Wayland server generated bindings, Qt signals/tests (`QVERIFY/QCOMPARE`).
- **Integration role:** Simulates compositor-side protocol state transitions needed by higher-level shell tests.
- **Risks:** Several explicit TODOs (version assertions, cleanup of cursor roles, shm memory lifecycle); asserts make behavior strict and test-oriented (not production-safe).
- **Study notes:** Surface commit/role logic and serial tracking are central for debugging flaky pointer/xdg/layer-shell tests.

---

### `sources/desktop/plasma-workspace/shell/autotests/mockserver/coreprotocol.h`
- **Purpose:** Declares mock protocol object model for core Wayland globals and per-client resources.
- **Important symbols/config:**  
  - Base abstractions: `Buffer`, `Callback`, `SurfaceRole`, `Surface`, `WlCompositor`, `Output`, `Seat`, `Pointer`, `Touch`, `Keyboard`, `Shm*`.  
  - Double-buffered state structs for `Surface` and `Output`.  
  - Deleted low-level send methods to force state-tracked wrappers (safety-by-API design).
- **Dependencies:** `corecompositor.h`, `qwayland-server-wayland.h`, Qt object/signals model.
- **Integration role:** Type definitions and protocol contracts consumed by `mockcompositor`, `xdgshell`, `layershell`, `datadevice`, and tests.
- **Risks:** Manual ownership in many places; object lifetimes span Wayland resource destruction and test references.
- **Study notes:** Resource/object mapping (`Resource::fromResource`, `resourceMap()`) is the key mechanism for per-client event routing.

---

### `sources/desktop/plasma-workspace/shell/autotests/mockserver/datadevice.cpp`
- **Purpose:** Implements mock data-device manager/device/offer behavior for selection and offer lifecycle tests.
- **Important symbols/config:**  
  - `DataDeviceManager::isClean()` fails if selection offers were sent but not destroyed by client.  
  - `deviceFor(seat)` caches one `DataDevice` per `Seat`.  
  - `sendDataOffer(...)` emits offer + MIME list; `sendSelection(...)` tracks outstanding offers.  
  - `DataOffer::data_offer_destroy(...)` removes from tracking and destroys resource.
- **Dependencies:** `datadevice.h`, core protocol seat/resource helpers.
- **Integration role:** Enables clipboard/selection protocol testing and leak detection in clients.
- **Risks:** Relies on strict client destruction behavior; release logic uses `QVERIFY` assertions (hard test failure).
- **Study notes:** Outstanding `m_sentSelectionOffers` is the cleanliness signal worth checking first in data-offer-related failures.

---

### `sources/desktop/plasma-workspace/shell/autotests/mockserver/datadevice.h`
- **Purpose:** Declares data device protocol classes and cleanup tracking structures.
- **Important symbols/config:** `DataDeviceManager` map `Seat* -> DataDevice*`, `DataDevice::m_sentSelectionOffers`, `data_device_release` removes device mapping, `DataOffer::receive` signal.
- **Dependencies:** Includes `coreprotocol.h` (noted with TODO), QtWayland server data-device bindings.
- **Integration role:** API surface used by tests/mock setup to trigger offer/selection flows.
- **Risks:** Tight coupling through raw pointers; version handling notes (`m_version` TODO) suggest technical debt.
- **Study notes:** Manager owns devices; devices track offer lifecycle correctness explicitly for assertions.

---

### `sources/desktop/plasma-workspace/shell/autotests/mockserver/layershell.cpp`
- **Purpose:** Implements minimal compositor-side `zwlr_layer_shell_v1` and layer-surface behavior.
- **Important symbols/config:**  
  - Validates layer enum (`layer <= overlay`) or posts protocol error.  
  - Creates `LayerSurface` from raw resource; binds surface role; chooses requested/default output.  
  - On surface commit: computes configured size from anchors + desired size, sends `configure` on change.
- **Dependencies:** `layershell.h`, core protocol surface/output objects, generated wlr protocol bindings.
- **Integration role:** Provides layer-shell protocol simulation for Plasma shell component tests (panels/overlays).
- **Risks:** Partial implementation (many protocol requests/events unhandled); defunct behavior when output destroyed is minimal (`send_closed`).
- **Study notes:** Size derivation logic (full width/height when anchored to opposite edges) is the main behavior implemented.

---

### `sources/desktop/plasma-workspace/shell/autotests/mockserver/layershell.h`
- **Purpose:** Declares `LayerShell` global and `LayerSurface` role state.
- **Important symbols/config:** `LayerSurface::Anchor` enum mirrors protocol bitfield; double-buffered state contains desired/pending size + anchor; stores requested output/layer/scope.
- **Dependencies:** `coreprotocol.h`, `qwayland-server-wlr-layer-shell-unstable-v1.h`.
- **Integration role:** Connects wl_surface role assignment to layer-shell-specific configure logic.
- **Risks:** Only subset of interface requests implemented in `.cpp`; unsupported requests may silently remain default-generated behavior.
- **Study notes:** Role object extends `SurfaceRole`, which is how core surface lifecycle can detect special handling (e.g., auto-enter skip in default compositor).

---

### `sources/desktop/plasma-workspace/shell/autotests/mockserver/mockcompositor.cpp`
- **Purpose:** Builds a ready-to-use default mock compositor with common globals and convenience automation.
- **Important symbols/config:**  
  - Registers globals: `WlCompositor`, `XdgOutputManagerV1`, `Output`, `OutputOrder`, `Seat`, `Shm`, `XdgWmBase`, `LayerShell`.  
  - Config flags: `autoRelease`, `autoEnter`, `autoConfigure`.  
  - Hooks surface commits to auto-release buffers and auto-enter output.  
  - `sendXdgShellPing()` and `xdgPingAndWaitForPong()` helper flow.
- **Dependencies:** `mockcompositor.h` + all protocol modules.
- **Integration role:** Primary fixture object used by tests to avoid manual per-global setup.
- **Risks:** Auto behaviors can mask client ordering bugs unless explicitly disabled; assumes single xdg_wm_base binding in ping helper.
- **Study notes:** For deterministic tests, inspect and possibly reset/tune `m_config` early.

---

### `sources/desktop/plasma-workspace/shell/autotests/mockserver/mockcompositor.h`
- **Purpose:** Declares `DefaultCompositor` convenience API and test helper macros.
- **Important symbols/config:**  
  - Accessors (`output/pointer/touch/keyboard/surface/xdg*`).  
  - Runtime config struct (`autoEnter`, `autoRelease`, `autoConfigure`) with `resetConfig()` via locked exec.  
  - `QCOMPOSITOR_*` macros wrap checks inside `exec(...)`.  
  - `QCOMPOSITOR_TEST_MAIN` sets Wayland-centric env vars (`XDG_RUNTIME_DIR`, `QT_QPA_PLATFORM=wayland`, etc.).
- **Dependencies:** All mock protocol headers + QtGui/QTest.
- **Integration role:** Standardizes test harness setup and thread-safe assertions.
- **Risks:** Macro-heavy style can obscure control flow; env var setup in macro may conflict with external harness assumptions.
- **Study notes:** `QCOMPOSITOR_TEST_MAIN` is the canonical entry point pattern for these autotests.

---

### `sources/desktop/plasma-workspace/shell/autotests/mockserver/outputorder.cpp`
- **Purpose:** Implements KDE output-order global event emission.
- **Important symbols/config:** `setList(QStringList)` stores order and broadcasts `output` then `done`; bind handler replays current list.
- **Dependencies:** `outputorder.h`, generated KDE output-order server binding.
- **Integration role:** Lets tests validate client handling of output ordering metadata.
- **Risks:** Stateless per-resource replay is simple; no diffing/partial updates, so frequent full-list pushes may hide incremental-update bugs.
- **Study notes:** Behavior is deterministic and small; useful as a stable protocol fixture.

---

### `sources/desktop/plasma-workspace/shell/autotests/mockserver/outputorder.h`
- **Purpose:** Declares `OutputOrder` global wrapper around `kde_output_order_v1`.
- **Important symbols/config:** `m_list` persisted order payload; bind override for initial sync.
- **Dependencies:** `coreprotocol.h`, `qwayland-server-kde-output-order-v1.h`.
- **Integration role:** Glue between default compositor setup and KDE-specific protocol tests.
- **Risks:** Minimal validation of list contents (string semantics are caller-defined).
- **Study notes:** Names in list should align with output connector naming used elsewhere (`WL-*` etc.).

---

### `sources/desktop/plasma-workspace/shell/autotests/mockserver/wlr-layer-shell-unstable-v1.xml`
- **Purpose:** Protocol spec source for generated layer-shell server/client stubs in tests.
- **Important symbols/config:** Interfaces `zwlr_layer_shell_v1` and `zwlr_layer_surface_v1`; layer enum (`background/bottom/top/overlay`), anchor bitfield, configure/closed events, error enums.
- **Dependencies:** Consumed by CMake `qt6_generate_wayland_protocol_server_sources(...)`.
- **Integration role:** Defines ABI/API contract that `LayerShell`/`LayerSurface` mock classes partially implement.
- **Risks:** Implementation/spec drift risk: mock code handles only subset of requests and validation paths from XML.
- **Study notes:** Use XML to verify whether a test failure is implementation bug vs intentionally unimplemented protocol path.

---

### `sources/desktop/plasma-workspace/shell/autotests/mockserver/xdgoutputv1.cpp`
- **Purpose:** Implements `zxdg_output_v1` per-output metadata emission.
- **Important symbols/config:** `s_nextId` auto connector naming (`WL-%n`), `sendLogicalSize`, `addResource` version-gated `name/description` and done semantics (`zxdg_output_v1.done` vs `wl_output.done` for v3+).
- **Dependencies:** `xdgoutputv1.h`, output object from core protocol.
- **Integration role:** Bridges base `wl_output` to xdg-output extension behavior expected by modern clients.
- **Risks:** Static ID counter can leak cross-test assumptions if process reuses state unexpectedly.
- **Study notes:** Version branching in `addResource` is important for compatibility assertions.

---

### `sources/desktop/plasma-workspace/shell/autotests/mockserver/xdgoutputv1.h`
- **Purpose:** Declares xdg-output manager and per-output object.
- **Important symbols/config:** `XdgOutputV1` tracks logical geometry/name/description; `XdgOutputManagerV1::getXdgOutput()` caches by `Output*`, deletes on output destruction.
- **Dependencies:** `coreprotocol.h`, `qwayland-server-xdg-output-unstable-v1.h`.
- **Integration role:** Extension global instantiated by `DefaultCompositor`; used by tests needing logical output geometry.
- **Risks:** Raw pointer map requires careful destruction ordering (handled via `destroyed` connection).
- **Study notes:** Default logical size = output mode resolution divided by output scale.

---

### `sources/desktop/plasma-workspace/shell/autotests/mockserver/xdgshell.cpp`
- **Purpose:** Implements mock `xdg_wm_base`, `xdg_surface`, `xdg_toplevel`, `xdg_popup` behavior and state tracking.
- **Important symbols/config:**  
  - `XdgWmBase` creates `XdgSurface`, emits `pong`.  
  - `XdgSurface` enforces initial no-buffer invariant, tracks configure serial queue/ack/commit linkage.  
  - `xdg_surface_ack_configure` validates serial presence in pending list.  
  - `XdgToplevel` tracks min/max size via double-buffered state.  
  - `XdgPopup` enforces grab-parent validity and manages topmost grabbing popup chain.
- **Dependencies:** `xdgshell.h`, core surface/resource plumbing, Qt test asserts.
- **Integration role:** Core shell protocol simulation used by many Plasma/QtWayland behavior tests.
- **Risks:** Assertion-heavy strictness can fail fast on subtle ordering; popup/grab logic assumes specific parent-chain invariants.
- **Study notes:** Configure serial bookkeeping is the critical correctness path for xdg-related tests.

---

### `sources/desktop/plasma-workspace/shell/autotests/mockserver/xdgshell.h`
- **Purpose:** Declares xdg-shell mock classes and protocol-facing state models.
- **Important symbols/config:**  
  - `XdgWmBase` cleanliness = no remaining xdg surfaces.  
  - `XdgSurface` methods for tracked configure, popup-grab parent validity helpers, `verifyConfigured()` slot.  
  - `XdgToplevel`/`XdgPopup` helper configure senders + buffered state.
- **Dependencies:** `coreprotocol.h`, `qwayland-server-xdg-shell.h`.
- **Integration role:** Public API used by `DefaultCompositor` and tests to drive shell negotiation.
- **Risks:** Partial protocol coverage (many optional handlers omitted); correctness depends on tests following required handshake order.
- **Study notes:** Deleted raw `send_configure` overloads are intentional guardrails to keep serial tracking consistent.


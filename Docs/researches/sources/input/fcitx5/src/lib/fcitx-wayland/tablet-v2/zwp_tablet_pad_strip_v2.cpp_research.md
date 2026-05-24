# Research: sources/input/fcitx5/src/lib/fcitx-wayland/tablet-v2/zwp_tablet_pad_strip_v2.cpp

Source group: `group-022587-dbc1fb8c340c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/input/fcitx5/src/lib/fcitx-wayland/tablet-v2/CMakeLists.txt`
- **Purpose:** Builds a static Wayland tablet-v2 wrapper library for Fcitx (`Fcitx5WaylandTablet`), including generated protocol bindings.
- **Important symbols/config:** `ecm_add_wayland_client_protocol(...)` generates `WAYLAND_TABLET_PROTOCOL_SRCS` from `tablet-unstable-v2.xml`; library sources list all wrapper `.cpp` units.
- **Dependencies:** `Wayland::Client`, `Fcitx5::Utils`, `Fcitx5::Wayland::Core`; include dirs expose source + parent + binary dir (for generated headers).
- **Integration role:** Publishes alias target `Fcitx5::Wayland::Tablet` for downstream linkage.
- **Risks:** Protocol is `unstable/tablet/tablet-unstable-v2.xml`; ABI/protocol churn risk. Static lib + PIC suggests reuse in shared objects.
- **Study notes:** Build-time protocol codegen is central; verify `WAYLAND_PROTOCOLS_PKGDATADIR` and generated header availability in binary dir.

### `sources/input/fcitx5/src/lib/fcitx-wayland/tablet-v2/zwp_tablet_manager_v2.cpp`
- **Purpose:** Implements manager wrapper lifecycle and tablet-seat acquisition.
- **Important symbols/config:** `ZwpTabletManagerV2::getTabletSeat(WlSeat*)` creates `ZwpTabletSeatV2` from protocol call.
- **Dependencies:** Generated protocol API, `WlSeat` wrapper, `ZwpTabletSeatV2`.
- **Integration role:** Entry point from global tablet manager to per-seat tablet object graph.
- **Risks:** Returns raw `new` pointer; ownership must be handled by caller/signals. Destructor branches only for `version >= 1`.
- **Study notes:** `set_user_data(*this, this)` enables reverse lookup from C object to C++ wrapper.

### `sources/input/fcitx5/src/lib/fcitx-wayland/tablet-v2/zwp_tablet_manager_v2.h`
- **Purpose:** Declares RAII wrapper for `zwp_tablet_manager_v2`.
- **Important symbols/config:** `interface`, `wlInterface`, `version=1`, `UniqueCPtr<..., &destructor>`, `actualVersion()`, custom `userData_`.
- **Dependencies:** Wayland client headers, Fcitx `misc.h` (`UniqueCPtr`), generated protocol header.
- **Integration role:** Type-safe boundary for manager protocol object; exposes `rawPointer(...)` helper for interop.
- **Risks:** Move disabled; object identity pinned. `userData_` field is separate from Wayland `user_data`, so dual state exists.
- **Study notes:** Pattern is repeated across all wrappers; useful template for understanding module conventions.

### `sources/input/fcitx5/src/lib/fcitx-wayland/tablet-v2/zwp_tablet_pad_group_v2.cpp`
- **Purpose:** Implements event listener dispatch for pad-group events.
- **Important symbols/config:** Listener callbacks: `buttons`, `ring`, `strip`, `modes`, `done`, `mode_switch`; wraps subobjects (`new ZwpTabletPadRingV2/StripV2`).
- **Dependencies:** Generated protocol API; pad ring/strip wrappers; `<cassert>` for identity checks.
- **Integration role:** Converts C callbacks into Fcitx signal emissions.
- **Risks:** Dynamic allocations in callbacks require external ownership discipline. `assert(*obj == wldata)` only active in debug builds.
- **Study notes:** Callback style is uniform lambda-based trampoline with minimal transformation.

### `sources/input/fcitx5/src/lib/fcitx-wayland/tablet-v2/zwp_tablet_pad_group_v2.h`
- **Purpose:** Declares pad-group wrapper and its signal surface.
- **Important symbols/config:** Signals for `buttons`, `ring`, `strip`, `modes`, `done`, `modeSwitch`.
- **Dependencies:** Fcitx signals, Wayland headers, generated protocol header; forward declarations for ring/strip.
- **Integration role:** Event hub for tablet pad grouping and mode behavior.
- **Risks:** Signal payloads include raw pointers and `wl_array*`; consumers must respect lifetimes and data format.
- **Study notes:** Exposes only event subscriptions; no outbound protocol requests in this type.

### `sources/input/fcitx5/src/lib/fcitx-wayland/tablet-v2/zwp_tablet_pad_ring_v2.cpp`
- **Purpose:** Handles ring input events and outbound feedback request.
- **Important symbols/config:** Listener events `source/angle/stop/frame`; method `setFeedback(description, serial)`.
- **Dependencies:** Generated ring protocol, assertions.
- **Integration role:** Represents a tablet pad ring control and forwards events to signals.
- **Risks:** `wl_fixed_t` angle requires conversion by consumers; feedback serial correctness depends on caller.
- **Study notes:** Simple wrapper with one request method and four event channels.

### `sources/input/fcitx5/src/lib/fcitx-wayland/tablet-v2/zwp_tablet_pad_ring_v2.h`
- **Purpose:** Declares ring wrapper interface.
- **Important symbols/config:** Signals: `source`, `angle`, `stop`, `frame`; request `setFeedback`.
- **Dependencies:** Fcitx `Signal`, `UniqueCPtr`, Wayland protocol header.
- **Integration role:** Encapsulates ring object identity/lifecycle and typed event subscription.
- **Risks:** Raw fixed-point and pointer semantics leak through API by design.
- **Study notes:** Mirrors strip wrapper closely; good pair for comparative reading.

### `sources/input/fcitx5/src/lib/fcitx-wayland/tablet-v2/zwp_tablet_pad_strip_v2.cpp`
- **Purpose:** Handles strip input events and feedback request.
- **Important symbols/config:** Listener events `source/position/stop/frame`; `setFeedback`.
- **Dependencies:** Generated strip protocol, assertions.
- **Integration role:** Converts strip callbacks to signals for higher-level input handling.
- **Risks:** Position is protocol raw `uint32_t`; interpretation/scaling is external.
- **Study notes:** Structure is nearly identical to ring wrapper, differing in event payloads.

### `sources/input/fcitx5/src/lib/fcitx-wayland/tablet-v2/zwp_tablet_pad_strip_v2.h`
- **Purpose:** Declares strip wrapper contract.
- **Important symbols/config:** Signals for `source`, `position`, `stop`, `frame`; feedback setter.
- **Dependencies:** Fcitx signal/misc utilities + generated protocol.
- **Integration role:** Typed event/request façade for pad strip controls.
- **Risks:** Lifetime and ownership of wrapper remain external; move disabled.
- **Study notes:** Consistent wrapper idiom aids maintainability across protocol objects.

### `sources/input/fcitx5/src/lib/fcitx-wayland/tablet-v2/zwp_tablet_pad_v2.cpp`
- **Purpose:** Implements pad-level events, including group creation and surface/tablet enter/leave mapping.
- **Important symbols/config:** Listener callbacks `group/path/buttons/done/button/enter/leave/removed`; `setFeedback(button, description, serial)`.
- **Dependencies:** Group wrapper, tablet wrapper, `WlSurface` wrapper, generated protocol.
- **Integration role:** Central pad object linking controls/groups with focus transitions on surfaces.
- **Risks:** `enter/leave` silently drop events on null `tablet`/`surface`; relies on `get_user_data` having been set correctly elsewhere.
- **Study notes:** Cross-wrapper lookup via Wayland `user_data` is a key integration mechanism.

### `sources/input/fcitx5/src/lib/fcitx-wayland/tablet-v2/zwp_tablet_pad_v2.h`
- **Purpose:** Declares pad wrapper and its event API.
- **Important symbols/config:** Signals for device metadata, button activity, focus transitions, removal.
- **Dependencies:** Fcitx signals, forward declarations for `WlSurface`, `ZwpTabletV2`, `ZwpTabletPadGroupV2`.
- **Integration role:** Consumer-facing event source for pad interaction lifecycle.
- **Risks:** Event payloads include raw pointers to peer wrappers; caller must avoid stale references.
- **Study notes:** Only one outbound request (`setFeedback`); most behavior is callback-driven.

### `sources/input/fcitx5/src/lib/fcitx-wayland/tablet-v2/zwp_tablet_seat_v2.cpp`
- **Purpose:** Implements seat-level discovery callbacks for tablets/tools/pads.
- **Important symbols/config:** Listener events `tablet_added`, `tool_added`, `pad_added`; each allocates corresponding wrapper.
- **Dependencies:** Tablet, tool, pad wrappers; generated protocol.
- **Integration role:** Object factory at seat scope; seeds the tablet device graph.
- **Risks:** Raw `new` object creation in callbacks; ownership contract is implicit.
- **Study notes:** This wrapper is discovery-oriented, with no request methods shown.

### `sources/input/fcitx5/src/lib/fcitx-wayland/tablet-v2/zwp_tablet_seat_v2.h`
- **Purpose:** Declares seat wrapper and discovery signals.
- **Important symbols/config:** Signals `tabletAdded`, `toolAdded`, `padAdded`.
- **Dependencies:** Fcitx signal/misc utilities, generated protocol, forward-declared wrapper peers.
- **Integration role:** Aggregates per-seat tablet ecosystem events for consumers.
- **Risks:** Lifetime boundaries between seat and child objects are not enforced in this API.
- **Study notes:** Good root subscription point when wiring tablet handling in client code.

### `sources/input/fcitx5/src/lib/fcitx-wayland/tablet-v2/zwp_tablet_tool_v2.cpp`
- **Purpose:** Implements full stylus/tool event stream and cursor-setting request.
- **Important symbols/config:** Extensive listener (`type`, serial/id, capabilities, proximity, down/up, motion, pressure, tilt, wheel, button, frame, etc.); `setCursor(...)`.
- **Dependencies:** `WlSurface`, `ZwpTabletV2`, generated protocol.
- **Integration role:** High-frequency input channel for pen/tool interaction, mapped into Fcitx signals.
- **Risks:** Heavy callback volume; consumers must batch/synchronize on `frame` if needed. Null guards can drop malformed events quietly.
- **Study notes:** `proximity_in` does cross-object resolution via `get_user_data`, same pattern as pad enter.

### `sources/input/fcitx5/src/lib/fcitx-wayland/tablet-v2/zwp_tablet_tool_v2.h`
- **Purpose:** Declares tool wrapper with broad event surface and cursor request.
- **Important symbols/config:** Many typed `fcitx::Signal` members matching protocol event set; `setCursor(...)`.
- **Dependencies:** Fcitx signals/misc, Wayland protocol header; forward declarations for surface/tablet wrappers.
- **Integration role:** Primary abstraction for stylus behavior integration.
- **Risks:** API exposes protocol-level primitives directly (`wl_fixed_t`, raw ids/states), shifting interpretation burden to caller.
- **Study notes:** Treat `frame` signal as natural synchronization boundary when consuming multiple axis/button updates.

### `sources/input/fcitx5/src/lib/fcitx-wayland/tablet-v2/zwp_tablet_v2.cpp`
- **Purpose:** Implements tablet device metadata/removal events.
- **Important symbols/config:** Listener callbacks `name`, `id(vid,pid)`, `path`, `done`, `removed`.
- **Dependencies:** Generated tablet protocol header.
- **Integration role:** Represents a physical tablet descriptor in the seat graph.
- **Risks:** Device identity data is purely event-driven; consumer must cache if needed beyond callback.
- **Study notes:** Minimal wrapper with no outbound requests, focused on discovery/state updates.

### `sources/input/fcitx5/src/lib/fcitx-wayland/tablet-v2/zwp_tablet_v2.h`
- **Purpose:** Declares tablet descriptor wrapper and signals.
- **Important symbols/config:** Signals for name/id/path lifecycle; `UniqueCPtr` RAII ownership and static `destructor`.
- **Dependencies:** Fcitx signal/misc utilities, generated protocol.
- **Integration role:** Leaf object used by tool/pad proximity/enter events and seat discovery.
- **Risks:** Pointer-based interop via `rawPointer` requires caller discipline; no explicit thread-safety primitives.
- **Study notes:** Together with `ZwpTabletSeatV2`, forms the discovery layer for tablet hardware metadata.


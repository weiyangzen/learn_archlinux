# Research: sources/desktop/mutter/src/wayland/meta-wayland-presentation-time-private.h

Source group: `group-011716-b65650c91fbc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/mutter/src/wayland/meta-wayland-pointer.c`
- **Purpose:** Core Wayland pointer implementation for Mutter seat input: focus tracking, motion/button/scroll dispatch, cursor management, implicit grabs, popup/grab serial checks, and relative pointer protocol support.
- **Important symbols/config:**
  - `MetaWaylandPointer` state fields (`focus_surface`, `focus_client`, `implicit_grab_surface`, `cursor_surface`, `button_count`, `grab_serial`, `click_serial`, etc.).
  - `CursorSource` (`UNSET/SHAPE/SURFACE`) and cursor update pipeline (`meta_wayland_pointer_update_cursor`).
  - Protocol paths: `wl_pointer` events, `zwp_relative_pointer_v1` events.
  - `DEFAULT_AXIS_STEP_DISTANCE` and version-gated axis behavior (`AXIS_VALUE120`, `AXIS_DISCRETE`, `AXIS_STOP`, relative direction).
- **Dependencies:** Clutter events/sprites/cursors, Meta backend/cursor tracker/renderer, Wayland core resources, surface role system, optional XWayland scale path (`HAVE_XWAYLAND`), native backend guard for relative pointer global.
- **Integration role:** Called by seat update/dispatch path; exposes helper checks used by popup/grab/warp logic; emits `"focus-surface-changed"` signal for other components.
- **Risks:** Complex lifecycle/resource-list cleanup (defunct resources, destroy handlers), subtle serial ordering/wraparound checks, gesture cancel correctness when focus changes, protocol-version-specific scroll filtering incompatibilities if wrong.
- **Study notes:** Trace event flow: `meta_wayland_pointer_update` (state) vs `meta_wayland_pointer_handle_event` (protocol dispatch). Serial-sensitive operations (`set_cursor`, popup/warp/grab checks) are key for security correctness.

### `sources/desktop/mutter/src/wayland/meta-wayland-pointer.h`
- **Purpose:** Public/internal interface for pointer device object and pointer-client resource buckets.
- **Important symbols/config:** `MetaWaylandPointerClient` wl_list groups per protocol family; API for enable/disable/update/handle events, grab info, popup/warp checks, focus/serial/cursor access.
- **Dependencies:** Seat, surface-private, pointer gesture/constraints modules, Wayland server types.
- **Integration role:** Contract used by seat, popup, pointer-warp, and protocol binding code.
- **Risks:** Header exposes struct layout for `MetaWaylandPointerClient`; callers must maintain list ownership/lifecycle discipline.
- **Study notes:** Pair each exported function with its state field in `.c` to understand invariants (`focus_serial`, `grab_serial`, `button_count`).

### `sources/desktop/mutter/src/wayland/meta-wayland-popup.c`
- **Purpose:** Popup grab stack and event-handler shim enforcing popup modality/client ownership during active popup sequences.
- **Important symbols/config:**
  - `MetaWaylandPopupGrab` (seat, handler, `grab_client`, popup list).
  - `MetaWaylandPopup` links popup surface into stack.
  - Event interface hooks (`get_focus_surface`, `focus`, `release`) for chain-up behavior.
- **Dependencies:** Seat/input handler chain, surface client identity, Clutter focus/event state masks.
- **Integration role:** Used by popup-capable shell protocols (xdg-popup style) to constrain focus and dismiss on outside click/release.
- **Risks:** Correctness relies on list ordering (top popup = list head) and release-state popcount rule; wrong ordering can misroute focus.
- **Study notes:** Follow `meta_wayland_popup_grab_finish()` loop and `finish()` callback semantics for multi-popup teardown behavior.

### `sources/desktop/mutter/src/wayland/meta-wayland-popup.h`
- **Purpose:** Interface definitions for popup surfaces and popup grab lifecycle APIs.
- **Important symbols/config:** `MetaWaylandPopupSurfaceInterface` virtuals (`done`, `dismiss`, `finish`, `get_surface`); grab create/destroy/query APIs.
- **Dependencies:** Wayland seat/pointer types and generic Wayland surface type.
- **Integration role:** Abstraction point allowing different popup surface implementations to share common grab semantics.
- **Risks:** Implementers must honor virtual contract ordering (`done/dismiss/finish`) to avoid leaks or stale grabs.
- **Study notes:** Check all popup-surface implementers to confirm consistent `finish()` meaning.

### `sources/desktop/mutter/src/wayland/meta-wayland-presentation-time-private.h`
- **Purpose:** Internal data model/API for wp_presentation feedback tracking and dispatch.
- **Important symbols/config:** `MetaWaylandPresentationFeedback`, `MetaWaylandPresentationTime` (`feedback_surfaces`, stage-view keyed `feedbacks` map), present/discard APIs.
- **Dependencies:** Clutter frame/stage view, cursor-surface integration, Wayland resources.
- **Integration role:** Shared internal contract between compositor core and presentation-time implementation.
- **Risks:** Two-level mapping (stage view + frame counter) requires strict cleanup on monitor/view churn.
- **Study notes:** Keep this with `.c` to understand when feedbacks move from pending surface lists to scheduled per-frame lists.

### `sources/desktop/mutter/src/wayland/meta-wayland-presentation-time.c`
- **Purpose:** Implements `wp_presentation` protocol: feedback creation, scheduling, and final presented/discarded events with timing/sequence metadata.
- **Important symbols/config:**
  - Request handlers: `wp_presentation_feedback`, bind/destructor paths.
  - Scheduling: `on_after_paint`, `meta_wayland_presentation_time_ensure_feedbacks`.
  - Presentation: `meta_wayland_presentation_feedback_present`, monotonic sequence logic in `maybe_update_presentation_sequence`.
  - Global version from `META_WP_PRESENTATION_VERSION`.
- **Dependencies:** Clutter frame info, outputs/monitor modes, surface actor primary-view checks, compositor outputs map.
- **Integration role:** Bridges render pipeline (`after-paint`, frame counters) to client protocol feedback timing.
- **Risks:** Sequence validity/overflow handling is subtle; output lookup assumptions on cloned outputs; feedback loss/discard on monitor reconfig or missed frame counters.
- **Study notes:** Verify lifecycle: pending state list -> surface `feedback_list` -> per-view/frame hash -> present/discard; monitor change path clears maps.

### `sources/desktop/mutter/src/wayland/meta-wayland-private.h`
- **Purpose:** Central internal compositor structs and shared types across Wayland subsystem.
- **Important symbols/config:** `MetaWaylandCompositor` fields (display, outputs, seat, transactions, presentation_time, dma-buf manager), optional `MetaXWaylandManager`.
- **Dependencies:** Wide cross-module imports (seat, pointer gestures, tablet manager, presentation-time, versions).
- **Integration role:** Internal glue header for components that need direct compositor state access.
- **Risks:** High coupling; struct layout changes ripple broadly.
- **Study notes:** Treat as architectural map of Wayland compositor runtime state.

### `sources/desktop/mutter/src/wayland/meta-wayland-region.c`
- **Purpose:** Implements `wl_region` objects backed by `MtkRegion`.
- **Important symbols/config:** `MetaWaylandRegion` (`wl_resource`, `MtkRegion*`), handlers for `add/subtract/destroy`.
- **Dependencies:** Wayland region protocol interface, MTK region geometry ops.
- **Integration role:** Provides region resources used by surface input/opaque region state.
- **Risks:** Minimal; correctness mostly in MTK region semantics.
- **Study notes:** Straight protocol-to-region adapter; good low-complexity entry point.

### `sources/desktop/mutter/src/wayland/meta-wayland-region.h`
- **Purpose:** Region creation/accessor API.
- **Important symbols/config:** `meta_wayland_region_create`, `meta_wayland_region_peek_region`.
- **Dependencies:** Wayland types and compositor types.
- **Integration role:** Called by compositor interface handlers when clients create regions.
- **Risks:** `peek_region` returns internal pointer; callers must not assume ownership.
- **Study notes:** Cross-check call sites for ownership discipline.

### `sources/desktop/mutter/src/wayland/meta-wayland-seat.c`
- **Purpose:** Seat orchestration layer: capabilities, resource binding (`wl_seat`), input update and dispatch routing to pointer/keyboard/touch/tablet/text-input.
- **Important symbols/config:**
  - Capability transitions (`CAPABILITY_ENABLED/DISABLED`, `meta_wayland_seat_set_capabilities`).
  - Default event handler interface (`default_get_focus_surface`, `default_focus`, `default_handle_event`).
  - Update vs handle split (`meta_wayland_seat_update` state updates; `meta_wayland_seat_handle_event_internal` dispatch/consume).
- **Dependencies:** Pointer/keyboard/touch/tablet/text-input/data-device subsystems, Clutter seat/device capability APIs, Wayland globals.
- **Integration role:** Main per-seat input hub connecting backend events to Wayland protocol objects.
- **Risks:** Event filtering for hardware/input-method flags can drop expected events if misclassified; capability hotplug transitions must keep resources consistent.
- **Study notes:** Understand two-stage pipeline (update first, then handler chain) and focus model (`input_focus` for key focus vs sprite roles for pointing/touch/tablet).

### `sources/desktop/mutter/src/wayland/meta-wayland-seat.h`
- **Purpose:** Seat struct and API surface for other Wayland modules.
- **Important symbols/config:** `MetaWaylandSeat` composition fields (device objects, data devices, handlers, focus, capabilities) and query helpers.
- **Dependencies:** Nearly all input-related Wayland modules.
- **Integration role:** Shared handle passed through compositor/input code.
- **Risks:** Exposed struct encourages tight coupling and direct field access.
- **Study notes:** Use helper APIs rather than direct field mutation where possible.

### `sources/desktop/mutter/src/wayland/meta-wayland-shell-surface.c`
- **Purpose:** Abstract base behavior for shell-managed surfaces tied to windows (geometry computation, window binding, actor sync hooks, DnD role setup).
- **Important symbols/config:**
  - Private state (`window`, signal IDs, monitor binding).
  - Geometry functions (`calculate_geometry`, `determine_geometry`) include subsurface union.
  - Virtual dispatch wrappers (`configure/ping/close/managed`).
  - Role hooks (`assigned`, `pre_apply_state`, `notify_subsurface_state_changed`, window/preferred-scale accessors).
- **Dependencies:** Window/window-actor subsystem, actor-surface base class, subsurface module, surface-private state.
- **Integration role:** Base class used by concrete shell roles (e.g., xdg toplevel/popup implementations) to map Wayland role lifecycle to Mutter window lifecycle.
- **Risks:** Window lifetime coupling (unmanaging signal, dispose/unmanage path) is sensitive; missing cleanup could leave reactive actors or stale bindings.
- **Study notes:** Track how `set_window()` toggles actor reactivity and monitor bindings; this is key for mapped/unmapped transitions.

### `sources/desktop/mutter/src/wayland/meta-wayland-shell-surface.h`
- **Purpose:** Abstract shell-surface type declaration and vfunc contract.
- **Important symbols/config:** `MetaWaylandShellSurfaceClass` virtuals (`configure`, `managed`, `ping`, `close`) and shared helpers.
- **Dependencies:** Actor-surface and Wayland window configuration types.
- **Integration role:** Defines extension points for concrete protocol roles.
- **Risks:** Concrete subclasses must implement protocol-specific configure/ping semantics correctly.
- **Study notes:** Map subclass overrides to client protocol requirements.

### `sources/desktop/mutter/src/wayland/meta-wayland-single-pixel-buffer.c`
- **Purpose:** Implements `wp_single_pixel_buffer_manager_v1`; creates 1x1 wl_buffer resources and uploads them as textures on attach.
- **Important symbols/config:**
  - `MetaWaylandSinglePixelBuffer` RGBA32 storage.
  - Manager request `create_1px_rgba32_buffer`.
  - Upload path chooses texture format by driver features:
    - half-float preferred,
    - ABGR 2101010 path for opaque + feature,
    - fallback BGRA/BGR 8-bit.
- **Dependencies:** Wayland buffer abstraction, Cogl context/driver/texture APIs, backend/clutter context.
- **Integration role:** Specialized buffer source used when clients send protocol single-pixel buffers (often for solid-color surfaces/optimization paths).
- **Risks:** Precision/alpha premultiplication and format-selection correctness; `wl_resource_set_implementation(..., NULL)` means cleanup depends on buffer wrapper path.
- **Study notes:** Confirm where `meta_wayland_single_pixel_buffer_free()` is invoked (likely buffer object teardown) to validate ownership chain.

### `sources/desktop/mutter/src/wayland/meta-wayland-single-pixel-buffer.h`
- **Purpose:** API for detecting/attaching/freeing single-pixel buffers and manager init.
- **Important symbols/config:** `attach`, `from_buffer`, `is_opaque_black`, manager init.
- **Dependencies:** Wayland buffer type + multi-texture/cogl types.
- **Integration role:** Consumed by surface/buffer pipeline when attaching client buffers.
- **Risks:** Callers must respect returned texture ownership and error contract.
- **Study notes:** `is_opaque_black` is a likely fast-path predicate in compositor rendering decisions.

### `sources/desktop/mutter/src/wayland/meta-wayland-subsurface.c`
- **Purpose:** Implements `wl_subcompositor`/`wl_subsurface` role, hierarchy, placement, sync/desync commit behavior, and actor positioning.
- **Important symbols/config:**
  - Role class hooks for toplevel/window/sync/preferred-scale propagation.
  - Placement ops (`MetaWaylandSubsurfacePlacementOp`) built via tree (`GNode`) reordering.
  - Sync model: `surface->sub.synchronous` + deferred transaction on parent commit.
  - Protocol handlers: `set_position`, `place_above/below`, `set_sync/desync`, `get_subsurface`.
- **Dependencies:** Surface state/transactions, actor-surface framework, window actor rebuild path.
- **Integration role:** Core compositor support for subsurface trees and z-order under parent surfaces.
- **Risks:** Tree reordering and placement-op staging are easy to break; circular relationship checks are critical; XWayland subsurfaces explicitly warned as unsupported.
- **Study notes:** Read alongside transaction apply code to understand when pending placement/position actually becomes visible.

### `sources/desktop/mutter/src/wayland/meta-wayland-subsurface.h`
- **Purpose:** Subsurface type and placement-op API declarations.
- **Important symbols/config:** placement enum/op struct, geometry union helper, parent-destroy handler, global init.
- **Dependencies:** Actor-surface + generic Wayland types.
- **Integration role:** Shared interface for surface transaction/state code.
- **Risks:** Placement op carries object refs; requires explicit destroy helper usage.
- **Study notes:** Use this to locate where placement ops are produced vs consumed.

### `sources/desktop/mutter/src/wayland/meta-wayland-surface-private.h`
- **Purpose:** Central private definition for `MetaWaylandSurface`, `MetaWaylandSurfaceState`, and role class vfunc contract; includes many protocol extension states.
- **Important symbols/config:**
  - Role vfuncs (`commit_state`, `apply_state`, `get_toplevel`, `is_synchronized`, etc.).
  - `MetaWaylandSurfaceState` fields for attach/damage/regions/frame callbacks/geometry/viewport/syncobj/presentation feedback/color/fifo.
  - `MetaWaylandSurface` runtime state: resource/client/role, pending vs applied/committed substate, subsurface/viewport/fractional-scale, presentation tracking, transactions.
  - Iteration macros for subsurface tree traversal.
- **Dependencies:** Broad cross-cutting dependencies (monitor manager, textures, commit timing protocol, syncobj, pointer constraints, xkb).
- **Integration role:** Foundational internal contract for nearly all Wayland surface-related modules.
- **Risks:** Very high complexity and coupling; pending/committed/applied state separation must stay consistent to avoid protocol/state corruption.
- **Study notes:** This is the key schema file for understanding Mutter Wayland state machine; start from `MetaWaylandSurfaceState` and transaction linkage fields when debugging commit-order issues.


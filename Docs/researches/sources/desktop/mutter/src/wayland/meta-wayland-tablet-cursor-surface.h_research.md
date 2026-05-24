# Research: sources/desktop/mutter/src/wayland/meta-wayland-tablet-cursor-surface.h

Source group: `group-011717-0aeade3c8b09`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/mutter/src/wayland/meta-wayland-surface.c`
- **Purpose:** Core `wl_surface` implementation in Mutter Wayland: lifecycle, role assignment, pending/committed/applied state flow, transaction integration, damage processing, output enter/leave tracking, and scanout eligibility.
- **Important symbols/config:**
  - Types/signals: `MetaWaylandSurface`, `MetaWaylandSurfaceRole` (abstract), `MetaWaylandSurfaceState`; signals like `destroy`, `configure`, `geometry-changed`, `pre-state-applied`, state `"applied"`.
  - Protocol handlers: `wl_surface_attach/damage/frame/commit/set_buffer_*`, `wl_surface_offset`, destructor hooks.
  - State machinery: `meta_wayland_surface_state_reset/merge_into`, `meta_wayland_surface_commit`, `meta_wayland_surface_apply_state`.
  - Role vfunc bridge: `assigned`, `commit_state`, `pre/apply/post_apply_state`, `is_synchronized`, `get_toplevel`, `get_window`, monitor checks.
  - Feature gates: `#ifdef HAVE_XWAYLAND`, FIFO/syncobj, color state, viewporter/fractional scale/presentation feedback.
- **Dependencies:** Heavy coupling to Wayland server API, GLib/GObject, Clutter/Cogl, Meta window/compositor internals, region math (`MtkRegion`), transactions, outputs, subsurfaces, explicit sync, color management, Xwayland path.
- **Integration role:** Central glue between client protocol commits and compositor rendering/window management; almost every shell role and input/scanout path depends on this state machine being correct.
- **Risks:** High complexity and ordering sensitivity (buffer refs/use-count symmetry, pending vs committed vs applied), tricky coordinate transforms (scale/viewport/rotation), Xwayland special-case scaling, and many signal/list lifetimes that can regress with small edits.
- **Study notes:** Trace commit path in order: protocol request → pending state mutate → `meta_wayland_surface_commit()` validation/import/transaction → `meta_wayland_surface_apply_state()` final mutation + role hooks; separately map buffer lifetime rules (`buffer_held`, unassigned surfaces, release points).

## `sources/desktop/mutter/src/wayland/meta-wayland-system-bell.c`
- **Purpose:** Implements `xdg_system_bell_v1` global and forwards bell ring requests to Mutter’s bell subsystem.
- **Important symbols/config:** `system_bell_ring()` resolves optional surface→window and calls `meta_bell_notify(display, window_or_null)`; `meta_wayland_init_system_bell()` registers global with `META_WP_SYSTEM_BELL_V1_VERSION`.
- **Dependencies:** Wayland global/resource APIs, `meta-wayland-surface` for resource→window mapping, core `bell.h`, compositor/context/display accessors.
- **Integration role:** Small protocol bridge letting Wayland clients request audible/visible bell events with optional window association.
- **Risks:** Minimal; relies on `wl_resource_get_user_data()` validity for surface resources.
- **Study notes:** Compare with protocol XML/version constants (`meta-wayland-versions.h`) when auditing compatibility.

## `sources/desktop/mutter/src/wayland/meta-wayland-system-bell.h`
- **Purpose:** Public declaration for system bell global init.
- **Important symbols/config:** `void meta_wayland_init_system_bell (MetaWaylandCompositor *compositor);`
- **Dependencies:** `meta-wayland-types.h`.
- **Integration role:** Hook point during compositor Wayland interface setup.
- **Risks:** None beyond init ordering.

## `sources/desktop/mutter/src/wayland/meta-wayland-tablet-cursor-surface.c`
- **Purpose:** Declares tablet-specific cursor surface role type derived from generic cursor surface.
- **Important symbols/config:** `MetaWaylandTabletCursorSurface` final GObject type; empty init/class init.
- **Dependencies:** `meta-wayland-cursor-surface` base behavior.
- **Integration role:** Role token used by tablet tool `set_cursor` path to enforce role semantics.
- **Risks:** Behavior is inherited; changes should usually happen in base cursor-surface logic, not here.

## `sources/desktop/mutter/src/wayland/meta-wayland-tablet-cursor-surface.h`
- **Purpose:** Type declaration/macro for tablet cursor surface role.
- **Important symbols/config:** `META_TYPE_WAYLAND_TABLET_CURSOR_SURFACE`, `G_DECLARE_FINAL_TYPE`.
- **Dependencies:** Cursor surface base type.
- **Integration role:** Enables compile-time/runtime type checks in tablet tool cursor assignment.

## `sources/desktop/mutter/src/wayland/meta-wayland-tablet-manager.c`
- **Purpose:** Implements `zwp_tablet_manager_v2` global and per-seat tablet-seat object creation.
- **Important symbols/config:** `tablet_manager_get_tablet_seat`, `bind_tablet_manager`, `meta_wayland_tablet_manager_ensure_seat`; global version capped with `MIN(version, 2)`.
- **Dependencies:** Wayland global/resource APIs, compositor, `MetaWaylandTabletSeat`.
- **Integration role:** Entry point for tablet protocol namespace; owns seat map (`GHashTable *seats`).
- **Risks:** Seat lifecycle correctness (hash ownership/destroy funcs) and resource list unlinking on unbind.
- **Study notes:** Follow seat creation chain into `meta-wayland-tablet-seat.c` for device discovery and event routing.

## `sources/desktop/mutter/src/wayland/meta-wayland-tablet-manager.h`
- **Purpose:** Declares manager struct and APIs.
- **Important symbols/config:** Struct fields include `resource_list` and `seats`; init/finalize/ensure APIs.
- **Dependencies:** GLib, Wayland server, wayland type defs.
- **Integration role:** Shared state between compositor and tablet seat instances.
- **Risks:** Struct is public in header; changes ripple widely.

## `sources/desktop/mutter/src/wayland/meta-wayland-tablet-pad-dial.c`
- **Purpose:** Wayland tablet pad dial feature object/resource handling and event broadcast.
- **Important symbols/config:** `meta_wayland_tablet_pad_dial_handle_event()` emits `delta`/`frame`; `set_feedback` gated by `group->mode_switch_serial`; focus/resource list migration helpers.
- **Dependencies:** Pad/group objects, Clutter pad events, tablet protocol v2 dial interface.
- **Integration role:** One feature channel under pad groups, per-client focus-filtered delivery.
- **Risks:** Feedback string replaced without preserving old value until sync; focus list moves rely on correct client matching.
- **Study notes:** Pattern is nearly identical to ring/strip implementations.

## `sources/desktop/mutter/src/wayland/meta-wayland-tablet-pad-dial.h`
- **Purpose:** Dial struct/API declarations.
- **Important symbols/config:** Struct keeps `resource_list`, `focus_resource_list`, `feedback`, backrefs to pad/group.
- **Dependencies:** Wayland/GLib plus wayland type defs.
- **Integration role:** Shared feature API used by group/pad code.

## `sources/desktop/mutter/src/wayland/meta-wayland-tablet-pad-group.c`
- **Purpose:** Implements tablet pad mode group object: resource creation, feature advertisement (buttons/rings/strips/dials), mode switching, and event dispatch.
- **Important symbols/config:**
  - `meta_wayland_tablet_pad_group_notify()` sends buttons, features, modes, done.
  - `mode_switch_serial` generated via `wl_display_next_serial` and required for feedback acceptance.
  - Event handlers route to ring/strip/dial subobjects; mode-switch button logic on pad button events.
- **Dependencies:** Pad + ring/strip/dial modules, Clutter feature-group queries, tablet protocol version checks.
- **Integration role:** Protocol-level grouping abstraction linking physical pad groups to per-client state and mode semantics.
- **Risks:** Group index assumptions (`g_list_index`), ordering dependence between Clutter feature numbering and list order, mode serial correctness for feedback validity.
- **Study notes:** Audit together with `meta_wayland_tablet_pad_update()` because mode updates and event handling are split.

## `sources/desktop/mutter/src/wayland/meta-wayland-tablet-pad-group.h`
- **Purpose:** Group struct/API declarations.
- **Important symbols/config:** Holds current mode, mode serial, focused/global resource lists, rings/strips/dials lists.
- **Dependencies:** Clutter + Wayland + shared wayland types.
- **Integration role:** Central state carrier for per-group pad behavior.
- **Risks:** Exposed mutable struct fields can make invariants fragile.

## `sources/desktop/mutter/src/wayland/meta-wayland-tablet-pad-ring.c`
- **Purpose:** Ring feature resource management, feedback reception, and ring event forwarding.
- **Important symbols/config:** `meta_wayland_tablet_pad_ring_handle_event()` sends optional `source`, then `angle` or `stop`, then `frame`; focus sync moves resources by client.
- **Dependencies:** Pad/group, Clutter ring events (`CLUTTER_PAD_RING`), tablet protocol ring interface.
- **Integration role:** Feature-specific transport from Clutter pad ring axis to Wayland events.
- **Risks:** Angle handling treats `<0` as stop; precision/semantic mismatches with device drivers could affect clients.
- **Study notes:** Compare with strip/dial for consistency; all three share same focus model.

## `sources/desktop/mutter/src/wayland/meta-wayland-tablet-pad-ring.h`
- **Purpose:** Ring struct/API declarations.
- **Important symbols/config:** Same structural pattern as strip/dial (`feedback`, resource lists, pad/group refs).
- **Dependencies:** Wayland/GLib + wayland types.
- **Integration role:** Header contract for pad group and pad modules.

## `sources/desktop/mutter/src/wayland/meta-wayland-tablet-pad-strip.c`
- **Purpose:** Strip feature resource management, feedback reception, and strip event forwarding.
- **Important symbols/config:** `meta_wayland_tablet_pad_strip_handle_event()` emits source/position/stop/frame; position uses `[0..65535]` mapping via `value * 65535`.
- **Dependencies:** Pad/group, Clutter strip events, tablet protocol strip interface.
- **Integration role:** Feature-specific axis transport for strip controls.
- **Risks:** Value normalization assumptions; out-of-range or noisy values may affect client UX.
- **Study notes:** Same serial-gated feedback mechanism as ring/dial.

## `sources/desktop/mutter/src/wayland/meta-wayland-tablet-pad-strip.h`
- **Purpose:** Strip struct/API declarations.
- **Important symbols/config:** Mirrors ring/dial header pattern.
- **Dependencies:** Wayland/GLib + wayland types.
- **Integration role:** Shared interface for strip feature integration.

## `sources/desktop/mutter/src/wayland/meta-wayland-tablet-pad.c`
- **Purpose:** Main tablet pad object: construction from Clutter device capabilities, protocol resource creation/notification, focus handling, button/ring/strip/dial event dispatch, and user feedback label storage.
- **Important symbols/config:**
  - Constructor enumerates groups/rings/strips/dials from Clutter device counts and associates features to groups (`group_rings_strips_dials`).
  - Focus lifecycle via `meta_wayland_tablet_pad_set_focus()`: leave old client, move resources, enter new client, update group focuses.
  - `tablet_pad_set_feedback()` accepts per-button labels only with valid mode-switch serial and non-grabbed/non-mode-switch button.
  - Label APIs: `meta_wayland_tablet_pad_get_button_label()` and `..._get_feature_label()`.
- **Dependencies:** Clutter input device APIs, tablet seat/tablet/group/feature modules, pad action mapper, Wayland resources/events.
- **Integration role:** Per-pad state machine connecting physical pad inputs to focused client protocol streams.
- **Risks:** List-order/index mapping to hardware features, focus/resource migration correctness, feedback lifetime/reset behavior, and action-mapper bypass edge cases.
- **Study notes:** Read alongside `meta-wayland-tablet-seat.c` for when focus is updated and paired tablet lookup logic.

## `sources/desktop/mutter/src/wayland/meta-wayland-tablet-pad.h`
- **Purpose:** Pad struct/API declarations.
- **Important symbols/config:** Contains focus tracking (`focus_surface`, listener, serial), feature lists, feedback hash.
- **Dependencies:** Wayland/GLib and shared types.
- **Integration role:** Defines mutable pad state used by seat/group/feature modules.
- **Risks:** Public struct exposure again makes invariants cross-module.

## `sources/desktop/mutter/src/wayland/meta-wayland-tablet-seat.c`
- **Purpose:** Seat-level tablet subsystem: tracks tablets/tools/pads for one `MetaWaylandSeat`, handles device add/remove, creates `zwp_tablet_seat_v2` resources, routes events to tool/pad handlers, and provides helper queries (popup/grab/focus/cursor).
- **Important symbols/config:**
  - Hash tables: `tablets`, `tools`, `pads` with destroy funcs.
  - Device classification by capabilities (`TABLET_TOOL`, `TABLET_PAD`), dynamic add/remove signal hooks on `ClutterSeat`.
  - Event flow split: `update` mutates internal state, `handle_event` emits protocol events.
  - Pairing helpers via grouped device discovery (`lookup_grouped_devices`, paired tablet/pads).
- **Dependencies:** Clutter seat/device/tool APIs, manager/pad/tablet/tool modules, Wayland resource lists.
- **Integration role:** Coordination hub between backend device model and Wayland tablet protocol objects/resources.
- **Risks:** Dynamic hotplug and pairing assumptions (expects one grouped tablet in one path), hash/list lifetime during device churn, and correctness of event ordering between `update` and `handle_event`.
- **Study notes:** Confirm caller ordering of `meta_wayland_tablet_seat_update()` vs `..._handle_event()` in the main input pipeline.

## `sources/desktop/mutter/src/wayland/meta-wayland-tablet-seat.h`
- **Purpose:** Tablet seat struct/API declarations.
- **Important symbols/config:** Struct stores manager/seat/clutter seat/resource list and three device maps.
- **Dependencies:** GLib/Wayland + wayland types.
- **Integration role:** Shared interface consumed by manager, tablet/tool/pad modules.

## `sources/desktop/mutter/src/wayland/meta-wayland-tablet-tool.c`
- **Purpose:** Implements Wayland tablet tool object (`zwp_tablet_tool_v2`) including focus/proximity lifecycle, axis/button/motion event emission, serial checks for privileged requests, cursor management (shape or surface), and grab metadata.
- **Important symbols/config:**
  - Cursor model: `CURSOR_SOURCE_{UNSET,SHAPE,SURFACE}`, `meta_wayland_tablet_tool_set_cursor_shape`, `tool_set_cursor`.
  - Focus/resource splitting into general vs focused lists; proximity enter/leave broadcast on focus transitions.
  - Event broadcast: motion/down/up/button/axes(pressure/distance/tilt/rotation/slider/wheel)+frame.
  - Security-ish serial check: `meta_wayland_tablet_tool_check_focus_serial` for cursor requests.
  - Grab helpers: `down_serial/button_serial`, `grab_x/grab_y`, subtree surface checks for popup/grab permissions.
- **Dependencies:** Clutter tool/axis APIs, tablet seat/tablet/surface modules, cursor renderer/backend APIs, optional Xwayland scaling adjustment.
- **Integration role:** Core per-stylus protocol translator and cursor owner for tablet input path.
- **Risks:** Serial arithmetic edge cases, button bitmask limit (`pressed_buttons` as 32-bit), subtle focus/current surface transitions, and cursor-surface role/renderer cleanup ordering.
- **Study notes:** Distinguish `current` surface (repicked actor target) vs `focus_surface` (protocol target); many bugs hide in that distinction.

## `sources/desktop/mutter/src/wayland/meta-wayland-tablet-tool.h`
- **Purpose:** Tablet tool public API declarations.
- **Important symbols/config:** Constructors/resource APIs plus update/handle, grab/can_popup/focus/cursor helpers.
- **Dependencies:** Wayland/GLib and shared types.
- **Integration role:** Contract used by tablet seat and other input components.

## `sources/desktop/mutter/src/wayland/meta-wayland-tablet.c`
- **Purpose:** Implements `zwp_tablet_v2` device object/resource handling and static tablet metadata advertisement.
- **Important symbols/config:** `meta_wayland_tablet_notify()` sends name/path/vendor+product id/bustype/versioned fields/done; `meta_wayland_tablet_update_sprite()` tracks sprite tied to current event.
- **Dependencies:** Clutter device metadata APIs, tablet seat, Wayland resources.
- **Integration role:** Represents physical tablet tool device in protocol and provides sprite context for tool cursor integration.
- **Risks:** Minor: duplicated `pid` assignment line is redundant (harmless but cleanup candidate).
- **Study notes:** `tablet->sprite` is consumed by tablet tool cursor invalidation paths.

## `sources/desktop/mutter/src/wayland/meta-wayland-tablet.h`
- **Purpose:** Tablet struct/API declarations.
- **Important symbols/config:** Fields for seat/device/sprite/resource list/current surface; resource create/lookup and sprite update APIs.
- **Dependencies:** Wayland + shared wayland types.
- **Integration role:** Basic data container/interface for tablet seat/tool orchestration.


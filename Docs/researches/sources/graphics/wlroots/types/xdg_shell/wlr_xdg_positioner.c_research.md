# Research: sources/graphics/wlroots/types/xdg_shell/wlr_xdg_positioner.c

Source group: `group-022322-c1505e4ce70f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/wlroots/types/xdg_shell/wlr_xdg_popup.c`
- **Purpose:** Implements `xdg_popup` role behavior: configure/ack flow, popup grabs (pointer/keyboard/touch), lifecycle (create/reset/destroy), and popup coordinate/constraining helpers.
- **Important symbols/config:**
  - `handle_xdg_popup_ack_configure`, `send_xdg_popup_configure` synchronize scheduled/pending/current popup state.
  - `xdg_popup_handle_grab`, `get_xdg_shell_popup_grab_from_seat`, grab interfaces (`xdg_pointer_grab_impl`, `xdg_keyboard_grab_impl`, `xdg_touch_grab_impl`) enforce “input confined to same client or dismiss”.
  - `create_xdg_popup`, `reset_xdg_popup`, `destroy_xdg_popup`, `wlr_xdg_popup_destroy` manage role object + recursive child popup teardown.
  - Reposition path: `xdg_popup_handle_reposition` + `WLR_XDG_POPUP_CONFIGURE_REPOSITION_TOKEN`.
- **Dependencies:** Wayland resources/signals (`wl_resource_*`, `wl_signal_*`, lists), seat grab APIs (`wlr_seat_*_start/end_grab`), positioner rules API, xdg-surface configure scheduler.
- **Integration role:** Connects protocol requests (`grab`, `reposition`, `destroy`) to compositor policy hooks and shared xdg-surface state machine.
- **Risks/edge cases:**
  - `get_xdg_shell_popup_grab_from_seat` can return `NULL`, but `xdg_popup_handle_grab` does not null-check before use.
  - Keyboard grab cancel ends pointer grab (`wlr_seat_pointer_end_grab`) which is cross-device coupling; likely intentional but non-obvious.
  - Many correctness checks rely on protocol errors/asserts; debug asserts on listener-list emptiness can hard-fail in misuse.
- **Study notes:** Follow call chain `xdg_popup_handle_grab -> start_grab -> *_grab_* callbacks -> xdg_popup_grab_end` to understand dismissal semantics.

### `sources/graphics/wlroots/types/xdg_shell/wlr_xdg_positioner.c`
- **Purpose:** Implements `xdg_positioner` request handling and popup placement math (initial geometry + unconstraining).
- **Important symbols/config:**
  - Request handlers fill `wlr_xdg_positioner_rules` (`set_size`, `set_anchor_rect`, `set_anchor`, `set_gravity`, etc.).
  - `wlr_xdg_positioner_is_complete` gates popup creation/reposition.
  - `wlr_xdg_positioner_rules_get_geometry` computes popup box from anchor/gravity/offset.
  - `wlr_xdg_positioner_rules_unconstrain_box` applies protocol-ordered adjustments: **flip -> slide -> resize**.
- **Dependencies:** `wlr_box` utilities, edge flags (`WLR_EDGE_*`), xdg enum validation helpers, Wayland resource lifecycle.
- **Integration role:** Provides core geometry engine used by popup creation/reposition/unconstrain paths in popup/surface code.
- **Risks/edge cases:**
  - Completeness check requires `size.width > 0` and `anchor_rect.width > 0` only; height constraints are looser than many readers expect.
  - Several paths depend on bitflag correctness and enum-version validity; bad callers trigger protocol errors.
  - Uses `abort()` in enum conversion default; assumes validated enum inputs always.
- **Study notes:** Read unconstrain helpers with `constraint_offsets` comments; they encode protocol behavior details and tie-break rules.

### `sources/graphics/wlroots/types/xdg_shell/wlr_xdg_shell.c`
- **Purpose:** Owns global `xdg_wm_base` object, per-client objects, ping/pong liveness, and top-level shell lifecycle.
- **Important symbols/config:**
  - `WM_BASE_VERSION 7`, `wlr_xdg_shell_create(display, version)`.
  - Bind/request handlers: `xdg_shell_handle_create_positioner`, `xdg_shell_handle_get_xdg_surface`, `xdg_shell_handle_pong`, `xdg_shell_handle_destroy`.
  - Client cleanup: `xdg_client_handle_resource_destroy`.
  - Liveness: `xdg_client_ping_timeout` emits per-surface `ping_timeout`.
- **Dependencies:** Wayland globals/resources/event loop timers, linked lists of clients/surfaces/popups, xdg surface/positioner constructors.
- **Integration role:** Entry point from protocol bind to all xdg-surface/toplevel/popup machinery; central registry for shell clients and popup grabs.
- **Risks/edge cases:**
  - If timer creation fails in `xdg_shell_bind`, client remains with `ping_timer == NULL`; no immediate rollback.
  - Destroy ordering is strict (`DEFUNCT_SURFACES` error if `xdg_wm_base` destroyed before children).
- **Study notes:** Start with `wlr_xdg_shell_create` and `xdg_shell_bind`, then trace creation of positioner/surface objects.

### `sources/graphics/wlroots/types/xdg_shell/wlr_xdg_surface.c`
- **Purpose:** Implements shared `xdg_surface` role-neutral state machine: role assignment, configure queue/ack handling, commit/map/unmap behavior, and popup traversal helpers.
- **Important symbols/config:**
  - Configure lifecycle: `wlr_xdg_surface_schedule_configure`, `surface_send_configure`, `xdg_surface_handle_ack_configure`.
  - Role hooks: `xdg_surface_role_client_commit`, `xdg_surface_role_commit`, `xdg_surface_role_map`, `xdg_surface_role_destroy`.
  - Reset/destroy: `reset_xdg_surface`, `destroy_xdg_surface_role_object`, `destroy_xdg_surface`.
  - Role assignment guards: `set_xdg_surface_role`, `set_xdg_surface_role_object`.
  - Geometry/path utilities: `update_geometry`, `wlr_xdg_surface_surface_at`, popup recursive iterators.
- **Dependencies:** `wlr_surface` role/synced-state APIs, Wayland resources/signals/event-loop idles, popup/toplevel-specific handlers.
- **Integration role:** Core coordination layer between generic Wayland surface commits and role-specific popup/toplevel behavior.
- **Risks/edge cases:**
  - Configure list handling is serial-sensitive; wrong serial triggers protocol error and disconnect path.
  - Recursive popup hit-testing/iteration can deepen with nested popup chains.
  - State-reset paths are subtle (unmap vs role-resource destroy vs full destroy) and easy to regress.
- **Study notes:** Build a timeline: `create_xdg_surface -> role object creation -> schedule configure -> ack -> first mapped commit -> unmap/reset`.

### `sources/graphics/wlroots/types/xdg_shell/wlr_xdg_toplevel.c`
- **Purpose:** Implements `xdg_toplevel` protocol: state/configure serialization, client requests (move/resize/fullscreen/etc), parent relations, and toplevel lifecycle.
- **Important symbols/config:**
  - Configure flow: `handle_xdg_toplevel_ack_configure`, `send_xdg_toplevel_configure`, `wlr_xdg_toplevel_configure` and setter helpers.
  - Request handlers emit compositor-facing signals (`request_move`, `request_resize`, `request_fullscreen`, etc.).
  - Parenting: `wlr_xdg_toplevel_set_parent`, `handle_parent_unmap` with loop prevention.
  - Lifecycle: `create_xdg_toplevel`, `reset_xdg_toplevel`, `destroy_xdg_toplevel`.
  - Version-gated protocol fields/states (bounds, WM capabilities, tiled/suspended/constrained flags).
- **Dependencies:** xdg-surface configure scheduler, output resource mapping, UTF-8 validator (`is_utf8`), edges enums, Wayland resources/signals.
- **Integration role:** Role-specific implementation layered on xdg-surface core; converts compositor decisions into protocol `configure` events and client requests into internal signals.
- **Risks/edge cases:**
  - Size validity (min/max) is enforced on commit, not immediately at setter calls.
  - Protocol/version checks are spread across handlers and send path; mismatches can become subtle compatibility bugs.
  - Listener cleanup for parent/fullscreen output must remain correct to avoid dangling links.
- **Study notes:** Compare “requested” vs “scheduled/pending/current” fields; this separation is key to understanding compositor intent vs client-acknowledged state.


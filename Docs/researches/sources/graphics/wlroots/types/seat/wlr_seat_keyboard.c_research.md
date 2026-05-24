# Research: sources/graphics/wlroots/types/seat/wlr_seat_keyboard.c

Source group: `group-022320-519a79f72e8b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/wlroots/types/seat/wlr_seat.c`

- **Purpose:** Core seat lifecycle and client binding logic for `wl_seat` global (version `SEAT_VERSION 9`), including creation/destruction of `wlr_seat` and `wlr_seat_client`, capability/name propagation, and serial tracking.
- **Important symbols/config:**
  - `seat_handle_bind`, `seat_impl` (`get_pointer/get_keyboard/get_touch/release`).
  - `wlr_seat_create`, `wlr_seat_destroy`.
  - `wlr_seat_set_capabilities`, `wlr_seat_set_name`.
  - `wlr_seat_client_next_serial`, `wlr_seat_client_validate_event_serial` with `wlr_serial_ringset`.
  - `accumulated_capabilities` enforces protocol rule: client cannot request interface that never existed.
- **Dependencies:** Wayland server core (`wl_resource`, `wl_global`, listeners/signals), wlroots seat internals (`types/wlr_seat.h`), data/primary selection modules, compositor surfaces.
- **Integration role:** Acts as the hub connecting per-device modules (pointer/keyboard/touch), client resource lists, focus ownership, drag/selection state, and global teardown ordering.
- **Risks/edge cases:**
  - Heavy reliance on inert resources (`user_data = NULL`) to avoid UAF after capability drops/destruction.
  - Destruction ordering is strict; many `assert(wl_list_empty(...listener_list))` require consumers to unregister listeners correctly.
  - Serial validation uses wraparound math; correctness depends on ringset maintenance and display serial monotonicity.
- **Study notes:** Read this first to understand object graph (`seat` ↔ `seat_client` ↔ per-interface resources), then map how pointer/keyboard/touch files plug into resource creation/destruction hooks.

---

## `sources/graphics/wlroots/types/seat/wlr_seat_keyboard.c`

- **Purpose:** Keyboard event/focus/grab pipeline for seat clients, including keymap/repeat-info distribution and keyboard resource lifecycle.
- **Important symbols/config:**
  - `default_keyboard_grab_impl` and `wlr_seat_keyboard_start_grab/end_grab`.
  - Focus transitions: `wlr_seat_keyboard_enter`, `wlr_seat_keyboard_clear_focus`, leave helper `seat_client_send_keyboard_leave_raw`.
  - Event sends: `wlr_seat_keyboard_send_key`, `wlr_seat_keyboard_send_modifiers`.
  - Device attachment: `wlr_seat_set_keyboard` (hooks destroy/keymap/repeat listeners, sends updates).
  - Resource ops: `seat_client_create_keyboard`, `seat_client_create_inert_keyboard`, `seat_client_destroy_keyboard`.
- **Dependencies:** Wayland `wl_keyboard` protocol, `wlr_keyboard` device state (keymap fd/size, modifiers, repeat info), seat serial generator, data-device selection sync (`seat_client_send_selection`).
- **Integration role:** Bridges physical keyboard state to focused client resources and keeps new keyboard resources synchronized (keymap/repeat/modifiers/focus enter).
- **Risks/edge cases:**
  - Keymap fallback opens `/dev/null`; failure logs error and skips send.
  - Focus changes rely on surface destroy listener reset; missing resets would stale-focus.
  - When capability absent, resource is kept inert (`user_data NULL`), so call sites must guard via `seat_client_from_keyboard_resource`.
- **Study notes:** Track distinction between `notify_*` (grab-aware API) vs `send_*` (raw dispatch). This pattern repeats in pointer/touch.

---

## `sources/graphics/wlroots/types/seat/wlr_seat_pointer.c`

- **Purpose:** Pointer focus, motion/button/axis/frame dispatch, cursor requests, and pointer grab/state bookkeeping.
- **Important symbols/config:**
  - `default_pointer_grab_impl`; `wlr_seat_pointer_start_grab/end_grab`.
  - Focus path: `wlr_seat_pointer_enter/clear_focus`, `seat_client_send_pointer_leave_raw`.
  - Event path: `wlr_seat_pointer_send_motion/button/axis/frame`.
  - Cursor protocol: `pointer_set_cursor` with `pointer_cursor_surface_role` (`"wl_pointer-cursor"`).
  - Button tracking (`button_count`, `buttons[]`, `grab_serial`) and validation `wlr_seat_validate_pointer_grab_serial`.
  - Scroll compatibility: `update_value120_accumulators` for pre-`AXIS_VALUE120` clients.
- **Dependencies:** Wayland `wl_pointer` versions/features (`frame`, `axis_source`, `axis_discrete`, `axis_value120`, relative direction), wlroots surface role system.
- **Integration role:** Converts compositor pointer events into per-client protocol events while preserving protocol-version compatibility and serial semantics needed by higher-level operations (e.g., popup grabs/set_cursor).
- **Risks/edge cases:**
  - Axis source must be consistent within frame (`assert` on cached source).
  - Duplicate motion suppression uses fixed-point conversion; precision behavior tied to Wayland fixed format.
  - Button bookkeeping silently drops events on overflow (`WLR_POINTER_BUTTONS_CAP`) or unmatched release.
- **Study notes:** The axis compatibility branch is a key interoperability area; verify behavior across mixed client protocol versions when debugging scroll issues.

---

## `sources/graphics/wlroots/types/seat/wlr_seat_touch.c`

- **Purpose:** Touch point lifecycle, focus routing, grab handling, and `wl_touch` event dispatch/frame batching.
- **Important symbols/config:**
  - `default_touch_grab_impl` and `wlr_seat_touch_start_grab/end_grab`.
  - Point lifecycle: `touch_point_create`, `wlr_seat_touch_get_point`, `touch_point_destroy`.
  - Notify/send split: `wlr_seat_touch_notify_down/up/motion/frame/cancel/clear_focus` vs `wlr_seat_touch_send_*`.
  - Focus APIs: `wlr_seat_touch_point_focus`, `wlr_seat_touch_point_clear_focus`, internal `touch_point_set_focus`.
  - Validation helpers: `wlr_seat_validate_touch_grab_serial`, `wlr_surface_accepts_touch`.
- **Dependencies:** Wayland `wl_touch` protocol, seat client lookup, surface/client destroy listeners, seat serial generator.
- **Integration role:** Manages multi-touch state per seat, ties each touch ID to originating client/surface, and ensures orderly cleanup on client/surface teardown or cancel.
- **Risks/edge cases:**
  - Unknown touch IDs log errors and drop events (down/up/motion/focus paths).
  - `needs_touch_frame` batching is per-client; missed frame flush could stall client-side gesture processing.
  - Touch point validity depends on existing client touch resources; points are rejected if client has no touch objects.
- **Study notes:** Follow one touch ID end-to-end (`notify_down` → grab callbacks → `send_down`/motion/up → destroy) to understand invariants around `grab_serial`/`grab_id` and focus reassignment.


# Research: sources/graphics/wlroots/types/data_device/wlr_data_device.c

Source group: `group-022316-137f3708591e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/wlroots/types/data_device/wlr_data_device.c`

- **Purpose**: Implements Wayland `wl_data_device_manager`/`wl_data_device` server-side glue for clipboard selection and drag initiation at seat-client scope.
- **Important symbols/config**:
  - `DATA_DEVICE_MANAGER_VERSION = 3` (protocol cap exposed by `wl_global_create`).
  - `data_device_set_selection`, `data_device_start_drag`, `data_device_release` (`wl_data_device_interface` handlers).
  - `wlr_seat_request_set_selection` (serial validation + emits `seat->events.request_set_selection`).
  - `wlr_seat_set_selection` (authoritative selection state update, source destroy listener wiring, focus-client notification).
  - `seat_client_send_selection` / `device_resource_send_selection` (broadcast selection offers to client resources).
- **Dependencies**:
  - Wayland server resource/global APIs (`wl_resource_*`, `wl_global_*`, `wl_signal_*`).
  - wlroots seat/compositor/data-device internals (`wlr_seat`, `wlr_surface`, `wlr_drag_create`, `data_offer_create`, client data sources).
- **Integration role**:
  - Entry point from protocol requests into wlroots seat event model.
  - Separates *request* (`request_set_selection`, `request_start_drag`) from *state mutation* (`wlr_seat_set_selection`, drag start accepted by compositor).
  - Manages per-client data-device resources linked under `wlr_seat_client->data_devices`.
- **Risks/edge cases**:
  - Serial ordering logic uses wrap-safe half-range compare; correctness depends on consistent uint32 serial discipline.
  - Drag objects are created before `request_start_drag`; compositor policy handlers must eventually resolve ownership (accept/start or destroy) to avoid stale objects.
  - Null `seat_client` path creates inert resources; safe but easy to overlook in downstream assumptions.
- **Study notes**:
  - Trace clipboard flow: `set_selection` request -> `request_set_selection` signal -> compositor calls `wlr_seat_set_selection` -> offers sent to focused keyboard client.
  - Trace drag flow: client `start_drag` -> `wlr_drag_create` -> `request_start_drag` signal -> compositor starts pointer/touch drag explicitly.

---

## `sources/graphics/wlroots/types/data_device/wlr_data_offer.c`

- **Purpose**: Implements `wl_data_offer` lifecycle and DnD action negotiation for selection/drag offers.
- **Important symbols/config**:
  - `data_offer_choose_action` and `data_offer_update_action` (source/destination action intersection + preferred/compositor selection).
  - Request handlers: `accept`, `receive`, `finish`, `set_actions`, `destroy`.
  - `data_offer_destroy` (critical lifecycle path, source listener unlink, list unlink, inert resource).
  - `data_offer_create` (resource creation, insertion into `selection_offers` or `drag_offers`, MIME advertisement).
- **Dependencies**:
  - `wlr_data_source_*` callbacks (accept/send/dnd_action/dnd_finish/destroy).
  - Wayland protocol version gates (`WL_DATA_OFFER_ACTION_SINCE_VERSION`, etc.).
  - Seat-client device resources from `wlr_data_device.c`.
- **Integration role**:
  - Per-target-client transport object for clipboard or drag payload metadata.
  - Bridges protocol events (`wl_data_offer_send_*`) and source callbacks (`wlr_data_source_*`).
  - Coordinates DnD completion semantics with source capabilities and protocol version.
- **Risks/edge cases**:
  - Lifecycle is subtle: offer destroy can trigger source finish/destroy depending on version and source impl hooks.
  - `finish` validation rejects non-accepted or invalid actions; protocol misuse becomes hard errors.
  - TODO indicates incomplete guard around active drag-and-drop grab when processing `finish`.
- **Study notes**:
  - Compare behavior for old dest versions (`< action since v3`) vs newer clients; fallback finish handling is intentionally different.
  - `offer->in_ask` path affects when action callbacks are emitted; inspect callers for ASK-mode choreography.

---

## `sources/graphics/wlroots/types/data_device/wlr_data_source.c`

- **Purpose**: Defines generic `wlr_data_source` abstraction and concrete Wayland-client-backed data source (`wlr_client_data_source`).
- **Important symbols/config**:
  - Core API: `wlr_data_source_init/send/accept/destroy/dnd_drop/dnd_finish/dnd_action`.
  - Client-backed impl callbacks: `client_data_source_accept/send/destroy/dnd_*`.
  - Protocol handlers: `data_source_offer`, `data_source_set_actions`, `data_source_destroy`.
  - `client_data_source_create` wires version-dependent DnD capability callbacks.
- **Dependencies**:
  - Wayland `wl_data_source_interface` requests/events.
  - wlroots data-device constants (`DATA_DEVICE_ALL_ACTIONS`) and seat usage paths.
- **Integration role**:
  - Canonical source object used by selection and drag code (`wlr_data_device.c`, `wlr_data_offer.c`, `wlr_drag.c`).
  - Stores MIME types and accepted/action state shared across offer negotiations.
- **Risks/edge cases**:
  - `data_source_offer` allows post-finalization MIME offers (logged only); tolerated but can complicate expectations.
  - Duplicate MIME suppression is string-based exact match only.
  - In `client_data_source_create`, failure path calls `wl_resource_post_no_memory(source->resource)` when resource creation failed (resource is NULL); likely fragile/bug-prone error reporting path.
- **Study notes**:
  - Distinguish generic source lifetime (`wlr_data_source_destroy`) from client resource lifetime (resource destroy handler triggers source destroy).
  - Version gates define which DnD events can legally be sent back to source client.

---

## `sources/graphics/wlroots/types/data_device/wlr_drag.c`

- **Purpose**: Implements drag-and-drop runtime state machine: focus tracking, seat grabs (keyboard/pointer/touch), offer enter/motion/drop signaling, drag icon handling, and teardown.
- **Important symbols/config**:
  - `drag_set_focus` (core transition: leave old focus, destroy/retain offers, send enter + new offers).
  - Grab interfaces:
    - `data_device_pointer_drag_interface`
    - `data_device_touch_drag_interface`
    - `data_device_keyboard_drag_interface`
  - `drag_drop`, `drag_destroy`, `wlr_drag_create`.
  - Seat APIs: `wlr_seat_request_start_drag`, `wlr_seat_start_drag`, `wlr_seat_start_pointer_drag`, `wlr_seat_start_touch_drag`.
  - Drag icon role: `drag_icon_surface_role` with commit hook clearing input region.
- **Dependencies**:
  - Seat grab subsystem (`wlr_seat_*_start_grab/end_grab`, focus clear).
  - Data-offer/source modules for offer creation and DnD callbacks.
  - Surface lifecycle listeners for focus/icon cleanup.
- **Integration role**:
  - Executes compositor-approved drag operation after request phase.
  - Couples seat input routing with Wayland data-device enter/motion/drop protocol messages.
  - Maintains `seat->drag` / `seat->drag_source` invariants and emits drag lifecycle signals.
- **Risks/edge cases**:
  - Heavy listener-driven teardown/reentrancy; correctness depends on `drag->cancelling` and unlink order.
  - Focus switches destroy old offers while preserving post-drop transfer semantics; easy place for regressions.
  - If start request is rejected externally, drag object ownership/disposal must still be handled by compositor-side logic.
- **Study notes**:
  - Follow one full pointer DnD timeline: create -> request -> start pointer grab -> focus enter/motion -> drop or cancel -> destroy.
  - Validate assumptions around `accepted/current_dnd_action` gates before drop completion and source finish.


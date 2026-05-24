# Research: sources/graphics/wlroots/types/tablet_v2/wlr_tablet_v2_tablet.c

Source group: `group-022321-0dee2871481d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/wlroots/types/tablet_v2/wlr_tablet_v2.c`

- **Purpose**: Core `zwp_tablet_manager_v2` server-side lifecycle. Manages per-Wayland-client manager bindings, per-seat tablet state (`wlr_tablet_seat_v2`), and per-seat-per-client bindings (`wlr_tablet_seat_client_v2`).
- **Important symbols/config**:
  - `TABLET_MANAGER_VERSION 1`: protocol version exposed by global.
  - `wlr_tablet_v2_create()`: creates global, initializes lists/signals, hooks display destroy.
  - `get_or_create_tablet_seat()`: central seat registry by `wlr_seat*`.
  - `get_tablet_seat()`: protocol request handler creating `zwp_tablet_seat_v2` resource and wiring client-side tablet/tool/pad objects.
  - Destructors: `tablet_seat_destroy`, `tablet_seat_client_v2_destroy`, `wlr_tablet_manager_v2_destroy`, `handle_display_destroy`.
- **Dependencies**:
  - Wayland server resource/global APIs (`wl_resource_*`, `wl_global_create`, listeners/signals).
  - wlroots seat layer (`wlr_seat_client_from_resource`, serial domain via seat clients in downstream files).
  - Cross-file factories/destructors: `add_tablet_client`, `add_tablet_pad_client`, `add_tablet_tool_client`, and corresponding destroy funcs.
- **Integration role**: Entry point and ownership root for tablet-v2 subsystem. It binds protocol clients, creates seat-scoped state, then delegates concrete device objects (tablet/pad/tool) to sibling modules.
- **Risks**:
  - Error path subtlety: inert manager branch sets impl on `seat_resource` (input arg) rather than newly created seat object path; behavior relies on caller/resource validity.
  - Complex teardown ordering via linked lists/listeners; double-remove or stale user-data bugs would be catastrophic if invariants drift.
  - Assumes all child resources are discoverable through maintained lists.
- **Study notes**:
  - Track ownership graph: manager -> tablet seats -> seat clients -> tablet/pad/tool client resources.
  - Understand “late bind” behavior: when seat client is created, existing devices are replayed immediately.

---

## `sources/graphics/wlroots/types/tablet_v2/wlr_tablet_v2_pad.c`

- **Purpose**: Implements tablet pad protocol objects (`zwp_tablet_pad_v2`, groups, strips, rings), feedback routing, and pad event dispatch/grab logic.
- **Important symbols/config**:
  - `tablet_pad_auxiliary_user_data`: maps group/ring/strip resource back to `(pad client, index)`.
  - `add_tablet_pad_client()` + `add_tablet_pad_group()`: allocates protocol objects, sends static descriptor events (`buttons`, `path`, `modes`, group strip/ring refs, `done`).
  - Send path: `wlr_send_tablet_v2_tablet_pad_enter/leave/button/strip/ring/mode`.
  - Grab API: `wlr_tablet_v2_start_grab`, `wlr_tablet_v2_end_grab`, default interface forwarding to send functions.
  - Feedback handlers emit wlroots signals: `button_feedback`, `strip_feedback`, `ring_feedback`.
- **Dependencies**:
  - Wayland protocol send funcs from generated `tablet-v2-protocol.h`.
  - wlroots seat serial generation, `wlr_surface`, `wlr_tablet_pad` descriptors.
  - `util/time.h` for frame timestamps in mode-switch/enter flows.
- **Integration role**: Bridges low-level pad hardware/group topology to each bound client and enforces per-client focus (`current_client`) for runtime events.
- **Risks**:
  - Explicit comment acknowledges non-robust destroy-order assumptions for nested resources.
  - Index-based access to `rings/strips/groups` depends on driver-provided indices being within allocated bounds.
  - `current_client` focus correctness is critical; wrong client match leaks events across clients.
- **Study notes**:
  - Distinguish static enumeration phase (on add) vs dynamic event phase (enter+runtime).
  - Follow how `group_count`/mode state is cached in `pad->groups` and reflected on enter/mode change.

---

## `sources/graphics/wlroots/types/tablet_v2/wlr_tablet_v2_tablet.c`

- **Purpose**: Implements basic tablet device object (`zwp_tablet_v2`) creation, client advertisement, and teardown.
- **Important symbols/config**:
  - `wlr_tablet_create()`: creates `wlr_tablet_v2_tablet`, hooks device destroy, inserts into seat, advertises to existing seat clients.
  - `add_tablet_client()`: creates per-client resource and sends descriptor events (`name`, USB IDs, device paths, `done`).
  - `destroy_tablet_v2()`, `handle_wlr_tablet_destroy()`: cleanup paths.
- **Dependencies**:
  - wlroots tablet device conversion (`wlr_tablet_from_input_device`), seat registry from core file.
  - Protocol interfaces and send functions for `zwp_tablet_v2`.
- **Integration role**: Device metadata publisher and per-client tablet object registry used by tool/pad modules for proximity/enter correlation.
- **Risks**:
  - In `handle_wlr_tablet_destroy`, clients are sent `removed` but not directly destroyed there; correctness depends on broader resource lifecycle.
  - OOM handling in `add_tablet_client()` is partial (posts no-memory in some paths, silent return in others).
- **Study notes**:
  - This file is intentionally lean: no motion/state events here; those live in tool/pad logic.
  - Client matching later relies on stored `client->client` wl_client pointer.

---

## `sources/graphics/wlroots/types/tablet_v2/wlr_tablet_v2_tool.c`

- **Purpose**: Implements tablet tool protocol (`zwp_tablet_tool_v2`) including cursor setting, proximity/focus transitions, motion/axis/button event streaming, frame batching, and grab/implicit-grab behavior.
- **Important symbols/config**:
  - `tablet_tool_cursor_surface_role`: dedicated surface role for tool cursors; commit handler clears input region and maps if buffered.
  - `add_tablet_tool_client()`: sends tool identity/type/capabilities.
  - Event senders: `wlr_send_tablet_v2_tablet_tool_*` (proximity, motion, pressure, tilt, rotation, slider, wheel, down/up, button).
  - Frame coalescing: `queue_tool_frame()` schedules idle `send_frame`.
  - Button state tracking: `tablet_tool_button_update()` with fixed-cap set helpers and serial bookkeeping.
  - Grab system:
    - Default grab forwards to senders.
    - Custom grabs via `wlr_tablet_tool_v2_start_grab/end_grab`.
    - Implicit grab (`implicit_tool_grab_interface`) holds target during press/down, then releases/focus-switches when all presses clear.
- **Dependencies**:
  - wlroots surface role APIs, seat serials, tablet/tablet-tool structures.
  - Helpers: `util/set.h` for pressed-button set, `util/time.h` for frame timestamps.
  - Cross-module dependency on tablet client lists for client matching during proximity-in.
- **Integration role**: Main runtime dispatch engine for stylus interaction semantics, converting compositor-side tool events into protocol-correct, client-scoped streams.
- **Risks**:
  - `tablet_type_from_wlr_type()` aborts on unsupported `TOTEM`; safe only if caller filtering remains correct.
  - Serial/state consistency is subtle (pressed buttons, down serial, proximity transitions); regressions can break client gesture correctness.
  - Surface-destroy listener rewire during focus changes must stay balanced to avoid stale links.
- **Study notes**:
  - Read in order: client creation -> proximity_in/out path -> queued frame model -> grab overrides.
  - Implicit grab logic is key for matching expected “drag while focus changes” behavior.


# Research: sources/graphics/wlroots/types/wlr_xdg_foreign_registry.c

Source group: `group-022314-2c2c732f5870`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/wlroots/types/wlr_text_input_v3.c`
- Purpose: Implements `zwp_text_input_v3` and manager globals; tracks per-client text input state (`pending` vs `current`) and focus routing to a surface.
- Important symbols/config: `wlr_text_input_v3_send_*`, `text_input_commit`, `current_serial`, feature bitmask (`WLR_TEXT_INPUT_V3_FEATURE_*`), `events.enable/commit/disable/destroy`.
- Dependencies: Wayland resources/signals, `wlr_surface`, `wlr_seat_client`, generated `text-input-unstable-v3` protocol.
- Integration role: Compositor listens to manager `new_text_input`, then reacts to enable/commit/disable events to drive IME behavior and sends text updates/done back to client.
- Risks: Focus lifecycle is assert-heavy (`enter/leave` expectations). Commit can arrive unfocused (logged debug only). Multiple strdup/free paths require strict ownership discipline.
- Study notes: The state machine is in `text_input_enable/disable/set_*` + `text_input_commit`; lifecycle cleanup is centralized in `wlr_text_input_destroy`.

## `sources/graphics/wlroots/types/wlr_touch.c`
- Purpose: Minimal base helpers for touch devices (`wlr_touch` creation/teardown around generic input device).
- Important symbols/config: `wlr_touch_from_input_device`, `wlr_touch_init`, `wlr_touch_finish`, touch event signals (`down/up/motion/cancel/frame`).
- Dependencies: `wlr_input_device_*`, touch interface header, Wayland signal/list utilities.
- Integration role: Backend drivers call init/finish; higher layers subscribe to emitted touch signals.
- Risks: Teardown asserts all listeners removed; misuse can crash in debug/assert builds.
- Study notes: No protocol handling here; purely internal device abstraction scaffolding.

## `sources/graphics/wlroots/types/wlr_transient_seat_v1.c`
- Purpose: Implements `ext_transient_seat_manager_v1`; lets clients request a transient seat object which compositor later marks ready or denied.
- Important symbols/config: `manager_create_transient_seat`, `wlr_transient_seat_v1_ready`, `wlr_transient_seat_v1_deny`, events `create_seat/destroy`.
- Dependencies: `wlr_seat`, generated `ext-transient-seat-v1` protocol, Wayland globals/resources/listeners.
- Integration role: Manager emits `create_seat`; compositor decides to create a real `wlr_seat` and call `ready`, or call `deny`.
- Risks: `transient_seat_destroy` destroys `seat->seat`; ownership expectations must match compositor policy.
- Study notes: Resource-destroy and seat-destroy paths both converge on object cleanup and inerting user data.

## `sources/graphics/wlroots/types/wlr_viewporter.c`
- Purpose: Implements `wp_viewporter/wp_viewport`; validates and applies source/destination crop/scale state on surfaces.
- Important symbols/config: `VIEWPORTER_VERSION 1`, `viewport_handle_set_source/destination`, `viewport_handle_surface_client_commit`, `WP_VIEWPORT_ERROR_*`.
- Dependencies: `wlr_surface` pending state, `wlr_addon`, transform helpers (`wlr_output_transform_coords`), generated `viewporter` protocol.
- Integration role: One viewport addon per surface; hooks `client_commit` to reject invalid pending viewport state before apply.
- Risks: Strict protocol validation; malformed client state leads to explicit protocol errors/rejected commits. Correct addon cleanup is essential.
- Study notes: Inert viewport semantics are handled by setting resource user-data `NULL` after surface teardown.

## `sources/graphics/wlroots/types/wlr_virtual_keyboard_v1.c`
- Purpose: Implements `zwp_virtual_keyboard_manager_v1` and per-client virtual keyboard devices.
- Important symbols/config: `keyboard_impl`, `virtual_keyboard_keymap/key/modifiers`, `has_keymap` gate, manager event `new_virtual_keyboard`.
- Dependencies: `xkbcommon` (keymap parse), `mmap`/fd handling, `wlr_keyboard_*`, seat client mapping.
- Integration role: Creates synthetic `wlr_keyboard` devices bound to client requests; compositor can route as normal keyboard input.
- Risks: Error path maps many failures to `wl_client_post_no_memory` (not semantically precise). Key/modifier events rejected until keymap exists.
- Study notes: Resource cleanup must remove from manager list and seat-destroy listener; seat destruction also tears down keyboard.

## `sources/graphics/wlroots/types/wlr_virtual_pointer_v1.c`
- Purpose: Implements virtual pointer protocol (relative/absolute motion, buttons, scroll axis batching).
- Important symbols/config: `pointer_impl`, axis staging arrays (`axis_event`, `axis_valid`), `frame` flush behavior, manager global version `2`.
- Dependencies: `wlr_pointer` APIs, seat/output resource conversion, generated `wlr-virtual-pointer-unstable-v1` protocol.
- Integration role: Emits pointer events into compositor input pipeline; optional suggested seat/output passed via `new_virtual_pointer` event.
- Risks: Axis events buffered until `frame`; clients omitting frame may produce stale behavior. Enum validation posts protocol errors.
- Study notes: Destroy path calls `wlr_pointer_finish`, unlinks from manager list, and nulls resource user data.

## `sources/graphics/wlroots/types/wlr_xcursor_manager.c`
- Purpose: Manages cursor themes by scale and provides cursor lookup.
- Important symbols/config: `wlr_xcursor_manager_create/load/get_xcursor/destroy`, `scaled_themes` list, per-scale lazy load.
- Dependencies: `wlr_xcursor_theme_load/get_cursor/destroy`.
- Integration role: Shared utility for output-scale-aware cursor asset retrieval.
- Risks: Scale equality uses float exact comparison; near-equal values may duplicate theme loads.
- Study notes: Ownership is straightforward: manager owns list nodes and their loaded themes.

## `sources/graphics/wlroots/types/wlr_xdg_activation_v1.c`
- Purpose: Implements xdg-activation token lifecycle and activate requests.
- Important symbols/config: `token_timeout_msec` default `30000`, `token_init`, `token_handle_commit`, `activation_handle_activate`, events `new_token/request_activate/destroy`.
- Dependencies: `wlr_seat` serial validation, focused-surface checks, generated tokens (`util/token.h`), timer/event loop APIs.
- Integration role: Clients request/commit token; compositor receives activation request event with validated token context.
- Risks: Security-sensitive path; correctness depends on serial/focus checks. Invalid commit still gets a syntactically valid but unusable token string.
- Study notes: Tokens are one-shot/inerted after commit, tracked in activation token list, and cleaned on timeout/display destroy.

## `sources/graphics/wlroots/types/wlr_xdg_decoration_v1.c`
- Purpose: Implements server-side support for `zxdg_decoration_manager_v1` and per-toplevel decoration mode negotiation.
- Important symbols/config: `wlr_xdg_toplevel_decoration_v1_set_mode`, `requested_mode/scheduled_mode/pending.mode`, configure queue list.
- Dependencies: XDG shell configure/ack pipeline, `wlr_surface_synced`, decoration protocol.
- Integration role: Bridges client mode requests to compositor policy and sends configure mode updates tied to xdg_surface configure serial flow.
- Risks: Ordering-sensitive configure bookkeeping; leaks/logic bugs possible if configure list handling is wrong under unusual ack patterns.
- Study notes: Hard protocol checks: no buffer at decoration object creation; only one decoration object per toplevel.

## `sources/graphics/wlroots/types/wlr_xdg_dialog_v1.c`
- Purpose: Implements `xdg_wm_dialog_v1`/`xdg_dialog_v1` for modal dialog signaling on xdg_toplevels.
- Important symbols/config: `set_modal`, `events.set_modal`, addon key `"xdg_wm_dialog_v1"` enforcing one dialog object per toplevel.
- Dependencies: XDG shell toplevel objects, `wlr_addon` association, dialog protocol.
- Integration role: Emits `new_dialog` and modal toggle events so compositor can apply modal window behavior.
- Risks: `surface_addon_destroy` calls `abort()` if reached (assumes toplevel always destroyed first); invariant violation is fatal.
- Study notes: Dialog object becomes inert/destroyed when toplevel is destroyed.

## `sources/graphics/wlroots/types/wlr_xdg_foreign_registry.c`
- Purpose: Shared registry for exported xdg-foreign handles and lookup by token string.
- Important symbols/config: `wlr_xdg_foreign_exported_init/find_by_handle/finish`, fixed handle size check, uniqueness loop via token generation.
- Dependencies: `util/token.h`, Wayland lists/signals.
- Integration role: Backend store used by both xdg-foreign v1/v2 exporters/importers.
- Risks: Display-destroy asserts exported list already empty; implementations must drain exports before registry teardown.
- Study notes: Exported object lifecycle is external; registry provides indexing plus destroy signaling.

## `sources/graphics/wlroots/types/wlr_xdg_foreign_v1.c`
- Purpose: Implements xdg-foreign v1 exporter/importer to share toplevel relationships across clients.
- Important symbols/config: `xdg_exporter_handle_export`, `xdg_importer_handle_import`, `set_parent_of`, child tracking list for parent linkage cleanup.
- Dependencies: XDG shell toplevel parenting, shared foreign registry, v1 protocol interfaces.
- Integration role: Export creates handle; import resolves handle and lets importer set parent of its toplevel to exported toplevel.
- Risks: Parenting correctness and cleanup are delicate; listeners must clear parent on destroy/set_parent changes to avoid stale links.
- Study notes: Unknown handle yields immediate imported `destroyed` event and inert object.

## `sources/graphics/wlroots/types/wlr_xdg_foreign_v2.c`
- Purpose: v2 counterpart of xdg-foreign with nearly identical behavior but v2 protocol/error enums.
- Important symbols/config: `export_toplevel/import_toplevel`, same imported-child parent management pattern as v1.
- Dependencies: XDG shell, shared foreign registry, v2 protocol.
- Integration role: Same cross-client parent-link mechanism, versioned protocol namespace.
- Risks: Same lifecycle/parenting race risks as v1; duplicated logic means fixes must often be mirrored in both files.
- Study notes: Error code for invalid surface is explicit `ZXDG_EXPORTER_V2_ERROR_INVALID_SURFACE`.

## `sources/graphics/wlroots/types/wlr_xdg_output_v1.c`
- Purpose: Implements `zxdg_output_manager_v1` exposing logical output geometry/name/description over output layout.
- Important symbols/config: manager version `3`; compatibility constants for deprecated `done` and mutable description behavior.
- Dependencies: `wlr_output_layout`, `wlr_output`, output events (`description`, layout add/change/destroy), xdg-output protocol.
- Integration role: Maintains per-layout-output wrapper objects; pushes detail updates to bound client resources and schedules `wl_output.done`.
- Risks: Assumes layout/output object consistency (`assert(layout_output)`); stale resource links must be managed carefully.
- Study notes: Supports protocol-version-conditional behavior for done/name/description emission.

## `sources/graphics/wlroots/types/wlr_xdg_system_bell_v1.c`
- Purpose: Implements xdg-system-bell global; forwards client bell requests to compositor event.
- Important symbols/config: `XDG_SYSTEM_BELL_V1_VERSION 1`, `bell_handle_ring`, events `ring/destroy`.
- Dependencies: compositor surface resource conversion, bell protocol.
- Integration role: Compositor listens for `ring` and decides UX/system response (sound/notification/etc.).
- Risks: No policy/validation beyond optional surface resolution; all behavior delegated to compositor listener.
- Study notes: Lightweight protocol bridge with standard global bind/destroy lifecycle.

## `sources/graphics/wlroots/types/wlr_xdg_toplevel_icon_v1.c`
- Purpose: Implements icon objects and manager for associating icon metadata/buffers with xdg_toplevel.
- Important symbols/config: icon mutability gate (`immutable`), refcount API (`ref/unref`), buffer constraints (must be `wl_shm` and square), manager `set_icon` event.
- Dependencies: `wlr_buffer` lock/unlock + shm attributes, XDG shell toplevel, protocol manager/resources.
- Integration role: Clients create icon payloads then call manager `set_icon`; compositor consumes emitted event and applies icon policy.
- Risks: In `icon_handle_add_buffer`, `calloc` failure posts no-memory but does not return before dereference (`icon_buffer->...`) -> potential null dereference bug.
- Study notes: Setting icon with empty payload (`no name` and `no buffers`) is normalized to `NULL` icon in emitted event.

## `sources/graphics/wlroots/types/wlr_xdg_toplevel_tag_v1.c`
- Purpose: Implements manager allowing clients to set free-form tag and description on xdg_toplevel.
- Important symbols/config: `set_toplevel_tag`, `set_toplevel_description`, emitted events `set_tag/set_description/destroy`.
- Dependencies: XDG shell toplevel resource conversion, tag protocol global.
- Integration role: Pure signaling interface; compositor decides whether/how to store or expose tags.
- Risks: No validation/sanitization of client-provided strings at protocol layer.
- Study notes: Simple manager-only protocol (no per-toplevel child object), minimal lifecycle complexity.


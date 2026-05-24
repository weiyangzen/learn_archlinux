# Research: sources/graphics/wlroots/include/wlr/types/wlr_xdg_toplevel_icon_v1.h

Source group: `group-022295-17687aa0a325`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/wlroots/include/wlr/types/wlr_transient_seat_v1.h`
- **Purpose**: Unstable protocol wrapper for client-requested transient seats, with compositor approval/denial flow.
- **Important symbols/configuration**:
  - `WLR_USE_UNSTABLE` required.
  - `wlr_transient_seat_manager_v1` emits `create_seat` and `destroy`.
  - `wlr_transient_seat_v1_ready()` and `wlr_transient_seat_v1_deny()` must be called in response to `create_seat`.
- **Dependencies**: Wayland server core, `wlr_seat`.
- **Integration role**: Manager mediates seat creation requests; compositor decides policy and binds lifecycle between transient object and real `wlr_seat`.
- **Risks**:
  - Missing `ready/deny` handling can leave requests unresolved.
  - Seat lifetime coupling: destroying either side can inert/tear down the other path.
- **Study notes**: Treat `create_seat` as required-decision event; verify seat destroy listener behavior in implementation.

## `sources/graphics/wlroots/include/wlr/types/wlr_viewporter.h`
- **Purpose**: Implements Wayland viewporter protocol (source crop + destination size semantics).
- **Important symbols/configuration**:
  - `wlr_viewporter_create()`.
  - Docs explicitly require compositor rendering updates:
    - Surface size and texture size can diverge.
    - Use `wlr_surface_get_buffer_source_box()` for cropping.
- **Dependencies**: Wayland server core; indirectly `wlr_surface` rendering pipeline.
- **Integration role**: Global protocol enabling advanced buffer scaling/cropping from clients.
- **Risks**:
  - Rendering bugs if compositor still assumes texture size == logical surface size.
  - Incorrect sampling/crop artifacts without source-box handling.
- **Study notes**: Audit renderer and damage logic for buffer/source transforms.

## `sources/graphics/wlroots/include/wlr/types/wlr_virtual_keyboard_v1.h`
- **Purpose**: Virtual keyboard protocol manager and device representation.
- **Important symbols/configuration**:
  - `wlr_virtual_keyboard_manager_v1` with `new_virtual_keyboard`/`destroy`.
  - `wlr_virtual_keyboard_v1` embeds `wlr_keyboard`, tracks `seat`, `has_keymap`.
  - Helpers: `wlr_virtual_keyboard_v1_from_resource()`, `wlr_input_device_get_virtual_keyboard()`.
- **Dependencies**: Wayland server core, `wlr_keyboard`, `wlr_seat`, input device layer.
- **Integration role**: Lets clients inject keyboard input through compositor-managed virtual devices.
- **Risks**:
  - Accepting input from untrusted clients without policy checks.
  - Keymap state (`has_keymap`) misuse causing invalid key events.
- **Study notes**: Confirm authorization model around `new_virtual_keyboard` and seat assignment.

## `sources/graphics/wlroots/include/wlr/types/wlr_virtual_pointer_v1.h`
- **Purpose**: Virtual pointer protocol manager and pointer event transport object.
- **Important symbols/configuration**:
  - `wlr_virtual_pointer_manager_v1` with `new_virtual_pointer`.
  - `wlr_virtual_pointer_v1` embeds `wlr_pointer`; caches axis events (`axis_event[2]`, `axis_valid`).
  - New-pointer event carries `suggested_seat` and `suggested_output` (hints, not strict binding).
- **Dependencies**: Wayland server core/protocol, pointer/output interfaces, seat/output types.
- **Integration role**: Client-created synthetic pointer devices integrated into compositor input routing.
- **Risks**:
  - Trust/policy issues similar to virtual keyboard.
  - Axis state buffering can produce wrong scroll behavior if not consumed/reset correctly.
- **Study notes**: Verify how suggested seat/output are validated and applied.

## `sources/graphics/wlroots/include/wlr/types/wlr_xcursor_manager.h`
- **Purpose**: Dynamic xcursor theme loader per output scale factor.
- **Important symbols/configuration**:
  - `wlr_xcursor_manager_create/destroy/load/get_xcursor`.
  - `scaled_themes` list of `wlr_xcursor_manager_theme {scale, theme}`.
  - Base size configured at creation; additional sizes lazy-loaded by scale.
- **Dependencies**: Wayland list types, `wlr/xcursor.h`.
- **Integration role**: Central cursor asset manager for mixed-DPI output setups.
- **Risks**:
  - Missing `load()` per output scale causes NULL cursor lookups.
  - Memory/resource pressure if many scales/themes loaded.
- **Study notes**: Map output-scale changes to `load()` calls and cursor fallback strategy.

## `sources/graphics/wlroots/include/wlr/types/wlr_xdg_activation_v1.h`
- **Purpose**: xdg-activation token issuance and activation request mediation.
- **Important symbols/configuration**:
  - `wlr_xdg_activation_v1` with configurable `token_timeout_msec`.
  - Events: `new_token`, `request_activate`, `destroy`.
  - Token object stores source `surface`, `seat`, input `serial`, optional `app_id`, private token string/resource/timeout.
  - APIs: create/find/add token, get token name, destroy token.
- **Dependencies**: Wayland server core, `wlr_surface`, `wlr_seat`.
- **Integration role**: Security-sensitive focus transfer gate between apps/compositor.
- **Risks**:
  - Weak validation of token provenance/expiry can permit focus-stealing.
  - Timeout disabled (`0`) may leave stale tokens unless explicitly managed.
- **Study notes**: Trace `request_activate` decision path and token invalidation rules.

## `sources/graphics/wlroots/include/wlr/types/wlr_xdg_decoration_v1.h`
- **Purpose**: xdg-decoration manager and toplevel decoration negotiation (client-side vs server-side).
- **Important symbols/configuration**:
  - Modes enum: `NONE`, `CLIENT_SIDE`, `SERVER_SIDE`.
  - Manager emits `new_toplevel_decoration`.
  - Decoration tracks `current/pending`, `scheduled_mode`, `requested_mode`, configure list.
  - `wlr_xdg_toplevel_decoration_v1_set_mode()` schedules mode and returns configure serial.
- **Dependencies**: Wayland core, `wlr_xdg_shell` types, synced surface/configure machinery.
- **Integration role**: Window decoration policy interface layered on xdg-toplevel configure/ack flow.
- **Risks**:
  - Mode/configure sequencing errors can desync compositor/client state.
  - Not handling `request_mode` may break protocol expectations.
- **Study notes**: Compare decoration configure lifecycle with base xdg configure serial handling.

## `sources/graphics/wlroots/include/wlr/types/wlr_xdg_dialog_v1.h`
- **Purpose**: xdg dialog protocol support (modal state on xdg toplevels).
- **Important symbols/configuration**:
  - `wlr_xdg_dialog_v1` with `modal` flag, `set_modal` + `destroy` signals.
  - Manager `wlr_xdg_wm_dialog_v1` emits `new_dialog`.
  - Lookup helper: `wlr_xdg_dialog_v1_try_from_wlr_xdg_toplevel()`.
- **Dependencies**: Wayland core, addon utility, xdg toplevel types.
- **Integration role**: Adds modal dialog metadata/events to existing toplevel management.
- **Risks**:
  - Ignoring modal toggles can produce broken focus/stacking UX.
  - Addon/lifecycle coupling with toplevel destroy must be respected.
- **Study notes**: Inspect how modal state should affect seat focus and parent interactions.

## `sources/graphics/wlroots/include/wlr/types/wlr_xdg_foreign_registry.h`
- **Purpose**: Shared registry of exported toplevel handles for xdg-foreign interop across protocol versions.
- **Important symbols/configuration**:
  - `WLR_XDG_FOREIGN_HANDLE_SIZE 37`.
  - Registry stores `wlr_xdg_foreign_exported` entries with unique `handle`.
  - APIs: create, exported init/finish, find by handle.
- **Dependencies**: Wayland core, xdg toplevel types (via exported struct use).
- **Integration role**: Common backend for v1/v2 foreign protocols.
- **Risks**:
  - Caller-responsible cleanup (`finish`) can leak stale exports if missed.
  - Handle uniqueness/collision behavior is critical.
- **Study notes**: Verify ownership contract and destruction ordering between exported object and registry.

## `sources/graphics/wlroots/include/wlr/types/wlr_xdg_foreign_v1.h`
- **Purpose**: xdg-foreign v1 protocol frontend over shared registry.
- **Important symbols/configuration**:
  - `wlr_xdg_foreign_v1` has exporter/importer globals and object lists.
  - `wlr_xdg_exported_v1` wraps `wlr_xdg_foreign_exported`.
  - `wlr_xdg_imported_v1` references exported object and tracks imported-child relations.
- **Dependencies**: Wayland core, `wlr_xdg_foreign_registry`.
- **Integration role**: Exposes parent/child toplevel linkage between clients via handles.
- **Risks**:
  - Imported objects must react to exported destruction (`exported_destroyed` listener) to avoid dangling refs.
  - Cross-client parenting can create complex focus/stacking edge cases.
- **Study notes**: Compare v1 behavior with v2 and ensure shared registry semantics are consistent.

## `sources/graphics/wlroots/include/wlr/types/wlr_xdg_foreign_v2.h`
- **Purpose**: xdg-foreign v2 protocol frontend, structurally parallel to v1.
- **Important symbols/configuration**:
  - Mirrors v1: manager with exporter/importer globals, exported/imported/child structs, create API.
- **Dependencies**: Wayland core, shared foreign registry.
- **Integration role**: Alternative client protocol version using same exported-handle store.
- **Risks**:
  - Version skew issues if compositor policies differ between v1/v2 paths.
  - Same lifetime hazards as v1 for imported/exported teardown.
- **Study notes**: Since API shape is near-identical, prioritize behavioral differences in implementation source.

## `sources/graphics/wlroots/include/wlr/types/wlr_xdg_output_v1.h`
- **Purpose**: xdg-output manager built on output layout; publishes logical output geometry/metadata to clients.
- **Important symbols/configuration**:
  - Manager binds `wlr_output_layout`, tracks per-output `wlr_xdg_output_v1`.
  - Output stores `x/y/width/height`, resource list, and listeners for destroy/description.
  - Manager listens to layout add/change/destroy.
- **Dependencies**: Wayland core, `wlr_output_layout`.
- **Integration role**: Bridge between compositor output layout and client-visible xdg-output protocol.
- **Risks**:
  - Failing to propagate layout changes leads to stale geometry seen by clients.
  - Resource list/lifecycle management must match dynamic output hotplug.
- **Study notes**: Audit update path for output description and geometry recomputation.

## `sources/graphics/wlroots/include/wlr/types/wlr_xdg_shell.h`
- **Purpose**: Core xdg-shell server API: toplevel/popup lifecycle, configure/ack protocol, interaction requests.
- **Important symbols/configuration**:
  - `wlr_xdg_shell` manager: `new_surface/new_toplevel/new_popup`, `ping_timeout`, popup grabs.
  - Rich state structs:
    - Positioning: `wlr_xdg_positioner_rules`.
    - Toplevel: `current/pending`, scheduled configure, requested state.
    - Popup: scheduled/current/pending configure, seat/client grab links.
    - Surface: role, configure queue, current/pending state, `initialized/configured`.
  - Configure helpers (`set_size`, `set_activated`, `set_maximized`, etc.) all return configure serials.
  - Traversal/hit-test APIs (`surface_at`, `for_each_surface`, popup variants).
- **Dependencies**: Wayland core + xdg protocol enums, compositor/surface, seat/input grabs, geometry box utilities.
- **Integration role**: Primary window-management contract between compositor and Wayland clients.
- **Risks**:
  - Protocol violations if request_* events are not answered with configure sequences.
  - Configure serial/state desync around ack handling is a major correctness risk.
  - Popup grab/focus behavior errors can break input security/UX.
- **Study notes**:
  - Track state transitions: `requested -> scheduled -> acked/current`.
  - Validate ping timeout handling for hung clients.
  - Review role/resource inert-object semantics (`*_from_resource` and `try_from_*` helpers).

## `sources/graphics/wlroots/include/wlr/types/wlr_xdg_system_bell_v1.h`
- **Purpose**: xdg system bell protocol manager; surfaces bell/ring requests to compositor.
- **Important symbols/configuration**:
  - Events: `ring` (with `client` and optional `surface`), `destroy`.
  - `wlr_xdg_system_bell_v1_create(display, version)`.
- **Dependencies**: Wayland core, surface/client types.
- **Integration role**: Hook for compositor-level notification/sound policy from clients.
- **Risks**:
  - Unthrottled or untrusted bell events can be abused (spam/DoS-like UX impact).
- **Study notes**: Implement per-client rate limiting and policy filters if needed.

## `sources/graphics/wlroots/include/wlr/types/wlr_xdg_toplevel_icon_v1.h`
- **Purpose**: xdg toplevel icon manager with icon objects, buffer variants, and refcounting.
- **Important symbols/configuration**:
  - Manager tracks bound resources and preferred `sizes[]`.
  - `set_icon` event emits toplevel + optional icon; icon must be `ref`’d for post-callback use.
  - Icon struct stores optional name and list of buffers (`buffer`, `scale`), private `n_refs` and `immutable`.
  - APIs: create manager, set sizes, `ref/unref`.
- **Dependencies**: Wayland core, addon utility, `wlr_buffer`, xdg toplevel types.
- **Integration role**: Supplies compositor/clients with toplevel icon metadata/assets.
- **Risks**:
  - Refcount misuse can cause UAF or leaks.
  - Size preference changes need consistent propagation to clients.
- **Study notes**: Verify ownership rules around `set_icon` event and immutability enforcement.

## `sources/graphics/wlroots/include/wlr/types/wlr_xdg_toplevel_tag_v1.h`
- **Purpose**: Protocol manager for client-provided toplevel tag/description metadata.
- **Important symbols/configuration**:
  - Events: `set_tag`, `set_description`, `destroy`.
  - Event payloads: target `wlr_xdg_toplevel` + string pointer.
  - Create API accepts protocol version.
- **Dependencies**: Wayland core, xdg toplevel types.
- **Integration role**: Optional metadata channel for compositor UI/grouping/workflow features.
- **Risks**:
  - Strings are client-controlled; validate/sanitize before UI/logging use.
  - Lifetime/ownership of provided `const char *` should be treated as callback-scoped unless implementation docs guarantee more.
- **Study notes**: Check implementation for string storage semantics and update policy.


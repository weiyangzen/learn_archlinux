# Research: sources/graphics/wlroots/types/wlr_foreign_toplevel_management_v1.c

Source group: `group-022312-13da293c9e7b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/wlroots/types/wlr_ext_data_control_v1.c`
- **Purpose:** Implements `ext-data-control-v1` manager/device/source/offer objects for clipboard and primary-selection exchange between clients and compositor seats.
- **Important symbols/config:** `EXT_DATA_CONTROL_MANAGER_VERSION=1`; `data_control_source` lifecycle (`finalized`, `active_source`/`active_primary_source`); `control_handle_set_selection`; `create_offer`; `wlr_ext_data_control_device_v1_destroy`.
- **Dependencies:** Wayland resource APIs, wlroots `wlr_seat`, `wlr_data_source`, `wlr_primary_selection_source`, generated `ext-data-control-v1` protocol.
- **Integration role:** Bridges protocol requests to seat selection requests and sends seat selection changes back as protocol offers.
- **Risks:** Complex ownership transfer of MIME arrays; inert-resource patterns require strict NULL checks; potential double-destroy pitfalls avoided via `wl_resource_set_user_data(NULL)` but fragile if refactored.
- **Study notes:** Trace source state transitions (`offer` -> `set_selection` -> seat callbacks -> offer recreation) and verify serial usage (`wl_display_next_serial`).

## `sources/graphics/wlroots/types/wlr_ext_foreign_toplevel_list_v1.c`
- **Purpose:** Implements `ext-foreign-toplevel-list-v1` read-only listing of toplevel metadata (title/app_id/identifier) to clients.
- **Important symbols/config:** `FOREIGN_TOPLEVEL_LIST_V1_VERSION=1`; `update_string`; `wlr_ext_foreign_toplevel_handle_v1_update_state`; per-client handle resources.
- **Dependencies:** Wayland globals/resources, wlroots compositor/seat headers, `generate_token()` for stable identifiers, protocol stubs.
- **Integration role:** Exposes compositor-maintained toplevel objects to bound clients and propagates state updates/destroy notifications.
- **Risks:** Allocation failures silently skip some clients; identifier must exist (`assert`), so creation path robustness is critical.
- **Study notes:** Compare with legacy `foreign_toplevel_management_v1` to understand differences: list protocol is simpler and mostly one-way.

## `sources/graphics/wlroots/types/wlr_ext_image_copy_capture_v1.c`
- **Purpose:** Implements `ext-image-copy-capture-v1` sessions/frames for screen-copy style capture, including cursor session support.
- **Important symbols/config:** `IMAGE_COPY_CAPTURE_MANAGER_V1_VERSION=1`; frame API (`attach_buffer`, `damage_buffer`, `capture`); copy paths `copy_dmabuf`/`copy_shm`; session damage accumulation and constraints events.
- **Dependencies:** `pixman`, wlroots renderer/buffer/image-capture-source interfaces, seat/pointer resources, protocol stubs.
- **Integration role:** Mediates client capture requests to pluggable `wlr_ext_image_capture_source_v1` backends and reports readiness/failure/timestamps/damage.
- **Risks:** Many async listeners and inert-resource paths; failure reasons can degrade to generic unknown; TODOs indicate non-optimal copy behavior; likely bug in `cursor_session_update` (`prev.hotspot.y` assigned twice, `prev.hotspot.x` not updated).
- **Study notes:** Follow one full frame lifecycle (`create_frame` -> buffer attach -> `capture` -> backend `copy_frame` -> `ready`/`failed`) and verify damage semantics.

## `sources/graphics/wlroots/types/wlr_ext_workspace_v1.c`
- **Purpose:** Implements `ext-workspace-v1` manager/group/workspace objects with batched request commit and state broadcast.
- **Important symbols/config:** `EXT_WORKSPACE_V1_VERSION=1`; per-manager-resource request queue; request types (`ACTIVATE`, `DEACTIVATE`, `ASSIGN`, `REMOVE`, `CREATE_WORKSPACE`); idle `done` coalescing.
- **Dependencies:** Wayland event loop/listeners/resources, wlroots output integration, protocol stubs.
- **Integration role:** Acts as protocol frontend; compositor consumes queued requests via `events.commit` and drives workspace/group state via exported setters/destroy helpers.
- **Risks:** Request objects can outlive target handles until cleanup/nulling (`clear_requests_by`); many cross-linked resource lists require strict teardown ordering.
- **Study notes:** Key concept is per-client request batching on `commit`; inspect how `manager_schedule_done` avoids flooding clients.

## `sources/graphics/wlroots/types/wlr_fixes.c`
- **Purpose:** Minimal implementation of `wl_fixes` global (version-gated helper protocol).
- **Important symbols/config:** `FIXES_VERSION=1`; handlers only destroy resources/registry.
- **Dependencies:** Wayland core protocol interface `wl_fixes_interface`.
- **Integration role:** Exposes protocol presence and lifecycle; no extra behavior beyond object cleanup.
- **Risks:** Low; mainly lifecycle correctness.
- **Study notes:** Good reference for smallest wlroots global pattern.

## `sources/graphics/wlroots/types/wlr_foreign_toplevel_management_v1.c`
- **Purpose:** Implements unstable `zwlr_foreign_toplevel_management_v1` with bidirectional control requests and state/event broadcasts.
- **Important symbols/config:** `FOREIGN_TOPLEVEL_MANAGEMENT_V1_VERSION=3`; request events (`maximize/minimize/fullscreen/activate/close/set_rectangle`); state serialization; parent relationships; idle `done` batching.
- **Dependencies:** wlroots compositor/seat/output/surface APIs, protocol stubs.
- **Integration role:** Lets external clients observe and request control over compositor toplevels; compositor handles emitted request signals.
- **Risks:** Parent-child ordering complexity; version-dependent fields; large teardown logic to avoid dangling parent pointers.
- **Study notes:** Two-pass bind (create handles then send details) is key to parent-link correctness.

## `sources/graphics/wlroots/types/wlr_fractional_scale_v1.c`
- **Purpose:** Implements `wp_fractional_scale_manager_v1` and per-surface fractional-scale objects using addon storage.
- **Important symbols/config:** `FRACTIONAL_SCALE_VERSION=1`; dummy-addon path storing scale before protocol object exists; `double_to_v120`.
- **Dependencies:** wlroots surface/addon system, compositor types, protocol stubs.
- **Integration role:** Compositor calls `wlr_fractional_scale_v1_notify_scale`; protocol object receives `preferred_scale`.
- **Risks:** Duplicate object prevention depends on addon/resource state; precision and rounding behavior (`*120`) should match protocol expectations.
- **Study notes:** Understand addon-as-state-cache pattern used when protocol object creation order is client-driven.

## `sources/graphics/wlroots/types/wlr_gamma_control_v1.c`
- **Purpose:** Implements unstable gamma control manager/control objects to accept LUT ramps from clients and expose helpers to apply transforms.
- **Important symbols/config:** `GAMMA_CONTROL_MANAGER_V1_VERSION=1`; `set_gamma` FD read path; `fallback_gamma_size`; helpers `wlr_gamma_control_v1_get_color_transform` and `_apply`.
- **Dependencies:** wlroots output/color-transform APIs, Wayland resources, `fcntl`/`pread` FD handling.
- **Integration role:** Emits `events.set_gamma` when control changes or is destroyed; compositor applies transform to output state.
- **Risks:** FD handling and size validation are security-sensitive; immediate destroy on failures changes client behavior; one control per output enforcement is critical.
- **Study notes:** Review event contract: destroying control emits `set_gamma` with `control=NULL` semantics via event struct.

## `sources/graphics/wlroots/types/wlr_idle_inhibit_v1.c`
- **Purpose:** Implements idle-inhibit manager/inhibitor protocol (prevent idle behavior while surface exists).
- **Important symbols/config:** manager `create_inhibitor`; inhibitor tracks `surface_destroy`; `events.new_inhibitor` and per-inhibitor `events.destroy`.
- **Dependencies:** wlroots compositor surface types, Wayland globals/resources, protocol stubs.
- **Integration role:** Provides compositor-visible inhibitor objects tied to surfaces; compositor policy layer decides how to enforce inhibition.
- **Risks:** Assumes valid surface resource; inert-resource cleanup must stay consistent across surface and client destroy paths.
- **Study notes:** Simple object model; good baseline before reading keyboard-shortcuts inhibition variant.

## `sources/graphics/wlroots/types/wlr_idle_notify_v1.c`
- **Purpose:** Implements `ext-idle-notify-v1` idle notifications per seat with optional inhibitor obedience.
- **Important symbols/config:** `IDLE_NOTIFIER_VERSION=2`; notification timer logic; `obey_inhibitors`; APIs `set_inhibited` and `notify_activity`.
- **Dependencies:** wlroots seat types, Wayland event loop timers/resources, protocol stubs.
- **Integration role:** Compositor feeds activity/inhibition signals; clients receive `idled`/`resumed` events.
- **Risks:** Timer behavior differs for timeout=0 (immediate idle unless activity occurs); inhibition interaction can be subtle.
- **Study notes:** Distinguish `get_idle_notification` vs `get_input_idle_notification` (only first obeys inhibitors).

## `sources/graphics/wlroots/types/wlr_input_device.c`
- **Purpose:** Base init/finish helpers for generic wlroots input devices.
- **Important symbols/config:** `wlr_input_device_init`, `wlr_input_device_finish`; destroy signal lifecycle asserts.
- **Dependencies:** minimal libc + Wayland signal/list primitives via included interface header.
- **Integration role:** Shared foundation for keyboard/pointer/etc device types.
- **Risks:** Caller must guarantee listeners are removed before finish; name ownership is internal (`strdup`/`free`).
- **Study notes:** Tiny but foundational; many higher-level device types rely on these invariants.

## `sources/graphics/wlroots/types/wlr_input_method_v2.c`
- **Purpose:** Implements `input-method-unstable-v2` manager/input-method/popup-surface/keyboard-grab objects.
- **Important symbols/config:** pending/current state swap on `commit(serial)`; popup surface role; keyboard grab with keymap/repeat/modifier forwarding; serial-driven `send_done`.
- **Dependencies:** wlroots compositor/surface/seat/keyboard APIs, xkbcommon, Wayland resources/signals.
- **Integration role:** Connects IM client to seat text-input flow, popup rendering, and optional keyboard event path.
- **Risks:** Many ownership transitions (pending/current strings, popup lifetimes); serial mismatch drops pending state; keyboard keymap loop-prevention logic is subtle but crucial.
- **Study notes:** Track `active` vs `client_active`: popups map only after `send_done` sync point.

## `sources/graphics/wlroots/types/wlr_keyboard.c`
- **Purpose:** Core keyboard state engine: key tracking, xkb keymap/state, modifiers, LEDs, repeat info, and utility conversions.
- **Important symbols/config:** `wlr_keyboard_set_keymap`; `wlr_keyboard_notify_key/modifiers`; `keyboard_modifier_update`; shared-memory export of keymap string.
- **Dependencies:** xkbcommon, Linux input key codes, wlroots input interfaces/utils (`shm`, `time`, set helpers).
- **Integration role:** Provides canonical keyboard behavior used by physical keyboards, virtual keyboards, and keyboard groups.
- **Risks:** Keymap FD/shm lifecycle and xkb state consistency are sensitive; mismatch between raw modifiers and xkb-derived state can cause subtle bugs.
- **Study notes:** Understand difference between `keyboard_key_update` (pressed set bookkeeping) and `xkb_state_update_key` (layout/modifier semantics).

## `sources/graphics/wlroots/types/wlr_keyboard_group.c`
- **Purpose:** Aggregates multiple keyboards into one logical keyboard while deduplicating repeated keypress streams.
- **Important symbols/config:** group impl with LED fanout; `process_key` count tracking; enter/leave events for unique key ownership transitions.
- **Dependencies:** wlroots keyboard core, Wayland signals/lists, time helpers.
- **Integration role:** Lets compositor treat multiple physical keyboards as a synchronized logical input source.
- **Risks:** Dedup logic relies on correct press/release symmetry; refresh on add/remove can be tricky with already-held keys.
- **Study notes:** `refresh_state` is central: it synthesizes state transitions to keep group and compositor key state consistent.

## `sources/graphics/wlroots/types/wlr_keyboard_shortcuts_inhibit_v1.c`
- **Purpose:** Implements shortcuts inhibition protocol per surface+seat pair.
- **Important symbols/config:** uniqueness check for `(surface, seat)` inhibitor; activate/deactivate signaling helpers; destroy paths deactivate on referenced resource loss.
- **Dependencies:** wlroots compositor/seat types, Wayland globals/resources, protocol stubs.
- **Integration role:** Creates inhibitor objects; compositor focus/shortcut routing logic can consult and activate/deactivate them.
- **Risks:** Duplicate inhibitor race avoidance depends on list check; lifecycle of seat/surface destroy must not leak active inhibition.
- **Study notes:** Compare behavior with idle inhibit: this protocol has explicit active/inactive signaling, not just existence semantics.

## `sources/graphics/wlroots/types/wlr_layer_shell_v1.c`
- **Purpose:** Implements `wlr-layer-shell-unstable-v1` layer surfaces, including configure/ack state machine, popup parenting, and geometry hit-testing helpers.
- **Important symbols/config:** `LAYER_SHELL_VERSION=5`; surface role hooks (`client_commit`, `commit`, `destroy`); pending/current synced state; configure list and serial ack validation.
- **Dependencies:** wlroots compositor/output/xdg-shell APIs, Wayland core, protocol stubs.
- **Integration role:** Main protocol frontend for panels/OSD/desktop layers; compositor arranges created `wlr_layer_surface_v1` objects.
- **Risks:** Strict commit validation (size/anchor/exclusive edge) can reject client commits; role and configure sequencing correctness is critical.
- **Study notes:** Separate `client_commit` validation from `commit` state transitions when debugging protocol errors.

## `sources/graphics/wlroots/types/wlr_linux_dmabuf_v1.c`
- **Purpose:** Implements linux-dmabuf protocol: import params -> wl_buffer, feedback tables/tranches, per-surface feedback overrides.
- **Important symbols/config:** `LINUX_DMABUF_VERSION=5`; `wlr_linux_buffer_params_v1`; compiled feedback table (`format+modifier` entries); default vs surface feedback; import check callback.
- **Dependencies:** DRM (`xf86drm`, fourcc), wlroots renderer/buffer/compositor/output APIs, shared memory helpers, protocol stubs.
- **Integration role:** Central zero-copy buffer import/export compatibility layer between Wayland clients and compositor renderer/scanout capabilities.
- **Risks:** High complexity and attack surface: fd validation, plane bounds checks, modifier consistency, and feedback compilation correctness; protocol-version-dependent behavior must stay exact.
- **Study notes:** Study `params_create_common` validation pipeline and `feedback_compile` index mapping first; these are the highest-value correctness hotspots.


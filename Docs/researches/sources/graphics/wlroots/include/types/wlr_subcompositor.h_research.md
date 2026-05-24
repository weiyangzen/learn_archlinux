# Research: sources/graphics/wlroots/include/types/wlr_subcompositor.h

Source group: `group-022288-531fb7906f9c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/wlroots/include/types/wlr_buffer.h`
- **Purpose:** Internal helpers around `wlr_buffer` for wrapping raw read-only CPU data and DMA-BUFs, plus client-buffer creation/update utilities.
- **Important symbols/config:** `wlr_readonly_data_buffer`, `readonly_data_buffer_create/drop`; `wlr_dmabuf_buffer`, `dmabuf_buffer_create/drop`; `wlr_client_buffer_create`, `wlr_client_buffer_apply_damage`; `buffer_get_drm_format`.
- **Dependencies:** Public wlroots buffer types, DMA-BUF attributes, renderer/texture pipeline, Pixman damage regions, DRM format constants.
- **Integration role:** Bridges buffer ownership/lifetime semantics between producers (raw pointer or DMA-BUF) and consumers that only accept `wlr_buffer`; supports incremental updates for client-facing buffers.
- **Risks:** Lifetime races when dropping while locked; copy/dup fallback paths can be expensive; format/stride mismatches can cause rendering corruption; mutable-update path fails under multi-ref conditions.
- **Study notes:** Verify lock/refcount behavior in `*_drop()` implementations and whether `saved_data/saved` paths are hot in real compositors.

### `sources/graphics/wlroots/include/types/wlr_data_device.h`
- **Purpose:** Internal data-device/selection/drag-and-drop plumbing for Wayland seat clients.
- **Important symbols/config:** `DATA_DEVICE_ALL_ACTIONS`; `wlr_client_data_source`; `drag_icon_surface_role`; offer lifecycle (`data_offer_create/update_action/destroy`); selection dispatch (`seat_client_send_selection`).
- **Dependencies:** `wayland-server-core`, wlroots data device/seat abstractions, Wayland DnD action protocol constants.
- **Integration role:** Connects client resources to compositor-side `wlr_data_source`/`wlr_data_offer`, negotiates DnD action, and emits selection events per seat client.
- **Risks:** Finalization/order bugs (`finalized` flag); stale resources if seat client/device disappears mid-offer; action negotiation mismatches across protocol versions.
- **Study notes:** Check destruction paths and listener teardown for selection changes and client disconnect cases.

### `sources/graphics/wlroots/include/types/wlr_keyboard.h`
- **Purpose:** Internal keyboard state mutation helpers.
- **Important symbols/config:** `keyboard_key_update`, `keyboard_modifier_update`, `keyboard_led_update`.
- **Dependencies:** Public `wlr_keyboard` types/events and likely backend input state.
- **Integration role:** Centralizes key state, modifier recalculation, and LED sync operations after input events.
- **Risks:** Incorrect modifier/LED synchronization can desync client-visible state; ordering between key and modifier updates matters.
- **Study notes:** Confirm event sequencing expectations in callers and whether updates emit signals immediately or batch.

### `sources/graphics/wlroots/include/types/wlr_output.h`
- **Purpose:** Internal output-state/commit/render helpers for display pipeline and cursor composition.
- **Important symbols/config:** Pending-state queries (`output_pending_*`), format selection (`output_pick_format`), buffer provisioning (`output_ensure_buffer`), cursor texture setup (`output_cursor_set_texture`), commit lifecycle (`output_prepare_commit/apply/send_commit_event`), source/destination box extractors.
- **Dependencies:** wlroots output state, DRM format sets, textures, transforms, syncobj timeline sync primitives.
- **Integration role:** Implements key pre-commit decision logic and execution paths for output updates, including cursor and color transform handling.
- **Risks:** Commit ordering mistakes can break atomic output updates; format negotiation failures may force fallbacks; sync timeline misuse can cause stalls/tearing.
- **Study notes:** Trace call graph around prepare/apply/send to verify invariants and rollback/error handling.

### `sources/graphics/wlroots/include/types/wlr_region.h`
- **Purpose:** Internal constructor for Wayland region resources.
- **Important symbols/config:** `region_create(client, version, id)`.
- **Dependencies:** Wayland `wl_client`/`wl_resource` and protocol versioning.
- **Integration role:** Binds protocol object creation for region interfaces used by surface state APIs.
- **Risks:** Version/id validation and resource lifetime handling are critical; malformed client requests can leak/invalid-state if unchecked.
- **Study notes:** Inspect implementation for protocol error paths and region operation hooks.

### `sources/graphics/wlroots/include/types/wlr_scene.h`
- **Purpose:** Internal scene graph utility helpers.
- **Important symbols/config:** `scene_node_get_root`, `scene_node_get_size`, `scene_surface_set_clip`.
- **Dependencies:** wlroots scene/node/surface types and geometry boxes.
- **Integration role:** Convenience helpers for traversing scene graph, sizing nodes, and applying clipping to scene surfaces.
- **Risks:** Ambiguous size semantics for non-surface nodes; clip lifetime/mutability expectations may cause subtle rendering bugs.
- **Study notes:** Check how size is derived per node type and whether clipping is copied or referenced.

### `sources/graphics/wlroots/include/types/wlr_seat.h`
- **Purpose:** Internal seat device resource creation/destruction and default grab interfaces.
- **Important symbols/config:** `default_*_grab_impl` for pointer/keyboard/touch; `seat_client_create_*`, `seat_client_create_inert_*`, `seat_client_destroy_*`; raw leave send helpers.
- **Dependencies:** Wayland server core, wlroots seat/surface input abstractions.
- **Integration role:** Manages per-client capability objects and low-level event dispatch mechanics for seat devices.
- **Risks:** Incorrect inert-vs-active object behavior can expose capability/state bugs; destroy ordering mistakes may cause use-after-free in leave/event paths.
- **Study notes:** Review how “raw leave” differs from higher-level leave APIs and where protocol-version gates are applied.

### `sources/graphics/wlroots/include/types/wlr_subcompositor.h`
- **Purpose:** Internal subsurface state transition helpers.
- **Important symbols/config:** `subsurface_consider_map`, `subsurface_handle_parent_commit`.
- **Dependencies:** wlroots subcompositor/subsurface and parent surface commit flow.
- **Integration role:** Coordinates subsurface mapping and synchronization with parent commit lifecycle.
- **Risks:** Parent-child commit ordering is error-prone; map/unmap race conditions can produce flicker or stale damage.
- **Study notes:** Validate handling of synchronized vs desynchronized subsurface modes in implementation.

### `sources/graphics/wlroots/include/types/wlr_tablet_v2.h`
- **Purpose:** Internal tablet-v2 protocol state model and resource management across seats/clients/tools/pads/tablets.
- **Important symbols/config:** Core structs (`wlr_tablet_seat_v2`, `wlr_tablet_seat_client_v2`, per-device client structs); create/get helpers (`get_or_create_tablet_seat`, `add_*_client`); destroy/from-resource helpers.
- **Dependencies:** `tablet-v2-protocol.h`, Wayland server lists/resources/events, wlroots seat/tablet manager abstractions.
- **Integration role:** Maintains many-to-many mapping between compositor tablet objects and per-client protocol resources, including frame scheduling (`frame_source`).
- **Risks:** Complex linked-list ownership and listener teardown; dynamic arrays for pad groups/rings/strips need strict lifetime control; cross-links between seat/client/device are high UAF risk.
- **Study notes:** Audit all destroy functions for symmetric unlink/free patterns and event-source cancellation.

### `sources/graphics/wlroots/include/types/wlr_xdg_shell.h`
- **Purpose:** Internal xdg-shell object lifecycle and configure/ack handling for surfaces, popups, toplevels, and positioners.
- **Important symbols/config:** `create/destroy_xdg_surface`; role setters; `create_xdg_positioner`; popup lifecycle + configure/ack handlers; toplevel lifecycle + configure/ack handlers.
- **Dependencies:** Wayland server core, `xdg-shell-protocol.h`, wlroots xdg-shell/public surface abstractions.
- **Integration role:** Implements protocol object creation, role enforcement, and configure serial/state negotiation between compositor and clients.
- **Risks:** Role assignment violations and bad configure/ack bookkeeping can break protocol compliance; popup parent/positioner validity and reset flows are common bug sources.
- **Study notes:** Verify serial tracking and pending/current state transitions, especially around reset and client commit handlers.


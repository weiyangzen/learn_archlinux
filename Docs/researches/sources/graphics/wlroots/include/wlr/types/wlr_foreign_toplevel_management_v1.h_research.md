# Research: sources/graphics/wlroots/include/wlr/types/wlr_foreign_toplevel_management_v1.h

Source group: `group-022294-80ff9638d955`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## sources/graphics/wlroots/include/wlr/types/wlr_alpha_modifier_v1.h
- **Purpose:** Exposes `wp_alpha_modifier_v1`-style surface alpha multiplier state to compositors.
- **Important symbols/config:** `wlr_alpha_modifier_surface_v1_state.multiplier` (`0..1`), manager struct `wlr_alpha_modifier_v1`, `wlr_alpha_modifier_v1_create()`, `wlr_alpha_modifier_v1_get_surface_state()`.
- **Dependencies:** `wayland-server-core.h`, `wlr_surface` forward declaration.
- **Integration role:** Optional protocol manager; compositor reads per-surface committed alpha metadata during composition.
- **Risks & study notes:** Unstable API gate (`WLR_USE_UNSTABLE`); validate clamping/default semantics in implementation when state is missing.

## sources/graphics/wlroots/include/wlr/types/wlr_buffer.h
- **Purpose:** Core cross-subsystem buffer abstraction (lifetime, lock/unlock, dma-buf/shm/data-ptr access).
- **Important symbols/config:** `wlr_buffer`, `wlr_buffer_impl` capability bits (`DATA_PTR`, `DMABUF`, `SHM`), `wlr_buffer_lock/unlock/drop`, `wlr_buffer_begin/end_data_ptr_access`, `wlr_client_buffer`, `wlr_single_pixel_buffer_v1`.
- **Dependencies:** Pixman, Wayland server core, `wlr/render/dmabuf.h`, addon infra.
- **Integration role:** Shared contract between clients, renderer, scene, output, screencopy/export paths.
- **Risks & study notes:** Lifetime misuse is high-risk (drop vs unlock symmetry); data pointer access is scoped and must always be ended; capability checks are mandatory before backend-specific paths.

## sources/graphics/wlroots/include/wlr/types/wlr_color_management_v1.h
- **Purpose:** Color-management protocol manager and helpers for image descriptions, primaries/transfer functions/intents.
- **Important symbols/config:** `wlr_image_description_v1_data`, feature/options structs, `wlr_color_manager_v1_create`, conversion helpers to/from wlroots enums, renderer capability list builders.
- **Dependencies:** Wayland protocol enums (`color-management-v1`), `wlr/render/color.h`, renderer/surface.
- **Integration role:** Negotiates color metadata between clients and compositor/output pipeline.
- **Risks & study notes:** Unstable; conversion functions may abort on unsupported mappings; ensure protocol-supported lists align with renderer-supported lists.

## sources/graphics/wlroots/include/wlr/types/wlr_color_representation_v1.h
- **Purpose:** Protocol for per-surface color representation fields (alpha mode, coefficients/range/chroma location).
- **Important symbols/config:** manager/options structs, `wlr_color_representation_v1_surface_state`, `*_to_wlr` conversion helpers.
- **Dependencies:** `color-representation-v1` enums, `wlr/render/color.h`, renderer/surface.
- **Integration role:** Lets compositor translate client color encoding hints into internal output/render settings.
- **Risks & study notes:** Unset fields encoded as zero; callers must treat zero as “unspecified”, not a valid enum value.

## sources/graphics/wlroots/include/wlr/types/wlr_compositor.h
- **Purpose:** Fundamental wl_surface/wl_compositor implementation API including commit pipeline, roles, mapping, damage, and synced state helpers.
- **Important symbols/config:** `wlr_surface`, `wlr_surface_state`, `wlr_surface_role`, commit/map/unmap events, role setters, pending/cached commit lock APIs, `wlr_surface_synced*`, `wlr_compositor_create/set_renderer`.
- **Dependencies:** Pixman, Wayland core, addon/box utils, buffer/texture/output types.
- **Integration role:** Central coordination point for all higher-level shell protocols and rendering scene setup.
- **Risks & study notes:** Large state machine (pending/current/cached/locks) is error-prone; role/object lifecycle correctness is critical to avoid protocol violations and stale mapped state.

## sources/graphics/wlroots/include/wlr/types/wlr_content_type_v1.h
- **Purpose:** Implements content-type protocol manager and per-surface content-type query.
- **Important symbols/config:** `wlr_content_type_manager_v1_create`, `wlr_surface_get_content_type_v1`.
- **Dependencies:** `content-type-v1` enums, Wayland core, surface.
- **Integration role:** Provides hints (e.g., photo/video/text) that compositors can use for policy/render tuning.
- **Risks & study notes:** Manager context is required in query API; check behavior when surface has no content-type object.

## sources/graphics/wlroots/include/wlr/types/wlr_cursor.h
- **Purpose:** High-level cursor aggregation/motion/mapping helper across devices and output layout.
- **Important symbols/config:** `wlr_cursor`, motion/button/touch/tablet event fan-out, warp/move APIs, image setters (`set_buffer`, `set_surface`, `set_xcursor`), device/output mapping functions.
- **Dependencies:** Wayland core, `wlr_output_layout`, input device/surface/xcursor manager.
- **Integration role:** Converts backend device events into compositor-global cursor coordinates and cursor image updates.
- **Risks & study notes:** Compositor must rebroadcast to seat and enforce focus policy; constraints/mapping interactions can cause surprising motion if not consistently configured.

## sources/graphics/wlroots/include/wlr/types/wlr_cursor_shape_v1.h
- **Purpose:** Cursor shape protocol manager for symbolic cursor-shape requests.
- **Important symbols/config:** manager events (`request_set_shape`), device-type enum, `wlr_cursor_shape_v1_name()` helper.
- **Dependencies:** `cursor-shape-v1` enums, seat client/tablet tool types.
- **Integration role:** Alternative to custom cursor surface; compositor maps shape enum to theme cursor.
- **Risks & study notes:** Must validate serial/device context like regular set-cursor requests.

## sources/graphics/wlroots/include/wlr/types/wlr_damage_ring.h
- **Purpose:** Tracks incremental repaint damage across rotating buffers.
- **Important symbols/config:** `wlr_damage_ring`, per-buffer damage entries, `add*` APIs, `rotate_buffer`.
- **Dependencies:** Pixman regions, Wayland listeners, `wlr_buffer`.
- **Integration role:** Used by scene/output paths to compute redraw regions efficiently.
- **Risks & study notes:** On render/submit failure callers should damage whole ring; otherwise stale content artifacts are likely.

## sources/graphics/wlroots/include/wlr/types/wlr_data_control_v1.h
- **Purpose:** Legacy data-control manager/device for clipboard/primary selection control.
- **Important symbols/config:** manager/device structs and events, create/destroy functions.
- **Dependencies:** Wayland core, `wlr_seat`.
- **Integration role:** Clipboard managers interacting with seat selection state.
- **Risks & study notes:** Explicitly deprecated in favor of `ext-data-control-v1`; plan migration paths.

## sources/graphics/wlroots/include/wlr/types/wlr_data_device.h
- **Purpose:** Core data-device and drag-and-drop infrastructure.
- **Important symbols/config:** `wlr_data_source`/impl callbacks, `wlr_data_offer`, `wlr_drag`/`wlr_drag_icon`, seat selection and drag start APIs.
- **Dependencies:** Wayland data-device protocol types, seat/surface/input abstractions.
- **Integration role:** Powers copy/paste and DnD semantics for seat clients.
- **Risks & study notes:** Serial validation and grab type correctness matter; lifecycle has many destroy listeners (source/seat/focus/icon) that must remain consistent.

## sources/graphics/wlroots/include/wlr/types/wlr_drm.h
- **Purpose:** Legacy Mesa `wl_drm` protocol stub and DRM-backed buffer wrapper.
- **Important symbols/config:** `wlr_drm_buffer`, `wlr_drm_create`, `wlr_drm_buffer_try_from_resource`.
- **Dependencies:** Wayland protocol, DRM format set, generic buffer.
- **Integration role:** Compatibility shim for older clients while modern path is linux-dmabuf.
- **Risks & study notes:** Deprecated; do not build new features on this interface.

## sources/graphics/wlroots/include/wlr/types/wlr_drm_lease_v1.h
- **Purpose:** DRM leasing protocol manager/device/request/lease APIs (e.g., VR direct control).
- **Important symbols/config:** manager request signal, offer/withdraw output, request grant/reject, lease revoke.
- **Dependencies:** Wayland core, backend/output abstractions.
- **Integration role:** Temporarily transfers connectors/resources to privileged clients.
- **Risks & study notes:** Granting invalid/conflicting requests can fail; leased outputs are destroyed and later re-announced, so compositor must handle output churn.

## sources/graphics/wlroots/include/wlr/types/wlr_export_dmabuf_v1.h
- **Purpose:** Export output frames as dma-buf to clients.
- **Important symbols/config:** manager/frame structs with output commit/destroy listeners; create API.
- **Dependencies:** Wayland core, dma-buf attributes, output/buffer types.
- **Integration role:** Capture/recording pipeline for consumers that can import dma-buf.
- **Risks & study notes:** Cursor locking and frame lifecycle must be handled carefully to avoid stale/corrupt exports.

## sources/graphics/wlroots/include/wlr/types/wlr_ext_background_effect_v1.h
- **Purpose:** Ext protocol for surface background effects (currently blur region state).
- **Important symbols/config:** `wlr_ext_background_effect_surface_v1_state.blur_region`, manager capabilities bitmask, state getter.
- **Dependencies:** Pixman region, protocol enums, surface.
- **Integration role:** Supplies compositor effect metadata per surface.
- **Risks & study notes:** Capabilities negotiation determines what clients may request; ensure region lifetime/copy semantics are respected.

## sources/graphics/wlroots/include/wlr/types/wlr_ext_data_control_v1.h
- **Purpose:** New data-control manager replacing legacy `wlr_data_control_v1`.
- **Important symbols/config:** manager/device structs/events; versioned create API; device destroy API.
- **Dependencies:** Wayland core, seat.
- **Integration role:** Clipboard manager protocol endpoint for modern clients.
- **Risks & study notes:** Similar lifecycle complexity as legacy manager but preferred going forward.

## sources/graphics/wlroots/include/wlr/types/wlr_ext_foreign_toplevel_list_v1.h
- **Purpose:** Read-only foreign toplevel listing protocol (publish title/app-id/identifier).
- **Important symbols/config:** list manager, handle create/update/destroy, handle state struct, resource lookup.
- **Dependencies:** Wayland core.
- **Integration role:** Taskbar/switcher-like clients observe toplevel set.
- **Risks & study notes:** Identifier/title/app-id string ownership and update ordering need care for client consistency.

## sources/graphics/wlroots/include/wlr/types/wlr_ext_image_capture_source_v1.h
- **Purpose:** Defines reusable capture source abstraction (output/toplevel/scene-node backed).
- **Important symbols/config:** `wlr_ext_image_capture_source_v1` constraints/frame events, cursor subtype, output and foreign-toplevel source managers, accept request API, scene-node source factory.
- **Dependencies:** Pixman, drm format sets, allocator/renderer/scene/output.
- **Integration role:** Producer side for new copy-capture protocols.
- **Risks & study notes:** Constraints updates (size/formats/device) are dynamic; clients must re-negotiate buffers when signaled.

## sources/graphics/wlroots/include/wlr/types/wlr_ext_image_copy_capture_v1.h
- **Purpose:** New capture session/frame protocol consuming image capture sources.
- **Important symbols/config:** manager/session/frame structs, frame ready/fail/copy APIs.
- **Dependencies:** Wayland protocol + enums, Pixman, renderer, generic buffers.
- **Integration role:** Replacement for deprecated screencopy; copy into client-provided buffers with explicit status.
- **Risks & study notes:** Frame object is destroyed on ready/fail; double-use bugs are easy if caller retains stale pointers.

## sources/graphics/wlroots/include/wlr/types/wlr_ext_workspace_v1.h
- **Purpose:** Workspace/group management protocol with client request batching and compositor commit event.
- **Important symbols/config:** request types union, manager/group/workspace structs, create/destroy/update helpers (name, coords, active/urgent/hidden, assignment).
- **Dependencies:** Wayland core, workspace protocol enums, output.
- **Integration role:** External workspace-aware shells/panels synchronize state with compositor.
- **Risks & study notes:** Requests can reference destroyed objects (`NULL` fields); handlers must null-check and validate before applying.

## sources/graphics/wlroots/include/wlr/types/wlr_fixes.h
- **Purpose:** Manager for `wlr_fixes` protocol extension.
- **Important symbols/config:** `wlr_fixes` struct with destroy signal, `wlr_fixes_create`.
- **Dependencies:** Wayland core.
- **Integration role:** Optional protocol compatibility/feature bucket.
- **Risks & study notes:** Header is minimal; behavior needs implementation/source review for exact semantics.

## sources/graphics/wlroots/include/wlr/types/wlr_foreign_toplevel_management_v1.h
- **Purpose:** Full foreign toplevel management protocol (state publication + client requests).
- **Important symbols/config:** manager/handle structs, request signals (`maximize/minimize/activate/fullscreen/close/set_rectangle`), state flags, parent/output association APIs.
- **Dependencies:** Wayland core, output/seat/surface.
- **Integration role:** Drives taskbars/window switchers and external controllers.
- **Risks & study notes:** Parent-child destruction ordering has explicit caveat; compositor must avoid dangling parent semantics for remaining handles.

## sources/graphics/wlroots/include/wlr/types/wlr_fractional_scale_v1.h
- **Purpose:** Fractional scale protocol manager and per-surface scale notifier.
- **Important symbols/config:** `wlr_fractional_scale_v1_notify_scale`, manager create function.
- **Dependencies:** Wayland core, surface.
- **Integration role:** Communicates non-integer preferred scaling to clients.
- **Risks & study notes:** Compositor should keep this consistent with output/layout scale decisions to avoid blurry rendering.

## sources/graphics/wlroots/include/wlr/types/wlr_gamma_control_v1.h
- **Purpose:** Gamma LUT control protocol manager and control objects per output.
- **Important symbols/config:** manager `set_gamma` event, `fallback_gamma_size`, control lookup/apply helpers, color-transform getter, failure sender.
- **Dependencies:** Wayland core, output/output_state, color transform type.
- **Integration role:** Color calibration pipeline integration with output commit path.
- **Risks & study notes:** Unlike most headers here, no `WLR_USE_UNSTABLE` guard; fallback path requires compositor/renderer support and must be validated per output.

## sources/graphics/wlroots/include/wlr/types/wlr_idle_inhibit_v1.h
- **Purpose:** Idle-inhibit protocol manager/inhibitor tracking per surface.
- **Important symbols/config:** manager `new_inhibitor` signal, inhibitor surface/resource lifecycle.
- **Dependencies:** Wayland core, surface.
- **Integration role:** Lets clients prevent idle actions while visible/focused per compositor policy.
- **Risks & study notes:** Policy decision is compositor-side; inhibitors should only affect relevant visible outputs/surfaces.

## sources/graphics/wlroots/include/wlr/types/wlr_idle_notify_v1.h
- **Purpose:** `ext-idle-notify-v1` global plus activity/inhibition notifications.
- **Important symbols/config:** notifier internal `inhibited` state, notification list, `set_inhibited`, `notify_activity`.
- **Dependencies:** Wayland core, seat.
- **Integration role:** Bridges compositor idle logic and client idle-notify subscriptions.
- **Risks & study notes:** Must feed real input activity events; stale inhibition toggles will break lock/power UX.

## sources/graphics/wlroots/include/wlr/types/wlr_input_device.h
- **Purpose:** Base input device abstraction and device-type enum.
- **Important symbols/config:** `wlr_input_device`, types (`keyboard/pointer/touch/tablet/pad/switch`), `wlr_button_state`.
- **Dependencies:** Wayland core.
- **Integration role:** Shared base embedded by all concrete input device structs.
- **Risks & study notes:** Type assertions in `*_from_input_device()` APIs rely on correct device type tagging.

## sources/graphics/wlroots/include/wlr/types/wlr_input_method_v2.h
- **Purpose:** Input method (IME) protocol manager, input-method objects, popup surfaces, keyboard grab bridge.
- **Important symbols/config:** pending/current IME state structs, activate/deactivate/surrounding/content/done senders, popup lookup, keyboard-grab send/set/destroy APIs.
- **Dependencies:** Wayland core, seat, compositor box/surface/keyboard types.
- **Integration role:** IME server side for text input systems.
- **Risks & study notes:** Dual state (`active` vs `client_active`) and serial commit handling are critical; popup/keyboard-grab lifetimes are linked to seat client.

## sources/graphics/wlroots/include/wlr/types/wlr_keyboard.h
- **Purpose:** Keyboard device abstraction with XKB integration, key/modifier state, repeat and LED control.
- **Important symbols/config:** modifier/LED enums, `wlr_keyboard`, key/modifier/keymap events, `wlr_keyboard_set_keymap`, `wlr_keyboard_set_repeat_info`, keysym->pointer helpers.
- **Dependencies:** input device base, Wayland protocol key enums, `xkbcommon`.
- **Integration role:** Source of keyboard events/state for seats and bindings.
- **Risks & study notes:** `key` signal is emitted before state update; handlers must respect ordering when interpreting modifiers.

## sources/graphics/wlroots/include/wlr/types/wlr_keyboard_group.h
- **Purpose:** Aggregate multiple physical keyboards into one logical keyboard state.
- **Important symbols/config:** `wlr_keyboard_group`, add/remove APIs, `enter`/`leave` signals with pressed-key arrays.
- **Dependencies:** Wayland core, `wlr_keyboard`.
- **Integration role:** Multi-keyboard setups with unified modifier/key tracking.
- **Risks & study notes:** Enter/leave key arrays are for internal state sync, not user-facing binding triggers.

## sources/graphics/wlroots/include/wlr/types/wlr_keyboard_shortcuts_inhibit_v1.h
- **Purpose:** Protocol for clients requesting compositor shortcut inhibition.
- **Important symbols/config:** manager/inhibitor structs, activate/deactivate functions, inhibitor `active` flag.
- **Dependencies:** Wayland core, seat/surface.
- **Integration role:** Needed for remote desktop/VM clients that need raw shortcuts.
- **Risks & study notes:** Activation is explicit compositor policy; failure to send `active` means client must assume not honored.

## sources/graphics/wlroots/include/wlr/types/wlr_layer_shell_v1.h
- **Purpose:** Layer-shell protocol server (panels/background/overlays) and layer-surface role state.
- **Important symbols/config:** manager `new_surface`, layer-surface state fields, configure queue/serials, surface traversal/hit-test helpers, exclusive-edge helper.
- **Dependencies:** compositor surface APIs, edges util, unstable layer-shell protocol header.
- **Integration role:** Core shell protocol for bars/notifications/OSD surfaces.
- **Risks & study notes:** Initial configure/map handshake is strict; incorrect configure sizing/serial handling causes unmapped/stuck clients.

## sources/graphics/wlroots/include/wlr/types/wlr_linux_dmabuf_v1.h
- **Purpose:** linux-dmabuf protocol server, dma-buf-backed wl_buffer wrapper, and feedback/tranche management.
- **Important symbols/config:** `wlr_dmabuf_v1_buffer`, feedback structs, create/create_with_renderer, per-surface feedback setter, optional dmabuf check callback, feedback init options.
- **Dependencies:** Wayland core, buffer, dmabuf attributes, DRM format sets, renderer/output.
- **Integration role:** Primary zero-copy buffer import/export path for modern Wayland clients.
- **Risks & study notes:** Device/format feedback correctness directly affects import success/perf; callback-based custom validation can reject otherwise renderable buffers.

## sources/graphics/wlroots/include/wlr/types/wlr_linux_drm_syncobj_v1.h
- **Purpose:** Explicit sync protocol support for surface acquire/release timeline points.
- **Important symbols/config:** per-surface state (`acquire_timeline/point`, release fields), manager create with DRM FD, helpers to register/signal release points.
- **Dependencies:** Wayland core, addon infra, buffer/surface, DRM syncobj timeline/merger types.
- **Integration role:** Synchronization glue between client fences and compositor/backend pipeline.
- **Risks & study notes:** Requires end-to-end explicit sync support; incorrect release signaling can cause GPU hazards or client stalls.

## sources/graphics/wlroots/include/wlr/types/wlr_output.h
- **Purpose:** Central output abstraction/state machine (modes, commit/test, rendering, presentation, color, timelines, cursors, layers).
- **Important symbols/config:** `wlr_output`, `wlr_output_state` fields/bitmask, commit/test APIs, state setters, render-pass entry, present events, direct-scanout/software-cursor locks, image description and color encoding/range controls.
- **Dependencies:** Pixman, Wayland protocol, renderer/swapchain/buffer/color/addon/box infra.
- **Integration role:** Final compositor->backend submission interface and output lifecycle/event source.
- **Risks & study notes:** Atomic state correctness is critical; timeline/color fields introduce advanced constraints (e.g., buffer required with wait/signal points).

## sources/graphics/wlroots/include/wlr/types/wlr_output_layer.h
- **Purpose:** Overlay/plane-style output layers API for backend offload.
- **Important symbols/config:** `wlr_output_layer`, `wlr_output_layer_state.accepted`, feedback event with target device/formats, create/destroy.
- **Dependencies:** output, drm format set, addon/box.
- **Integration role:** Enables composition splitting between primary buffer and hardware layers.
- **Risks & study notes:** Caller must include all layer states every test/commit and fallback-render rejected layers.

## sources/graphics/wlroots/include/wlr/types/wlr_output_layout.h
- **Purpose:** 2D arrangement helper for outputs and coordinate conversions.
- **Important symbols/config:** add/add_auto/remove/get/output_at/closest_point/get_box/adjacent/farthest APIs; `wlr_output_layout_output`.
- **Dependencies:** Wayland util lists, output/addon types.
- **Integration role:** Shared geometry backbone for cursor mapping, window placement, and scene output positioning.
- **Risks & study notes:** Auto-configured outputs move dynamically; consumers must handle `change` events rather than caching stale coordinates.

## sources/graphics/wlroots/include/wlr/types/wlr_output_management_v1.h
- **Purpose:** Output-management protocol for clients proposing/test/apply output configurations.
- **Important symbols/config:** manager `apply`/`test` events, configuration/head structs, serialize/feedback APIs, head-state apply helper, backend state builder.
- **Dependencies:** Wayland core, output API.
- **Integration role:** External display settings clients interact with compositor-managed output state.
- **Risks & study notes:** Ownership transfer of configuration objects is explicit; compositor must always send succeeded/failed feedback for client-originated configs.

## sources/graphics/wlroots/include/wlr/types/wlr_output_power_management_v1.h
- **Purpose:** Output power management protocol objects and set-mode event path.
- **Important symbols/config:** manager `set_mode` event, per-output power objects, mode event enum from unstable protocol.
- **Dependencies:** Wayland core, output-power protocol header.
- **Integration role:** Clients request DPMS-like output on/off mode transitions.
- **Risks & study notes:** No `WLR_USE_UNSTABLE` guard in this header; still protocol-specific and compositor must validate requested modes against policy.

## sources/graphics/wlroots/include/wlr/types/wlr_output_swapchain_manager.h
- **Purpose:** Helper to pre-allocate/reallocate swapchains for multi-output mode-setting commits.
- **Important symbols/config:** init/prepare/get_swapchain/apply/finish workflow; internal pending output array.
- **Dependencies:** Wayland core, backend/output/swapchain types.
- **Integration role:** Simplifies staged mode-set retries and final apply after successful `wlr_backend_commit()`.
- **Risks & study notes:** Must call `finish()` in both success/failure paths to avoid leaked pending swapchain state.

## sources/graphics/wlroots/include/wlr/types/wlr_pointer.h
- **Purpose:** Pointer device abstraction and pointer/gesture event structs.
- **Important symbols/config:** `wlr_pointer`, event signals and event payload structs, axis discrete step constant, `wlr_pointer_from_input_device`.
- **Dependencies:** Wayland core/protocol, input device base.
- **Integration role:** Backend pointer input source consumed by cursor/seat layers.
- **Risks & study notes:** Keep button array/count coherent; gesture events include per-event fingers and cancellation flags that higher layers should preserve.

## sources/graphics/wlroots/include/wlr/types/wlr_pointer_constraints_v1.h
- **Purpose:** Locked/confined pointer protocol state attached to surface+seat pairs.
- **Important symbols/config:** constraint type/state enums, constraint struct with current/pending region/hint, activation/deactivation helpers, lookup by surface+seat.
- **Dependencies:** pointer-constraints protocol enums, pixman, compositor synced state, seat.
- **Integration role:** Pointer confinement/locking policy in compositor focus paths.
- **Risks & study notes:** Deactivation may destroy constraint; callers should not continue using object afterward.

## sources/graphics/wlroots/include/wlr/types/wlr_pointer_gestures_v1.h
- **Purpose:** Server-side sender for pointer gestures protocol (swipe/pinch/hold).
- **Important symbols/config:** manager create and per-gesture begin/update/end send functions.
- **Dependencies:** Wayland core, seat.
- **Integration role:** Converts compositor pointer gesture state into client protocol events.
- **Risks & study notes:** Gesture sequencing integrity (begin->updates->end) is compositor responsibility.

## sources/graphics/wlroots/include/wlr/types/wlr_pointer_warp_v1.h
- **Purpose:** Protocol manager for client warp requests.
- **Important symbols/config:** manager `warp` event and event payload (`surface`, `seat_client`, coords, serial).
- **Dependencies:** Wayland core, seat/surface types.
- **Integration role:** Lets trusted clients request pointer warp; compositor decides policy/enforcement.
- **Risks & study notes:** Security-sensitive; serial and focus checks should be strict.

## sources/graphics/wlroots/include/wlr/types/wlr_presentation_time.h
- **Purpose:** Presentation-time protocol integration and feedback lifecycle helpers.
- **Important symbols/config:** `wlr_presentation`, `wlr_presentation_feedback`, sampled/textured/scanned-out helpers, conversion from `wlr_output_event_present`.
- **Dependencies:** Wayland core, output present events, surface/backend.
- **Integration role:** Accurate frame-present timestamps/flags for clients.
- **Risks & study notes:** Feedback objects require explicit destroy; missed present/failure handling can leak or misreport timing.

## sources/graphics/wlroots/include/wlr/types/wlr_primary_selection.h
- **Purpose:** Core primary-selection source abstraction and seat set/request APIs.
- **Important symbols/config:** source impl (`send`/`destroy`), source init/send/destroy, `wlr_seat_request_set_primary_selection`, `wlr_seat_set_primary_selection`.
- **Dependencies:** Wayland core, seat.
- **Integration role:** Clipboard-like middle-click selection path separate from regular data-device selection.
- **Risks & study notes:** Serial validation semantics mirror regular selection; source lifecycle must be single-owner.

## sources/graphics/wlroots/include/wlr/types/wlr_primary_selection_v1.h
- **Purpose:** Protocol device manager for primary-selection v1 clients.
- **Important symbols/config:** manager/device structs tracking seat/resources/offers; manager create API.
- **Dependencies:** Wayland core, seat.
- **Integration role:** Exposes primary selection state to clients per seat focus.
- **Risks & study notes:** Focus-change and selection-change listeners drive offers; stale offer cleanup is important.

## sources/graphics/wlroots/include/wlr/types/wlr_relative_pointer_v1.h
- **Purpose:** Relative pointer protocol manager/object and send API.
- **Important symbols/config:** manager with `new_relative_pointer`, `send_relative_motion()` (microsecond timestamp), resource lookup.
- **Dependencies:** Wayland core, seat.
- **Integration role:** Delivers unbounded relative motion to focused clients (e.g., FPS apps).
- **Risks & study notes:** Timestamp unit differs from wl_pointer (usec vs msec); mixing units is a common bug.

## sources/graphics/wlroots/include/wlr/types/wlr_scene.h
- **Purpose:** Declarative scene-graph composition API spanning nodes, buffers, surfaces, outputs, rendering, damage, and helpers for layer/xdg/subsurface trees.
- **Important symbols/config:** node/tree/buffer/rect/output structs, extensive mutators (`set_buffer`, crop/scale/transform/opacity/filter), output commit/build-state, dmabuf/gamma/color-manager integration setters.
- **Dependencies:** Pixman, renderer, damage ring, linux-dmabuf, output/output-layout, many shell/input surface types.
- **Integration role:** High-level compositor rendering framework built atop `wlr_output` and `wlr_surface`.
- **Risks & study notes:** Very broad API surface; correctness hinges on damage tracking, buffer lifetimes, and output-specific state options (color transform, swapchain, timelines).

## sources/graphics/wlroots/include/wlr/types/wlr_screencopy_v1.h
- **Purpose:** Legacy screencopy protocol manager/frame structures.
- **Important symbols/config:** manager/frame structs with format/box/cursor/damage options and output listeners; create API.
- **Dependencies:** Wayland core, buffer, box/output types.
- **Integration role:** Older screen capture path.
- **Risks & study notes:** Deprecated in favor of `ext-image-copy-capture-v1`; avoid adding new dependencies on this protocol.

## sources/graphics/wlroots/include/wlr/types/wlr_seat.h
- **Purpose:** Core seat abstraction covering pointer/keyboard/touch focus, grabs, serial validation, selection, drag-and-drop, and client resource tracking.
- **Important symbols/config:** `wlr_seat`, `wlr_seat_client`, pointer/keyboard/touch state structs, grab interfaces, focus/notify/send APIs, selection/primary selection/drag request APIs, serial ringset helpers.
- **Dependencies:** Wayland core, input device/keyboard/pointer abstractions, surface.
- **Integration role:** Central input routing/security/state machine for compositor interaction with clients.
- **Risks & study notes:** High-complexity concurrency/lifecycle domain; distinguish `send_*` (bypass grabs) vs `notify_*` (respect grabs) correctly.

## sources/graphics/wlroots/include/wlr/types/wlr_security_context_v1.h
- **Purpose:** Security-context protocol manager allowing lookup of sandbox/app metadata per client.
- **Important symbols/config:** manager `commit` event with `wlr_security_context_v1_state`, lookup API by `wl_client`.
- **Dependencies:** Wayland core.
- **Integration role:** Complements global-filter policy decisions with client identity/context metadata.
- **Risks & study notes:** Lookup may return absent metadata fields (`NULL`); policy code should handle partial context gracefully.

## sources/graphics/wlroots/include/wlr/types/wlr_server_decoration.h
- **Purpose:** KDE server-decoration negotiation (obsolete).
- **Important symbols/config:** decoration mode enum, manager/default mode setter, decoration object with mode/destroy signals.
- **Dependencies:** Wayland core, surface.
- **Integration role:** Legacy decoration negotiation when xdg-decoration is unavailable.
- **Risks & study notes:** Explicitly obsolete; prioritize xdg-decoration for future work.

## sources/graphics/wlroots/include/wlr/types/wlr_session_lock_v1.h
- **Purpose:** Session lock protocol manager/lock/lock-surface role.
- **Important symbols/config:** manager `new_lock`, lock `new_surface/unlock`, lock-surface configure flow and role lookup helper.
- **Dependencies:** Wayland core, compositor surface role/synced state, output.
- **Integration role:** Lock-screen implementations that fully control output surfaces during locked session.
- **Risks & study notes:** Configure handshake and lock lifecycle are security-critical; unlocked/destroy paths must reliably release lock state.

## sources/graphics/wlroots/include/wlr/types/wlr_shm.h
- **Purpose:** `wl_shm` global management and advertised shm format set.
- **Important symbols/config:** `wlr_shm_create`, `wlr_shm_create_with_renderer`, stored format array.
- **Dependencies:** Wayland core, renderer (optional).
- **Integration role:** Basic shared-memory client buffer import path.
- **Risks & study notes:** Header notes thread-unsafety of shm buffer access and global concurrency limitation for data-ptr access.

## sources/graphics/wlroots/include/wlr/types/wlr_single_pixel_buffer_v1.h
- **Purpose:** Manager for single-pixel-buffer protocol.
- **Important symbols/config:** `wlr_single_pixel_buffer_manager_v1` and create API.
- **Dependencies:** Wayland core.
- **Integration role:** Allows clients to submit solid-color buffers efficiently; integrates via `wlr_buffer` single-pixel wrapper.
- **Risks & study notes:** Minimal API here; actual behavior mostly in buffer/compositor/scene integration code.

## sources/graphics/wlroots/include/wlr/types/wlr_subcompositor.h
- **Purpose:** Subcompositor protocol and subsurface parent-state synchronization.
- **Important symbols/config:** `wlr_subsurface` with parent-relative state and sync flags, `wlr_subsurface_try_from_wlr_surface`, `wlr_subcompositor_create`.
- **Dependencies:** Wayland core, compositor synced-state APIs.
- **Integration role:** Enables hierarchical surface trees with parent-commit synchronized state.
- **Risks & study notes:** Parent-state is applied on parent commit (not child commit), a common source of ordering bugs.

## sources/graphics/wlroots/include/wlr/types/wlr_switch.h
- **Purpose:** Switch input device abstraction (lid/tablet-mode/keypad-slide).
- **Important symbols/config:** switch type/state enums, toggle event struct, `wlr_switch_from_input_device`.
- **Dependencies:** Wayland core, input device base.
- **Integration role:** Power/session/UI policy triggers based on hardware switch state.
- **Risks & study notes:** Switch events are policy signals; compositor should debounce and combine with other state as needed.

## sources/graphics/wlroots/include/wlr/types/wlr_tablet_pad.h
- **Purpose:** Tablet pad device abstraction (buttons/rings/strips/groups).
- **Important symbols/config:** `wlr_tablet_pad`, group struct, pad event structs (`button/ring/strip`), attach-tablet signal.
- **Dependencies:** Wayland core, input device base.
- **Integration role:** Backend tablet pad input source used by tablet-v2 seat integration.
- **Risks & study notes:** Header notes limited support for multi-mode tablets; compositors should test hardware-specific behavior.

## sources/graphics/wlroots/include/wlr/types/wlr_tablet_tool.h
- **Purpose:** Tablet tool and tablet device abstractions with rich axis/proximity/tip/button events.
- **Important symbols/config:** tool type enum, axis bitmask enum, event structs, `wlr_tablet_from_input_device`.
- **Dependencies:** Wayland core, input device base.
- **Integration role:** Raw stylus/tablet event source before protocol translation (tablet-v2 or compositor gestures).
- **Risks & study notes:** Axis update mask must gate field usage; not all tools expose all capabilities.

## sources/graphics/wlroots/include/wlr/types/wlr_tablet_v2.h
- **Purpose:** Full tablet-v2 protocol manager with tablet/tool/pad seat objects and grab interfaces.
- **Important symbols/config:** manager/seat-linked objects, send vs notify APIs for all tool/pad events, grab interfaces/start/end helpers, cursor request signal.
- **Dependencies:** Wayland core + tablet-v2 enums, seat/input/tablet abstractions.
- **Integration role:** Translates raw tablet events into per-client protocol state with focus/serial handling.
- **Risks & study notes:** Complex focus/grab/current-client transitions; implicit grab behavior and pressed button serial tracking are critical for correctness.

## sources/graphics/wlroots/include/wlr/types/wlr_tearing_control_v1.h
- **Purpose:** Per-surface tearing presentation-hint protocol manager/object.
- **Important symbols/config:** surface hint object with current/pending hint, manager `new_object`, query helper `surface_hint_from_surface`.
- **Dependencies:** tearing-control protocol enums, compositor synced/addon infra.
- **Integration role:** Allows clients to express tearing preference that compositor can map to output state (`tearing_page_flip`).
- **Risks & study notes:** Hint is advisory; compositor/backends may not honor it. Track previous/current hint transitions carefully.

## sources/graphics/wlroots/include/wlr/types/wlr_text_input_v3.h
- **Purpose:** Text-input-v3 manager and per-client text input state machine.
- **Important symbols/config:** state features bitmask, pending/current enabled state, enter/leave/preedit/commit/delete/done send APIs.
- **Dependencies:** Wayland core, seat, box, surface.
- **Integration role:** Counterpart to input-method protocol, carrying app text context and compositor/IME responses.
- **Risks & study notes:** Active feature tracking is granular; enabling commit semantics require careful handling of `features` and `current_serial`.

## sources/graphics/wlroots/include/wlr/types/wlr_touch.h
- **Purpose:** Touch device abstraction and touch event payload types.
- **Important symbols/config:** `wlr_touch` with down/up/motion/cancel/frame signals, absolute normalized coordinates, `wlr_touch_from_input_device`.
- **Dependencies:** Wayland core, input device base.
- **Integration role:** Backend touch input source for seat touch focus/grab routing.
- **Risks & study notes:** Normalized coordinates need layout/output mapping at higher layers; touch IDs must remain consistent through down/up lifecycle.


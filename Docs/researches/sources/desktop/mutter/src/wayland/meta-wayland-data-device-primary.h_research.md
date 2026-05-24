# Research: sources/desktop/mutter/src/wayland/meta-wayland-data-device-primary.h

Source group: `group-011714-efa6377a023c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/mutter/src/wayland/meta-wayland-data-device-primary.c`
- **Purpose:** Implements Wayland primary selection (`zwp_primary_selection_*_v1`) handling for a seat: source creation, device binding, focus tracking, and offer dispatch.
- **Important symbols/config:** `meta_wayland_data_device_primary_set_selection()`, `create_and_send_primary_offer()`, `owner_changed_cb()`, `meta_wayland_data_device_primary_set_focus()`, global init via `META_ZWP_PRIMARY_SELECTION_V1_VERSION`.
- **Dependencies:** Wayland protocol `primary-selection-unstable-v1`; Mutter selection core (`MetaSelection`, `MetaSelectionSource*`), seat/compositor/context plumbing, primary-specific offer/source helpers.
- **Integration role:** Bridges compositor-wide `META_SELECTION_PRIMARY` ownership to per-client Wayland resources and sends `selection` events only to focused client resources.
- **Risks:** Serial freshness check uses wraparound arithmetic; wrong focus handling cancels sources; owner-change signal is one-time connected and assumed lifetime-safe; resource list moves are mutation-sensitive.
- **Study notes:** Compare with clipboard path in `meta-wayland-data-device.c` to see near-parallel design and intentional differences (protocol objects and event names).

## FILE: `sources/desktop/mutter/src/wayland/meta-wayland-data-device-primary.h`
- **Purpose:** Declares `MetaWaylandDataDevicePrimary` state container and API.
- **Important symbols/config:** Struct fields `serial`, `data_source`, `resource_list`, `focus_resource_list`, `focus_client`, `owner`; APIs for manager init, seat init, focus update.
- **Dependencies:** `MetaWaylandSeat`, `MetaWaylandDataSource`, `MetaSelectionSource`, Wayland `wl_list`.
- **Integration role:** Seat-embedded state consumed by `meta-wayland-seat` and primary selection implementation.
- **Risks:** Public struct layout is mutable shared state; list/owner lifetime consistency is critical.
- **Study notes:** Track where `seat->primary_data_device` is allocated/owned for lifecycle context.

## FILE: `sources/desktop/mutter/src/wayland/meta-wayland-data-device.c`
- **Purpose:** Main clipboard + drag-and-drop data device implementation (`wl_data_device_manager`, `wl_data_device`, DnD grab lifecycle).
- **Important symbols/config:** `MetaWaylandDragGrab`, `meta_wayland_data_device_start_drag()`, `data_device_start_drag()`, `meta_wayland_data_device_set_selection()`, `create_and_send_dnd_offer()`, `create_and_send_clipboard_offer()`, `owner_changed_cb()`, `META_WL_DATA_DEVICE_MANAGER_VERSION`, `ROOTWINDOW_DROP_MIME`.
- **Dependencies:** Core selection, Wayland data source/offer, surface roles, input event handler chain, Clutter cursor/state, compositor DnD actor, optional Xwayland DnD path.
- **Integration role:** Central coordinator for data transfer semantics among seat focus, selection ownership, protocol messaging, and compositor drag visuals/modal input routing.
- **Risks:** Complex teardown paths (origin/icon/source/focus destruction) can double-cleanup if invariants break; several protocol validation gaps marked `FIXME`; interaction with toplevel drag and ask-action states is subtle.
- **Study notes:** Map state transitions for `current_grab`, `dnd_data_source`, and `selection_data_source`; this file is the best entry point for Mutter’s Wayland DnD behavior.

## FILE: `sources/desktop/mutter/src/wayland/meta-wayland-data-device.h`
- **Purpose:** Declares `MetaWaylandDataDevice`, drag-grab API, clipboard/DnD APIs.
- **Important symbols/config:** `owners[META_N_SELECTION_TYPES]`, `selection_serial`, `selection_data_source`, `dnd_data_source`, `current_grab`, getter/setter APIs and drag-dest function accessor.
- **Dependencies:** Wayland types, input/event interfaces, selection source types.
- **Integration role:** Public contract used by seat/input/surface modules to interact with data device state machine.
- **Risks:** Struct is open and stateful; misuse of setters can desync protocol and selection state.
- **Study notes:** Use header as index; concrete behavior lives in `meta-wayland-data-device.c`.

## FILE: `sources/desktop/mutter/src/wayland/meta-wayland-data-offer-primary.c`
- **Purpose:** Implements primary-selection offer object (`zwp_primary_selection_offer_v1`) receive/destroy behavior.
- **Important symbols/config:** `primary_offer_receive()`, async transfer callback `transfer_cb()`, `destroy_primary_offer()`, constructor `meta_wayland_data_offer_primary_new()`.
- **Dependencies:** `MetaSelection` transfer APIs, unix output stream, primary selection protocol server stubs.
- **Integration role:** Consumer-side endpoint that validates MIME type against current primary selection and streams payload to client-provided FD.
- **Risks:** MIME validation races against owner changes are possible by design; destruction may cancel current source offer.
- **Study notes:** Contrasts with generic offer path by lacking DnD action negotiation.

## FILE: `sources/desktop/mutter/src/wayland/meta-wayland-data-offer-primary.h`
- **Purpose:** Declares factory for primary-selection offers.
- **Important symbols/config:** `meta_wayland_data_offer_primary_new()`.
- **Dependencies:** Generic `MetaWaylandDataOffer` type.
- **Integration role:** Used by primary data device when sending primary selection offers.
- **Risks:** Minimal; correctness depends on caller lifecycle.
- **Study notes:** Thin wrapper header.

## FILE: `sources/desktop/mutter/src/wayland/meta-wayland-data-offer.c`
- **Purpose:** Implements generic `wl_data_offer` for clipboard and DnD, including action negotiation and finish semantics.
- **Important symbols/config:** `data_offer_accept/receive/finish/set_actions`, `data_offer_choose_action()`, `meta_wayland_data_offer_update_action()`, `ALL_ACTIONS`, destroy behavior conditioned on protocol version and DnD state.
- **Dependencies:** `MetaSelection` transfer, `MetaWaylandDataSource`, `MetaWaylandDataDevice/Seat`, Wayland data-offer protocol.
- **Integration role:** Negotiates destination/source actions and forwards transfer requests while enforcing protocol validity.
- **Risks:** Action/finish validity logic is easy to regress; legacy-client behavior branches by interface version; source cancellation on destroy is state-sensitive.
- **Study notes:** Carefully trace `accepted`, `action_sent`, `drop_performed`, and `in_ask` interactions.

## FILE: `sources/desktop/mutter/src/wayland/meta-wayland-data-offer.h`
- **Purpose:** Defines `MetaWaylandDataOffer` struct and key APIs.
- **Important symbols/config:** Fields `accepted`, `action_sent`, `dnd_actions`, `preferred_dnd_action`, `selection_type`; factory/update/getters.
- **Dependencies:** selection type enum, data source type.
- **Integration role:** Shared state object passed between data-device and data-source logic.
- **Risks:** Mutable public struct fields can be misused outside intended sequencing.
- **Study notes:** Use with implementation to understand protocol-version-dependent flags.

## FILE: `sources/desktop/mutter/src/wayland/meta-wayland-data-source-primary.c`
- **Purpose:** Primary-selection-specific subclass of `MetaWaylandDataSource`.
- **Important symbols/config:** GObject type `MetaWaylandDataSourcePrimary`; protocol handlers `primary_source_offer/destroy`; virtual overrides `send` and `cancel`; constructor `meta_wayland_data_source_primary_new()`.
- **Dependencies:** Primary-selection protocol server API, base data source class.
- **Integration role:** Adapts base data-source operations to `zwp_primary_selection_source_v1` wire messages.
- **Risks:** Resource nullability during cancel path; MIME list growth depends on allocation success.
- **Study notes:** Very small subclass, mostly protocol glue.

## FILE: `sources/desktop/mutter/src/wayland/meta-wayland-data-source-primary.h`
- **Purpose:** Declares primary data source GType and constructor.
- **Important symbols/config:** `META_TYPE_WAYLAND_DATA_SOURCE_PRIMARY`, `meta_wayland_data_source_primary_new()`.
- **Dependencies:** Base data source class.
- **Integration role:** Used by primary-selection manager during `create_source`.
- **Risks:** None beyond base class lifecycle.
- **Study notes:** Header mirrors subclass boilerplate.

## FILE: `sources/desktop/mutter/src/wayland/meta-wayland-data-source.c`
- **Purpose:** Core mutable model for offered data: MIME types, actions, target/offer linkage, drop lifecycle, fake-read completion path.
- **Important symbols/config:** private state (`mime_types`, `dnd_actions`, `user/current action`, `in_ask`, `drop_performed`, `offer`, `seat`), protocol handlers `data_source_offer/destroy/set_actions`, signals `destroy` and `action-changed`, helpers like `meta_wayland_data_source_fake_read()`.
- **Dependencies:** Wayland data-source protocol, GLib/GObject, optional toplevel drag linkage.
- **Integration role:** Shared backend object for clipboard, primary selection subclassing, and DnD negotiation.
- **Risks:** Action state depends on seat attachment timing; fake-read pipe/watch lifecycle must be cleaned correctly; version gates affect emitted protocol events.
- **Study notes:** This is foundational; understand this before debugging DnD/selection behavior elsewhere.

## FILE: `sources/desktop/mutter/src/wayland/meta-wayland-data-source.h`
- **Purpose:** Public API for base data source class and behavior contracts.
- **Important symbols/config:** virtual methods (`send/target/cancel/action/drop_performed/drag_finished`) and full accessor/setter surface for actions, offers, seat, MIME types.
- **Dependencies:** Wayland types and forward declarations.
- **Integration role:** Interface boundary between protocol handlers and higher-level data-device logic.
- **Risks:** Many imperative setters expose ordering constraints not encoded in type system.
- **Study notes:** Treat API calls as state-machine transitions, not independent toggles.

## FILE: `sources/desktop/mutter/src/wayland/meta-wayland-dma-buf.c`
- **Purpose:** Full linux-dmabuf protocol implementation: advertise formats/modifiers/feedback, create buffers from params, realize textures, readiness sources, and optional direct scanout acquisition.
- **Important symbols/config:** `MetaWaylandDmaBufManager`, `MetaWaylandDmaBufBuffer`, feedback/tranche structs, `META_WAYLAND_DMA_BUF_MAX_FDS=4`, protocol bind/create handlers, `meta_wayland_dma_buf_realize_texture()`, `meta_wayland_dma_buf_try_acquire_scanout()`, format table initialization.
- **Dependencies:** EGL/GBM/DRM/KMS backend internals, Cogl textures, Wayland linux-dmabuf + feedback protocol, optional native backend and syncobj timeline.
- **Integration role:** Critical bridge between client GPU buffers and compositor rendering/scanout path; provides capability advertisement and import validation.
- **Risks:** Highly platform/version dependent; modifier negotiation fallback paths are subtle; FD ownership and sync readiness handling are error-prone; scanout compatibility checks can fail late.
- **Study notes:** Split mentally into 4 domains: protocol objects, format/feedback discovery, texture realization/import, and scanout/synchronization helpers.

## FILE: `sources/desktop/mutter/src/wayland/meta-wayland-dma-buf.h`
- **Purpose:** Declares dma-buf manager/buffer types and external API.
- **Important symbols/config:** manager creation, buffer attach, buffer extraction helpers, readiness source creators, scanout attempt API.
- **Dependencies:** Cogl, MetaMultiTexture, Wayland types.
- **Integration role:** API surface used by Wayland buffer management and rendering pipeline.
- **Risks:** Callers must honor ownership/lifetime and async source semantics.
- **Study notes:** Header is concise map to key dma-buf entry points.

## FILE: `sources/desktop/mutter/src/wayland/meta-wayland-dnd-surface.c`
- **Purpose:** Implements DnD icon surface role behavior (`MetaWaylandSurfaceRoleDND`) and syncs icon actor/feedback geometry with pointer and monitor scaling.
- **Important symbols/config:** role property `sprite`, pending offsets (`dx/dy`), overrides `assigned`, `apply_state`, `get_preferred_scale_monitor`, actor-surface overrides `get_geometry_scale`, `sync_actor_state`.
- **Dependencies:** Wayland actor surface framework, monitor manager, feedback actor.
- **Integration role:** Ensures drag icon rendering and anchoring behave correctly across monitors/scales during DnD.
- **Risks:** Scaling logic depends on backend stage-view scaling mode; anchor adjustments from pending offsets can drift if state ordering changes.
- **Study notes:** Useful when investigating mispositioned drag icons or fractional-scale issues.

## FILE: `sources/desktop/mutter/src/wayland/meta-wayland-dnd-surface.h`
- **Purpose:** Declares DnD surface role type.
- **Important symbols/config:** `META_TYPE_WAYLAND_SURFACE_ROLE_DND`.
- **Dependencies:** `MetaWaylandActorSurface`.
- **Integration role:** Used when assigning role to drag icon surfaces.
- **Risks:** None beyond role assignment constraints.
- **Study notes:** Boilerplate type declaration.

## FILE: `sources/desktop/mutter/src/wayland/meta-wayland-drm-lease.c`
- **Purpose:** Implements Wayland DRM lease protocol (`wp_drm_lease_*_v1`) mapping to backend lease manager/devices/connectors/leases.
- **Important symbols/config:** manager/device/connector/request/lease structs; request flow `request_connector` -> `submit`; connector add/remove signaling; pending resource handling when DRM fd unavailable; lease revocation/destruction paths.
- **Dependencies:** Native backend KMS/DRM lease infrastructure, launcher session state, EDID parsing for connector descriptions, Wayland drm-lease protocol.
- **Integration role:** Exposes controlled display resource leasing (e.g., VR direct display use cases) to clients on native backend.
- **Risks:** Multi-list/resource lifetime complexity; dynamic connector updates and withdrawal ordering; session-active gating for pending fd delivery; revocation handling must stay synchronized with backend lease IDs.
- **Study notes:** Focus on ownership model (`g_rc_box`) and event-driven connector/device changes.

## FILE: `sources/desktop/mutter/src/wayland/meta-wayland-drm-lease.h`
- **Purpose:** Declares DRM lease manager initialization entrypoint.
- **Important symbols/config:** `meta_wayland_drm_lease_manager_init()`.
- **Dependencies:** Wayland compositor type.
- **Integration role:** Hook called during compositor Wayland feature setup.
- **Risks:** Minimal in header.
- **Study notes:** Implementation-only heavy feature behind single init API.

## FILE: `sources/desktop/mutter/src/wayland/meta-wayland-egl-stream.c`
- **Purpose:** Supports NVIDIA EGLStream Wayland interop: controller global init and `MetaWaylandEglStream` object for stream-backed buffer textures.
- **Important symbols/config:** dynamic `dlopen("libnvidia-egl-wayland.so.1")`, `meta_wayland_eglstream_controller_init()`, stream creation/attach/texture/snippet APIs, `meta_wayland_is_egl_stream_buffer()`.
- **Dependencies:** EGL stream extensions, Cogl texture external image path, Wayland EGLStream controller protocol.
- **Integration role:** Optional vendor-specific buffer import path when dmabuf is not the mechanism.
- **Risks:** Runtime symbol loading is non-fatal but environment-sensitive; texture lifetime uses callback-managed unref; EGL extension presence gating is essential.
- **Study notes:** Separate from dmabuf path; useful for NVIDIA-specific compatibility debugging.

## FILE: `sources/desktop/mutter/src/wayland/meta-wayland-egl-stream.h`
- **Purpose:** Declares EGLStream controller init and stream object APIs.
- **Important symbols/config:** type macro `META_TYPE_WAYLAND_EGL_STREAM`, create/attach/texture/snippet/y-inversion API.
- **Dependencies:** Cogl and Wayland types.
- **Integration role:** Public interface for EGLStream-backed buffer handling.
- **Risks:** Call-order assumptions (create -> texture/attach) are implicit.
- **Study notes:** Thin API façade over implementation.

## FILE: `sources/desktop/mutter/src/wayland/meta-wayland-fifo.c`
- **Purpose:** Implements `wp_fifo_manager_v1` / `wp_fifo_v1` protocol wiring to surface pending state flags for barrier/wait semantics.
- **Important symbols/config:** per-surface `MetaWaylandFifoSurface`, `set_barrier`, `wait_barrier`, one-fifo-per-surface guard using `g_object_set_data("-meta-wayland-fifo")`, protocol version `META_WP_FIFO_V1_VERSION`.
- **Dependencies:** Surface pending state API (`fifo_barrier`, `fifo_wait`), Wayland fifo protocol.
- **Integration role:** Adds scheduling/synchronization hints from clients into surface commit state.
- **Risks:** Surface-destroy race handled via pointer nulling; duplicate queue creation is rejected; semantics depend on downstream use of pending flags.
- **Study notes:** Small protocol shim; inspect surface state application path to see runtime effect.

## FILE: `sources/desktop/mutter/src/wayland/meta-wayland-fifo.h`
- **Purpose:** Declares FIFO protocol init.
- **Important symbols/config:** `meta_wayland_fifo_init()`.
- **Dependencies:** compositor type.
- **Integration role:** Feature registration hook.
- **Risks:** None in header.
- **Study notes:** Minimal.

## FILE: `sources/desktop/mutter/src/wayland/meta-wayland-filter-manager.c`
- **Purpose:** Wraps Wayland global filter registration and per-global access-policy callbacks.
- **Important symbols/config:** `MetaWaylandFilterManager`, `MetaWaylandFilterFunc`, `global_filter_func()`, `meta_wayland_filter_manager_add_global/remove_global()`.
- **Dependencies:** `wl_display_set_global_filter`, GLib hash tables.
- **Integration role:** Central policy point to allow/deny client visibility/binding of specific globals.
- **Risks:** Filter table keyed by `wl_global*`; missing removal could leave stale policy; only allow/deny states (no tri-state fallback beyond assert).
- **Study notes:** Good extension point for security/isolation features.

## FILE: `sources/desktop/mutter/src/wayland/meta-wayland-filter-manager.h`
- **Purpose:** Declares filter manager API and access enum.
- **Important symbols/config:** `MetaWaylandAccess` (`ALLOWED`/`DENIED`), filter callback signature, add/remove APIs (exported for tests too).
- **Dependencies:** Wayland core types, compositor types.
- **Integration role:** Public contract for modules installing global visibility filters.
- **Risks:** API assumes one filter per global.
- **Study notes:** Pair with implementation for lifecycle expectations.

## FILE: `sources/desktop/mutter/src/wayland/meta-wayland-fixes.c`
- **Purpose:** Registers and implements a minimal `wl_fixes` global.
- **Important symbols/config:** interface handlers `wl_fixes_destroy`, `wl_fixes_destroy_registry`; init with `META_WL_FIXES_VERSION`.
- **Dependencies:** custom `wl_fixes_interface` protocol, compositor global registration.
- **Integration role:** Exposes compositor-side fixes extension object; current behavior is mostly object lifecycle management.
- **Risks:** Very thin implementation; actual functional semantics likely protocol-side or future expansion.
- **Study notes:** Investigate protocol XML and call sites to understand why this extension exists.

## FILE: `sources/desktop/mutter/src/wayland/meta-wayland-fixes.h`
- **Purpose:** Declares `wl_fixes` initialization API.
- **Important symbols/config:** `meta_wayland_init_fixes()`.
- **Dependencies:** Wayland compositor headers.
- **Integration role:** Hook for enabling fixes extension during compositor startup.
- **Risks:** None in header.
- **Study notes:** Minimal declaration file.


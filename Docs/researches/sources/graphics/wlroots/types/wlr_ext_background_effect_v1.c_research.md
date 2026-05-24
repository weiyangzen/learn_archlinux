# Research: sources/graphics/wlroots/types/wlr_ext_background_effect_v1.c

Source group: `group-022311-91e3d8096a32`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/wlroots/types/meson.build`
- **Purpose:** Registers `types/` compilation units into `wlr_files` for wlroots type-layer protocols and core objects.
- **Important symbols/config:** `wlr_files += files(...)`; feature gate `if features.get('drm-backend')` adds `wlr_drm_lease_v1.c`.
- **Dependencies:** Meson feature map (`features`), file layout under `types/`.
- **Integration role:** This list is the build-level contract for which protocol managers/state handlers are present in the library.
- **Risks:** Missing/extra file entries cause silent feature loss or link errors; DRM lease support depends on backend feature flag.
- **Study notes:** Treat this as the authoritative module index for protocol coverage in this directory.

## `sources/graphics/wlroots/types/wlr_alpha_modifier_v1.c`
- **Purpose:** Implements `wp_alpha_modifier_v1` manager and per-surface alpha multiplier state.
- **Important symbols/config:** `ALPHA_MODIFIER_VERSION=1`; `wlr_alpha_modifier_surface_v1`; `wlr_surface_synced` pending/current state; `set_multiplier` normalized by `UINT32_MAX`.
- **Dependencies:** Wayland protocol stubs (`alpha-modifier-v1-protocol.h`), `wlr_surface`, `wlr_addon`, compositor surface lifecycle.
- **Integration role:** Adds optional per-surface alpha metadata, committed in lockstep with surface commits via synced state.
- **Risks:** Inert-resource paths must be respected after surface destroy; one-object-per-surface enforcement via addon lookup.
- **Study notes:** Pattern matches many wlroots extensions: addon attachment + synced state + manager global.

## `sources/graphics/wlroots/types/wlr_color_management_v1.c`
- **Purpose:** Implements `wp_color_manager_v1` v2: output image description queries, surface image-description assignment, feedback, and parametric image-description creation.
- **Important symbols/config:** `COLOR_MANAGEMENT_V1_VERSION=2`; structs for output/surface/feedback/image-description; feature advertisement from `manager->features`; conversion helpers between protocol enums and wlroots color enums.
- **Dependencies:** Renderer feature flags, output commit events (`WLR_OUTPUT_STATE_IMAGE_DESCRIPTION`), protocol-generated interfaces, `render/color.h`, `memdup`.
- **Integration role:** Central color metadata exchange path between clients, surfaces, outputs, and compositor policy.
- **Risks:** Several protocol features are explicitly unsupported/TODO; strict assertions in create path can abort if options violate assumptions; version-gated events (`ready2`, `preferred_changed2`) need compatibility handling.
- **Study notes:** Key flows to trace: `manager_bind` capability broadcast, `get_surface` synced state, `set_surface_preferred_image_description` feedback fanout.

## `sources/graphics/wlroots/types/wlr_color_representation_v1.c`
- **Purpose:** Implements `wp_color_representation_manager_v1` and per-surface color representation metadata (alpha mode, coefficients/range, chroma location).
- **Important symbols/config:** `WP_COLOR_REPRESENTATION_VERSION=1`; enum mapping helpers; per-surface synced state commit hook validates buffer format vs encoding/range.
- **Dependencies:** DRM format inspection (`buffer_get_drm_format`), pixel format helper `pixel_format_is_ycbcr`, renderer-supported encoding bitmask.
- **Integration role:** Lets clients declare signal representation details; compositor can consume via `wlr_color_representation_v1_get_surface_state`.
- **Risks:** Commit-time protocol errors for RGB/YUV mismatches; unsupported values abort in conversion helpers (assumes validated input).
- **Study notes:** `create_with_renderer` auto-derives supported coeff/range pairs from renderer capabilities.

## `sources/graphics/wlroots/types/wlr_compositor.c`
- **Purpose:** Core wl_surface/wl_compositor implementation: buffer attach, damage, commit pipeline, role handling, synced extension state, map/unmap, frame callbacks, and output enter/leave.
- **Important symbols/config:** `COMPOSITOR_VERSION=6`; `wlr_surface_state` move/commit logic; `wlr_surface_synced_init/finish/get_state`; pending/cached state locking (`wlr_surface_lock_pending`, `wlr_surface_unlock_cached`).
- **Dependencies:** pixman regions, `wlr_buffer`/client buffer upload, output transforms, subsurface module, renderer lifecycle.
- **Integration role:** Foundational state machine all protocol extensions build on (especially via `wlr_surface_synced` and addons).
- **Risks:** Complex lifetime and lock sequencing; rejection paths during `client_commit`; many assertions require listeners/roles to clean up correctly.
- **Study notes:** Most extension files in this group rely directly on this file’s synced-state API and surface lifecycle guarantees.

## `sources/graphics/wlroots/types/wlr_content_type_v1.c`
- **Purpose:** Implements `wp_content_type_manager_v1` and per-surface content-type metadata.
- **Important symbols/config:** `CONTENT_TYPE_VERSION=1`; `wlr_content_type_v1_surface` with `pending/current`; addon keyed by manager pointer.
- **Dependencies:** `wlr_surface_synced`, `wlr_addon`, compositor surface resources.
- **Integration role:** Provides compositor query API `wlr_surface_get_content_type_v1()` for per-manager content typing.
- **Risks:** Resource can become inert; per-surface singleton enforced per manager.
- **Study notes:** Minimal extension, good reference for “enum-only synced state” implementations.

## `sources/graphics/wlroots/types/wlr_cursor.c`
- **Purpose:** High-level cursor aggregator for pointer/touch/tablet input, output-layout mapping, and cursor image management (buffer/surface/xcursor).
- **Important symbols/config:** `wlr_cursor_state`, `wlr_cursor_device`, `wlr_cursor_output_cursor`; mapping precedence (`device box/output` over `cursor box/output`); image setters `set_buffer`, `set_surface`, `set_xcursor`.
- **Dependencies:** input device event streams, output layout, output cursor API, fractional-scale + preferred-scale signaling for cursor surfaces, linux-drm-syncobj for explicit sync.
- **Integration role:** Bridges raw device events to compositor cursor logic and updates hardware/software cursors per output.
- **Risks:** Many listener lifetimes and image mode transitions; transform remapping mutates incoming absolute event coordinates; output commit-triggered cursor updates can be subtle.
- **Study notes:** Event forwarding is mostly pass-through; behavior complexity is in mapping, image source switching, and per-output updates.

## `sources/graphics/wlroots/types/wlr_cursor_shape_v1.c`
- **Purpose:** Implements `wp_cursor_shape_manager_v1` to let clients request semantic cursor shapes for pointer/tablet tool devices.
- **Important symbols/config:** `CURSOR_SHAPE_MANAGER_V1_VERSION=2`; device objects carry `seat_client`, type, optional `tablet_tool`; emits `request_set_shape` event; `shape_names[]` mapping helper.
- **Dependencies:** seat client resolution, tablet-v2 tool objects, protocol enum validation per resource version.
- **Integration role:** Decouples “requested shape” from actual rendering; compositor policy consumes emitted events.
- **Risks:** Inert device resources when seat/tool goes away; compositor must validate serial/use policy externally.
- **Study notes:** `wlr_cursor_shape_v1_name()` is a convenience bridge to xcursor theme names.

## `sources/graphics/wlroots/types/wlr_damage_ring.c`
- **Purpose:** Tracks rolling damage across rotating render buffers.
- **Important symbols/config:** `WLR_DAMAGE_RING_MAX_RECTS=20`; `ring->current` plus per-buffer historical damage entries; `wlr_damage_ring_rotate_buffer`.
- **Dependencies:** pixman regions, `wlr_buffer` destroy signals.
- **Integration role:** Supports incremental rendering strategies when swapping among multiple buffers.
- **Risks:** If region complexity exceeds cap, damage collapses to extents (performance/overdraw tradeoff); missing allocation on new entry silently loses fine-grained history.
- **Study notes:** Rotation logic both returns effective damage and updates history ordering.

## `sources/graphics/wlroots/types/wlr_data_control_v1.c`
- **Purpose:** Implements zwlr data-control v1 manager/device/source/offer for clipboard and primary selection mediation.
- **Important symbols/config:** `DATA_CONTROL_MANAGER_VERSION=2`; `data_control_source` lifecycle (`finalized`, one-time use); per-device offer resources for selection and primary selection.
- **Dependencies:** seat selection APIs (`wlr_seat_request_set_selection`, primary selection variant), data source and primary source abstractions, Wayland fd transfer.
- **Integration role:** Privileged clipboard protocol path used by clipboard managers/compositors.
- **Risks:** Source reuse is protocol error; many inert-resource paths; fd ownership/close behavior must stay correct.
- **Study notes:** Distinguishes protocol-side source objects from active `wlr_data_source` wrappers created at set-selection time.

## `sources/graphics/wlroots/types/wlr_drm.c`
- **Purpose:** Implements legacy `wl_drm` global for PRIME dma-buf buffer creation and format advertisement.
- **Important symbols/config:** `WLR_DRM_VERSION=2`; `wlr_drm_buffer` wrapping dmabuf attrs; rejects flink-based APIs; only `create_prime_buffer` path supported.
- **Dependencies:** renderer DRM fd and texture formats, libdrm device queries, buffer resource interface registration.
- **Integration role:** Compatibility bridge for clients/protocols expecting `wl_drm` while using dma-buf-backed buffers.
- **Risks:** Protocol surface is legacy and narrow; strict assumptions around render node/primary fallback; resource drop/release ordering is critical.
- **Study notes:** Also registers `wlr_buffer_resource_interface` for this wl_buffer subtype.

## `sources/graphics/wlroots/types/wlr_drm_lease_v1.c`
- **Purpose:** Implements `wp_drm_lease_device_v1` ecosystem: offer connectors, collect lease requests, compositor-granted/rejected DRM leases.
- **Important symbols/config:** `DRM_LEASE_DEVICE_V1_VERSION=1`; objects: device, connector, request, lease; manager events include `request`.
- **Dependencies:** DRM backend internals, multi-backend traversal, output objects for connector identity, safe global destroy helper.
- **Integration role:** Enables VR/direct-display style connector leasing to clients.
- **Risks:** Request validity, cross-device connector checks, and connector withdrawal during lifecycle; compositor must actively handle `request` or requests auto-reject.
- **Study notes:** Lease grant path converts requested connectors to `wlr_output[]` then calls `wlr_drm_create_lease`.

## `sources/graphics/wlroots/types/wlr_export_dmabuf_v1.c`
- **Purpose:** Implements `zwlr_export_dmabuf_manager_v1` one-shot output frame export as dma-buf planes.
- **Important symbols/config:** `EXPORT_DMABUF_MANAGER_VERSION=1`; frame object listens for next output buffer commit, emits `frame/object/ready` or `cancel`.
- **Dependencies:** output commit events, dmabuf extraction from committed buffer, output render/cursor locks.
- **Integration role:** Screen-capture path for clients needing direct dma-buf frame access.
- **Risks:** Depends on next committed buffer being exportable as dma-buf; uses transient locking and async frame lifecycle; must handle output disable/destroy cleanly.
- **Study notes:** Capture is deferred by `wlr_output_update_needs_frame()` to avoid reusing potentially released front buffer.

## `sources/graphics/wlroots/types/wlr_ext_background_effect_v1.c`
- **Purpose:** Implements custom `ext_background_effect_manager_v1` and per-surface blur-region metadata.
- **Important symbols/config:** `BACKGROUND_EFFECT_VERSION=1`; per-surface synced state stores `pixman_region32_t blur_region`; manager sends `capabilities` on bind.
- **Dependencies:** `wlr_surface_synced`, `wlr_addon`, region resources (`wlr_region_from_resource`), compositor lifecycle.
- **Integration role:** Supplies compositor-side effect hints (e.g., blurred backdrop region) synchronized with surface commits.
- **Risks:** Region state requires proper init/finish/move hooks; inert-resource error when associated surface is destroyed.
- **Study notes:** Good example of synced state carrying non-trivial heap-backed data (pixman region).


# Research: sources/graphics/wlroots/include/backend/drm/properties.h

Source group: `group-022283-8dacd1887dd9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/graphics/wlroots/include/backend/drm/drm.h`
- **Purpose**: Core internal DRM backend model for wlroots: defines backend, connector/CRTC/plane/layer/page-flip/device-state structs and the main lifecycle/commit/hotplug entry points.
- **Important symbols/configuration**:
  - `wlr_drm_backend`: owns fd/device/session, CRTCs/planes/connectors, page-flip tracking, fb list, multi-GPU renderer/supported formats, teardown listeners.
  - `wlr_drm_connector_state` + `wlr_drm_device_state`: per-commit staging (mode, active, FBs, fences, VRR, colorspace/HDR blob IDs, damage clips).
  - `wlr_drm_plane`/`wlr_drm_crtc`/`wlr_drm_connector`: split of scanout resources and per-object properties; explicit queued/current FB and release timeline points.
  - `wlr_drm_page_flip`: in-flight commit bookkeeping; supports superseding nonblocking flips.
  - Logging macros `wlr_drm_conn_log*` have C23 `__VA_OPT__` and pre-C23 fallback.
- **Dependencies**: Wayland server lists/listeners, libdrm KMS types (`drmModeModeInfo`), wlroots output/session/render/format APIs, backend-local `iface.h`, `properties.h`, `renderer.h`, plus liftoff objects.
- **Integration role**: Central contract used by DRM backend implementation files (resource probing, connector scans, commit path, event handling, lease/page-flip cleanup, layer mapping).
- **Risks**:
  - Many nullable/optional fields (`lease`, `liftoff`, property IDs, timelines) require strict feature gating.
  - Multiple FB states (`pending/queued/current`) and in-flight flips create lifetime/race hazards.
  - Atomic vs legacy behavior diverges in same structs; mode/gamma blob ownership flags (`own_mode_id`) are easy to misuse.
- **Study notes**: Trace `commit_drm_device()` and `handle_drm_event()` implementations first; then follow page-flip completion path and FB refcount transfer (`queued`→`current`).

### FILE: `sources/graphics/wlroots/include/backend/drm/fb.h`
- **Purpose**: DRM framebuffer wrapper around `wlr_buffer` with backend linkage and addon-based attachment.
- **Important symbols/configuration**:
  - `struct wlr_drm_fb { wlr_buf, addon, backend, link, id }`.
  - Import/destruct APIs: `drm_fb_import`, `drm_fb_destroy`.
  - Ownership helpers: `clear/copy/move/lock` imply explicit pointer-state transitions.
- **Dependencies**: wlroots addon system, backend FB list in `wlr_drm_backend`, format-set constraints during import.
- **Integration role**: Shared FB object used by connector/plane commit staging and page-flip lifecycle.
- **Risks**:
  - Misusing `copy/move/clear` can cause double-free or stale pointer use.
  - Import compatibility depends on format/modifier support; failure paths are critical for fallback rendering.
- **Study notes**: Verify refcount semantics of `drm_fb_lock` and exact behavior of `copy` vs `move` in implementation.

### FILE: `sources/graphics/wlroots/include/backend/drm/iface.h`
- **Purpose**: Backend strategy interface for DRM commit engines (atomic, legacy, liftoff-assisted).
- **Important symbols/configuration**:
  - `struct wlr_drm_interface { init, finish, commit }`.
  - Exported implementations: `atomic_iface`, `legacy_iface`, `liftoff_iface`.
  - Atomic helpers for prepare/apply/rollback connector state and reset/gamma/damage-blob utilities.
- **Dependencies**: libdrm APIs, pixman regions for damage blobs, DRM backend state structs.
- **Integration role**: Pluggable dispatch point letting one high-level backend choose commit path per capability/runtime mode.
- **Risks**:
  - Divergent semantics across backends (test-only, fence handling, rollback guarantees).
  - Blob/fd resource cleanup on failed atomic prepares is a likely leak/error hotspot.
- **Study notes**: Compare each iface `commit` implementation for flag mapping and error unwinding consistency.

### FILE: `sources/graphics/wlroots/include/backend/drm/monitor.h`
- **Purpose**: Hotplug monitor helper to spawn/manage DRM sub-backends when new DRM cards appear.
- **Important symbols/configuration**:
  - `wlr_drm_backend_monitor` holds `multi`, `primary_drm`, `session`, and listeners for destroy/session add-card events.
  - Factory: `drm_backend_monitor_create(...)`.
- **Dependencies**: wlroots multi-backend + session event system.
- **Integration role**: Bridges session hotplug events into multi-backend topology updates.
- **Risks**:
  - Listener teardown ordering across `multi/primary/session` destruction can produce use-after-free if mishandled.
- **Study notes**: Inspect create/destroy listener callback ordering and whether duplicate card-add events are deduplicated.

### FILE: `sources/graphics/wlroots/include/backend/drm/properties.h`
- **Purpose**: Typed storage and lookup helpers for DRM/KMS property IDs and property values/blobs/enums.
- **Important symbols/configuration**:
  - Property structs per object: `wlr_drm_connector_props`, `wlr_drm_crtc_props`, `wlr_drm_plane_props`.
  - Many fields explicitly “not guaranteed to exist” (feature probing required).
  - Color enums mirror kernel constants for `color_encoding`/`color_range`.
  - Accessors: `get_drm_*_props`, `get_drm_prop`, `get_drm_prop_blob`, `get_drm_prop_enum`, `introspect_drm_prop_range`.
- **Dependencies**: libdrm property interfaces.
- **Integration role**: Capability discovery layer feeding atomic/legacy commit building.
- **Risks**:
  - Treating optional property IDs as always present breaks on older/driver-specific stacks.
  - Blob/enumeration allocations and ownership are easy leak points.
- **Study notes**: Audit callers for robust `prop_id != 0` checks and fallback behavior when properties are absent.

### FILE: `sources/graphics/wlroots/include/backend/drm/renderer.h`
- **Purpose**: DRM-side rendering utilities for allocator/renderer init, swapchain surfaces, and blit path (notably multi-GPU copy paths).
- **Important symbols/configuration**:
  - `wlr_drm_renderer` wraps `wlr_renderer` + `wlr_allocator`.
  - `wlr_drm_surface` tracks swapchain and sync timeline point.
  - APIs: init/finish renderer/surface, `drm_surface_blit`, `drm_plane_pick_render_format`.
- **Dependencies**: wlroots renderer/allocator/swapchain/buffer/syncobj timeline abstractions.
- **Integration role**: Supplies renderable/importable buffers matching plane format constraints; supports synchronization handoff through timeline points.
- **Risks**:
  - Sync timeline misuse can cause tearing/stalls or rendering before producer completion.
  - Format selection mismatches can fail scanout/import.
- **Study notes**: Inspect how `drm_surface_blit` wires wait timeline/fence semantics and how format picking intersects plane `in_formats`.

### FILE: `sources/graphics/wlroots/include/backend/drm/util.h`
- **Purpose**: DRM utility helpers for mode timing, EDID parsing, connector status strings, CVT mode generation, and connector↔CRTC matching.
- **Important symbols/configuration**:
  - Timing/metadata: `calculate_refresh_rate`, `get_picture_aspect_ratio`, `parse_edid`, `generate_cvt_mode`.
  - Matching API: `match_connectors_with_crtcs(...)` with `UNMATCHED` sentinel.
- **Dependencies**: libdrm mode structs, wlroots output mode enums, connector struct for EDID population.
- **Integration role**: Shared low-level logic used during connector scan/probing and output mode setup.
- **Risks**:
  - Matching algorithm correctness directly affects output assignment stability and hotplug behavior.
  - EDID parsing robustness matters for malformed displays/firmware quirks.
- **Study notes**: Validate matching behavior under constrained CRTC compatibility sets and check EDID fallback defaults for missing fields.


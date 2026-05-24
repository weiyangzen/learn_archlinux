# Research: sources/graphics/wlroots/backend/drm/gen_pnpids.sh

Source group: `group-022271-84f4121b47b1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/wlroots/backend/drm/atomic.c`
- **Purpose:** Implements the atomic KMS commit path (`atomic_iface.commit`) and per-connector atomic state preparation/apply/rollback.
- **Important symbols/config:**
  - `struct atomic`, `atomic_begin/add/commit/finish` wrap `drmModeAtomicReq`.
  - Blob lifecycle helpers: `create_mode_blob`, `create_gamma_lut_blob`, `create_fb_damage_clips_blob`, `create_hdr_output_metadata_blob`, `commit_blob`, `rollback_blob`.
  - Connector flow: `drm_atomic_connector_prepare`, `drm_atomic_connector_apply_commit`, `drm_atomic_connector_rollback_commit`.
  - Commit entry: `atomic_device_commit`, exported via `atomic_iface`.
- **Dependencies:** libdrm atomic APIs, wlroots DRM structs/state, syncobj timeline export, pixman damage regions, color/HDR conversion helpers.
- **Integration role:** Core atomic backend implementation used when `drm->iface == &atomic_iface`; also reused by libliftoff path for shared connector prepare/apply logic.
- **Risks:** Several `abort()` branches for unsupported transfer functions/primaries; failure sensitivity around blob/fd cleanup; property presence assumptions (e.g., color encoding/range/in-fence) can fail commits.
- **Study notes:** Track state transitions (`prepare -> commit -> apply|rollback`) and blob ownership rules first; they are central to avoiding leaks and stale KMS objects.

## `sources/graphics/wlroots/backend/drm/backend.c`
- **Purpose:** Defines DRM backend object lifecycle and `wlr_backend_impl` hooks (`start/destroy/test/commit/get_drm_fd`).
- **Important symbols/config:**
  - `backend_impl`, `wlr_backend_is_drm`, `wlr_drm_backend_get_parent`.
  - Event handlers: session active, device change/remove, parent/session destroy.
  - Creation path: `wlr_drm_backend_create` sets listeners, event fd, feature/resource init, optional multi-GPU renderer.
- **Dependencies:** wlroots backend/session/device event system, DRM resource init/teardown, renderer init.
- **Integration role:** Entry point binding session/device to DRM internals; routes output-state testing/commit to device-level commit logic.
- **Risks:** Complex error unwinding path in create/destroy; incorrect listener removal/order would leak or UAF.
- **Study notes:** Follow create error labels and destroy ordering together; they are paired.

## `sources/graphics/wlroots/backend/drm/drm.c`
- **Purpose:** Main DRM runtime: capability probing, connector discovery/hotplug, output commit flow, CRTC allocation, page-flip event handling, leasing.
- **Important symbols/config:**
  - Capability/interface selection: `check_drm_features` (`WLR_DRM_FORCE_LIBLIFTOFF`, `WLR_DRM_NO_ATOMIC`, `WLR_DRM_NO_MODIFIERS`).
  - Commit pipeline: `drm_connector_prepare`, `drm_connector_commit_state`, `commit_drm_device`, `drm_commit`.
  - CRTC matching/allocation: `realloc_crtcs`, `match_connectors_with_crtcs`.
  - Connector lifecycle: `scan_drm_connectors`, `connect_drm_connector`, `disconnect_drm_connector`, `destroy_drm_connector`.
  - Presentation path: `handle_page_flip`, `handle_drm_event`.
- **Dependencies:** libdrm KMS APIs, wlroots output state/types, syncobj timelines, renderer/mgpu path, property utilities, EDID parsing.
- **Integration role:** Coordinates all DRM backend behavior across atomic/legacy/liftoff interfaces; bridges compositor output API to KMS.
- **Risks:** Large state machine with many mode/enable/page-flip edge cases; pending page-flip synchronization is critical; mgpu test-only shortcuts can hide runtime-only failures.
- **Study notes:** Build a mental model of per-connector state (`pending/queued/current`) and page-flip ownership (`wlr_drm_page_flip`) before modifying commit logic.

## `sources/graphics/wlroots/backend/drm/fb.c`
- **Purpose:** Imports wlroots buffers as DRM framebuffers, caches per-buffer FB objects via addons, and handles FB lifetime.
- **Important symbols/config:**
  - `drm_fb_import/create/destroy`, `drm_fb_lock/clear/move/copy`.
  - Import path includes `drmPrimeFDToHandle`, `drmModeAddFB2(WithModifiers)` fallback, handle cleanup.
  - “Poisoned buffer” addon prevents repeated failed import attempts.
- **Dependencies:** wlroots buffer/addon APIs, DRM FB APIs, DRM format set and pixel format metadata.
- **Integration role:** Shared low-level scanout import layer used by both primary/cursor/layer commit paths.
- **Risks:** BO handle management must avoid leaks/double-close; poisoning can mask transient issues if conditions later change.
- **Study notes:** Pay attention to addon ownership semantics: FB object is attached to source buffer and reused across imports.

## `sources/graphics/wlroots/backend/drm/gen_pnpids.sh`
- **Purpose:** Build-time generator converting `pnp.ids` to a C switch (`get_pnp_manufacturer`).
- **Important symbols/config:** `PNP_ID` macro encoding 3-char manufacturer ID; script expects `< pnp.ids > pnpids.c`.
- **Dependencies:** POSIX shell, hwdata `pnp.ids`.
- **Integration role:** Supplies vendor lookup used during EDID parsing for human-readable monitor make.
- **Risks:** Strict input assumption (`id` length == 3) aborts generation on malformed lines.
- **Study notes:** This is purely generated source plumbing; runtime behavior lives in `util.c` EDID parsing.

## `sources/graphics/wlroots/backend/drm/legacy.c`
- **Purpose:** Implements legacy (non-atomic) KMS commit interface (`legacy_iface.commit`) including modeset/pageflip/cursor/gamma handling.
- **Important symbols/config:**
  - Validation: `legacy_crtc_test` (no scaling/crop; FB layout stability across non-modeset flips).
  - Commit: `legacy_crtc_commit` uses `drmModeSetCrtc`, `drmModePageFlip`, legacy cursor APIs, DPMS, VRR property.
  - Gamma helper: `drm_legacy_crtc_set_gamma`.
- **Dependencies:** legacy DRM uAPI, wlroots output/color transform state.
- **Integration role:** Fallback path selected when atomic unavailable/disabled.
- **Risks:** Legacy constraints are strict; feature parity gaps (e.g., image description/HDR metadata not supported); cursor path depends on temporary BO handle extraction.
- **Study notes:** Compare with atomic path to identify intentionally unsupported behaviors and compatibility fallbacks.

## `sources/graphics/wlroots/backend/drm/libliftoff.c`
- **Purpose:** Atomic commit implementation using libliftoff plane assignment/composition (`liftoff_iface`).
- **Important symbols/config:**
  - Lifecycle: `init`, `finish`, per-CRTC plane registration.
  - Property setup: `set_plane_props`, `set_layer_props`, `add_connector`.
  - Commit path: `commit` builds atomic req, calls `liftoff_output_apply`, then KMS atomic commit.
  - Feedback: `update_layer_feedback`, `connector_update_layers_feedback`.
- **Dependencies:** libliftoff, libdrm atomic APIs, shared atomic connector prep/apply helpers, wlroots output layer state.
- **Integration role:** Optional optimization backend for hardware plane usage and composition fallback decisions.
- **Risks:** Dual property-setting paths (liftoff layer state + explicit atomic props) increase complexity; blob cleanup for per-layer damage clips must stay balanced.
- **Study notes:** Understand layer acceptance/feedback semantics (`accepted`, `needs_composition`) for compositor plane-allocation decisions.

## `sources/graphics/wlroots/backend/drm/meson.build`
- **Purpose:** DRM backend build wiring, dependency gating, generated sources, optional libliftoff integration.
- **Important symbols/config:**
  - Required deps: `hwdata`, `libdisplay-info`, session feature.
  - Optional dep: `libliftoff >= 0.4.0`, sets `HAVE_LIBLIFTOFF_0_5`.
  - Generates `pnpids.c` via `gen_pnpids.sh`.
- **Dependencies:** Meson dependency resolution and feature flags (`backends`, `features`, options).
- **Integration role:** Controls whether DRM backend and liftoff codepaths are compiled/available.
- **Risks:** Build-time feature skew can change runtime behavior significantly (legacy vs atomic vs liftoff availability).
- **Study notes:** Map config flags to `check_drm_features` runtime env toggles for full behavior matrix.

## `sources/graphics/wlroots/backend/drm/monitor.c`
- **Purpose:** Watches session for new DRM cards and dynamically attaches new DRM backends into a multi-backend setup.
- **Important symbols/config:**
  - `drm_backend_monitor_create/destroy`.
  - Listener handlers for `add_drm_card`, session/primary/multi destroy.
- **Dependencies:** session hotplug events, `wlr_drm_backend_create`, `wlr_multi_backend_add`.
- **Integration role:** Enables runtime expansion for hotplugged DRM devices (not just connectors on one device).
- **Risks:** Listener teardown ordering must be correct to avoid dangling monitor on backend/session destruction.
- **Study notes:** Distinguish this “new DRM device” hotplug handling from connector hotplug in `drm.c`.

## `sources/graphics/wlroots/backend/drm/properties.c`
- **Purpose:** Discovers and reads DRM object properties; maps property names into wlroots property-id structs.
- **Important symbols/config:**
  - Name→field maps: `connector_info`, `crtc_info`, `plane_info` (must remain sorted for `bsearch`).
  - Scanners/getters: `get_drm_*_props`, `get_drm_prop`, `get_drm_prop_blob`, `get_drm_prop_enum`, `introspect_drm_prop_range`.
- **Dependencies:** libdrm property/object APIs.
- **Integration role:** Foundational introspection layer used by all commit/resource code.
- **Risks:** Map ordering drift breaks `bsearch`; missing properties are tolerated implicitly so callers must guard per-property usage.
- **Study notes:** Any newly used KMS property must be added here (with sorted insertion) and consumed defensively.

## `sources/graphics/wlroots/backend/drm/renderer.c`
- **Purpose:** Multi-GPU copy/blit support: create renderer/allocator, per-plane swapchain surfaces, and blit source buffers into scanout-capable local buffers.
- **Important symbols/config:**
  - `init_drm_renderer`, `finish_drm_renderer`.
  - Surface lifecycle: `init_drm_surface`, `finish_drm_surface`.
  - Blit path: `drm_surface_blit` with optional timeline signaling.
  - Format negotiation: `drm_plane_pick_render_format`.
- **Dependencies:** wlroots renderer/allocator/swapchain/texture APIs, DRM format set utilities, syncobj timeline support.
- **Integration role:** Used when backend runs as secondary GPU (`mgpu_renderer`) to make buffers importable for KMS on target device.
- **Risks:** Format/modifier intersection failures are common hard-stop points; timeline feature availability varies by renderer/driver.
- **Study notes:** Keep separation clear between rendering capability formats and plane scanout formats; intersection logic is the key gate.

## `sources/graphics/wlroots/backend/drm/util.c`
- **Purpose:** Utility functions for mode timing, EDID parsing, connector status strings, CRTC matching algorithm, and CVT mode generation.
- **Important symbols/config:**
  - Timing/aspect: `calculate_refresh_rate`, `get_picture_aspect_ratio`, `generate_cvt_mode`.
  - EDID parsing: `parse_edid` populates make/model/serial/color/HDR capabilities.
  - Matching: `match_connectors_with_crtcs` (naive bipartite search preserving prior assignments when possible).
- **Dependencies:** libdisplay-info (EDID/CVT), DRM mode flags/types, generated PNP lookup.
- **Integration role:** Shared support for connector setup and allocation decisions across DRM backend.
- **Risks:** Recursive matching can scale poorly with many connectors/CRTCs (though typical counts are low); EDID parsing failures degrade metadata/capability detection.
- **Study notes:** The matching routine optimizes both coverage and minimal reassignment, which explains “keep old configuration” behavior in realloc paths.


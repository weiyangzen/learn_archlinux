# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/kms/gstkmsbufferpool.c

Source group: `group-024571-e753430e91d3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/kms/gstkmsallocator.c`
- **Purpose:** Implements a custom `GstAllocator` (`GstKMSAllocator`) that creates/imports KMS framebuffer-backed memory (`GstKMSMemory`) and bridges DUMB buffers, DRM FB IDs, and DMABuf.
- **Important symbols/config:**
  - `GST_KMS_MEMORY_TYPE`, `gst_is_kms_memory()`, `gst_kms_memory_get_fb_id()`
  - `PROP_DRM_FD` (construct-only); allocator duplicates (`dup`) external DRM fd.
  - `gst_kms_allocator_bo_alloc()`, `gst_kms_allocator_dmabuf_import()`, `gst_kms_allocator_dmabuf_export()`
  - `gst_kms_allocator_add_fb()` chooses `drmModeAddFB2WithModifiers` vs `drmModeAddFB2`.
  - Cache helpers: `gst_kms_allocator_cache()`, `gst_kms_allocator_get_cached()`, `gst_kms_allocator_clear_cache()`.
- **Dependencies:** GStreamer core/allocators (`gstdmabuf`, `gstdrmdumb`), libdrm KMS/PRIME ioctls, `gstkmsutils` format conversion.
- **Integration role:** Central memory bridge for `kmssink` and `gstkmsbufferpool`; ensures each displayed memory has a valid `fb_id`.
- **Risks:**
  - Cache uses `qdata` on upstream memory with explicit “not tee safe” FIXME.
  - DRM/GEM handle lifecycle is delicate; import path must avoid double close (handled manually).
  - Assumes DUMB allocator + linear modifier for allocation path.
- **Study notes:** Track ownership transitions carefully (`transfer-full` comments, weak refs, `gst_memory_unref` destroy notify).

---

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/kms/gstkmsallocator.h`
- **Purpose:** Public/private interface for KMS allocator/memory objects.
- **Important symbols/config:**
  - `GstKMSMemory` fields: `fb_id`, `bo`, `bo_map`, `bo_map_refs`.
  - API for BO alloc, DMABuf import/export, cache lookup/maintenance.
- **Dependencies:** `gst/gst.h`, `gst/video/video.h`; implementation relies on DRM DUMB/DMABuf internals.
- **Integration role:** Contract used by sink and buffer pool to obtain displayable memory.
- **Risks:** Exposes low-level memory API; misuse of returned object ownership can leak FBs/handles.
- **Study notes:** Distinguish `GstMemory*` vs `GstKMSMemory*` call sites; many APIs assume KMS memory type.

---

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/kms/gstkmsbufferpool.c`
- **Purpose:** `GstVideoBufferPool` specialization that allocates KMS-backed frames, optionally exports as DMABuf.
- **Important symbols/config:**
  - Options exposed: `VIDEO_META`, `KMS_BUFFER`, `KMS_PRIME_EXPORT`.
  - `set_config` validates caps; rejects non-linear modifier for DUMB allocation.
  - `alloc_buffer` calls `gst_kms_allocator_bo_alloc()` and optional `dmabuf_export`.
- **Dependencies:** GStreamer video meta/caps handling, `gstkmsallocator`, DRM modifier constants.
- **Integration role:** Pool used by `kmssink` for internal upload and upstream allocation proposals.
- **Risks:**
  - `KMS_BUFFER` option declared but not implemented behavior-wise.
  - PRIME export failure is non-fatal; falls back to dumb memory with warning.
- **Study notes:** Pool requires allocator injection; without KMS allocator config fails hard.

---

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/kms/gstkmsbufferpool.h`
- **Purpose:** Type definitions and option constants for KMS buffer pool.
- **Important symbols/config:**
  - `GST_BUFFER_POOL_OPTION_KMS_BUFFER` (documented as not implemented).
  - `GST_BUFFER_POOL_OPTION_KMS_PRIME_EXPORT` for DMABuf export request.
- **Dependencies:** `gst/video/video.h`, `gstkmssink.h`.
- **Integration role:** Used by sink and potentially upstream elements negotiating pool options.
- **Risks:** Option names are API surface; behavior mismatch (esp. KMS_BUFFER) can confuse integrators.
- **Study notes:** Header docs encode intended semantics; implementation only partially matches.

---

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/kms/gstkmsedid.c`
- **Purpose:** Minimal EDID parser to detect CTA HDR static metadata support and extract key HDR values.
- **Important symbols/config:**
  - EDID offsets/tags (`EDID_OFFSET_EXT_COUNT`, CTA extension/static HDR tags).
  - `gst_kms_parse_hdr_metadata()` parses CTA data blocks, extracts EOTF/metadata type and luminance-derived fields.
  - `gst_kms_edid_parse()` validates EDID header/length, iterates extensions.
- **Dependencies:** `<math.h>` (`pow`), fixed-width integer types, used by sink HDR path.
- **Integration role:** Gate for enabling HDR infoframe programming in `kmssink`.
- **Risks:**
  - Parser is intentionally narrow (HDR-focused); returns `-1` for many non-target cases.
  - Some length checks are minimal; robustness depends on valid EDID blob.
- **Study notes:** Derived from Weston's unmerged patch; behavior intentionally simplified.

---

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/kms/gstkmsedid.h`
- **Purpose:** Declares HDR metadata struct and EDID parse API.
- **Important symbols/config:** `struct gst_kms_hdr_static_metadata` and `gst_kms_edid_parse(...)`.
- **Dependencies:** `stddef.h`, `stdint.h`.
- **Integration role:** Shared contract between EDID parser and sink HDR logic.
- **Risks:** Struct fields are small integer types; parser writes computed luminance into `uint16_t` fields (precision/range limitations).
- **Study notes:** Header comment explicitly states modified behavior: “return -1 if no HDR in EDID”.

---

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/kms/gstkmssink.c`
- **Purpose:** Full KMS/DRM video sink element (`kmssink`) implementation: device discovery, mode/plane setup, caps negotiation, buffer import/copy/display, sync, HDR metadata push.
- **Important symbols/config:**
  - Lifecycle: `gst_kms_sink_start/stop`, rendering: `gst_kms_sink_show_frame`.
  - Capabilities probing: `get_drm_caps()` (`DUMB_BUFFER`, PRIME import/export, async page flip).
  - Caps construction and filtering via plane formats/modifiers (`ensure_allowed_caps`, `create_dma_drm_caps`, `create_raw_caps`).
  - Buffer handling: direct KMS mem, DMABuf import (`gst_kms_sink_import_dmabuf`), fallback copy to dumb buffer.
  - HDR: `gst_kms_sink_set_hdr10_caps`, `gst_kms_push_hdr_infoframe`, EDID-based support gating.
  - Properties include device selection, connector/plane IDs, custom DRM props, external fd, skip-vsync, scaling/modeset controls.
- **Dependencies:** GStreamer video sink/overlay/allocators/meta/caps APIs, libdrm (modesetting/planes/properties/vblank/pageflip), internal allocator/pool/utils/edid modules.
- **Integration role:** Core plugin entry (`GST_PLUGIN_DEFINE`) and runtime orchestrator tying all KMS modules together.
- **Risks:**
  - Non-atomic KMS property programming for HDR; race/tearing behavior may differ across drivers.
  - Fallback behavior toggles `can_scale` on plane-set failures; may hide driver-specific scaling constraints.
  - External fd precedence/invalidations can be surprising if mixed with `driver-name`/`bus-id`.
  - Sync path can block on poll/event handling; `skip-vsync` exists to mitigate double-sync cases.
- **Study notes:** This file is the control plane; allocator/pool files are data plane helpers. Follow start -> set_caps -> propose_allocation/show_frame paths first.

---

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/kms/gstkmssink.h`
- **Purpose:** Declares `GstKMSSink` state layout and type registration.
- **Important symbols/config:**
  - Stores DRM ids/fd/caps flags, negotiation state (`vinfo`, `vinfo_drm`, `allowed_caps`), pool/allocator, render rectangles, sync poll fd, HDR state.
- **Dependencies:** `gstvideosink.h`, `video-hdr.h`.
- **Integration role:** Shared state contract for sink implementation and compile-time type checks.
- **Risks:** Large mutable struct with mixed concerns; lock discipline is required for display geometry/rect fields.
- **Study notes:** Good map of subsystem responsibilities (KMS core, buffer mgmt, overlay, HDR).

---

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/kms/gstkmsutils.c`
- **Purpose:** Utility layer for DRM<->GStreamer format mapping, rough bpp/height helpers, caps template creation, display PAR estimation.
- **Important symbols/config:**
  - `format_map[]` ordered by “decreasing quality”.
  - `gst_video_format_from_drm()` / `gst_drm_format_from_video()`.
  - `gst_kms_sink_caps_template_fill()` merges raw formats with `GST_VIDEO_DMA_DRM_CAPS_MAKE`.
  - `gst_video_calculate_device_ratio()` approximates device PAR via predefined ratio map.
- **Dependencies:** GStreamer video/caps API, `drm_fourcc.h`.
- **Integration role:** Shared by sink/allocator for format translation and caps exposure.
- **Risks:**
  - Mapping table completeness determines negotiated format coverage.
  - `gst_drm_bpp_from_drm` defaulting to 32 for unknown formats can mislead callers if used for sizing assumptions.
- **Study notes:** Keep this file synchronized with evolving DRM fourcc and GStreamer format support.

---

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/kms/gstkmsutils.h`
- **Purpose:** Public prototypes for KMS utility helpers.
- **Important symbols/config:** Format conversion, bpp/height helpers, caps template builder, device ratio calculator.
- **Dependencies:** `gst/video/video.h`.
- **Integration role:** Shared interface across KMS module sources.
- **Risks:** Consumers may over-trust helper outputs (especially approximate PAR and generic bpp logic).
- **Study notes:** Minimal header; behavior specifics are all in `.c`.

---

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/kms/meson.build`
- **Purpose:** Build wiring for `kms` plugin (`gstkms` shared library).
- **Important symbols/config:**
  - Source/header lists include allocator, bufferpool, edid, sink, utils.
  - Linux-only guard: `if host_system != 'linux' subdir_done()`.
  - Dependency gate: `libdrm >= 2.4.108`, optional `-lm`.
  - Plugin registered into `plugins` only if `libdrm_dep.found()`.
- **Dependencies:** Meson build system, GStreamer deps (`gstbase`, `gstvideo`, `gstallocators`), libdrm.
- **Integration role:** Controls whether kmssink is compiled/installed and included in plugin sources metadata.
- **Risks:** Feature silently absent when `kms` option/libdrm unmet; downstream packaging must ensure `kms` option and libdrm version.
- **Study notes:** Build-time dependency and OS gating explain runtime availability differences across platforms.


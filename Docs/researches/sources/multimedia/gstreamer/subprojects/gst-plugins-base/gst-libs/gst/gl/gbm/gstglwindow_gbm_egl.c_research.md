# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/gl/gbm/gstglwindow_gbm_egl.c

Source group: `group-024756-8242056947c6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `gstgl_gbm_utils.c`
**Purpose**
- Low-level GBM/DRM helper layer for GL-on-GBM path: enum-to-name conversion, pixel format metadata (depth/bpp), GBM BO to DRM framebuffer binding, and DRM node autodiscovery via GUdev.

**Important symbols / configuration**
- `gst_gl_gbm_get_name_for_drm_connector()`, `gst_gl_gbm_get_name_for_drm_encoder()`: logging/diagnostics string mapping.
- `gst_gl_gbm_format_to_string()`, `gst_gl_gbm_depth_from_format()`, `gst_gl_gbm_bpp_from_format()`: central format lookup tables; normalize legacy `GBM_BO_FORMAT_*` aliases.
- `gst_gl_gbm_drm_fb_get_from_bo()`: one-time `drmModeAddFB()` per BO; caches `GstGLDRMFramebuffer` in `gbm_bo` user data.
- `gst_gl_gbm_drm_fb_destroy_callback()`: paired cleanup with `drmModeRmFB()`.
- `gst_gl_gbm_find_and_open_drm_node()`: scans udev `drm` subsystem, picks `/dev/dri/card*`, opens with `O_RDWR|O_CLOEXEC`.

**Dependencies**
- libdrm (`drmMode*`), GBM (`gbm_bo_*`, `gbm_device_*`), GLib/GObject, GUdev, GStreamer logging/macros, POSIX `open/close`.

**Integration role**
- Shared utility backend used by GBM display/window implementations for mode setup and scanout framebuffer lifecycle.

**Risks**
- Format tables are manual and can drift from driver-supported formats.
- `gst_gl_gbm_get_name_for_drm_encoder()` lacks null assert (unlike connector helper), so caller must ensure non-null.
- DRM autodetect may pick first card node, not necessarily intended GPU in multi-GPU systems.

**Study notes**
- BO user-data caching pattern is critical: avoids duplicate `drmModeAddFB()` and ties framebuffer removal to BO lifetime safely.
- `depth` vs `bpp` distinction is explicitly handled for DRM FB creation.

---

### `gstgl_gbm_utils.h`
**Purpose**
- Private GBM utility header exposing helper APIs and `GstGLDRMFramebuffer` struct.

**Important symbols / configuration**
- `struct _GstGLDRMFramebuffer { struct gbm_bo *bo; guint32 fb_id; }`
- Public-to-module utility declarations for connector/encoder naming, format metadata, FB acquisition, DRM node discovery.

**Dependencies**
- Includes GBM, libdrm core+mode, GStreamer core headers.

**Integration role**
- Contract between GBM display/window code and utility implementation.

**Risks**
- Header guard name/comment mismatch (`__GST_GL_GBM_PRIVATE_H__` vs trailing comment text) is cosmetic but confusing.
- Exposed struct is minimal; callers rely on utility for lifecycle, not direct ownership management.

**Study notes**
- API surface is intentionally narrow and procedural; no ownership annotations, so call-site discipline matters.

---

### `gstgldisplay_gbm.c`
**Purpose**
- Implements `GstGLDisplayGBM` (a `GstGLDisplay` subtype) that owns DRM/GBM device state and chooses connector/mode/CRTC.

**Important symbols / configuration**
- GObject hooks: `gst_gl_display_gbm_finalize()`, `gst_gl_display_gbm_get_handle()`.
- DRM setup pipeline:
  - `gst_gl_display_gbm_setup_drm()`
  - connector selection (optionally by name)
  - mode choice (preferred else largest area)
  - encoder/CRTC resolution via `gst_gl_gbm_find_crtc_id_for_*`.
- GBM setup: `gst_gl_display_gbm_setup_gbm()`/shutdown.
- Environment variables:
  - `GST_GL_GBM_DRM_DEVICE` (explicit DRM node)
  - `GST_GL_GBM_DRM_CONNECTOR` (name filter like `HDMI-A-1`)

**Dependencies**
- GStreamer GL display base classes, libdrm modesetting APIs, GBM device API, GLib env/object lifecycle.

**Integration role**
- Core platform display object that subsequent EGL/GBM window/context code depends on for DRM FD, mode info, connector, CRTC, and GBM device handle.

**Risks**
- If DRM setup fails, code logs warning but still proceeds to GBM setup; downstream render path must tolerate missing mode info.
- Connector matching is string-based and case-insensitive; naming differences across drivers may surprise users.
- Multi-connector/complex routing logic is heuristic; first suitable path is selected.

**Study notes**
- Design separates persistent display init (DRM+GBM) from per-window buffer/page-flip logic.
- Cleanup paths are robust and centralized (`shutdown_*` + `finalize`).

---

### `gstgldisplay_gbm.h`
**Purpose**
- Type/interface declaration for `GstGLDisplayGBM`.

**Important symbols / configuration**
- GType macros for casting/type checks.
- `struct _GstGLDisplayGBM` fields:
  - `drm_fd`
  - `drm_mode_resources`, `drm_mode_connector`, `drm_mode_info`
  - `crtc_index`, `crtc_id`
  - `gbm_dev`
- Constructor: `gst_gl_display_gbm_new()`.

**Dependencies**
- GBM, libdrm, GStreamer GL display base, EGL headers.

**Integration role**
- Shared state carrier for GBM-specific display internals consumed by GBM EGL window implementation.

**Risks**
- Struct internals are visible in header (not opaque), increasing coupling across compilation units.
- `GST_GL_DISPLAY_GBM_PRIVATE` macro references `priv` though struct has no `priv` field; likely legacy macro, potential confusion if used.

**Study notes**
- Reserved padding indicates ABI-forward-compat pattern typical in GStreamer objects.

---

### `gstglwindow_gbm_egl.c`
**Purpose**
- Implements `GstGLWindowGBMEGL` window backend: GBM surface management, EGL swap integration, DRM CRTC setup, async page-flip presentation loop.

**Important symbols / configuration**
- Window vfuncs: `get_window_handle`, `get_display`, `set_window_handle` (stub), `close`, `draw`.
- `gst_gl_window_gbm_init_surface()`: delayed GBM surface creation after EGL display/config are valid; uses `EGL_NATIVE_VISUAL_ID` as GBM format.
- `draw_cb()`:
  - Ensures initial BO and `drmModeSetCrtc()`
  - Invokes client draw + `swap_buffers`
  - Locks next front buffer
  - Waits for previous flip via `poll()` + `drmHandleEvent()` and `_page_flip_handler`
  - Releases old BO and schedules `drmModePageFlip()`
  - Maintains `current_bo`/`prev_bo` triple-buffer-like cycle.

**Dependencies**
- GStreamer GL window/context internals, EGL private context internals, GBM surface/BO APIs, libdrm page-flip/event APIs, POSIX `poll`.

**Integration role**
- Presentation engine connecting GL rendering to kernel modesetting scanout on GBM displays.

**Risks**
- Several error paths explicitly note inability to propagate errors to pipeline; failures may be logged but not surfaced cleanly.
- Blocking `poll(-1)` in draw path can stall on event issues.
- `set_window_handle` unsupported; external/native BO interop not implemented.
- Correctness depends on strict BO lifecycle; leaks/stalls possible if flip/event sequencing breaks.

**Study notes**
- Comments document a clear BO state machine; this is the key mental model for understanding rendering/presentation behavior.
- First-frame special case (initial `drmModeSetCrtc`) is foundational for subsequent page flips.

---

### `gstglwindow_gbm_egl.h`
**Purpose**
- Type declaration for GBM/EGL window backend object and constructor APIs.

**Important symbols / configuration**
- `GstGLWindowGBMEGL` fields:
  - `gbm_surf`
  - `current_bo`, `prev_bo`
  - `waiting_for_flip`
  - `saved_crtc`
  - `display` pointer
- APIs: `gst_gl_window_gbm_egl_new()`, `gst_gl_window_gbm_egl_create_window()`.

**Dependencies**
- GBM, GStreamer GL core, EGL headers, GBM display header.

**Integration role**
- Exposes state contract used by implementation and broader GL subsystem for GBM window creation.

**Risks**
- Public struct field visibility increases coupling.
- Macro naming has minor inconsistency (`GstGLWindowGBMEGL_Class` in one macro) that may be fragile if relied on externally.

**Study notes**
- Object stores both rendering buffers and display-mode restoration state (`saved_crtc`), aligning with close-path restoration logic.


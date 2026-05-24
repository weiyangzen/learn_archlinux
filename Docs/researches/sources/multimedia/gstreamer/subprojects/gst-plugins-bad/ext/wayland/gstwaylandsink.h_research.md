# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/wayland/gstwaylandsink.h

Source group: `group-024352-a188917d2ba6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/wayland/gstwaylandsink.c`

- **Purpose**
  - Implements the `waylandsink` GStreamer video sink element for rendering video frames to Wayland surfaces (self-created toplevel window or app-provided surface via `GstVideoOverlay`).

- **Important symbols / configuration**
  - Type/registration: `G_DEFINE_TYPE_WITH_CODE(...)`, `GST_ELEMENT_REGISTER_DEFINE(waylandsink, ...)`, `GST_PLUGIN_DEFINE(...)`.
  - Pad caps template supports both DMA-DRM and raw Wayland formats: `GST_VIDEO_DMA_DRM_CAPS_MAKE` + `GST_WL_VIDEO_FORMATS`.
  - Core virtual methods:
    - State/context: `gst_wayland_sink_change_state`, `gst_wayland_sink_set_context`
    - Negotiation/allocation: `gst_wayland_sink_get_caps`, `gst_wayland_sink_set_caps`, `gst_wayland_sink_propose_allocation`
    - Rendering: `gst_wayland_sink_show_frame`
    - Events: `gst_wayland_sink_event`
  - User-facing properties:
    - `display`, `fullscreen`, `fullscreen-output` (since 1.28), `rotate-method` (since 1.22), `drm-device` (since 1.24, construct-only), `force-aspect-ratio` (since 1.28), plus overlay `render-rectangle`.
  - Locking model:
    - `display_lock` for display discovery/context ownership.
    - `render_lock` for window/render operations.
    - Explicit ordering constraint in header: `OBJECT_LOCK` before `render_lock`.

- **Dependencies**
  - GStreamer base/video APIs (`GstBaseSink`, `GstVideoSink`, caps/meta/allocation APIs).
  - Wayland wrapper objects/APIs from `gst/wayland` (`GstWlDisplay`, `GstWlWindow`).
  - DRM fourcc and DMA-buf paths (`drm_fourcc.h`, `GstVideoInfoDmaDrm`, dmabuf pool/allocator helpers).

- **Integration role**
  - Handles context-driven embedding: queries/posts `need-context` for Wayland display handle, with fallback to creating its own display.
  - Supports both embedded and standalone rendering workflows:
    - App-provided surface via `set_window_handle`.
    - Auto-created toplevel surface in `show_frame`.
  - Negotiates formats against display-supported shm/dmabuf formats, proposes allocators/pools, and advertises crop meta when viewporter exists.

- **Risks / edge cases**
  - Changing display/window handle after initial setup is intentionally unsupported; callers must set these correctly early.
  - External surface without external display handle triggers hard error (display ownership mismatch).
  - Rendering fails if window size/render rectangle is unset for overlay-driven embedding.
  - Concurrency correctness depends on strict lock ordering and careful unlock/relock around `prepare_window_handle`.
  - Duplicate-frame suppression compares first-memory pointer identity (`last_mem == next_mem`), which is efficient but narrow.

- **Study notes**
  - Follow startup path: `NULL->READY` display acquisition (`query_context` → `need_context` → self-create).
  - Trace fallback behavior between dmabuf and shm in `set_caps` + `propose_allocation`.
  - Validate overlay embedding lifecycle with `set_window_handle` + `set_render_rectangle` before first frame.
  - Check how HDR metadata fields (`minfo`, `linfo`) are consumed downstream in Wayland window code.

---

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/wayland/gstwaylandsink.h`

- **Purpose**
  - Declares `GstWaylandSink` type, class, and instance layout used by the Wayland sink implementation.

- **Important symbols / configuration**
  - GObject type macros (`GST_TYPE_WAYLAND_SINK`, cast/check helpers).
  - Public type declaration: `GType gst_wayland_sink_get_type(void)`.
  - Registration declaration: `GST_ELEMENT_REGISTER_DECLARE(waylandsink)`.
  - `GstWaylandSink` state fields include:
    - Display/window handles and locks (`display_lock`, `render_lock`, `display`, `window`)
    - Video format state (`render_info`, `video_info`, `drm_info`, `caps`)
    - HDR info (`minfo`, `linfo`, `have_mastering_info`, `have_light_info`)
    - UI/control state (`fullscreen`, `fullscreen_output`, rotation fields, `force_aspect_ratio`)
    - Buffer tracking (`last_buffer`) and display/DRM settings (`display_name`, `drm_device`)

- **Dependencies**
  - Includes `gst/gst.h`, `gst/video/video.h`, and `gst/wayland/wayland.h` for sink/video/Wayland types.

- **Integration role**
  - Defines the sink’s internal runtime state contract shared across implementation functions.
  - Encodes synchronization expectations directly in struct comment (lock ordering rule).

- **Risks / edge cases**
  - Because key mutable runtime state is centralized here, any future field access outside established lock discipline can introduce races/deadlocks.
  - Rotation/fullscreen/caps state interactions are spread across events, properties, and render path; consistency relies on disciplined updates.

- **Study notes**
  - Map each field to where it is set/consumed in `gstwaylandsink.c` to verify lifetime and lock coverage.
  - Pay special attention to state transitions affecting `display`, `window`, and `last_buffer`.

---

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/wayland/meson.build`

- **Purpose**
  - Build definition for the Wayland sink plugin library in `gst-plugins-bad`.

- **Important symbols / configuration**
  - Source/header lists: `wl_sources = ['gstwaylandsink.c']`, `wl_headers = ['gstwaylandsink.h']`.
  - Documentation/source indexing: adds these files to `plugin_sources['waylandsink']`.
  - Conditional build gate: `if use_wayland`.
  - Library target:
    - Name: `gstwaylandsink`
    - C args include `-DGST_USE_UNSTABLE_API`
    - Dependencies: `gst_dep`, `gstvideo_dep`, `gstwayland_dep`
    - Installed to `plugins_install_dir`

- **Dependencies**
  - Requires Wayland-enabled build config (`use_wayland`) and GStreamer core/video/wayland dev deps.

- **Integration role**
  - Connects the C implementation into the plugin set (`plugins += [gstwaylandsink]`) only when Wayland support is enabled.

- **Risks / edge cases**
  - Build is silently skipped when `use_wayland` is false; downstream packaging/tests must account for conditional availability.
  - `GST_USE_UNSTABLE_API` indicates reliance on unstable interfaces, potentially increasing upgrade friction.

- **Study notes**
  - Verify where `use_wayland` is set and how feature toggles are surfaced to packagers.
  - Track `gstwayland_dep` version compatibility when updating GStreamer subprojects.


# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/fbdev/gstfbdevsink.h

Source group: `group-024567-307b7a026f26`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/fbdev/gstfbdevsink.c`

- **Purpose**
  - Implements `fbdevsink`, a `GstVideoSink` that writes decoded raw video frames directly to a Linux framebuffer device (default `/dev/fb0`) via `mmap`.
  - Uses current framebuffer mode only; no mode switching. Frames are centered/cropped to fit.

- **Important symbols / configuration**
  - Type/registration: `G_DEFINE_TYPE (GstFBDEVSink, ...)`, `GST_ELEMENT_REGISTER_DEFINE`, `GST_PLUGIN_DEFINE`.
  - Pad caps template: `VIDEO_CAPS` + `GST_VIDEO_CAPS_MAKE(...)` for RGB/BGR family formats.
  - Lifecycle hooks:
    - `gst_fbdevsink_start`: opens device, `ioctl(FBIOGET_FSCREENINFO/FBIOGET_VSCREENINFO)`, `mmap`.
    - `gst_fbdevsink_stop`: `munmap`, `close`.
  - Negotiation:
    - `gst_fbdevsink_getcaps`: derives runtime format from fb bitfields/masks and maps with `gst_video_format_from_masks`.
    - `gst_fbdevsink_setcaps`: stores width/height/fps and computes copy geometry (`cx/cy/linelen/lines/bytespp`).
  - Rendering:
    - `gst_fbdevsink_show_frame`: maps buffer read-only and line-by-line `memcpy` into framebuffer.
  - Property:
    - `device` (`ARG_DEVICE`), read/write string framebuffer path.

- **Dependencies**
  - GStreamer core/video/base sink APIs.
  - Linux framebuffer API (`linux/fb.h`, `ioctl`, `mmap`, `open/close`).
  - GLib/GObject property/type system.

- **Integration role**
  - Low-level output sink plugin in `gst-plugins-bad/sys/fbdev`, intended for systems using fbdev instead of X/Wayland/KMS sinks.
  - Negotiates raw pixel format against actual framebuffer layout, then performs CPU copy into mapped VRAM.

- **Risks / limitations**
  - Error-path resource leaks: if `ioctl`/`mmap` fails after `open`, fd is not cleaned in this function path.
  - Minimal locking (`FIXME: locking` in `getcaps`), potential race if queried during state changes.
  - Assumes stride/packing via `bytespp = line_length / xres_virtual`; may mis-handle unusual fb layouts.
  - Copy-based rendering only; no zero-copy or page-flip, so higher CPU cost.
  - No explicit frame timing control (`get_times` code is disabled).
  - No mode setting; behavior depends entirely on preconfigured framebuffer mode.
  - `stop` returns `FALSE` on `munmap`/`close` error and does not attempt best-effort continuation/cleanup.

- **Study notes**
  - Good file to understand classic GStreamer sink lifecycle (`start`/`set_caps`/`show_frame`/`stop`).
  - Pixel-format mapping logic (bitfield masks + endianness handling) is central for portability across fb formats.
  - Compare with DRM/KMS sinks to see modern replacements for fbdev paths.

---

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/fbdev/gstfbdevsink.h`

- **Purpose**
  - Declares `GstFBDEVSink` object/class and per-instance state used by the fbdev sink implementation.

- **Important symbols / configuration**
  - GObject type macros: `GST_TYPE_FBDEVSINK`, cast/check helpers.
  - Struct fields:
    - fb metadata: `fb_fix_screeninfo fixinfo`, `fb_var_screeninfo varinfo`.
    - runtime I/O: `fd`, `framebuffer`, `device`.
    - negotiated/copy geometry: `width`, `height`, `cx`, `cy`, `linelen`, `lines`, `bytespp`.
    - timing capture: `fps_n`, `fps_d`.
  - API declarations: `gst_fbdevsink_get_type()`, `GST_ELEMENT_REGISTER_DECLARE (fbdevsink)`.

- **Dependencies**
  - GStreamer headers (`gst.h`, `gstvideosink.h`, `video.h`).
  - Linux framebuffer header (`linux/fb.h`).

- **Integration role**
  - Shared contract between implementation and plugin/type system; defines all sink private runtime fields needed across lifecycle callbacks.

- **Risks / limitations**
  - State is mutable and directly stored in instance struct; thread-safety depends on external lifecycle discipline.
  - Tight compile-time dependency on `linux/fb.h` (Linux-only target).

- **Study notes**
  - Field naming aligns directly with functions in `.c`; useful for tracing negotiation-to-render data flow.

---

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/fbdev/meson.build`

- **Purpose**
  - Build-system definition for conditionally compiling/installing the `gstfbdevsink` plugin.

- **Important symbols / configuration**
  - Source lists: `fbdevsink_sources`, `fbdevsink_headers`.
  - Documentation/source indexing: `plugin_sources += { 'fbdevsink': ... }`.
  - Feature gate: `get_option('fbdev')`; `subdir_done()` when disabled.
  - Capability probe: `cc.has_header('linux/fb.h')`.
  - Hard failure path: if option explicitly enabled but header missing, `error(...)`.
  - Library target: `library('gstfbdevsink', ...)` with deps `gstbase_dep`, `gstvideo_dep`, installed to `plugins_install_dir`.

- **Dependencies**
  - Meson build environment, C compiler header check, GStreamer base/video development dependencies.

- **Integration role**
  - Ensures fbdev plugin is built only on compatible systems and honors user feature toggles.
  - Registers plugin sources into broader gst-plugins-bad build metadata.

- **Risks / limitations**
  - Linux/fbdev availability is checked only by header presence; runtime device availability is not validated at build time.
  - On non-Linux or modern systems without fbdev headers, plugin is skipped or fails when forcibly enabled.

- **Study notes**
  - This file is the gating point for portability behavior (optional plugin vs explicit build error).


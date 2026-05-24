# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/examples/va/vaenc-dynamic-reconfigure.c

Source group: `group-024670-920868db97d0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/examples/va/main.c`
- **Purpose:** GTK/X11 demo that decodes H.264 with VA (`vah264dec`) and renders VA surfaces directly into a `GtkDrawingArea` via `vaPutSurface`, avoiding CPU readback.
- **Important symbols/configuration:** `_app` state struct (`window`, `video`, `pipeline`, `sample`, `mutex`, `va_dpy`); custom `GST_MAP_VA` map flag usage; bus `context_handler()` injects `GST_VA_DISPLAY_HANDLE_CONTEXT_TYPE_STR` with `"va-display"` pointer; appsink caps forced to `video/x-raw(memory:VA)`.
- **Dependencies:** GTK3/GDK X11, Xlib, libva-x11 (`va/va_x11.h`), GStreamer core + app + video + VA plugin APIs.
- **Integration role:** Example test app under VA examples showing end-to-end VA decode + appsink sample handling + manual presentation to X11 window.
- **Risks/edge cases:** X11-only hard requirement; potential threading sensitivity across GTK main thread, appsink callback, and draw callback (mutex mitigates sample access only); `vaTerminate()` is called on cleanup path even if `vaInitialize()` failed; only first CLI input file is used.
- **Study notes:** Good reference for `NEED_CONTEXT` handling and supplying VA display handle to elements; also useful for VA memory mapping pattern (`gst_buffer_map(...GST_MAP_VA)` then cast to `VASurfaceID*`).

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/examples/va/meson.build`
- **Purpose:** Build definitions for VA example binaries in this directory.
- **Important symbols/configuration:** Guards all VA examples behind `gstva_dep.found()`; `va-x11-render` additionally gated by `gtk+-3.0`, `gtk+-x11-3.0`, `x11`, `libva-x11`; all examples compile with `-DGST_USE_UNSTABLE_API`.
- **Dependencies:** `gst_dep`, `gstvideo_dep`, `gstva_dep` broadly; `gstapp_dep` for `va-x11-render`; `gstcontroller_dep` for `multiple-vpp`; `gstbase_dep` and shared `../key-handler.c` for dynamic reconfigure tool.
- **Integration role:** Connects test/example sources to Meson so they are built only when platform/libs support VA workflows.
- **Risks/edge cases:** Uses unstable VA API define; portability of `va-x11-render` limited by X11 and libva-x11 availability.
- **Study notes:** Clear map of which sample exercises which subsystem (display/context, postproc, encoder reconfigure).

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/examples/va/multiple-vpp.c`
- **Purpose:** Demonstrates multiple VA post-processing paths from one source using `tee`, including dynamic runtime changes (color balance, orientation, sharpen control, crop animation).
- **Important symbols/configuration:** CLI flags (`--camera`, `--num-buffers`, random toggles); `_app` stores shared VA display object and control state; sync bus `context_handler()` propagates/serves VA display via `"gst-display"` in VA context; pipeline string builds dual branches with `vapostproc`.
- **Dependencies:** GStreamer core/video/controller, VA GStreamer plugin (`gst/va/gstva.h`), GLib main loop/timers, optional v4l2 source.
- **Integration role:** Stress/example for VA context sharing and runtime property/control binding interactions across multiple VA elements.
- **Risks/edge cases:** Feature availability is device/driver dependent (properties like `video-direction`, `sharpen`, color-balance interface may be absent); context timing race possible before display is discovered (`no gst display yet` path); many runtime changes are timer-driven and not synchronized to frame boundaries.
- **Study notes:** Useful patterns: `gst_object_replace()` for shared display handoff, `gst_interpolation_control_source_new()` + direct control binding for animated encoder/vpp property control.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/examples/va/vaenc-dynamic-reconfigure.c`
- **Purpose:** Interactive VA encoder reconfiguration demo: changes resolution and encoder parameters live while pipeline runs, with keyboard-driven controls.
- **Important symbols/configuration:** `TestCallbackData` (pipeline/capsfilter/encoder/probe state); global `width/height/rc_ctrl/alive`; pad probe `resolution_change_probe()` rewrites capsfilter dimensions on-the-fly; `keyboard_cb()` mutates bitrate, target usage/percentage, QP values, rate-control mode, and can force keyframe.
- **Dependencies:** GStreamer core/video, external `key-handler` helper, codec-specific VA encoders/decoders/parsers selected from `elements_map`.
- **Integration role:** Validation/example harness for dynamic VA encoder property updates and runtime caps adjustments across multiple codecs (`h264/h265/vp8/vp9/av1` + low-power variants).
- **Risks/edge cases:** Heavy reliance on codec/driver property support; hardcoded VA rate-control numeric constants reduce readability/portability; lock scope includes buffer forwarding in probe (possible latency impact); keyboard help says `[Q]VBR` but `target-percentage` condition appears to exclude QVBR path.
- **Study notes:** Good reference for deep property notify tracing (`gst_element_add_property_deep_notify_watch`) and for live caps reconfiguration through a buffer probe rather than full pipeline restart.


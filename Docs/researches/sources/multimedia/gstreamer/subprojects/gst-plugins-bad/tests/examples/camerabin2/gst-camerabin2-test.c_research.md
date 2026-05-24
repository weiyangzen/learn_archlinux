# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/examples/camerabin2/gst-camerabin2-test.c

Source group: `group-024648-13b541a0e0e1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/examples/camerabin2/gst-camera2.c`
- **Purpose:** GTK demo app for interactive testing of `camerabin` (image/video capture, zoom, format switching, live viewfinder embedding).
- **Important symbols/configuration:**  
  `camera`, `builder`, `ui_main_window` globals; `GstCameraVideoFormat formats[]`; profile builders `create_ogg_profile`, `create_webm_profile`, `create_mp4_profile`; UI callbacks (`on_captureButton_clicked`, `on_formatComboBox_changed`, etc.); bus handlers `bus_sync_callback` and `bus_callback`.
- **Dependencies:** GStreamer core/video/pbutils, GTK3, GDK X11 (`gdkx.h`/`GDK_WINDOW_XID`), Glib signals/properties.
- **Integration role:** Bridges Glade UI (`gst-camera2.ui`) to `camerabin` properties/signals (`mode`, `zoom`, `video-profile`, `start-capture`, `stop-capture`) and binds overlay window handle on `"prepare-window-handle"` element messages.
- **Risks:** X11-only behavior (`GDK_BACKEND=x11` forced); sync bus callback touches GTK/XID from non-main context (explicit FIXME); `formatComboBox` active index is not range-checked before indexing `formats[]`; weak runtime diagnostics beyond dialog/console.
- **Study notes:** Good minimal reference for dynamic encoding-profile swapping and viewfinder overlay setup in a GTK app.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/examples/camerabin2/gst-camera2.h`
- **Purpose:** Callback declaration header for the GTK builder signal handlers implemented in `gst-camera2.c`.
- **Important symbols/configuration:** Function prototypes for window delete, capture start/stop, mode toggles, viewfinder realize, format change, zoom change.
- **Dependencies:** GTK types (`GtkWidget`, `GtkButton`, `GtkToggleButton`, `GdkEvent`, `gpointer`).
- **Integration role:** Contract between Glade signal names and C callback symbols; enables `gtk_builder_connect_signals`.
- **Risks:** No compile-time enforcement that `.ui` signal signatures stay aligned beyond runtime warnings.
- **Study notes:** Pure interface file; behavior is entirely in implementation/UI XML.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/examples/camerabin2/gst-camera2.ui`
- **Purpose:** Glade-defined GTK3 UI for the demo camera app.
- **Important symbols/configuration:**  
  `mainWindow`, `viewfinderArea`, `captureButton`, `stopCaptureButton`, `formatComboBox`, `zoomScale` (`zoomadjustment` 1..10), radio buttons `imageRButton`/`videoRButton`, and signal-handler bindings matching header names.
- **Dependencies:** GTK+ 3.0 widget schema; runtime loading via `GtkBuilder`.
- **Integration role:** Defines widget IDs/signals consumed by `gst-camera2.c` for property updates and capture control.
- **Risks:** Both mode radio buttons are marked `active=True` in XML (grouping usually resolves one, but default intent is ambiguous); no UI validation/guardrails for backend capability.
- **Study notes:** Useful map for locating widget IDs used in code paths (`viewfinderArea`, `formatComboBox`, etc.).

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/examples/camerabin2/gst-camerabin2-test.c`
- **Purpose:** CLI-driven camerabin2 test harness for scripted capture, source/sink overrides, caps control, photography settings, optional X11 preview, and performance timing.
- **Important symbols/configuration:**  
  Large option table (`GOptionEntry`); mode constants `MODE_IMAGE=1`, `MODE_VIDEO=2`; pipeline lifecycle (`setup_pipeline`, `run_pipeline`, `cleanup_pipeline`); performance structs `CaptureTiming` / `CaptureTimingStats`; bus handlers (`sync_bus_callback`, `bus_callback`); encoding profile loader (`load_encoding_profile`).
- **Dependencies:** GStreamer core/video/pbutils + unstable photography interface, GLib, X11 (`Xlib`, `Xatom`), libc time/io helpers.
- **Integration role:** End-to-end exerciser for `camerabin` behavior under varied runtime configurations; generates captures, preview dumps (`test_vga.rgb`), and timing summaries for regression/performance checks.
- **Risks:** Heavy global state and async callbacks increase lifetime/threading complexity; X11-specific window path; `parse_target_values` does not validate `sscanf` field count; preview output filename is fixed and overwritten each run; `run_pipeline` has a fragile `video_source` fallback path with questionable ref/lifetime handling before later pad access.
- **Study notes:** Best file here for understanding camerabin property surface area and practical timing instrumentation around capture flow.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/examples/camerabin2/meson.build`
- **Purpose:** Example-target build wiring for the two camerabin2 test apps.
- **Important symbols/configuration:**  
  Optional deps gated by `get_option('examples')`; `camera2_args` includes `-DGST_USE_UNSTABLE_API` and `-DCAMERA_APPS_UIDIR=...`; targets `gst-camera2` and `gst-camerabin2-test`; `install: false`.
- **Dependencies:**  
  `gst-camera2`: `gtk+-3.0`, `gdk-x11-3.0`, `gstphotography_dep`, `gst_dep`, `gstvideo_dep`, `gstpbutils_dep`, `gmodule-export-2.0`.  
  `gst-camerabin2-test`: `x11`, `gstphotography_dep`, `gst_dep`, `gstvideo_dep`, `gstpbutils_dep`.
- **Integration role:** Ensures examples compile only when GUI/X11 stacks are present; injects UI-file directory macro used by `gtk_builder_add_from_file`.
- **Risks:** Hard ties to X11-era deps (not Wayland-native); examples silently omitted when deps unavailable.
- **Study notes:** Build file confirms these are non-installed developer examples, not production-installed binaries.


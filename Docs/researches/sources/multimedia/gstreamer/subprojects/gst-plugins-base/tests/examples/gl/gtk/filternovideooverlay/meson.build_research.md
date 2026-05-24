# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/examples/gl/gtk/filternovideooverlay/meson.build

Source group: `group-024865-780fdde74465`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/examples/gl/gtk/filternovideooverlay/main.cpp`

**Purpose**
- GTK + GStreamer GL example app that builds and runs a simple GPU video pipeline:
  `videotestsrc -> glupload -> glfiltercube -> glimagesink`.
- Provides a small control window to force pipeline state changes (`NULL/READY/PAUSED/PLAYING`).

**Important symbols / configuration**
- `end_stream_cb(...)`: handles `message::error`, `message::warning`, and `message::eos` by stopping pipeline, unref’ing it, and quitting GTK main loop.
- `button_state_*_cb(...)`: explicit state transition callbacks for manual control.
- `slider_fps_cb(...)`: only formats slider label text; despite comment, it does not modify pipeline framerate.
- Caps filter on source link:
  - `video/x-raw`, `width=640`, `height=480`, `framerate=25/1`, `format=RGBA`.
- Startup behavior: immediately sets pipeline to `GST_STATE_PLAYING` before `gtk_main()`.

**Dependencies**
- GStreamer core (`gst/gst.h`) and GL elements (`glupload`, `glfiltercube`, `glimagesink` plugins).
- GTK/GDK (`gtk/gtk.h`, `gdk/gdk.h`) for control UI.
- GLib signal system for bus/button/scale callbacks.

**Integration role**
- Test/example under `gst-plugins-base` GL/GTK examples, demonstrating GL filter usage without explicit video overlay embedding in a GTK widget (sink manages output window itself).

**Risks / caveats**
- Callback naming/behavior mismatch: `end_stream_cb` is also used for warnings/errors, causing immediate teardown on warning.
- Slider UI is misleading: no runtime caps renegotiation or element property update is implemented.
- No explicit GTK window destroy handler (`gtk_main_quit` on close), so close behavior may depend on toolkit defaults.
- Error paths after failed links return `-1` without unref cleanup of created objects.

**Study notes**
- If dynamic framerate is intended, inspect expected pattern (capsfilter + property updates + renegotiation).
- Compare with sibling GL GTK examples that embed sink output via video overlay for contrast with “no video overlay” approach.

---

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/examples/gl/gtk/filternovideooverlay/meson.build`

**Purpose**
- Declares the `filternovideooverlay` example executable from `main.cpp`.

**Important symbols / configuration**
- `executable('filternovideooverlay', 'main.cpp', ...)`
- Uses shared compile args: `cpp_args : [gst_plugins_base_args]`.
- Includes common dirs: `[configinc, libsinc]`.
- Links dependency bundle: `[gstgtkhelper_dep]`.
- `install: false` (example is build/test artifact, not installed).

**Dependencies**
- Meson target-level dependency on `gstgtkhelper_dep` (likely aggregates GStreamer/GTK helper linkage needed by examples).

**Integration role**
- Hooks this example into the broader gst-plugins-base Meson build graph as a non-installed test/example binary.

**Risks / caveats**
- Tight coupling to shared Meson variables (`gst_plugins_base_args`, `configinc`, `libsinc`, `gstgtkhelper_dep`); build fails if parent scope changes.

**Study notes**
- To understand exact linked libs/flags, trace where `gstgtkhelper_dep` is defined in parent Meson files.


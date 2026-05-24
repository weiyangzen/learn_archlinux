# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/examples/gl/gtk/3dvideo/mviewwidget.h

Source group: `group-024864-e0cdc33fd0a4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `main.cpp`
- **Purpose**: Demo app that plays stereoscopic video in a GTK window using a GStreamer `playbin` with GL elements, and exposes runtime controls for multiview input/output modes, flags, and downmix behavior.
- **Important symbols/configuration**:
  - `LocalState`: caches initial/default multiview input/output mode+flags.
  - `USE_GLCONVERT_FOR_INPUT` (`1`): routes input multiview control through `glviewconvert` (`input-mode-override`, `input-flags-override`) instead of `playbin` properties.
  - Bus/UI callbacks: `create_window`, `end_stream_cb`, `draw_cb`, `resize_cb`, `destroy_cb`, state button callbacks.
  - Mode/flag wiring helpers: `set_mview_mode`, `set_mview_input_mode`, `set_mview_output_mode`, `input_flags_changed`, `output_flags_changed`, `downmix_method_changed`.
  - `detect_mode_from_uri`: heuristic URI-name parsing for SBS/HSBS defaults.
- **Dependencies**:
  - GTK3/GDK, Cairo draw signal path.
  - GStreamer core/video/GL, overlay APIs, `playbin`, `glupload ! glcolorconvert ! glviewconvert ! glimagesink`.
  - X11 threading init behind `GDK_WINDOWING_X11`.
  - Local helper headers: `gstgtk.h`, `mviewwidget.h`.
- **Integration role**: Top-level executable entrypoint for this example; creates pipeline + custom sink bin; binds custom `GstMViewWidget` UI to GStreamer properties for live stereoscopic tuning.
- **Risks / caveats**:
  - `message::warning` is connected to `end_stream_cb`, but that callback only handles EOS/ERROR, so warnings are ignored despite hookup.
  - URI-based mode detection is filename-fragile (`SBS`, `HSBS`, `half` substrings only).
  - Strong reliance on element names (`viewconvert`, `sink`) and property availability; pipeline description changes can silently break controls.
  - Some manual unref/state teardown paths are duplicated; safe here but easy to regress in edits.
- **Study notes**:
  - Good reference for `gst_video_overlay` embedding in GTK and for handling HiDPI render rectangles.
  - Shows practical use of enum nick strings (`active-id`) to bridge GTK combo boxes and GObject enum properties.

### `meson.build`
- **Purpose**: Builds the non-installed `3dvideo` test/example executable from `main.cpp` and `mviewwidget.c`.
- **Important symbols/configuration**:
  - `executable('3dvideo', [...])`.
  - `cpp_args : [gst_plugins_base_args]`.
  - Include dirs: `configinc`, `libsinc`.
  - Dependencies: `gstgtkhelper_dep`, `gstgl_dep`, `x11_dep`.
  - `install: false` indicates test/example-only artifact.
- **Dependencies**: Meson targets supplied by parent gst-plugins-base build system; especially GL + GTK helper + X11 support.
- **Integration role**: Registers this example in the local build graph under GStreamer GL GTK test examples.
- **Risks / caveats**:
  - Hard dependency on `x11_dep` may constrain non-X11 environments unless upstream conditionally defines it.
- **Study notes**:
  - Minimal template for wiring mixed C/C++ example sources against gst-plugins-base internal dependency objects.

### `mviewwidget.c`
- **Purpose**: Implements `GstMViewWidget`, a GTK grid-based custom control panel for multiview mode flags and optional output downmix selection.
- **Important symbols/configuration**:
  - GObject type: `G_DEFINE_TYPE (GstMViewWidget, ..., GTK_TYPE_GRID)`.
  - Properties:
    - `is-output` (construct-only): toggles input vs output UI variant.
    - `mode-selector` (readable): exposes combo widget to external code.
    - `flags` (`GstVideoMultiviewFlags`): bitmask mirrored to toggles.
    - `downmix-mode` (`GstGLStereoDownmix`): output-only combo.
  - UI/build helpers: `combo_box_from_enum`, `link_button_to_flag`, `sync_flags`, `sync_downmix`.
  - Signal/notify flow guards with `mv->synching` to avoid feedback loops while programmatically updating widgets.
- **Dependencies**:
  - GTK widgets/signals.
  - GObject property system and enum/flags reflection APIs.
  - GStreamer video multiview enums and GL stereo downmix enums.
- **Integration role**: Reusable UI component consumed by `main.cpp`; emits property notifications that are mapped to pipeline/sink runtime property updates.
- **Risks / caveats**:
  - Uses dynamic closures (`ToggleClosure`) per toggle; freed via `g_signal_connect_data` destroy notifier (correct, but editing this pattern incorrectly can leak).
  - `mode` field exists in struct but is not managed as a property here; external code interacts via `mode-selector` directly.
  - Enum-value lookup assumes `active-id` always maps to a valid nick; guarded with `g_return_val_if_fail`, so invalid IDs fail silently in non-debug flows.
- **Study notes**:
  - Clear example of exposing internal GTK subwidgets via readable GObject property for composition.
  - Good pattern for mapping enum types to combo-box entries using `value_nick` as stable IDs.

### `mviewwidget.h`
- **Purpose**: Declares `GstMViewWidget` type, cast/check macros, instance/class structs, and constructor API.
- **Important symbols/configuration**:
  - Type macros: `GST_TYPE_MVIEW_WIDGET`, `GST_MVIEW_WIDGET(...)`, etc.
  - Struct fields define internal widget handles (`mode_selector`, toggle buttons, `downmix_combo`) plus state (`flags`, `downmix_mode`, `synching`, `is_output`).
  - Public API: `gst_mview_widget_get_type()`, `gst_mview_widget_new(gboolean is_output)`.
- **Dependencies**:
  - GTK/GDK, GStreamer core/video, GStreamer GL (`GstGLStereoDownmix`).
- **Integration role**: Contract between the custom widget implementation and consuming code (`main.cpp`), including direct access to `mode_selector` used by the example.
- **Risks / caveats**:
  - Exposes full instance struct publicly (not opaque), so external code can couple to internals and make refactors harder.
  - Legacy macro style (`G_TYPE_INSTANCE_GET_CLASS`) reflects older GObject patterns.
- **Study notes**:
  - Useful when tracing which UI subcontrols are intended for external wiring vs internal sync logic.


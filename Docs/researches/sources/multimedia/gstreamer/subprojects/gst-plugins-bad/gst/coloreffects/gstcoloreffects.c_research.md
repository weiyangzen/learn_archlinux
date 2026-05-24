# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/coloreffects/gstcoloreffects.c

Source group: `group-024445-c5665d419805`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/coloreffects/gstchromahold.c`
- **Purpose**: Implements `chromahold` video filter element that preserves one target hue and desaturates other colors to grayscale in-place.
- **Important symbols/config**
  - GObject properties: `target-r`, `target-g`, `target-b` (`0..255`), `tolerance` (`0..180`).
  - Format caps limited to packed 32-bit RGB(A)/xRGB variants on sink/src pads.
  - Core funcs: `rgb_to_hue()`, `hue_dist()`, `gst_chroma_hold_process_xrgb()`.
  - Runtime hooks: `start`, `set_info`, `before_transform`, `transform_frame_ip`.
- **Dependencies**: `GstVideoFilter`/`GstBaseTransform`, `GstVideoFrame` APIs, GLib mutex/thread logging.
- **Integration role**: One of two elements registered by the `coloreffects` plugin; negotiation selects process function by `GstVideoFormat`.
- **Risks / edge cases**
  - If target color is grayscale (`r==g==b`), hue becomes `G_MAXUINT`; processing path then desaturates everything (effectively “hold nothing”).
  - Processing runs under object mutex for full frame loop, which may serialize property updates and reduce parallel throughput.
  - `get_property` reads fields without lock; usually acceptable but technically can observe concurrent updates.
- **Study notes**: Grayscale conversion uses fixed-point weights (approx BT.601-style luma). `tolerance` is hue-distance in degrees on a circular 0..359 domain.

---

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/coloreffects/gstchromahold.h`
- **Purpose**: Declares `GstChromaHold` type/state and registration macros.
- **Important symbols/config**
  - Instance state: negotiated `format/width/height`, target RGB/tolerance, cached `hue`, function pointer `process`.
  - Concurrency primitive: per-instance `GMutex lock`.
- **Dependencies**: `gst/gst.h`, `gst/video/video.h`, `gst/video/gstvideofilter.h`.
- **Integration role**: Shared ABI between `gstchromahold.c` and plugin registration unit.
- **Risks**: Struct fields are mutable across streaming/property threads; correctness depends on lock discipline in `.c`.

---

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/coloreffects/gstcoloreffects.c`
- **Purpose**: Implements `coloreffects` LUT-based filter with named presets (`none`, `heat`, `sepia`, `xray`, `xpro`, `yellowblue`).
- **Important symbols/config**
  - `GstColorEffectsPreset` enum type registration via `gst_color_effects_preset_get_type()`.
  - Large static 768-byte RGB LUTs (256 entries × 3 channels) per preset.
  - `map_luma` mode:
    - `TRUE`: map by computed luma to LUT RGB.
    - `FALSE`: map each RGB channel independently through LUT.
  - AYUV path converts YCbCr↔RGB with fixed integer matrices and `APPLY_MATRIX`.
- **Dependencies**: GStreamer video frame APIs, object lock (`GST_OBJECT_LOCK`), fixed-point color conversion constants.
- **Integration role**: Main effect engine in plugin; chosen process fn in `set_info` for RGB-family and AYUV formats.
- **Risks / edge cases**
  - Colorimetry mismatch risk: RGB luma path uses BT.709-like coefficients, AYUV matrix constants are SDTV-style; may cause tone shifts on some content.
  - `transform_frame_ip` checks `process`/`table` partly outside lock; practical risk is low but formally racy.
  - Preset `none` returns input unchanged by setting `table=NULL` (bypass behavior).
- **Study notes**: LUTs are handcrafted from image-curve workflows; extending with custom LUT loading was anticipated in comments but not implemented.

---

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/coloreffects/gstcoloreffects.h`
- **Purpose**: Public header for `GstColorEffects` type and preset enum.
- **Important symbols/config**
  - Enum `GstColorEffectsPreset` defines six presets.
  - Instance fields: `preset`, `table`, `map_luma`, negotiated format/size, `process` callback.
- **Dependencies**: Core GStreamer and video filter headers.
- **Integration role**: Type contract for property exposure (`preset`) and plugin API marking in `.c`.
- **Risks**: Header comment labels (`GST_CLUT_PRESET_*`) differ from actual enum identifiers (`GST_COLOR_EFFECTS_PRESET_*`), which may confuse readers but not runtime behavior.

---

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/coloreffects/gstplugin.c`
- **Purpose**: Plugin entrypoint registering `coloreffects` and `chromahold` elements.
- **Important symbols/config**
  - `plugin_init()` calls `GST_ELEMENT_REGISTER(coloreffects, plugin)` and `GST_ELEMENT_REGISTER(chromahold, plugin)`.
  - `GST_PLUGIN_DEFINE` metadata: plugin name `coloreffects`, description “Color Look-up Table filters”.
- **Dependencies**: GStreamer plugin ABI and both local element headers.
- **Integration role**: Bridges compiled shared object to GStreamer registry/discovery.
- **Risks**: `ret` starts `FALSE` and uses `|=`; plugin init succeeds if either element registers, so partial registration is possible.

---

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/coloreffects/meson.build`
- **Purpose**: Build manifest for coloreffects plugin shared library.
- **Important symbols/config**
  - Sources: `gstplugin.c`, `gstcoloreffects.c`, `gstchromahold.c`.
  - Headers included in `doc_sources` and exported via `plugin_sources['coloreffects']`.
  - Feature gate: `if get_option('coloreffects').disabled() subdir_done()`.
  - Library target: `gstcoloreffects` with deps `gstbase_dep`, `gstvideo_dep`; installs into `plugins_install_dir`.
- **Dependencies**: Meson option `coloreffects`, global vars (`gst_plugins_bad_args`, `configinc`, `plugins`, `plugin_sources`).
- **Integration role**: Ensures this subplugin is conditionally built and registered in overall `gst-plugins-bad` build graph.
- **Risks**: Relies on higher-level Meson context for option/dependency definitions; misconfigured parent build files can silently skip or mislink this plugin.


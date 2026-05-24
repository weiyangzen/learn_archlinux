# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/smpte/gstsmptealpha.h

Source group: `group-025023-c55cf9a12aad`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/smpte/barboxwipes.c`
- **Purpose**: Defines SMPTE transition geometry data and registers named transition definitions (`type` ids, nicknames, descriptions) used by mask generation.
- **Important symbols/config**:
  - Large static geometry tables: `boxes_*`, `box_clock_*`, `triangles_*`.
  - `GstWipeConfig` + `wipe_config[]`: binds geometry pointer + `nobjects` + scaling (`xscale`, `yscale`, `cscale`).
  - Drawers: `gst_wipe_boxes_draw`, `gst_wipe_triangles_draw`, `gst_wipe_triangles_clock_draw`.
  - `definitions[]`: authoritative mapping from numeric transition type to name/behavior/user_data.
  - `_gst_barboxwipes_register()`: one-time registration into mask registry.
- **Dependencies**: `paint.h` painting primitives and `gstmask.h` registry interfaces; GLib (`g_once_init_*`, `MIN`).
- **Integration role**: Supplies all transition presets consumed by both `smpte` and `smptealpha` via `gst_mask_factory_new()`.
- **Risks**:
  - Data-heavy/manual tables are error-prone and hard to validate.
  - `TRIGANLE_LINEAR` enum value is misspelled and unused (maintenance smell).
  - No explicit validation that object stream layout matches `nobjects` and object type-specific stride.
- **Study notes**: Treat this as a declarative transition catalog; behavior mostly comes from table values plus paint primitives.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/smpte/gstmask.c`
- **Purpose**: Central mask registry + factory for building per-transition scalar masks (`guint32` per pixel).
- **Important symbols/config**:
  - Global registry: `static GList *masks`.
  - `_gst_mask_init()` seeds registry via `_gst_barboxwipes_register()`.
  - `_gst_mask_register()`, `gst_mask_get_definitions()`, `gst_mask_find_definition()`.
  - `gst_mask_factory_new()`: allocates `GstMask`, draws it through definition callback, optional inversion.
- **Dependencies**: GLib list/memory utilities, GStreamer logging, draw callbacks from registered definitions.
- **Integration role**: Shared backend used by `gstsmpte.c` and `gstsmptealpha.c` to obtain transition masks.
- **Risks**:
  - Registry is global and not independently thread-safe (assumes registration during init path).
  - Invert math uses `max = (1 << bpp)`; correctness depends on consistent expected value range.
- **Study notes**: Start here to understand lifecycle (`register -> factory_new -> destroy`).

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/smpte/gstmask.h`
- **Purpose**: Public/internal contract for mask definitions and mask instances.
- **Important symbols/config**:
  - `GstMaskDefinition` fields (`type`, names, draw/destroy callbacks, `user_data`).
  - `GstMask` fields (`data`, dimensions, `bpp`, `user_data`, destroy hook).
  - APIs: `_gst_mask_init`, `_gst_mask_register`, `gst_mask_factory_new`, `gst_mask_destroy`, `_gst_barboxwipes_register`.
- **Dependencies**: `gst/gst.h` and GLib types.
- **Integration role**: Shared interface layer across registry (`gstmask.c`), transition catalog (`barboxwipes.c`), and elements (`smpte*`).
- **Risks**: `user_data` is untyped (`gconstpointer`), so draw callbacks rely on strict convention.
- **Study notes**: Key file for understanding extension points if adding new transition families.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/smpte/gstsmpte.c`
- **Purpose**: `smpte` element implementation (two I420 inputs blended over time using generated mask).
- **Important symbols/config**:
  - Pads: `sink1`, `sink2`, `src`; only `I420`.
  - Properties: `type`, `border`, `depth`, `duration`, `invert`.
  - Transition enum exposed from dynamic mask definitions (`gst_smpte_transition_type_get_type`).
  - Sync/collection core: `GstCollectPads`, callback `gst_smpte_collected`.
  - Blending kernel: `gst_smpte_blend_i420`.
- **Dependencies**: GStreamer core/base/video (`collectpads`, `video info/frame`), `gstmask` backend.
- **Integration role**: Runtime compositor transition element; consumes mask definitions and paint-generated mask buffer.
- **Risks**:
  - In `gst_smpte_blend_i420`, `in2v` row advance uses `GST_VIDEO_FRAME_COMP_STRIDE(frame1, 2)` (likely typo; should use `frame2` stride).
  - Property updates (`type/depth/invert`) don’t immediately force mask rebuild except through caps/update paths.
  - No explicit locking around mutable effect state in this element.
- **Study notes**: Main execution path is `setcaps -> update_mask -> collected -> blend -> push`.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/smpte/gstsmpte.h`
- **Purpose**: Object layout and type declarations for `GstSMPTE`.
- **Important symbols/config**:
  - `GstSMPTE` fields for pads, collectpads, properties, negotiated video info, transition state (`position/end_position`), and `GstMask*`.
  - GObject/GStreamer type macros + `GST_ELEMENT_REGISTER_DECLARE(smpte)`.
- **Dependencies**: `gst/gst.h`, `gst/base/gstcollectpads.h`, `gst/video/video.h`, `gstmask.h`.
- **Integration role**: Shared struct contract between class/init code and processing callbacks.
- **Risks**: Mutable fields accessed in multiple callbacks; synchronization strategy is minimal.
- **Study notes**: Useful to map which runtime fields are persistent vs per-negotiation/per-transition.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/smpte/gstsmptealpha.c`
- **Purpose**: `smptealpha` element implementation; applies SMPTE mask to alpha channel of one stream.
- **Important symbols/config**:
  - In/out caps support AYUV + multiple packed RGBA variants; can convert I420/YV12 input into AYUV output.
  - Properties: `type`, `border`, `depth`, `position` (controllable), `invert`.
  - Dynamic processing dispatch via `smpte->process` set in `gst_smpte_alpha_set_info`.
  - Pixel kernels: macro-generated ARGB-family functions, plus `gst_smpte_alpha_process_ayuv_ayuv` and `_i420_ayuv`.
  - Timeline sync: `gst_smpte_alpha_before_transform` calls `gst_object_sync_values`.
  - Caps transform logic: `gst_smpte_alpha_transform_caps`.
- **Dependencies**: GStreamer video filter/base transform framework, `gstmask`.
- **Integration role**: Single-stream alpha-mask effect variant complementary to two-input `smpte`.
- **Risks**:
  - `PROP_INVERT` spec default uses `DEFAULT_PROP_POSITION` instead of `DEFAULT_PROP_INVERT` (works as `FALSE`, but incorrect constant).
  - `set_info` leaves `process == NULL` for unsupported format pairs; runtime then errors as not-negotiated.
  - Border/depth/position are runtime-controlled; invalid assumptions can produce abrupt alpha edges.
- **Study notes**: Good reference for format negotiation + per-format function pointer dispatch pattern.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/smpte/gstsmptealpha.h`
- **Purpose**: Object/type definition for `GstSMPTEAlpha`.
- **Important symbols/config**:
  - `GstSMPTEAlpha` fields: properties, negotiated formats/sizes, `GstMask*`, processing callback pointer.
  - Type macros + `GST_ELEMENT_REGISTER_DECLARE(smptealpha)`.
- **Dependencies**: `gst/video/gstvideofilter.h`, `gstmask.h`.
- **Integration role**: Internal ABI for class methods and transform callbacks.
- **Risks**: Function pointer `process` must be set by negotiation; unset leads to transform failure.
- **Study notes**: Minimal header; behavior details live almost entirely in `.c`.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/smpte/meson.build`
- **Purpose**: Build rules for the SMPTE plugin shared library.
- **Important symbols/config**:
  - `smpte_sources` includes both elements + mask + paint + plugin entry.
  - `smpte_headers` exported for docs/source listing.
  - Feature gate: `if get_option('smpte').disabled() subdir_done()`.
  - Library target: `library('gstsmpte', ...)` with deps `[gstvideo_dep, gst_dep, libm]`.
- **Dependencies**: Meson, GStreamer deps, math library.
- **Integration role**: Compiles and installs plugin into `plugins_install_dir`; wires docs metadata into `plugin_sources`.
- **Risks**: Feature option disables whole module silently at build-time if off.
- **Study notes**: If plugin missing at runtime, verify `-Dsmpte=` option and install dir first.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/smpte/paint.c`
- **Purpose**: Low-level rasterization primitives used to paint scalar transition masks.
- **Important symbols/config**:
  - Basic fills: `gst_smpte_paint_vbox`, `gst_smpte_paint_hbox`.
  - Triangle gradient fills:
    - Linear interpolation: `gst_smpte_paint_triangle_linear`.
    - Angular/clock interpolation: `gst_smpte_paint_triangle_clock`.
  - Composite clock box: `gst_smpte_paint_box_clock`.
  - Internal helpers/macros: Bresenham line draw, 3D line stepping in `(x,y,color)` space.
- **Dependencies**: `math.h` (`acos`, `sqrt`), GLib assertions/warnings.
- **Integration role**: Computational core invoked by wipe draw functions in `barboxwipes.c`.
- **Risks**:
  - Clock routines only support axis-aligned configurations; otherwise warnings and partial behavior.
  - Heavy use of integer arithmetic and custom stepping can introduce subtle edge artifacts.
- **Study notes**: Read together with geometry tables to see how shape descriptors map into painted gradients.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/smpte/paint.h`
- **Purpose**: Declarations for mask painting primitives.
- **Important symbols/config**: Function prototypes for box, triangle-linear, triangle-clock, and box-clock painters.
- **Dependencies**: `glib.h`.
- **Integration role**: Shared interface used by `barboxwipes.c`.
- **Risks**: No semantic constraints in API; caller must pass valid coordinates/color-depth ranges.
- **Study notes**: API is intentionally low-level; geometry semantics live in caller data tables.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/smpte/plugin.c`
- **Purpose**: Plugin entry point registering `smpte` and `smptealpha` elements.
- **Important symbols/config**:
  - `plugin_init()` with `GST_ELEMENT_REGISTER(smpte, ...)` and `GST_ELEMENT_REGISTER(smptealpha, ...)`.
  - `GST_PLUGIN_DEFINE(...)` metadata: name `smpte`, description, LGPL.
- **Dependencies**: GStreamer plugin system and element registration macros.
- **Integration role**: Runtime discovery boundary; without this file, neither element is exposed.
- **Risks**:
  - `ret |= ...` means plugin may report success if either element registers; stricter behavior would usually require both.
- **Study notes**: First stop for plugin load/registration debugging (`gst-inspect-1.0 smpte`).


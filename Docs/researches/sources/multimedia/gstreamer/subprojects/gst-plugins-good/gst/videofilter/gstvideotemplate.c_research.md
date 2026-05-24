# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/videofilter/gstvideotemplate.c

Source group: `group-025028-b2bf7fc36dd8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/videofilter/gstgamma.c`
- **Purpose:** `gamma` element (`GstVideoFilter`) applies gamma correction in-place across multiple YUV/RGB raw formats.
- **Important symbols/config:** `gamma` property (`0.01..10`, default `1.0`, controllable at runtime), `gamma_table[256]`, per-format function pointer `process`, passthrough when gamma is exactly `1.0`.
- **Dependencies:** GObject properties, `GstBaseTransform` (`before_transform`, passthrough), `GstVideoFilter` (`set_info`, `transform_frame_ip`), `gst/video/video.h`, `libm` (`pow`, `floor`).
- **Integration role:** Chooses processing path in `gst_gamma_set_info()` (planar YUV, packed YUV, packed RGB). RGB path converts RGB→YCbCr, applies gamma to luma only, then converts back.
- **Risks:** Full-frame processing occurs under object lock (property/control updates can contend). RGB conversion uses fixed SDTV matrices for all RGB formats, which may be colorimetry-inaccurate for some streams.
- **Study notes:** Good example of LUT-based per-byte transform and dynamic runtime controllable property sync via `gst_object_sync_values()`.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/videofilter/gstgamma.h`
- **Purpose:** Public type declaration/state layout for `GstGamma`.
- **Important symbols/config:** `GstGamma` struct fields: `gamma`, `gamma_table[256]`, `process` callback; type/check macros and `GST_ELEMENT_REGISTER_DECLARE(gamma)`.
- **Dependencies:** `gst/gst.h`, `gst/video/video.h`, `gst/video/gstvideofilter.h`.
- **Integration role:** Shared contract between `gstgamma.c` and plugin registration (`plugin.c`).
- **Risks:** Struct is visible in header (marked private by comment), so field layout changes may affect ABI-sensitive code that improperly inspects internals.
- **Study notes:** Minimal header; behavior lives entirely in `.c`.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/videofilter/gstvideobalance.c`
- **Purpose:** `videobalance` element adjusts contrast/brightness/hue/saturation, plus implements `GstColorBalance` interface.
- **Important symbols/config:** Properties: contrast `0..2`, brightness `-1..1`, hue `-1..1`, saturation `0..2`; LUTs `tabley[256]` and 2D chroma LUTs `tableu/tablev[256][256]`; passthrough when all defaults.
- **Dependencies:** `gst/video/colorbalance.h`, math (`cos`, `sin`, `rint`), `GstBaseTransform`, `GstVideoFilter`.
- **Integration role:** `set_info()` selects processing function by format (planar/semiplanar/packed YUV, packed RGB). `transform_caps()` restricts formats only when non-passthrough. `transform_meta()` copies only safe video-related meta tags.
- **Risks:** Processing is lock-scoped for whole frame; heavy contention possible during frequent property automation. RGB path uses fixed YCbCr matrices (possible colorimetry mismatch). Large LUT memory is manually managed.
- **Study notes:** Strong reference for combining element properties with `GstColorBalance` channel API and value remapping (`-1000..1000`).

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/videofilter/gstvideobalance.h`
- **Purpose:** Type/state declaration for `GstVideoBalance`.
- **Important symbols/config:** Fields for channels list, 4 properties, luma/chroma LUT storage, `process` callback.
- **Dependencies:** Core/video GStreamer headers.
- **Integration role:** Used by implementation and plugin registration; exposes interface-capable element type.
- **Risks:** Raw pointer table ownership (`tableu[0]` backing block) requires exact allocation/free pairing.
- **Study notes:** Header captures the memory model for LUTs (single contiguous block split into U/V tables).

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/videofilter/gstvideoflip.c`
- **Purpose:** `videoflip` element performs rotations/flips, including auto mode driven by `image-orientation` tags.
- **Important symbols/config:** Method enum mapping (`none`, `clockwise`, `rotate-180`, etc.), deprecated `method` plus `video-direction` property, state machine fields (`method`, `tag_method`, `proposed_method`, `configuring_method`, `active_method`).
- **Dependencies:** `GstVideoFilter`, `GstVideoDirection` interface, navigation/tag/meta event handling, many raw format helpers.
- **Integration role:** 
  - `transform_caps()` swaps width/height and adjusts pixel-aspect-ratio for 90°/diagonal transforms.
  - `set_info()` validates negotiated geometry and binds format-specific process function.
  - `sink_event()` ingests orientation tags; `src_event()` remaps navigation coordinates.
  - `transform_meta()` forwards/adjusts orientation-sensitive metadata via matrix transform.
- **Risks:** Very branchy, format-specific pixel loops with no SIMD; correctness is sensitive to chroma subsampling math. Method negotiation/tag precedence logic is complex and reconfigure-heavy. Some Y422 chroma averaging expressions appear suspiciously self-averaged (quality risk).
- **Study notes:** High-value file for understanding nontrivial `GstBaseTransform` behavior: caps negotiation, dynamic reconfigure, event/meta propagation, and orientation-aware interaction semantics.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/videofilter/gstvideoflip.h`
- **Purpose:** Type declaration for `GstVideoFlip` and exposed flip method enum.
- **Important symbols/config:** `GstVideoFlipMethod` includes `AUTO`; instance fields track stream/tag orientation state and selected processing callback.
- **Dependencies:** GStreamer core/video headers and `GstVideoFilter`.
- **Integration role:** Shared schema for runtime method selection and stream-level orientation behavior in `.c`.
- **Risks:** Multiple related method fields increase chance of state desynchronization if future edits miss one path.
- **Study notes:** The header documents semantic split between user-set method and tag-derived method.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/videofilter/gstvideomedian.c`
- **Purpose:** `videomedian` element applies median filtering (size 5 or 9) on I420/YV12.
- **Important symbols/config:** Properties `filtersize` (`5`/`9`) and `lum-only` (default `TRUE`); kernels `median_5` (cross neighborhood) and `median_9` (3x3 neighborhood).
- **Dependencies:** `GstVideoFilter` frame API, plane copy helpers; no external math libs.
- **Integration role:** Always filters luma plane; optionally filters chroma planes at half resolution for 4:2:0.
- **Risks:** CPU-heavy scalar implementation; no lock around property updates during transform (possible mid-stream parameter switches between frames, though expected in GStreamer). `set_property` ignores unknown IDs silently.
- **Study notes:** Clear example of plane-wise processing and chroma-subsampled dimension handling.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/videofilter/gstvideomedian.h`
- **Purpose:** Type/enum declaration for `GstVideoMedian`.
- **Important symbols/config:** `GstVideoMedianSize` enum values are literal `5` and `9`; instance stores `filtersize` and `lum_only`.
- **Dependencies:** GStreamer video filter headers.
- **Integration role:** API surface for property-backed behavior in `gstvideomedian.c`.
- **Risks:** Narrow format support (I420/YV12 only) is hardcoded in implementation/caps.
- **Study notes:** Straightforward data holder header.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/videofilter/gstvideotemplate.c`
- **Purpose:** Legacy code-generation template for old `GstVideofilter` API plugins.
- **Important symbols/config:** Old-style manual type registration, format table (`I420` only), template process function copies frame memory.
- **Dependencies:** Legacy `gstvideofilter.h` API (not modern `GstVideoFilter` style used by active sources).
- **Integration role:** Not part of current Meson source list; appears to exist as scaffold input for `make_filter`.
- **Risks:** Likely stale/non-buildable in modern tree if enabled directly; mixed historical conventions and placeholder blocks.
- **Study notes:** Historical artifact useful for understanding how `make_filter` generated older plugins.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/videofilter/make_filter`
- **Purpose:** Shell generator that instantiates a new filter `.c` from `gstvideotemplate.c`.
- **Important symbols/config:** Inputs `Objectname [srcfile]`; performs case conversions and `sed` substitutions (`Videotemplate`/`videotemplate`/`VIDEOTEMPLATE`, version token replacement).
- **Dependencies:** POSIX shell, `sed`, `tr`.
- **Integration role:** Developer utility, not runtime plugin logic.
- **Risks:** Minimal argument quoting; assumes simple object names and template layout; tied to legacy template format.
- **Study notes:** Confirms template file’s practical role in historical code generation.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/videofilter/meson.build`
- **Purpose:** Build definition for `gstvideofilter` plugin library.
- **Important symbols/config:** `vfilter_sources` includes `plugin.c`, `gstvideoflip.c`, `gstvideobalance.c`, `gstgamma.c`, `gstvideomedian.c`; gated by `get_option('videofilter')`.
- **Dependencies:** `gstbase_dep`, `gstvideo_dep`, `libm`; install into `plugins_install_dir`.
- **Integration role:** Selects active implementation set and documentation source aggregation; excludes legacy `gstvideotemplate.c`.
- **Risks:** Source list is explicit/manual; new filters need updates here or they won’t ship.
- **Study notes:** Confirms which files are production path versus historical leftovers.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/videofilter/plugin.c`
- **Purpose:** Plugin entrypoint for `videofilter` module; registers element types.
- **Important symbols/config:** `plugin_init()` calls `GST_ELEMENT_REGISTER` for `gamma`, `videobalance`, `videoflip`, `videomedian`; `GST_PLUGIN_DEFINE(...)` metadata.
- **Dependencies:** Element headers and GStreamer plugin API.
- **Integration role:** Runtime glue that exposes all four filters from one shared library.
- **Risks:** `ret` aggregation uses `|=` starting from `FALSE`; return is true if *any* registration succeeds, not necessarily all.
- **Study notes:** Central place to verify which elements are exported by this plugin.


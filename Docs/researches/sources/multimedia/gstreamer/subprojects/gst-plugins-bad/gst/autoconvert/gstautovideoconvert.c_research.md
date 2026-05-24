# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/autoconvert/gstautovideoconvert.c

Source group: `group-024436-79546126e0d2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/autoconvert/gstautoconvert.c`
- **Purpose:** Implements `autoconvert`, a generic `GstBaseAutoConvert` subclass that auto-selects a 1-in/1-out transform element by caps.
- **Important symbols/config:** `PROP_FACTORIES` (raw `GList*` of `GstElementFactory`), `PROP_FACTORY_NAMES` (`GstValueArray` names, since 1.24), `GST_BASE_AUTO_CONVERT_CLASS(...)->registers_filters = FALSE` (use dynamic factory discovery path in base class).
- **Dependencies:** `gstbaseautoconvert.h`, GObject property system, `gst/pbutils` for missing-element bus messages.
- **Integration role:** Entry-point element for broad “auto convert” behavior; configures candidate factories consumed by base-class negotiation/selection logic.
- **Risks:** `factories` can be set only once; late reconfiguration attempts are ignored with warning. Uses pointer property ownership conventions that are easy to misuse externally.
- **Study notes:** This file mostly wires properties; conversion-selection algorithm lives in `gstbaseautoconvert.c`.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/autoconvert/gstautoconvert.h`
- **Purpose:** Public type declaration/registration for `GstAutoConvert`.
- **Important symbols/config:** `G_DECLARE_FINAL_TYPE(...)`, `GST_ELEMENT_REGISTER_DECLARE(autoconvert)`.
- **Dependencies:** `gstbaseautoconvert.h`.
- **Integration role:** Makes the element visible to plugin registration and external code.
- **Risks:** Minimal; thin declaration-only header.
- **Study notes:** Confirms `autoconvert` is final and directly based on `GstBaseAutoConvert`.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/autoconvert/gstautodeinterlace.c`
- **Purpose:** Implements `autodeinterlace`, selecting deinterlace pipelines across software/GL/D3D11/CUDA paths based on caps and user properties.
- **Important symbols/config:** Property enums `layout`, `fields`, `mode`; large `EnumMap` mapping wrapper properties to backend property names/values; `gst_auto_deinterlace_register_filters()` builds ranked generator table; deep-element hooks create property bindings to chosen backend element.
- **Dependencies:** `gstautovideo.h` generator registration helper, `GstBaseAutoConvert`, GLib binding APIs, GStreamer bin deep-element callbacks.
- **Integration role:** Specialized smart bin on top of base auto-convert; picks path and keeps user-facing properties synchronized into whichever deinterlacer is active.
- **Risks:** `deep_element_removed()` removes bindings from list but does not unref/unbind collected `GBinding`s (potential leak/stale bindings). Some mappings intentionally missing (`their_name = NULL`) so properties may be ignored on HW backends. Filter tables include fallback upload/download paths with performance penalties.
- **Study notes:** Key behavior split: default properties prefer HW-rich graph; non-default properties bias to software `deinterlace` for feature coverage.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/autoconvert/gstautodeinterlace.h`
- **Purpose:** Public declaration for `GstAutoDeinterlace`.
- **Important symbols/config:** `G_DECLARE_FINAL_TYPE(...)`, `GST_ELEMENT_REGISTER_DECLARE(autodeinterlace)`.
- **Dependencies:** `gstautoconvert.h`, GStreamer core/bin headers.
- **Integration role:** Exposes type for plugin and API consumers.
- **Risks:** Minimal declaration layer.
- **Study notes:** Inheritance chain is `GstAutoDeinterlace -> GstBaseAutoConvert`.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/autoconvert/gstautovideo.c`
- **Purpose:** Shared helper to turn compact generator specs into registered “known bin” filter candidates.
- **Important symbols/config:** `GstAutoVideoFilterGenerator` consumption, `append_elements()` factory existence check + bindesc assembly, `register_known_bin()` calls `gst_base_auto_convert_register_filter(...)`.
- **Dependencies:** `gstautovideo.h`, `gstbaseautoconvert` API, element factory lookup.
- **Integration role:** Reused by `autovideoconvert`, `autodeinterlace`, `autovideoflip` to register many candidate pipelines consistently.
- **Risks:** Any missing factory aborts that candidate silently (debug log only), which can reduce available negotiation paths.
- **Study notes:** Generator terminates on all-null entry; rank ordering is delegated to base filter-info sorting.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/autoconvert/gstautovideo.h`
- **Purpose:** Defines the generator struct and registration API for video auto-bin construction.
- **Important symbols/config:** `GstAutoVideoFilterGenerator` fixed-size arrays for `first_elements`, `colorspace_converters`, `last_elements`, `filters`, plus `GstRank`.
- **Dependencies:** GStreamer core, `gstautoconvert.h`.
- **Integration role:** Contract between specialized elements and shared generator logic.
- **Risks:** Fixed array lengths (`[4]`) constrain pipeline snippet complexity.
- **Study notes:** All higher-level auto-video elements depend on this schema.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/autoconvert/gstautovideoconvert.c`
- **Purpose:** Implements `autovideoconvert`, selecting color-conversion/scale paths across CPU/GL/CUDA/D3D11 memory domains.
- **Important symbols/config:** Static `gen[]` table with ranked candidates and explicit bridge paths (`glupload/gldownload`, `cudaupload/cudadownload`, `d3d11*`).
- **Dependencies:** `gstautovideo.h` for registration, `GstBaseAutoConvert` for runtime selection.
- **Integration role:** Practical caps-driven converter/scaler dispatcher for mixed-memory pipelines.
- **Risks:** Behavior depends heavily on element availability and rank tuning; fallback upload/download paths may be expensive. Typos in pipeline element names (e.g., `"glcoloconvert"` in other files) would cause candidate drop where present.
- **Study notes:** No custom properties; all intelligence is in predefined candidate graph/rank matrix.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/autoconvert/gstautovideoconvert.h`
- **Purpose:** Public declaration for `GstAutoVideoConvert`.
- **Important symbols/config:** Final type macro + element register declare.
- **Dependencies:** GStreamer core/bin headers, `gstautoconvert.h`.
- **Integration role:** Type exposure for plugin and users.
- **Risks:** None beyond declaration correctness.
- **Study notes:** Thin wrapper header.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/autoconvert/gstautovideoflip.c`
- **Purpose:** Implements `autovideoflip`, selecting `videoflip` vs `glvideoflip` (+ conversion bridges) based on caps/memory and forwarding `video-direction`.
- **Important symbols/config:** Property `video-direction` (`GST_TYPE_VIDEO_ORIENTATION_METHOD`), deep-element add/remove hooks, simple enum passthrough transform for bindings, generator table with CPU/GL/CUDA scenarios.
- **Dependencies:** `gst/video/video.h`, `gstautovideo.h`, `GstBaseAutoConvert`, GLib bindings.
- **Integration role:** Auto-selecting orientation effect element while preserving user-facing direction control.
- **Risks:** Same binding lifecycle concern as deinterlace (`deep_element_removed()` detaches list nodes but does not unref bindings). Candidate loss when factories missing.
- **Study notes:** Property is controllable/mutable in PLAYING, so live direction changes are expected to propagate through binding.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/autoconvert/gstautovideoflip.h`
- **Purpose:** Public declaration for `GstAutoVideoFlip`.
- **Important symbols/config:** Final type declaration and registration macro.
- **Dependencies:** GStreamer core/bin, `gstautoconvert.h`.
- **Integration role:** Exposes type to plugin loader and external code.
- **Risks:** Minimal.
- **Study notes:** Mirrors pattern used by other element headers.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/autoconvert/gstbaseautoconvert.c`
- **Purpose:** Core framework for caps-driven dynamic subelement selection, activation, switching, and proxying of data/events/queries.
- **Important symbols/config:** `GstBaseAutoConvert` pad templates; `GstAutoConvertFilterInfo`; internal proxy pad type; filter registration/ordering (`rank`, name tie-break); dynamic selection path (`gst_base_auto_convert_sink_setcaps`); capability unioning (`gst_base_auto_convert_getcaps`); lazy factory discovery when subclasses set `registers_filters = FALSE`.
- **Dependencies:** GStreamer bin/pad/caps/query/event APIs, registry/factory introspection, `gst_parse_bin_from_description_full` for bindesc materialization.
- **Integration role:** Shared engine used by all autoconvert-family elements; subclasses either pre-register candidate bins or provide factory lists.
- **Risks:** Complex runtime switching and locking can be fragile under reconfigure churn. Some query paths intentionally forward when no subelement selected (may expose downstream behavior). Candidate selection relies on static caps prefiltering; runtime failures still possible during activation/link.
- **Study notes:** Most important file for behavior correctness; understand `filters_info` lifecycle, `elements` hash of internal pads, and sticky-event replay when switching elements.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/autoconvert/gstbaseautoconvert.h`
- **Purpose:** Declares base type, filter-info struct, and registration/reset API for auto-convert subclasses.
- **Important symbols/config:** `GstBaseAutoConvert` state fields (`factories`, `filters_info`, current subelement/internal pads, `elements` map); `GstAutoConvertFilterInfo`; `registers_filters` class flag.
- **Dependencies:** GStreamer core.
- **Integration role:** ABI/API contract for subclasses and plugin API marking.
- **Risks:** Macro typo in `GST_BASE_AUTO_CONVERT_GET_CLASS` references `GST_TYPE_BASE_AUTO_CONCERT` (likely typo); risky if macro used. Also legacy manual type macros rather than modern `G_DECLARE_*` pattern.
- **Study notes:** Header explains concurrency assumption (“object lock and stream lock”) for current-element pointers.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/autoconvert/meson.build`
- **Purpose:** Build integration for `gstautoconvert` plugin library and docs source listing.
- **Important symbols/config:** `autocon_sources`, `autocon_headers`, option gate `get_option('autoconvert').disabled()`, dependencies `gstbase_dep`, `gstpbutils_dep`, `gstvideo_dep`.
- **Dependencies:** Meson project globals (`plugin_sources`, `plugins_install_dir`, args/deps).
- **Integration role:** Compiles and installs plugin as `gstautoconvert`; advertises files for plugin docs metadata.
- **Risks:** Feature gating can silently omit plugin when option disabled; dependency availability determines which backends are effectively usable at runtime.
- **Study notes:** All runtime element code in this work item is packaged into one shared plugin.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/autoconvert/plugin.c`
- **Purpose:** Plugin entrypoint registering `autoconvert`, `autovideoconvert`, `autodeinterlace`, and `autovideoflip`.
- **Important symbols/config:** `plugin_init`, `GST_PLUGIN_DEFINE`, `gst_type_mark_as_plugin_api (GST_TYPE_BASE_AUTO_CONVERT, 0)`.
- **Dependencies:** Element headers and GStreamer plugin registration API.
- **Integration role:** Bridges compiled types into runtime-discoverable plugin features.
- **Risks:** `ret |= GST_ELEMENT_REGISTER(...)` with initial `FALSE` means init succeeds if *any* registration succeeds, potentially masking partial registration failure.
- **Study notes:** If strict registration integrity is required, this aggregation logic is the first place to audit.


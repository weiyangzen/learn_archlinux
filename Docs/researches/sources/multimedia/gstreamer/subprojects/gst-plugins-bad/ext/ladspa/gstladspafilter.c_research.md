# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/ladspa/gstladspafilter.c

Source group: `group-024278-76841f4a32a5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/ladspa/gstladspa.c`
- **Purpose**: Plugin entrypoint and discovery layer. Scans LADSPA shared libraries, introspects descriptors, caches metadata, and dynamically registers one GStreamer element per LADSPA descriptor.
- **Important symbols/config**:
  - `plugin_init()`: initializes debug/category, i18n, dependency tracking, LRDF init, cache load/refresh, and element registration.
  - `ladspa_plugin_path_search()` + `ladspa_plugin_directory_search()`: build search path from `LADSPA_PATH`, platform defaults, and user dirs.
  - `ladspa_describe_plugin()`: computes type name (`ladspa-*`, `ladspasrc-*`, `ladspasink-*`), counts ports, stores per-plugin `GstStructure`.
  - `ladspa_meta_all` (global): cache structure shared with class init in utils.
  - OS-specific macros: `GST_LADSPA_DEFAULT_PATH`, `GST_MODULE_SUFFIX`, optional `GST_EXTRA_MODULE_SUFFIX`.
- **Dependencies**: GLib/GModule/GStreamer core, LADSPA C API (`ladspa.h`), optional LRDF (`HAVE_LRDF`).
- **Integration role**: Bridges external LADSPA plugin ecosystem into the GStreamer registry at runtime and persists scan results via plugin cache data.
- **Risks**:
  - Duplicate-path loop uses `if (skip) break;` (stops scanning remaining paths instead of continuing).
  - Dynamic module loading from search paths may load unexpected libraries.
  - Element identity based on filename+label; collisions are handled by skip+warning.
- **Study notes**: Central control plane; concrete DSP and caps/property behavior are delegated to filter/source/sink + utils.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/ladspa/gstladspa.h`
- **Purpose**: Minimal shared header exposing global metadata cache.
- **Important symbols/config**:
  - `extern GstStructure *ladspa_meta_all;`
- **Dependencies**: GStreamer core.
- **Integration role**: Lets class init code in other compilation units read scan/cache metadata.
- **Risks**: Global mutable state; lifecycle correctness depends on plugin init ordering.
- **Study notes**: Thin ABI surface; almost all behavior lives elsewhere.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/ladspa/gstladspafilter.c`
- **Purpose**: Abstract LADSPA filter base type (transform element) for descriptors with audio in+out.
- **Important symbols/config**:
  - Type lifecycle: `gst_ladspa_filter_type_base_init/class_init/init/dispose/finalize`.
  - Data path: `transform_ip` (in-place) and `transform` (copy path), `prepare_output_buffer`.
  - Negotiation: `transform_caps`, `fixate_caps`, `setup` (sample-rate setup).
  - Registration: `ladspa_register_filter_element()`.
- **Dependencies**: `GstAudioFilter`/`GstBaseTransform`, shared LADSPA utils.
- **Integration role**: Per-descriptor dynamic subclass hooks into common utils for property mapping and DSP invocation.
- **Risks**:
  - No explicit map-failure checks on `gst_buffer_map`.
  - Sample count arithmetic assumes `F32` interleaved layout consistency.
- **Study notes**: In-place decision respects LADSPA `INPLACE_BROKEN` flag and channel-count equality.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/ladspa/gstladspafilter.h`
- **Purpose**: Filter base type declarations and macros.
- **Important symbols/config**:
  - `GstLADSPAFilter` embeds `GstAudioFilter` + `GstLADSPA`.
  - `GstLADSPAFilterClass` embeds `GstAudioFilterClass` + `GstLADSPAClass`.
  - Exported helpers: `ladspa_register_filter_element`, `gst_my_audio_filter_class_add_pad_templates`.
- **Dependencies**: GStreamer audio filter API, shared LADSPA utils types.
- **Integration role**: Connects dynamic registration path to abstract filter runtime type.
- **Risks**: Legacy `G_TYPE_INSTANCE_GET_CLASS` macro style (older GLib idiom).
- **Study notes**: Structure embedding pattern is mirrored in source/sink headers.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/ladspa/gstladspasink.c`
- **Purpose**: Abstract LADSPA sink base type for descriptors with audio inputs but no audio outputs.
- **Important symbols/config**:
  - Properties: `can-activate-push`, `can-activate-pull`, `num-buffers`.
  - Core methods: `set_caps`, `render`, `preroll`, `query`, `change_state`.
  - Registration: `ladspa_register_sink_element()`.
- **Dependencies**: `GstBaseSink`, shared LADSPA utils.
- **Integration role**: Consumes incoming audio buffers, runs LADSPA processing for side effects/control-out exposure, and can EOS after configured buffer count.
- **Risks**:
  - `render` maps input but doesn’t check map success.
  - Uses direct struct fields (`can_activate_push/pull`) from base classes; sensitive to API/internal changes.
- **Study notes**: Semantics resemble a processing fakesink with LADSPA control/output behavior.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/ladspa/gstladspasink.h`
- **Purpose**: Sink base type declarations and instance/class layout.
- **Important symbols/config**:
  - `GstLADSPASink` fields: embedded `GstLADSPA`, `GstAudioInfo`, buffer-count controls.
  - Exported helpers: `ladspa_register_sink_element`, `gst_my_base_sink_class_add_pad_template`.
- **Dependencies**: `GstBaseSink`, shared utils.
- **Integration role**: Type contract for dynamically generated sink elements.
- **Risks**: Runtime behavior depends on correct init/reset of `num_buffers_left`.
- **Study notes**: Buffer-limit EOS behavior is configurable via property.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/ladspa/gstladspasource.c`
- **Purpose**: Abstract LADSPA source base type for descriptors with audio outputs but no audio inputs.
- **Important symbols/config**:
  - Properties: `samplesperbuffer`, `is-live`, `timestamp-offset`, `can-activate-push`, `can-activate-pull`.
  - Scheduling/seek: `is_seekable`, `do_seek`, `query(CONVERT/SCHEDULING)`.
  - Production: `fill()` generates buffers, timestamps/offsets/duration, handles partial buffer at seek stop, emits one-time tags.
  - Registration: `ladspa_register_source_element()`.
- **Dependencies**: `GstBaseSrc`, audio info conversion APIs, shared LADSPA utils.
- **Integration role**: Turns LADSPA generators/oscillators/noise plugins into native GStreamer audio sources.
- **Risks**:
  - Reverse playback math and EOS stop handling are stateful and easy to regress.
  - Map/unmap calls also assume success.
- **Study notes**: Uses `GST_FORMAT_TIME` and internal sample/byte/time cursors to align seeking with generated sample positions.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/ladspa/gstladspasource.h`
- **Purpose**: Source base type declarations plus state fields for generation/seeking.
- **Important symbols/config**:
  - `GstLADSPASource` embeds `GstLADSPA`, `GstAudioInfo`, and cursor/EOS/reverse state.
  - Exported helpers: `ladspa_register_source_element`, `gst_my_base_source_class_add_pad_template`.
- **Dependencies**: `GstBaseSrc`, shared utils.
- **Integration role**: Defines per-instance generation state used by `fill()/seek`.
- **Risks**: Many mutable timing fields; correctness requires consistent state transitions.
- **Study notes**: Good file to inspect when debugging timestamp drift or seek discontinuities.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/ladspa/gstladspautils.c`
- **Purpose**: Shared LADSPA/GStreamer glue used by source/filter/sink: class introspection, port mapping, property synthesis, metadata, caps templates, setup/cleanup, and audio buffer adaptation.
- **Important symbols/config**:
  - DSP path: `gst_ladspa_transform()` (alloc/deinterleave/connect/run/interleave/free).
  - Lifecycle: `gst_ladspa_setup/cleanup`, `gst_ladspa_open/close`, activate/deactivate.
  - Class construction: `gst_ladspa_class_init/finalize` builds port maps from descriptor.
  - Property system: `gst_ladspa_object_class_install_properties`, set/get helpers, default/range derivation from LADSPA hints.
  - Metadata: `gst_ladspa_element_class_set_metadata` with optional LRDF taxonomy enrichment.
  - Caps helpers for filter/source/sink templates.
- **Dependencies**: LADSPA API, GStreamer base/audio, GModule, libm, optional LRDF.
- **Integration role**: Core abstraction layer that makes per-descriptor dynamic element classes behave like normal GStreamer elements.
- **Risks**:
  - `gst_ladspa_transform` allocates/frees per buffer; potential perf hotspot/fragmentation under real-time load.
  - No non-interleaved support; channel-order semantics intentionally weak (documented FIXME).
  - Default computations for logarithmic hints assume valid positive bounds.
- **Study notes**: Most behavior-critical file; start here for performance, property correctness, or port mapping issues.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/ladspa/gstladspautils.h`
- **Purpose**: Shared struct/function declarations for all LADSPA element flavors.
- **Important symbols/config**:
  - `GstLADSPA` runtime state (`handle`, `rate`, port buffers).
  - `GstLADSPAClass` static descriptor/mapping/count metadata.
  - Public helper APIs for transform/setup/cleanup/property/class/registration flows.
- **Dependencies**: GModule, GStreamer core/base/audio, LADSPA headers.
- **Integration role**: Common contract ensuring source/filter/sink code paths stay aligned.
- **Risks**: Struct layout tightly coupled to implementation; ABI changes ripple across all LADSPA element types.
- **Study notes**: Read with `gstladspautils.c` to understand control/audio map indirection.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/ladspa/meson.build`
- **Purpose**: Build integration for the LADSPA plugin in gst-plugins-bad.
- **Important symbols/config**:
  - Source/header lists and doc-source registration into `plugin_sources`.
  - Feature gating: `get_option('ladspa')` and header probe `cc.has_header('ladspa.h')`.
  - Optional LRDF support via `dependency('lrdf', required: get_option('ladspa-rdf'))` and `-DHAVE_LRDF`.
  - Library target `gstladspa` with deps: `gstaudio_dep`, `gstbase_dep`, `gmodule_dep`, `lrdf_dep`, `libm`.
- **Dependencies**: Meson options, LADSPA headers, optional LRDF dev package.
- **Integration role**: Controls whether plugin is built, and with what metadata-enrichment capability.
- **Risks**:
  - Explicit `enabled` LADSPA option without `ladspa.h` hard-errors build.
  - LRDF toggles behavior at compile time; runtime expectations differ across builds.
- **Study notes**: Reproducibility/debugging should record both `ladspa` and `ladspa-rdf` option states.


# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst/dsd/gstdsdconvert.c

Source group: `group-024797-2b31a53310d4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst/dsd/gstdsdconvert.c`

- **Purpose**: Implements `dsdconvert`, a `GstBaseTransform` element that converts DSD stream representation across format/layout/byte-order variants without changing DSD rate or channel count.
- **Important symbols/configuration**:
  - `G_DEFINE_TYPE (GstDsdConvert, ...)`, `GST_ELEMENT_REGISTER_DEFINE (...)`: type + element registration.
  - Static pad templates (`sink`/`src`) use `GST_DSD_CAPS_MAKE (GST_DSD_FORMATS_ALL)`.
  - Core vfuncs:
    - `gst_dsd_convert_set_caps`: parses `GstDsdInfo` in/out, enables passthrough when equal.
    - `gst_dsd_convert_transform_caps`: strips `format/layout/reversed-bytes`, re-expands via template caps.
    - `gst_dsd_convert_transform_size`: aligns size to max DSD format width between caps.
    - `gst_dsd_convert_prepare_output_buffer`: pre-adds DSD plane-offset meta for non-interleaved output.
    - `gst_dsd_convert_transform`: maps buffers, resolves plane offsets/meta, computes `need_to_reverse_bytes`, calls `gst_dsd_convert(...)`.
  - Struct fields: `in_info`, `out_info`, `input_adapter` (declared but unused in this file).
- **Dependencies**:
  - GStreamer core/base/audio APIs: `GstBaseTransform`, `GstDsdInfo`, `gst_dsd_info_from_caps`, `gst_dsd_convert`, `GstDsdPlaneOffsetMeta`.
  - Relies on DSD helpers from `<gst/audio/gstdsd.h>`.
- **Integration role**:
  - Runtime conversion node inside DSD pipelines; negotiates broad DSD caps and performs per-buffer data reshaping.
  - Works with upstream/downstream elements that provide/consume DSD plane-offset metadata for planar layouts.
- **Risks / edge cases**:
  - Non-interleaved input/output hard-fails if `GstDsdPlaneOffsetMeta` is missing.
  - `transform_size` truncates to width-aligned size; tail bytes may be dropped if upstream sizes are odd.
  - Correctness depends on `num_dsd_bytes` and channel assumptions matching actual buffer/meta contents.
  - `input_adapter` is unused; could signal unfinished buffering/alignment intent or dead field.
- **Study notes**:
  - Follow dataflow in `transform`: meta acquisition → map → byte-count derivation → output-meta completion → `gst_dsd_convert(...)`.
  - Verify how `gst_dsd_convert(...)` interprets `num_dsd_bytes` (total vs per-channel semantics) when auditing conversions.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst/dsd/gstdsdconvert.h`

- **Purpose**: Public/local declaration for the `GstDsdConvert` final type and plugin registration symbol.
- **Important symbols/configuration**:
  - `GST_TYPE_DSD_CONVERT`
  - `G_DECLARE_FINAL_TYPE (GstDsdConvert, ...)`
  - `GST_DSD_CONVERT_CAST(obj)` convenience cast macro.
  - `GST_ELEMENT_REGISTER_DECLARE (dsdconvert)` for registration linkage.
- **Dependencies**:
  - Includes `gst/gst.h`, `gst/base/gstbasetransform.h`, `gst/audio/gstdsd.h`.
- **Integration role**:
  - Connects element implementation to plugin entrypoint (`plugin.c`) and build/export system.
- **Risks / edge cases**:
  - Cast macro is unchecked C-style cast; misuse can hide type errors if used outside expected code paths.
- **Study notes**:
  - Minimal header by design; most behavior is entirely in `gstdsdconvert.c`.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst/dsd/meson.build`

- **Purpose**: Build definition for the DSD plugin module (`gstdsd`).
- **Important symbols/configuration**:
  - `dsd_sources = ['gstdsdconvert.c', 'plugin.c']`
  - `dsd_headers = ['gstdsdconvert.h']`
  - `plugin_sources += { 'dsd': pathsep.join(doc_sources) }` for plugin/doc source aggregation.
  - Feature gate: `if get_option('dsd').disabled() subdir_done()`.
  - Library target: `library('gstdsd', ..., dependencies : [audio_dep, gst_base_dep], install : true, install_dir : plugins_install_dir)`.
- **Dependencies**:
  - Meson options/environment, `audio_dep`, `gst_base_dep`, plugin install path variables from parent project.
- **Integration role**:
  - Controls whether DSD support is built/installed and wires sources into plugin packaging/doc metadata.
- **Risks / edge cases**:
  - If `dsd` option is disabled, plugin is silently omitted from build outputs.
  - Missing/incorrect parent vars (`gst_plugins_base_args`, include dirs, install dir) would break build integration.
- **Study notes**:
  - Confirm top-level option defaults for `dsd` when diagnosing “element not found” at runtime.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst/dsd/plugin.c`

- **Purpose**: Plugin entrypoint that registers the `dsdconvert` element in a GStreamer plugin named `dsd`.
- **Important symbols/configuration**:
  - `plugin_init (GstPlugin *plugin)` calls `GST_ELEMENT_REGISTER (dsdconvert, plugin)`.
  - `GST_PLUGIN_DEFINE(...)` sets plugin metadata: name `dsd`, description, version/license/package/origin.
- **Dependencies**:
  - `gstdsdconvert.h` for element registration declaration.
  - GStreamer plugin macro/runtime loader.
- **Integration role**:
  - Bridges compiled shared object to GStreamer registry so `dsdconvert` can be instantiated in pipelines.
- **Risks / edge cases**:
  - If element registration fails, plugin init fails and element is unavailable.
  - Metadata/version fields depend on build-time macros (`VERSION`, `GST_PACKAGE_NAME`, `GST_PACKAGE_ORIGIN`).
- **Study notes**:
  - Runtime discovery/debug starts here: check plugin load and registration before inspecting transform logic.


# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/autodetect/gstautodetectelements.h

Source group: `group-024972-bb731ad27c39`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/autodetect/gstautoaudiosink.c`
- **Purpose**: Implements `autoaudiosink`, a `GstAutoDetect` subclass that auto-selects a usable audio sink and forwards a `ts-offset` property to the selected child.
- **Important symbols/config**: `GstAutoAudioSink`; `PROP_TS_OFFSET`; `gst_auto_audio_sink_configure()`; `autodetect->media_klass = "Audio"`; `autodetect->flag = GST_ELEMENT_FLAG_SINK`; `GST_ELEMENT_REGISTER_DEFINE_WITH_CODE(...)`.
- **Dependencies**: GObject property system, `GstAutoDetect` base class, plugin-side `autodetect_element_init()`.
- **Integration role**: Supplies sink-specific behavior over generic detection logic in `gstautodetect.c`; exposes a normal sink pad and metadata (`"Sink/Audio"`).
- **Risks**: `configure`/property forwarding assumes selected kid supports `ts-offset`; unsupported children may emit runtime property warnings.
- **Study notes**: Compare almost 1:1 with `gstautovideosink.c`; only media class/metadata differ.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/autodetect/gstautoaudiosink.h`
- **Purpose**: Public type declaration for `GstAutoAudioSink`.
- **Important symbols/config**: GType macros, `GstAutoAudioSink` struct embedding `GstAutoDetect` plus `GstClockTimeDiff ts_offset`.
- **Dependencies**: `<gst/gst.h>`, `gstautodetect.h`.
- **Integration role**: Defines ABI/type interface used by plugin registration and class implementation.
- **Risks**: Minimal; standard GObject macro pattern.
- **Study notes**: Symmetric with `gstautovideosink.h`.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/autodetect/gstautoaudiosrc.c`
- **Purpose**: Implements `autoaudiosrc`, auto-selecting an audio source element.
- **Important symbols/config**: `gst_auto_audio_src_create_fake_element()` fallback (`audiotestsrc` live + `wave=silence`, else `fakesrc`); sets `media_klass="Audio"` and `flag=GST_ELEMENT_FLAG_SOURCE`.
- **Dependencies**: `GstAutoDetect` virtual `create_fake_element`, element factories (`audiotestsrc`, `fakesrc`).
- **Integration role**: Source-specific subclass that plugs into common detection flow and provides safer test fallback behavior.
- **Risks**: If `audiotestsrc` missing, fallback `fakesrc` likely causes negotiation failure (explicitly noted in code comments).
- **Study notes**: Useful for headless/test systems where no real audio input exists.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/autodetect/gstautoaudiosrc.h`
- **Purpose**: Public type declaration for `GstAutoAudioSrc`.
- **Important symbols/config**: Type macros and `GstAutoAudioSrc`/`GstAutoAudioSrcClass` structs.
- **Dependencies**: `<gst/gst.h>`, `gstautodetect.h`.
- **Integration role**: Declares source subclass type used during element registration and instantiation.
- **Risks**: None beyond standard C/GObject ABI coupling.
- **Study notes**: No extra fields; behavior is fully in `.c` and base class.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/autodetect/gstautodetect.c`
- **Purpose**: Core abstract auto-detection engine shared by audio/video source/sink wrappers.
- **Important symbols/config**:
  - Class: `GstAutoDetect` (`G_DEFINE_ABSTRACT_TYPE(..., GST_TYPE_BIN)`).
  - Properties: `filter-caps` (`GST_TYPE_CAPS`), `sync` (`DEFAULT_SYNC=TRUE`).
  - Lifecycle hooks: `constructed`, `dispose`, custom `change_state`.
  - Detection path: `gst_auto_detect_find_best()` scans registry by class/rank, probes candidates by setting `GST_STATE_READY`, applies caps filtering.
  - Virtuals: `configure`, `create_fake_element`.
- **Dependencies**: GStreamer registry/factory APIs, bus/message handling, ghost pads, bin child management, plugin rank semantics.
- **Integration role**: Central orchestration; subclasses only provide media/type constants and optional customization hooks.
- **Risks**:
  - `plugin_init`-time candidates are selected by metadata substring + rank; metadata quality affects outcomes.
  - `filter-caps` doc says “set before READY”, but setter does not enforce state guard.
  - Buffer sizing via `sprintf` in fake-element naming is brittle if class strings grow beyond assumed lengths.
  - Some operations assume expected static pad/property presence on candidate elements.
- **Study notes**: State transitions are key: detection runs at `NULL->READY`; reset to fake child at `READY->NULL` to keep ghost pad linkability stable.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/autodetect/gstautodetect.h`
- **Purpose**: Base class declaration for all autodetect elements.
- **Important symbols/config**:
  - `GstAutoDetect` fields: subclass config (`media_klass`, `flag`), runtime (`pad`, `filter_caps`, `sync`, `kid`, `has_sync`, class-name strings).
  - `GstAutoDetectClass` virtuals: `configure`, `create_fake_element`.
- **Dependencies**: `GstBin`, `gstautodetectelements.h`.
- **Integration role**: Defines extension points and shared runtime state used by audio/video wrappers.
- **Risks**: Internal fields are exposed in header (not opaque), so ABI-sensitive and easy to misuse by in-tree users.
- **Study notes**: Understand which fields subclasses must set before `constructed` (`media_klass`, `flag`).

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/autodetect/gstautodetectelement.c`
- **Purpose**: Initializes shared debug category for autodetect elements.
- **Important symbols/config**: `GST_DEBUG_CATEGORY (autodetect_debug)`; `autodetect_element_init()` guarded by `g_once_init_enter/leave`.
- **Dependencies**: GStreamer debug subsystem, GLib one-time init primitives.
- **Integration role**: Called from each element’s `GST_ELEMENT_REGISTER_DEFINE_WITH_CODE` to ensure debug category exists.
- **Risks**: Low; idempotent by design.
- **Study notes**: This file is glue for logging infrastructure, not element logic.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/autodetect/gstautodetectelements.h`
- **Purpose**: Shared declarations for autodetect plugin elements and debug category.
- **Important symbols/config**: `autodetect_element_init()`, `GST_ELEMENT_REGISTER_DECLARE(...)` for four elements, `GST_CAT_DEFAULT`.
- **Dependencies**: GStreamer plugin registration macros.
- **Integration role**: Common header joining per-element compilation units with plugin entrypoint.
- **Risks**: Macro-based declarations must stay consistent with actual registered type names.
- **Study notes**: This is the registration contract between element files and `gstautodetectplugin.c`.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/autodetect/gstautodetectplugin.c`
- **Purpose**: Plugin entrypoint registering autodetect elements.
- **Important symbols/config**: `plugin_init()` with `GST_ELEMENT_REGISTER(...)` for `autovideosink/src`, `autoaudiosink/src`; `GST_PLUGIN_DEFINE(...)`.
- **Dependencies**: GStreamer plugin loader and registration macros, declarations from `gstautodetectelements.h`.
- **Integration role**: Exposes the autodetect plugin module to GStreamer registry.
- **Risks**: `ret |= ...` means one success can mask later failures (partial registration still returns `TRUE`).
- **Study notes**: If strict all-or-nothing registration is desired, this aggregation logic should be reviewed.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/autodetect/gstautovideosink.c`
- **Purpose**: Implements `autovideosink`, parallel to `autoaudiosink` for video sinks.
- **Important symbols/config**: `PROP_TS_OFFSET`; `gst_auto_video_sink_configure()`; `media_klass="Video"`; sink flag; metadata `"Sink/Video"`.
- **Dependencies**: `GstAutoDetect`, GObject properties, shared autodetect init/debug.
- **Integration role**: Video-sink specialization over shared detector core.
- **Risks**: Same as audio sink: assumes selected sink supports `ts-offset`.
- **Study notes**: Good pairwise reference with audio variant for understanding intended subclass minimalism.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/autodetect/gstautovideosink.h`
- **Purpose**: Type declaration for `GstAutoVideoSink`.
- **Important symbols/config**: Standard GObject type macros; struct contains `ts_offset`.
- **Dependencies**: `gstautodetect.h`.
- **Integration role**: ABI/type interface for video sink wrapper.
- **Risks**: Low.
- **Study notes**: Mirrors audio sink header almost exactly.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/autodetect/gstautovideosrc.c`
- **Purpose**: Implements `autovideosrc`, auto-selecting a video source.
- **Important symbols/config**: `gst_auto_video_src_create_fake_element()` uses `videotestsrc` live fallback, else `fakesrc`; sets `media_klass="Video"` and source flag.
- **Dependencies**: `GstAutoDetect` virtual hook, video test/fake source factories.
- **Integration role**: Source-specific subclass that keeps pipelines operable in no-device contexts.
- **Risks**: Missing `videotestsrc` falls back to `fakesrc` with expected negotiation problems.
- **Study notes**: Symmetric with `autoaudiosrc` except no `wave` config.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/autodetect/gstautovideosrc.h`
- **Purpose**: Type declaration for `GstAutoVideoSrc`.
- **Important symbols/config**: Standard type macros and subclass/class structs.
- **Dependencies**: `gstautodetect.h`.
- **Integration role**: Declares source wrapper type for registration/use.
- **Risks**: Low.
- **Study notes**: No added fields; behavior is inherited/implemented in `.c`.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/autodetect/meson.build`
- **Purpose**: Build system definition for the `gstautodetect` plugin library.
- **Important symbols/config**:
  - `autodetect_sources`/`autodetect_headers` lists.
  - Exposes sources to docs via `plugin_sources += {'autodetect': ...}`.
  - Feature gate: `if get_option('autodetect').disabled() subdir_done()`.
  - Builds shared module `library('gstautodetect', ...)` with `gst_dep`, install to `plugins_install_dir`.
- **Dependencies**: Meson, parent variables (`plugin_sources`, `gst_plugins_good_args`, `configinc`, `gst_dep`).
- **Integration role**: Controls compilation, installation, and documentation source mapping for this plugin.
- **Risks**: Relies on upstream Meson options/variables being defined consistently; misconfigured option disables the entire subdir.
- **Study notes**: File list is the authoritative module boundary for this work item.


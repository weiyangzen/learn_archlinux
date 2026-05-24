# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/rawparse/gstaudioparse.h

Source group: `group-024487-8630714a4500`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/rawparse/README`
- **Purpose:** Minimal usage doc for deprecated `videoparse`; shows how to generate raw I420 frames and parse them back.
- **Important symbols/configuration:** Example caps/properties: `format=I420`, `width=320`, `height=240`, `framerate=30/1`.
- **Dependencies:** `gst-launch-1.0`, `videotestsrc`, `filesrc/filesink`, `videoparse`, `xvimagesink`.
- **Integration role:** User-facing quick test path validating raw byte stream -> framed video pipeline.
- **Risks:** Example hardcodes legacy sink (`xvimagesink`) and deprecated element; modern environments may differ.
- **Study notes:** Confirms `videoparse` requires explicit geometry/rate metadata when input is raw bytes.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/rawparse/gstaudioparse.c`
- **Purpose:** Implements deprecated `audioparse` as a compatibility wrapper around `rawaudioparse`.
- **Important symbols/configuration:** `GstAudioParseFormat` enum (`raw/mulaw/alaw`), properties (`format`, `raw-format`, `rate`, `channels`, `interleaved`, `channel-positions`, `use-sink-caps`), pad templates (`sink:any`, rich `src` caps).
- **Dependencies:** GStreamer core (`gst/gst.h`), audio API (`gst/audio/audio.h`), `GstBin` + ghost pads, inner element factory `rawaudioparse`.
- **Integration role:** Preserves old API/property names while translating to new property names (`pcm-format`, `sample-rate`, `num-channels`, etc.).
- **Risks:** Deprecated GLib value-array API usage is explicitly tolerated via `GLIB_DISABLE_DEPRECATION_WARNINGS`; long-term maintenance risk.
- **Study notes:** This file is almost entirely property mapping + proxying; core parsing behavior lives in `rawaudioparse`.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/rawparse/gstaudioparse.h`
- **Purpose:** Public type declaration for `GstAudioParse`.
- **Important symbols/configuration:** Standard GObject/GStreamer type macros, `GstAudioParse` struct inherits `GstBin` and stores `GstElement *rawaudioparse`.
- **Dependencies:** `gst/gst.h`.
- **Integration role:** Exposes ABI for plugin registration and element instantiation.
- **Risks:** Thin wrapper type means behavior depends on inner element availability.
- **Study notes:** Confirms architectural pattern: legacy element as bin façade over modern parser.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/rawparse/gstvideoparse.c`
- **Purpose:** Implements deprecated `videoparse` as a wrapper around `rawvideoparse`.
- **Important symbols/configuration:** Properties include format/geometry/timing (`format`, `width`, `height`, `framerate`, `pixel-aspect-ratio`), scan flags, plane controls (`strides`, `offsets`), `framesize`.
- **Dependencies:** GStreamer core/video APIs, inner `rawvideoparse`, ghost pads, `GST_TYPE_ARRAY` helpers.
- **Integration role:** Translates legacy property UX to new parser properties, including string↔array conversion for plane metadata.
- **Risks:** `PROP_OFFSETS` uses `g_object_set(..., "plane-offsets", valarray, NULL)` while `PROP_STRIDES` passes `&valarray`; inconsistency suggests potential varargs/type bug. `plugin_init`-level deprecation and deprecated value-array APIs also raise maintenance risk.
- **Study notes:** `gst_video_parse_int_valarray_from_string()`/`to_string()` are key compatibility shims for legacy comma-separated plane config.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/rawparse/gstvideoparse.h`
- **Purpose:** Public type declaration for `GstVideoParse`.
- **Important symbols/configuration:** Type macros, `GstVideoParse` struct (`GstBin` + `GstElement *rawvideoparse`), register declaration.
- **Dependencies:** `gst/gst.h`.
- **Integration role:** ABI surface for legacy video parser element.
- **Risks:** Wrapper depends fully on inner element correctness/availability.
- **Study notes:** Mirrors `gstaudioparse.h`; consistent legacy-wrapper design.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/rawparse/meson.build`
- **Purpose:** Build definition for legacy raw-parse plugin library.
- **Important symbols/configuration:** `raw_sources`, `raw_headers`, `plugin_sources['legacyrawparse']` doc mapping, feature gate `get_option('rawparse').disabled()`, output library `gstlegacyrawparse`.
- **Dependencies:** `gstbase_dep`, `gstvideo_dep`, `gstaudio_dep`, shared plugin args/include dirs.
- **Integration role:** Compiles and installs plugin into GStreamer plugin dir when `rawparse` option is enabled.
- **Risks:** Option-gated build can silently omit legacy compatibility on minimal builds.
- **Study notes:** Library name and plugin name align to “legacyrawparse”, signaling explicit legacy compatibility scope.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/rawparse/plugin.c`
- **Purpose:** Plugin entry point registering legacy parse elements.
- **Important symbols/configuration:** `plugin_init()`, `GST_ELEMENT_REGISTER(videoparse)`, `GST_ELEMENT_REGISTER(audioparse)`, `GST_PLUGIN_DEFINE(... legacyrawparse ...)`.
- **Dependencies:** GStreamer plugin API + local element headers.
- **Integration role:** Binds both wrappers into one distributable plugin.
- **Risks:** `ret` logic uses `|=` starting from `FALSE`; plugin can report success if only one registration succeeds. Typical safer semantics are all-success checks.
- **Study notes:** Functional surface is intentionally small; most behavior sits in wrapper classes and underlying raw parsers.


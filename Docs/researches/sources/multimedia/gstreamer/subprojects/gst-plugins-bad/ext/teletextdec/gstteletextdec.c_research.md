# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/teletextdec/gstteletextdec.c

Source group: `group-024340-513c7dcfd923`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/teletextdec/gstteletextdec.c`

- **Purpose**
  - Implements `teletextdec`, a GStreamer element that decodes raw teletext/VBI packets (`application/x-teletext`) into:
    - `video/x-raw, format=RGBA`
    - `text/x-raw, format=utf-8`
    - `text/x-raw, format=pango-markup`

- **Important symbols/configuration**
  - Core type: `GstTeletextDec` (`G_DEFINE_TYPE`).
  - Key properties:
    - `page` (`PROP_PAGENO`, default 100)
    - `subpage` (`PROP_SUBNO`, default -1 for all)
    - `subtitles-mode` (strip/squash lines for subtitle-style output)
    - `subtitles-template` (line formatting for text mode)
    - `font-description` (Pango output font; default `"verdana 12"`)
  - Data flow:
    - `gst_teletextdec_chain()` → `gst_teletextdec_process_telx_buffer()` → ZVBI decode/event callback queues page IDs → `gst_teletextdec_push_page()` exports/pushes output buffer.
  - Output exporters:
    - `gst_teletextdec_export_rgba_page`
    - `gst_teletextdec_export_text_page`
    - `gst_teletextdec_export_pango_page`
  - Caps negotiation:
    - `gst_teletextdec_negotiate_caps()` picks exporter based on downstream caps and sets video width/height/framerate for RGBA.
  - Teletext parsing internals:
    - Handles data unit IDs (teletext subtitle/non-subtitle, stuffing, unsupported units).
    - Uses line/frame boundary detection via `lofp` and `gst_teletextdec_line_address()`.

- **Dependencies**
  - GStreamer core/video APIs (`gst/gst.h`, `gst/video/video.h`).
  - ZVBI (`libzvbi`) for teletext decode/render (`vbi_decode`, `vbi_fetch_vt_page`, `vbi_draw_vt_page`, etc.).
  - GLib structures and sync primitives (`GQueue`, `GMutex`, `GString`, allocations).

- **Integration role**
  - Acts as a decoder plugin inside `gst-plugins-bad`, registered as `teletextdec` in `GST_PLUGIN_DEFINE`.
  - Sits after demux/parsing in pipelines and before video sinks or text consumers.
  - Supports downstream allocation negotiation via buffer pool query for RGBA path.

- **Risks / edge cases**
  - `queue_lock` is held while `gst_teletextdec_push_page()` runs (including downstream push), which can increase contention with event callback queue writes.
  - `last_ts` increments by fixed `0.04` (25 fps assumption); mixed-rate/irregular inputs may stress decoder resync behavior.
  - Error handling on malformed data units can reset frame parsing frequently; robustness depends on stream quality.
  - Subtitle text shaping is simplistic (foreground inferred from first non-space char per row).
  - `segment` event is deferred until caps negotiation; logic depends on successful negotiation before first output.

- **Study notes**
  - Start from `gst_teletextdec_chain()` and trace the state machine around `extract_data_units` + `VBI_NEW_FRAME`.
  - Compare behavior between text and RGBA branches, especially timing/caps negotiation and buffer allocation.
  - Verify thread model assumptions of ZVBI event callback vs element chain thread in real pipeline usage.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/teletextdec/gstteletextdec.h`

- **Purpose**
  - Declares the `GstTeletextDec` element type, internal frame struct, and exporter function signature.

- **Important symbols/configuration**
  - GObject/GStreamer type macros:
    - `GST_TYPE_TELETEXTDEC`, `GST_TELETEXTDEC`, `GST_IS_TELETEXTDEC`, etc.
  - `GstTeletextExportFunc`: function pointer used to switch runtime output formatter after caps negotiation.
  - `GstTeletextDec` fields capture:
    - Pads/events/timestamps
    - Teletext selection properties (`pageno`, `subno`, subtitle formatting settings)
    - ZVBI decoder state (`decoder`, `frame`, `last_ts`)
    - Queue + lock for decoded page notifications
    - Negotiated RGBA geometry and optional `GstBufferPool`

- **Dependencies**
  - Requires GStreamer headers and `libzvbi.h`.
  - Struct layout tightly coupled to implementation in `.c`.

- **Integration role**
  - Internal plugin header used by the teletext decoder implementation/build; not a general public API surface.

- **Risks / edge cases**
  - Header comment has a small typo (`mod1ify`) but no functional effect.
  - Includes forward declaration `GstTeletextOutputFormat` enum type that is not defined/used in this file snippet, which can confuse maintenance if stale.

- **Study notes**
  - Use this header as a map for element state ownership/lifetime (notably `segment`, `queue`, `buf_pool`, and `frame`).

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/teletextdec/meson.build`

- **Purpose**
  - Build definition for the teletext decoder plugin (`gstteletext` shared library).

- **Important symbols/configuration**
  - `zvbi_dep = dependency('zvbi-0.2', required: get_option('teletext'))`
    - Teletext feature gate controlled by Meson option `teletext`.
  - Source/header lists:
    - `teletext_sources = ['gstteletextdec.c']`
    - `teletext_headers = ['gstteletextdec.h']`
  - Registers docs/source mapping:
    - `plugin_sources += { 'teletext': pathsep.join(doc_sources) }`
  - Conditional plugin build:
    - Only builds `library('gstteletext', ...)` if `zvbi_dep.found()`.
  - Links against `gstvideo_dep` and `zvbi_dep`; installs into `plugins_install_dir`.

- **Dependencies**
  - Meson options/environment must provide ZVBI and GStreamer video dev dependencies.

- **Integration role**
  - Hooks this element into the broader `gst-plugins-bad` build and plugin install set.

- **Risks / edge cases**
  - If `zvbi-0.2` is missing and `teletext` option is not strictly required, plugin is silently omitted from build artifacts.
  - Runtime availability of `teletextdec` therefore depends on build-time dependency resolution.

- **Study notes**
  - Confirm `teletext` Meson option defaults in parent project to understand whether missing ZVBI is fatal or optional in your target build profile.


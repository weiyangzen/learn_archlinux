# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/musepack/gstmusepackreader.h

Source group: `group-024290-d942b6f31713`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/musepack/gstmusepackdec.c`
- **Purpose**: Implements the `musepackdec` GStreamer element (`GstElement`) that decodes Musepack streamversion 7/8 into raw PCM (`audio/x-raw`), operating in pull mode.
- **Important symbols/config**
  - `G_DEFINE_TYPE_WITH_CODE (GstMusepackDec, ...)`, `GST_ELEMENT_REGISTER_DEFINE (musepackdec, ...)`
  - Pad templates:
    - Sink: `audio/x-musepack, streamversion={7,8}`
    - Src: `audio/x-raw` with format chosen by `MPC_FIXED_POINT` (`S32` vs `F32`)
  - Core functions: `gst_musepack_stream_init`, `gst_musepackdec_loop`, `gst_musepackdec_handle_seek_event`, `gst_musepackdec_src_query`, `gst_musepackdec_change_state`
  - Segment tracked in **samples** (`GST_FORMAT_DEFAULT`), converted to/from time for events/queries.
- **Dependencies**
  - GStreamer core/audio APIs (`GstPad`, `GstSegment`, events/queries/tags, task loop)
  - libmpcdec demux/decode (`mpc_demux_init`, `mpc_demux_decode`, `mpc_demux_seek_sample`, `mpc_streaminfo_*`)
  - Reader adapter from `gstmusepackreader.c`.
- **Integration role**
  - Works as a demux+decode pull-task element: probes peer scheduling, requires seekable pull-mode upstream, then repeatedly decodes frames and pushes raw audio downstream.
  - Emits stream-start, segment, tag, EOS, and segment-done signaling for pipeline coordination.
- **Risks / study notes**
  - Pull-only (`GST_PAD_MODE_PUSH` unsupported): cannot work in push-only topologies.
  - `gst_caps_new_simple()` caps are set but not obviously unreffed afterward; verify ownership expectations to avoid leak.
  - Buffer sizing path (`MPC_DECODER_BUFFER_LENGTH * 4`) should be validated against libmpcdec frame/channel contract.
  - Segment/time conversion uses atomic `rate`; ensure seek/query races remain benign under task restarts.
  - Error paths pause task; recovery depends on upstream state transitions/seeks.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/musepack/gstmusepackdec.h`
- **Purpose**: Declares `GstMusepackDec` type, instance layout, and registration hook.
- **Important symbols/config**
  - Type macros: `GST_TYPE_MUSEPACK_DEC`, `GST_MUSEPACK_DEC(...)`, etc.
  - `GstMusepackDec` fields:
    - Pads: `srcpad`, `sinkpad`
    - Byte offset: `offset`
    - libmpcdec handles: `mpc_demux *d`, `mpc_reader *r`
    - Atomics: `bps`, `rate`
    - Segment: `GstSegment segment` in sample units.
  - `GST_ELEMENT_REGISTER_DECLARE (musepackdec)`.
- **Dependencies**
  - `mpc/mpcdec.h`, `gst/gst.h`.
- **Integration role**
  - Shared contract between decoder core and reader adapter; exposes mutable state read by reader callbacks (`offset`, pads) and decode loop (`segment`, `rate`, `bps`).
- **Risks / study notes**
  - Concurrency-sensitive fields (`offset`, `segment`) are not all atomic; relies on task/stream-lock discipline in `.c`.
  - Header comments say “bytes per sample” for `bps`, but value set as `4 * channels` (bytes per frame sample-step); naming can mislead maintainers.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/musepack/gstmusepackreader.c`
- **Purpose**: Adapts GStreamer pull-range reading to libmpcdec’s `mpc_reader` callback interface.
- **Important symbols/config**
  - Callback implementations: `read`, `seek`, `tell`, `get_size`, `canseek`; helper `peek`.
  - `gst_musepack_init_reader()` wires function pointers and `r->data = GstMusepackDec*`.
  - Read flow: `gst_pad_pull_range(dec->sinkpad, dec->offset, size, &buf)` then `gst_buffer_extract`.
- **Dependencies**
  - GStreamer pad pull API, duration query API.
  - `GstMusepackDec` shared state from `gstmusepackdec.h`.
- **Integration role**
  - Bridges upstream byte-stream access to libmpcdec demuxer so decode loop can remain sample-focused.
- **Risks / study notes**
  - `gst_musepack_reader_get_size()` allocates `GstQuery` but does not unref it; likely leak.
  - `gint64` length cast to `mpc_int32_t`: potential overflow/truncation on large files.
  - `tell()` returns `mpc_int32_t` while internal `offset` is `guint64`; same large-file limitation.
  - `canseek()` always `TRUE`; actual seekability is enforced earlier by scheduling query, but this assumption should stay aligned.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/musepack/gstmusepackreader.h`
- **Purpose**: Declares reader initialization entry point used by decoder.
- **Important symbols/config**
  - `void gst_musepack_init_reader (mpc_reader *r, GstMusepackDec *musepackdec);`
- **Dependencies**
  - Includes libmpcdec headers and decoder type definition.
- **Integration role**
  - Minimal interface boundary between decode element setup and callback implementation.
- **Risks / study notes**
  - Tight coupling to `GstMusepackDec` internals (not opaque), which simplifies integration but reduces encapsulation.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/musepack/meson.build`
- **Purpose**: Build-system wiring for optional Musepack plugin compilation in `gst-plugins-bad`.
- **Important symbols/config**
  - `mpcdec_dep = cc.find_library('mpcdec', required: get_option('musepack'))`
  - Feature gate checks `mpc_demux_init` symbol in `mpc/mpcdec.h`.
  - Builds shared plugin lib `gstmusepack` with sources:
    - `gstmusepackdec.c`
    - `gstmusepackreader.c`
  - Registers doc sources into `plugin_sources`.
- **Dependencies**
  - External `libmpcdec`
  - GStreamer audio dep (`gstaudio_dep`)
  - Project-wide compile/link args (`gst_plugins_bad_args`, `noseh_link_args`, `configinc`).
- **Integration role**
  - Ensures plugin is only built when Musepack option and required headers/symbols are available; otherwise errors only when explicitly enabled.
- **Risks / study notes**
  - Library discovery uses `find_library` + symbol check; mismatched runtime vs build-time lib versions can still cause downstream runtime issues.
  - Optional feature behavior depends on Meson option mode (`enabled/auto/disabled`), so packaging defaults matter for plugin availability.


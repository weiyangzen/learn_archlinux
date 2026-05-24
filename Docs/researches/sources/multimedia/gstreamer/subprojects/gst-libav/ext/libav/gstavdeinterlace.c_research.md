# Research: sources/multimedia/gstreamer/subprojects/gst-libav/ext/libav/gstavdeinterlace.c

Source group: `group-024207-b248135415fe`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/gstreamer/subprojects/gst-libav/ext/libav/gstavdeinterlace.c`
- **Purpose:** Implements `avdeinterlace`, a simple video filter element that deinterlaces via libavfilter `yadif`, with passthrough when deinterlacing is disabled/not needed.
- **Important symbols/configuration:** `GstFFMpegDeinterlaceMode` (`auto`, `interlaced`, `disabled`), property `mode`, `passthrough` logic in `gst_ffmpegdeinterlace_update_passthrough()`, filter graph string `buffer -> yadif -> buffersink`.
- **Dependencies:** GStreamer core/video APIs; libavcodec/libavutil/libavfilter; local helpers (`gst_ffmpeg_caps_with_codectype`, `gst_ffmpeg_avpicture_fill`).
- **Integration role:** Receives `I420` raw video, optionally rewrites `interlace-mode` to progressive on src caps, pushes processed frames downstream.
- **Risks:** Chain path ignores `process_filter_graph()` return value; potential silent bad output on filter errors. Uses legacy `AVFrame` fill/copy style and fixed caps templates (`I420`) while runtime pixfmt is inferred from caps mapping. Reconfigure path is lock-sensitive and easy to regress.
- **Study notes:** Good reference for minimal libavfilter embedding in a Gst element, including lazy graph rebuild on width/height/pixfmt changes.

## `sources/multimedia/gstreamer/subprojects/gst-libav/ext/libav/gstavdemux.c`
- **Purpose:** Generic libav-backed demuxer framework that registers many `avdemux_*` elements dynamically and outputs per-stream pads (`audio_%u`, `video_%u`).
- **Important symbols/configuration:** `GstFFMpegDemux`, `GstFFStream`, `MAX_STREAMS` (20), dual scheduling modes (push/pull), seek pipeline (`gst_ffmpegdemux_perform_seek` + `gst_ffmpegdemux_do_seek`), metadata mapping to Gst tags.
- **Dependencies:** libavformat/libavcodec/libavutil; GStreamer tasks/events/segments/flow combiner; internal protocol bridge (`gstavprotocol`), codec/caps mappers, time conversion utils.
- **Integration role:** Central ingest path from upstream bytes into FFmpeg demuxing, stream pad creation, timestamp conversion, tag/event forwarding, EOS/segment handling.
- **Risks:** `MAX_STREAMS` hard limit with array indexing by `avstream->index` can overflow assumptions on files with many streams. Complex push-mode thread/cond interaction is race-prone. `av_read_frame` error handling conflates transient errors vs EOS in some cases.
- **Study notes:** Key file for understanding gst-libav runtime plugin population, seek behavior, and event coordination between FFmpeg and GStreamer semantics.

## `sources/multimedia/gstreamer/subprojects/gst-libav/ext/libav/gstavmux.c`
- **Purpose:** Generic libav-backed muxer/formatter framework registering `avmux_*` elements dynamically and combining requested audio/video sink pads into one output stream.
- **Important symbols/configuration:** `GstFFMpegMux`, `GstFFMpegMuxPad`, collectpads-driven scheduling (`gst_ffmpegmux_collected`), properties `preload`/`maxdelay`, replacement blacklist/rank policy.
- **Dependencies:** libavformat/libavutil opt API; GStreamer collectpads/tag-setter; internal protocol bridge for writing via src pad.
- **Integration role:** Converts per-pad negotiated caps to `AVStream` parameters, writes container header, interleaves packets by earliest timestamp, writes trailer/EOS.
- **Risks:** `av_write_frame()`/some write calls have no return checking; DTS forced equal to PTS (limited for reordering/B-frames); tag-to-container metadata path is mostly disabled (`#if 0`).
- **Study notes:** Useful model of “pull from multiple sink pads, write one muxed byte stream”, but with legacy FFmpeg assumptions and limited error propagation.

## `sources/multimedia/gstreamer/subprojects/gst-libav/ext/libav/gstavprotocol.c`
- **Purpose:** Implements AVIO bridges so FFmpeg can read/write through GStreamer pads, plus a pipe-style adapter protocol for push-mode demux.
- **Important symbols/configuration:** `GstProtocolInfo`, callbacks `gst_ffmpegdata_read/write/seek`, open/close helpers, `gst_ffmpeg_pipe_read` for threaded adapter consumption.
- **Dependencies:** libavformat AVIO APIs; GStreamer pad pull/push/query and adapter; synchronization primitives from `GstFFMpegPipe`.
- **Integration role:** Foundational IO shim used by both demux and mux paths to make FFmpeg operate on Gst dataflow instead of native files/sockets.
- **Risks:** Write callback returns `0` on push failure (EOF-like) instead of explicit error code; seek semantics differ by pad direction and are only partially implemented for push behavior.
- **Study notes:** Critical interoperability layer; understanding its return-code mapping is essential when debugging strange FFmpeg open/read/write failures.

## `sources/multimedia/gstreamer/subprojects/gst-libav/ext/libav/gstavprotocol.h`
- **Purpose:** Declares protocol APIs and defines `GstFFMpegPipe` synchronization/data structure.
- **Important symbols/configuration:** `GstFFMpegPipe` fields (`tlock`, `cond`, `eos`, `srcresult`, `adapter`, `needed`) and logging lock/wait/signal macros.
- **Dependencies:** GStreamer adapter + core types; AVIO context types via included headers.
- **Integration role:** Shared contract between demux push-mode code and protocol implementation.
- **Risks:** Typo in comment (`adpater`) is harmless, but macro-based synchronization can hide ordering bugs during maintenance.
- **Study notes:** Read alongside `gstavdemux.c` push-path and `gstavprotocol.c` pipe read loop.

## `sources/multimedia/gstreamer/subprojects/gst-libav/ext/libav/gstavutils.c`
- **Purpose:** Misc shared helpers: codec long-name lookup, sample format depth, pixel-format plane/stride fill logic, aligned buffer allocation, CPU thread-count detection, codec compliance enum type registration.
- **Important symbols/configuration:** `gst_ffmpeg_init_pix_fmt_info()`, `gst_ffmpeg_avpicture_fill()`, `new_aligned_buffer()`, `gst_ffmpeg_auto_max_threads()`, `gst_av_codec_compliance_get_type()`.
- **Dependencies:** libavcodec/libavutil; platform APIs (`sysconf`, `sysctl`, env vars); GStreamer buffer/memory APIs.
- **Integration role:** Low-level utility backing demux/deinterlace/mux and codec elements for memory layout and timestamp/compliance related helpers.
- **Risks:** Manual pixfmt table is legacy and incomplete for newer formats; `av_smp_format_depth()` returns byte-depth (name can mislead as bit-depth); `g_strdup`ed pixfmt names are static-lifetime allocations.
- **Study notes:** Legacy compatibility surface; prime candidate when modern FFmpeg pixel/sample format updates cause regressions.

## `sources/multimedia/gstreamer/subprojects/gst-libav/ext/libav/gstavutils.h`
- **Purpose:** Public utility header for gst-libav internals.
- **Important symbols/configuration:** Inline time conversion helpers (`gst_ffmpeg_time_ff_to_gst`, `gst_ffmpeg_time_gst_to_ff`), AV picture helpers, thread-count helper, codec compliance enum/type, compatibility define for `AV_CODEC_CAP_ENCODER_FLUSH`.
- **Dependencies:** libavcodec/libavutil math; GStreamer core.
- **Integration role:** Shared include used across demux/mux/codec/filter sources for common conversion and utility APIs.
- **Risks:** Inline conversion relies on valid `AVRational`; guarded but callers still must provide sane bases.
- **Study notes:** Start here to understand timestamp domain translation used throughout gst-libav.

## `sources/multimedia/gstreamer/subprojects/gst-libav/ext/libav/gstavvidcmp.c`
- **Purpose:** Implements `avvideocompare` (since 1.24): two-input video comparator using libavfilter (`ssim` or `psnr`) while forwarding sink_1 frames unchanged.
- **Important symbols/configuration:** Properties `stats-file` and `method`; collectpads on `sink_1`/`sink_2`; lazy filter graph build (`init_filter_graph`) with graph string `[in1][in2]{ssim|psnr}[out];[out]buffersink`.
- **Dependencies:** GStreamer collectpads/video APIs; libavfilter buffersrc/buffersink; codec map helper for pixfmt conversion.
- **Integration role:** QA/analysis element in pipelines (metric logging) without altering primary video payload from first input.
- **Risks:** Method/stats-file are effectively immutable after graph init; filter processing failure only warns and still forwards video; strict matching requirements (size/fps/format) fail hard if streams diverge.
- **Study notes:** Good modern example of dual-input collectpads + libavfilter metric use; behavior is intentionally “measure sidecar, passthrough primary stream.”


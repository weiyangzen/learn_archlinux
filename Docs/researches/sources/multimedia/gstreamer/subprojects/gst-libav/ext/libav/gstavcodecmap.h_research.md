# Research: sources/multimedia/gstreamer/subprojects/gst-libav/ext/libav/gstavcodecmap.h

Source group: `group-024206-1a591720ffc5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-libav/ext/libav/gstav.c`
- **Purpose:** Plugin entrypoint for `gst-libav`; initializes logging/config helpers and registers libav-backed audio/video encoders, decoders, demuxers, muxers, deinterlacer, and vidcmp elements.
- **Important symbols/config:** `GST_PLUGIN_DEFINE(...)`, `plugin_init()`, `gst_ffmpeg_avcodec_is_ffmpeg()` (rejects Libav by version micro check), global `gst_avcodec_mutex`, `GST_LIBAV_ENABLE_GPL` controls plugin license string.
- **Dependencies:** GStreamer core/plugin API, FFmpeg/libavcodec/libavformat, local modules `gstavcfg`, `gstavutils`, and per-element register functions.
- **Integration role:** Central bootstrap layer; all subtype elements depend on this for registration and shared wrappers (`gst_ffmpeg_avcodec_open`, `gst_ffmpeg_av_find_stream_info`) that serialize sensitive libav calls.
- **Risks:** FFmpeg-vs-Libav detection is heuristic (`micro >= 100`), could misclassify unusual builds; global mutex can limit concurrency and become contention point.
- **Study notes:** The log bridge (`av_log_set_callback`) maps FFmpeg levels into GStreamer debug categories and strips trailing newline for cleaner log formatting.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-libav/ext/libav/gstav.h`
- **Purpose:** Shared public internal header for gst-libav core integration points.
- **Important symbols/config:** `GST_DEBUG_CATEGORY_EXTERN(ffmpeg_debug)`, register function declarations for all subcomponents, wrappers `gst_ffmpeg_avcodec_open()` / `gst_ffmpeg_av_find_stream_info()`, `GST_FFMPEG_URL_STREAMHEADER`.
- **Dependencies:** FFmpeg headers (`avcodec`, `avformat`) and GStreamer audio/video/core headers.
- **Integration role:** Contract surface used across libav element implementations.
- **Risks:** Mostly low; API drift risk if declarations and implementation diverge.
- **Study notes:** `GST_FFMPEG_URL_STREAMHEADER` defines a custom URL flag behavior used by mux/demux paths for streamheader-on-caps behavior.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-libav/ext/libav/gstavauddec.c`
- **Purpose:** Dynamic audio decoder element implementation (`avdec_*`) on top of `GstAudioDecoder`.
- **Important symbols/config:** Lifecycle (`start/stop/flush/set_format/handle_frame`), renegotiation (`gst_ffmpegauddec_negotiate`, `settings_changed`), drain path (`gst_ffmpegauddec_drain`), per-codec class init via `GST_FFDEC_PARAMS_QDATA`.
- **Dependencies:** FFmpeg decode API (`avcodec_send_packet/receive_frame`, channel layout APIs), GStreamer audio baseclass/meta APIs, codec mapping helpers (`gstavcodecmap`), config helpers.
- **Integration role:** Converts compressed caps to `AVCodecContext`, decodes to raw audio buffers, negotiates output caps dynamically, and handles channel reorder between FFmpeg/GStreamer conventions.
- **Risks:** Complex state handling around clipping metadata, partial drain, and finish_frame/subframe sequencing; fragile compatibility branches for FFmpeg versions; manual buffer padding/copies for unsafe decoders can impact performance and correctness if assumptions change.
- **Study notes:** Registration intentionally excludes many codecs (PCM quasi-codecs, external `lib*` codecs, and some with preferred native alternatives) and adjusts rank by codec ID for autoplug behavior.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-libav/ext/libav/gstavauddec.h`
- **Purpose:** Type and instance/class struct definition for audio decoder objects.
- **Important symbols/config:** `GstFFMpegAudDec` fields (`context`, `frame`, `padded` buffer, `last_caps`, `GstAudioInfo`, layout/reorder flags), type macros.
- **Dependencies:** `GstAudioDecoder`, FFmpeg `AVCodecContext`/`AVFrame`.
- **Integration role:** Shared state container used by `gstavauddec.c`.
- **Risks:** Fixed-size `ffmpeg_layout[64]` assumes channel count cap; safe in current logic but should stay aligned with caller checks.
- **Study notes:** `last_caps` cache is used to avoid unnecessary close/reopen on repeated caps events.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-libav/ext/libav/gstavaudenc.c`
- **Purpose:** Dynamic audio encoder element implementation (`avenc_*`) on top of `GstAudioEncoder`.
- **Important symbols/config:** Class property bridge through `gst_ffmpeg_cfg_install_properties`, format setup (`gst_ffmpegaudenc_set_format`), frame send/packet receive split, `need_reopen` for encoders lacking flush capability.
- **Dependencies:** FFmpeg encode APIs and AVOptions, GStreamer audio encoder baseclass, codecmap/config/utils helpers.
- **Integration role:** Negotiates raw input to encoder-supported formats, translates buffers to AVFrame layout/alignment requirements, outputs encoded packets with metadata.
- **Risks:** Manual planar/interleaved repacking and alignment-copy paths are error-prone/perf-sensitive; reopening behavior after drain relies on correct reconfiguration; warning-only behavior on encode failures may hide repeated quality/throughput issues.
- **Study notes:** Registration filters out external `lib*` encoders and codecs with preferred native alternatives; AAC encoder rank is forced low (`GST_RANK_NONE`) per known quality/behavior concerns.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-libav/ext/libav/gstavaudenc.h`
- **Purpose:** Type and instance/class struct definition for audio encoder objects.
- **Important symbols/config:** `context`, `refcontext` (property staging context), `need_reopen`, `frame`, channel reorder fields, type macros.
- **Dependencies:** `GstAudioEncoder`, FFmpeg codec context/frame types.
- **Integration role:** Carries runtime state and deferred-config state used by encoder implementation.
- **Risks:** Two-context model (`refcontext` vs active `context`) can confuse maintenance if property flow is not followed.
- **Study notes:** `refcontext` enables exposing AVOptions before encoder open, then copying into active context on format set.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-libav/ext/libav/gstavcfg.c`
- **Purpose:** Generic AVOption-to-GObject property bridge for libav elements.
- **Important symbols/config:** `gst_ffmpeg_cfg_init/install_properties/set_property/get_property/fill_context`, `generic_overrides` hash for aliasing/skipping options, dynamic enum/flags type registration from AVOption units, custom tri-state enum `GstFFMpegTrilian`.
- **Dependencies:** GLib object/type/property APIs and FFmpeg AVOptions API.
- **Integration role:** Makes codec private/generic AVOptions available as GStreamer element properties and applies them into `AVCodecContext`.
- **Risks:** Runtime-generated property/type surfaces depend on libav option schema and may drift across versions; notable compatibility workaround keeps `bitrate` as 32-bit int despite AVOption 64-bit evolution.
- **Study notes:** Property specs store original `AVOption*` via qdata (`avoption_quark`) to support generic set/get/fill operations without hand-written per-option code.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-libav/ext/libav/gstavcfg.h`
- **Purpose:** Header for AVOption/property bridge APIs.
- **Important symbols/config:** Declarations for init/install/set/get/fill/finalize configuration functions.
- **Dependencies:** GLib object and FFmpeg codec headers.
- **Integration role:** Shared interface consumed by encoder/decoder/video components to expose and apply codec options.
- **Risks:** Minimal; mostly declaration consistency risk.
- **Study notes:** `gst_ffmpeg_cfg_install_properties` takes `flags` to select AVOption subsets (e.g., encoding/audio params).

## FILE: `sources/multimedia/gstreamer/subprojects/gst-libav/ext/libav/gstavcodecmap.c`
- **Purpose:** Large bidirectional mapping layer between FFmpeg codec/pixel/sample/channel/layout concepts and GStreamer caps/info/context.
- **Important symbols/config:**  
  - Codec support/mapping: `gst_ffmpeg_codecid_is_known`, `gst_ffmpeg_codecid_to_caps`, `gst_ffmpeg_caps_to_codecid`, `gst_ffmpeg_caps_with_codecid`.  
  - Raw format mapping: `gst_ffmpeg_codectype_to_audio_caps`, `gst_ffmpeg_codectype_to_video_caps`, pixel/sample conversion helpers, `pixtofmttable`.  
  - Container mapping: `gst_ffmpeg_formatid_to_caps`, `gst_ffmpeg_formatid_get_codecids`.  
  - Channel layout conversion: `gst_ffmpeg_channel_layout_to_gst` and reverse helper with FFmpeg-version branches.
- **Dependencies:** GStreamer caps/audio/video/pbutils, FFmpeg codec/format/util APIs, many version-gated codepaths.
- **Integration role:** Core compatibility shim used by demux/mux/enc/dec paths to negotiate caps and configure codec contexts reliably across frameworks.
- **Risks:** High maintenance surface; extensive hardcoded switch tables can lag new codecs/fields; version-conditional FFmpeg APIs and fallback behavior (generic `x-gst-av-*` caps) may mask incomplete semantic mappings.
- **Study notes:** This file is the semantic center of gst-libav interoperability; when debugging negotiation failures, first inspect codec-id known list, caps mapping branches, and channel/sample/pixfmt conversions.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-libav/ext/libav/gstavcodecmap.h`
- **Purpose:** Public declarations for codec/caps/context mapping functions.
- **Important symbols/config:** APIs for codec-id known checks, caps<->codec-id transforms, raw caps transforms, info-to-context helpers, container format mapping, channel layout conversion.
- **Dependencies:** FFmpeg codec/format, GStreamer audio/video/core.
- **Integration role:** Shared API consumed across decoder/encoder/muxer/demuxer implementations.
- **Risks:** Declaration stability is critical; mismatch would break many compilation units.
- **Study notes:** Header mirrors the major domains in `gstavcodecmap.c`: compressed mapping, raw mapping, and container-level mapping.


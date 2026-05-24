# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/audioparsers/gstmpegaudioparse.h

Source group: `group-024970-a04e7ac36fd4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/audioparsers/gstmpegaudioparse.c`

- **Purpose**
  - Implements `mpegaudioparse` (`GstBaseParse` subclass) for MPEG-1/2/2.5 Layer I/II/III framing, caps negotiation, seek conversion, and gapless playback support.

- **Important symbols / configuration**
  - Core vfuncs: `start`, `stop`, `handle_frame`, `pre_push_frame`, `src_query`, `sink_event`, `convert`, `get_sink_caps`.
  - Header math/parsing: `mp3_type_frame_length_from_header`, `gst_mpeg_audio_parse_head_check`, `gst_mp3parse_validate_extended`, `gst_mp3parse_find_freerate`.
  - Gapless/Xing/LAME/VBRI handling: `gst_mpeg_audio_parse_handle_first_frame`, `gst_mpeg_audio_parse_check_if_is_xing_header_frame`.
  - Seek conversion: `gst_mpeg_audio_parse_time_to_bytepos`, `gst_mpeg_audio_parse_bytepos_to_time`.
  - Uses `MIN_FRAME_SIZE=6`, `MIN_RESYNC_FRAMES=3`, hardcoded decoder delay `529` samples.

- **Dependencies**
  - GStreamer base/audio/pbutils (`gstbaseparse`, `gstbytereader`, tags, caps, clipping meta).
  - Internal headers: `gstaudioparserselements.h`, `gstmpegaudioparse.h`.

- **Integration role**
  - Produces `audio/mpeg` with `parsed=true`, sets frame rate/timing for `GstBaseParse`, posts codec+mode+crc tags, computes duration/bitrate from Xing/VBRI.
  - Marks Xing/Info metadata frame as decode-only/droppable and zero-duration to avoid timestamp drift.
  - Handles pull/byte-format queries by subtracting encoder/decoder padding from reported position.

- **Risks / edge cases**
  - Frame index for gapless clipping is inferred from `PTS / frame_duration` (explicit TODO); fragile under discontinuities/rounding.
  - Duplicate Xing-detection logic in two functions (maintainability risk).
  - TODO: baseparse index integration for seek tables not implemented.
  - “Frankenstein” concatenated streams are handled, but behavior depends on metadata consistency.

- **Study notes**
  - This parser does unusually deep stream-semantic work (not just framing): timestamp correction, sample-domain clipping metadata, duration correction, seek table interpolation.
  - Good reference for implementing parser-side gapless handling in GStreamer without pushing decoder complexity upstream.

---

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/audioparsers/gstmpegaudioparse.h`

- **Purpose**
  - Declares `GstMpegAudioParse` type and full parser state used by the `.c` implementation.

- **Important symbols / configuration**
  - State buckets: stream format (`rate/channels/layer/version/crc`), bitrate tracking, Xing/VBRI tables, LAME delay/padding, computed gapless timing/sample bounds.
  - Key flags: `sent_codec_tag`, `outgoing_frame_is_xing_header`, `bitrate_is_constant`, `vbri_valid`.

- **Dependencies**
  - `gst/gst.h`, `gst/base/gstbaseparse.h`.

- **Integration role**
  - Struct layout reflects parser responsibilities: negotiated caps, seeking conversion data, and runtime clipping/timestamp adjustment state.

- **Risks / edge cases**
  - Stateful parser fields are extensive; reset correctness is critical (handled in `.c` reset path).

- **Study notes**
  - Header is a map of algorithmic concerns: if changing gapless or seek behavior, most touched fields are declared here.

---

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/audioparsers/gstsbcparse.c`

- **Purpose**
  - Implements `sbcparse` for Bluetooth SBC: sync, header decode, CRC validation, frame sizing, batching multiple SBC frames per output buffer.

- **Important symbols / configuration**
  - `SBC_SYNCBYTE 0x9C`.
  - Core functions: `gst_sbc_parse_header`, `gst_sbc_calc_framelen`, `gst_sbc_calculate_crc8`, `gst_sbc_parse_handle_frame`.
  - Caps include SBC parameters (`channel-mode`, `blocks`, `subbands`, `allocation-method`, `bitpool`, `parsed=true`).

- **Dependencies**
  - GStreamer base/tag/audio/pbutils APIs.
  - Internal `gstsbcparse.h` + parser registry header.

- **Integration role**
  - Negotiates dynamic SBC caps when header parameters change.
  - Sets average bitrate and frame rate for baseparse timing.
  - Emits codec description tag once (`pre_push_frame`).

- **Risks / edge cases**
  - Resync is simple `memchr` on sync byte; potential false-positive churn before CRC rejects.
  - `max_frames` packing heuristic is intentionally arbitrary (throughput vs. predictability tradeoff).

- **Study notes**
  - Clear minimal parser pattern: validate header+CRC, set caps/timing, aggregate homogeneous frames.

---

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/audioparsers/gstsbcparse.h`

- **Purpose**
  - Declares SBC parser type, enums, and runtime state.

- **Important symbols / configuration**
  - Enums: `GstSbcChannelMode`, `GstSbcAllocationMethod`.
  - Runtime format cache fields: `alloc_method`, `ch_mode`, `rate`, `n_blocks`, `n_subbands`, `bitpool`, `sent_codec_tag`.

- **Dependencies**
  - `gst/gst.h`, `gst/base/gstbaseparse.h`.

- **Integration role**
  - Provides typed constants used for caps strings, header decoding, and format-change detection.

- **Risks / edge cases**
  - None obvious in header itself; correctness depends on consistent enum-to-bitfield mapping with parser logic.

- **Study notes**
  - Compact state model compared to MP3/WavPack; useful as “simple parser” baseline.

---

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/audioparsers/gstwavpackparse.c`

- **Purpose**
  - Implements `wavpackparse` for `audio/x-wavpack` and correction streams, including block sync, metadata extraction, caps derivation, and timestamping from block indices.

- **Important symbols / configuration**
  - Main vfuncs: `start`, `stop`, `handle_frame`, `get_sink_caps`, `pre_push_frame`.
  - Parsing helpers: `gst_wavpack_parse_frame_header`, `gst_wavpack_parse_frame_metadata`.
  - Channel layout helpers: `gst_wavpack_get_default_channel_mask`, `gst_wavpack_get_channel_positions`.
  - Uses WavPack header flags/metadata IDs from header file to infer rate, width/depth, channels, sample type (int/float/dsd).

- **Dependencies**
  - GStreamer base/audio/pbutils/tag.
  - Internal `gstwavpackparse.h` definitions (`WavpackHeader`, flags, IDs).

- **Integration role**
  - Scans for `wvpk`, parses potentially multi-block frames until `FLAG_FINAL_BLOCK`.
  - Sets PTS/DTS/duration from `block_index`/`block_samples`.
  - Negotiates output caps with optional `channel-mask`; sets overall duration when `total_samples` known.
  - Emits codec description tag once in `pre_push_frame`.

- **Risks / edge cases**
  - `gst_wavpack_parse_frame_header()` logs partial-read errors but still returns `TRUE`; weak error signaling.
  - `read_failed` path in metadata parser returns `TRUE` (“look the other way”), risking silent metadata degradation.
  - In caps setup: default mask fallback uses `wvparse->channels` (old state) instead of current `chans`; on first format set this can be invalid/stale.

- **Study notes**
  - Good example of container-like block parser inside baseparse, including metadata sub-block walk and channel-layout mapping to GStreamer positions.

---

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/audioparsers/gstwavpackparse.h`

- **Purpose**
  - Declares WavPack parser type plus WavPack block/header constants used by parser.

- **Important symbols / configuration**
  - Metadata ID constants (`ID_*`), block flags (`FLAG_*`), rate/shift masks.
  - `WavpackHeader` binary layout, `WavpackSampleType`, `WavpackInfo`.
  - `GstWavpackParse` runtime state (`sample_rate/channels/width/depth/channel_mask/sample_type/total_samples/sent_codec_tag`).

- **Dependencies**
  - `gst/gst.h`, `gst/base/gstbaseparse.h`.

- **Integration role**
  - Central protocol definition for `.c` parsing logic; parser correctness tightly coupled to these constants.

- **Risks / edge cases**
  - Header constants must track upstream WavPack spec revisions; parser currently assumes known IDs/flags.

- **Study notes**
  - This file is both type declaration and lightweight protocol spec snapshot.

---

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/audioparsers/meson.build`

- **Purpose**
  - Build wiring for the `gstaudioparsers` plugin library.

- **Important symbols / configuration**
  - Source list includes `gstmpegaudioparse.c`, `gstsbcparse.c`, `gstwavpackparse.c` plus other parsers and `plugin.c`.
  - Option gate: `if get_option('audioparsers').disabled() subdir_done()`.
  - Library deps: `gst`, `gstbase`, `gstpbutils`, `gstaudio`, `gsttag`.

- **Dependencies**
  - Meson option `audioparsers`, plugin install dir variables, common plugin compile args.

- **Integration role**
  - Produces installable `gstaudioparsers` shared library and doc source mapping for plugin metadata tooling.

- **Risks / edge cases**
  - No per-parser conditional granularity; all parsers in this directory build together under one option.

- **Study notes**
  - Confirms these parsers are part of one plugin module, not standalone binaries.

---

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/audioparsers/plugin.c`

- **Purpose**
  - Plugin entrypoint registering all audio parser elements in this module.

- **Important symbols / configuration**
  - `plugin_init()` calls `GST_ELEMENT_REGISTER(...)` for AAC/AMR/AC3/DCA/FLAC/MP3/SBC/WavPack.
  - `GST_PLUGIN_DEFINE(...)` exports metadata and init hook.

- **Dependencies**
  - `gstaudioparserselements.h` registration symbols/macros.

- **Integration role**
  - Runtime glue between built shared library and GStreamer plugin registry.

- **Risks / edge cases**
  - `ret` starts `FALSE` and uses `ret |= ...`; plugin init succeeds if **any** element registers, not necessarily all. This may hide partial registration failures.

- **Study notes**
  - Check project-wide convention: many plugins use `ret &= ...` with initial `TRUE` for strict failure semantics.


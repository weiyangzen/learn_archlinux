# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-base/ext/opus/gstopuselements.h

Source group: `group-024729-fee5d450421b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `gstopus.c`
- **Purpose:** Plugin entrypoint; registers Opus encoder/decoder elements with GStreamer.
- **Important symbols/config:** `plugin_init()`, `GST_ELEMENT_REGISTER(opusenc|opusdec)`, `GST_PLUGIN_DEFINE(...)` metadata (`opus`, LGPL, package/origin/version).
- **Dependencies:** `gstopuselements.h`, core GStreamer plugin macros.
- **Integration role:** Connects the shared library to GStreamer’s plugin loader; no media logic here.
- **Risks:** `ret |= ...` means success is “any registration succeeded”; if one registration fails and one succeeds, plugin still reports success.
- **Study notes:** Check `GST_ELEMENT_REGISTER` return semantics in this tree if strict all-or-nothing registration is desired.

## `gstopuscommon.c`
- **Purpose:** Shared Opus helpers/data: channel position tables, Vorbis mapping table, debug mapping logger, QEXT capability probe.
- **Important symbols/config:**  
  `gst_opus_channel_positions`, `gst_opus_vorbis_channel_map`, `gst_opus_channel_names`, `gst_opus_common_log_channel_mapping_table()`, `gst_opus_supports_qext()`.
- **Dependencies:** libopus (`opus_decoder_create/destroy`), GLib atomics/strings, GStreamer audio channel enums/debug categories.
- **Integration role:** Used by both encoder/decoder for channel mapping and runtime feature gating (96 kHz/QEXT behavior).
- **Risks:** QEXT detection is heuristic (`opus_decoder_create(96000,...)`) and cached forever; if runtime lib behavior is unexpected, caps/feature decisions may be wrong for process lifetime.
- **Study notes:** Mapping tables mirror Vorbis/Opus assumptions for 1–8 channels; compare with decoder/encoder reorder paths.

## `gstopuscommon.h`
- **Purpose:** Public internal header for shared Opus tables and helper functions.
- **Important symbols/config:** `GstOpusVorbisLayout`, externs for mapping/name arrays, log helper, `gst_opus_supports_qext()`.
- **Dependencies:** `gst/gst.h`, `gst/audio/audio.h`.
- **Integration role:** Contract used by `gstopusenc.c` and `gstopusdec.c`.
- **Risks:** Fixed-size arrays (`[8]`) and mapping assumptions are compile-time constraints; callers must enforce bounds.
- **Study notes:** Good hub for understanding shared encoder/decoder channel logic.

## `gstopusdec.c`
- **Purpose:** `opusdec` element implementation (`GstAudioDecoder`) for Opus packet decoding to raw audio.
- **Important symbols/config:**
  - Type/register: `G_DEFINE_TYPE`, `GST_ELEMENT_REGISTER_DEFINE_WITH_CODE`.
  - Pad caps: conditional format/rate support via `HAVE_LIBOPUS_0_9_7` / `HAVE_LIBOPUS_1_6`.
  - Properties: `use-inband-fec`, `apply-gain`, `phase-inversion`, read-only `stats`, `ignore-extensions`.
  - Core flow: `gst_opus_dec_set_format()`, `gst_opus_dec_handle_frame()`, `opus_dec_chain_parse_data()`, `gst_opus_dec_negotiate()`.
  - PLC/FEC: buffered-frame strategy with optional 120 ms latency; missing-buffer duration alignment to 2.5 ms.
- **Dependencies:** GStreamer audio decoder base class/caps utils/pbutils, Opus multistream decoder + CTLs, shared mapping/header helpers.
- **Integration role:** Consumes `audio/x-opus` (with/without streamheader), negotiates `audio/x-raw`, handles reordering, clipping metas, gain application, and decoder stats.
- **Risks:**
  - Complex duration handling for PLC/FEC (`last_known_buffer_duration`, leftovers) can drift if upstream durations are wrong.
  - Gain application does per-sample scalar loops; possible quality/perf tradeoff (noted in code).
  - Channel reorder call uses `GST_AUDIO_FORMAT_S16` constant even when negotiated F32/S24_32; worth validating against `gst_audio_buffer_reorder_channels` expectations.
  - `memcmp_buffers()` maps only `buf1` and compares against `buf2`; safe via API but subtle.
- **Study notes:** This is the highest-value file for behavior analysis; trace paths for “no headers”, FEC priming, and clipping meta pre/post skip.

## `gstopusdec.h`
- **Purpose:** Decoder object/class declaration and state layout.
- **Important symbols/config:** `GstOpusDec` fields for Opus state, header copies, mapping arrays (256), reorder flags, FEC/PLC bookkeeping, stats counters.
- **Dependencies:** `gstaudiodecoder`, `opus_multistream.h`.
- **Integration role:** Defines runtime state used across decoder lifecycle/property methods.
- **Risks:** Large mutable struct with mixed threading contexts; locking discipline matters (stats fields explicitly protected by object lock).
- **Study notes:** Useful to map each field to where it is mutated/read in `gstopusdec.c`.

## `gstopuselement.c`
- **Purpose:** One-time element-level initialization helper.
- **Important symbols/config:** `opus_element_init()` with `g_once_init_enter/leave`; registers MusicBrainz tags.
- **Dependencies:** `gst/tag/tag.h`, GLib once API.
- **Integration role:** Called from both `opusenc` and `opusdec` registration macros to ensure tag registration is initialized once.
- **Risks:** Minimal; static one-time init pattern is standard.
- **Study notes:** Explains why registration macro uses `_WITH_CODE(... opus_element_init(plugin))`.

## `gstopuselements.h`
- **Purpose:** Shared declarations for plugin-local element registration/initialization.
- **Important symbols/config:** `opus_element_init()`, `GST_ELEMENT_REGISTER_DECLARE(opusenc|opusdec)`.
- **Dependencies:** GStreamer core headers.
- **Integration role:** Glue header included by plugin entry and element implementation files.
- **Risks:** None significant.
- **Study notes:** Small but central to registration wiring.

## `gstopusenc.c`
- **Purpose:** `opusenc` element implementation (`GstAudioEncoder`) converting raw audio to `audio/x-opus`.
- **Important symbols/config:**
  - Enums/API types: bandwidth, frame size, audio type, bitrate type (`gst_type_mark_as_plugin_api`).
  - Properties: bitrate/bandwidth/frame-size/bitrate-type/complexity/FEC/DTX/loss/max-payload/qext with mutability rules.
  - Channel mapping setup: `gst_opus_enc_setup_channel_mappings()` using Vorbis mapping for positioned 3–8ch, fallback family `255`.
  - Encoder setup: `gst_opus_enc_setup()` chooses surround encoder path when available (`HAVE_LIBOPUS_1_1`), applies CTLs, builds Opus header + comments caps.
  - Runtime encoding: `gst_opus_enc_encode()` handles drain/padding, lookahead trim via clipping meta, optional reorder, format-specific encode calls.
- **Dependencies:** Opus encoder APIs + CTLs, GStreamer audio encoder/tag setter/pbutils/tag utilities, shared mapping/header helpers.
- **Integration role:** Negotiates sink caps dynamically (including optional 96 kHz path when QEXT supported), emits Opus stream with valid headers/comments and runtime-updatable encoder controls.
- **Risks:**
  - Many CTL return values are not checked during setup/property updates; silent misconfiguration possible.
  - Dynamic property updates plus encoding thread rely on `property_lock`; correctness depends on strict lock coverage.
  - Drain path uses zero-padding (explicitly noted as quality compromise).
  - QEXT advertised conditionally; mismatch between build/runtime support can affect expectations.
- **Study notes:** Pair with `gstopuscommon.c` and `gstopusdec.c` to understand end-to-end mapping/rate/QEXT behavior symmetry.

## `gstopusenc.h`
- **Purpose:** Encoder object/class declaration and mutable runtime/property state.
- **Important symbols/config:** `GstOpusEnc` fields for encoder handle, property lock, all property values, lookahead tracking, mapping/reorder state.
- **Dependencies:** `gstaudioencoder`, `opus_multistream`.
- **Integration role:** Defines storage contract for all encoder lifecycle/property/encode methods.
- **Risks:** Thread-safety depends on consistent `property_lock` use when touching play-time mutable values.
- **Study notes:** `frame_encoded` signal hook exists in class struct but not emitted in shown source.

## `gstopusheader.c`
- **Purpose:** Opus header identification/validation helpers.
- **Important symbols/config:** `gst_opus_header_is_header()`, `gst_opus_header_is_id_header()`, `gst_opus_header_is_comment_header()`.
- **Dependencies:** GStreamer buffer APIs and mapping.
- **Integration role:** Decoder uses these checks for streamheader detection and fallback packet sniffing.
- **Risks:** Validation is structural/basic (not deep semantic); malformed but superficially valid headers may pass.
- **Study notes:** `gst_opus_header_is_id_header()` enforces family-specific constraints (channels/stream counts/sizes).

## `gstopusheader.h`
- **Purpose:** Declarations for Opus header helper functions.
- **Important symbols/config:** Three `extern gboolean` checks for generic header, ID header, comment header.
- **Dependencies:** `gst/gst.h`.
- **Integration role:** Shared include for decoder/other Opus sources.
- **Risks:** None significant.
- **Study notes:** Small API surface; behavior is entirely in `gstopusheader.c`.

## `meson.build`
- **Purpose:** Build definition for the `gstopus` plugin in `gst-plugins-base/ext/opus`.
- **Important symbols/config:**
  - Source/header lists and doc source aggregation into `plugin_sources`.
  - `dependency('opus', version: '>= 0.9.4', required: get_option('opus'), allow_fallback: true, default_options: ['docs=disabled'])`.
  - Feature defines by version: `HAVE_LIBOPUS_0_9_7`, `HAVE_LIBOPUS_1_1`, `HAVE_LIBOPUS_1_6`.
  - Library target `gstopus` with deps: `pbutils_dep`, `tag_dep`, `audio_dep`, `gst_dep`, `gst_base_dep`, `opus_dep`, `libm`.
- **Dependencies:** Meson + system/bundled Opus and GStreamer component deps.
- **Integration role:** Controls conditional compilation paths that gate runtime features/formats (F32/S24_32/96k/QEXT/surround APIs).
- **Risks:** Behavior matrix changes significantly with libopus version; packaging/build environment directly impacts exposed caps and feature set.
- **Study notes:** This file is key to interpreting `#ifdef` branches in encoder/decoder sources.


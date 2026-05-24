# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/lc3/gstlc3common.h

Source group: `group-024279-377834bfa595`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/lc3/gstlc3common.h`
- **Purpose:** Shared LC3 plugin constants used by both encoder/decoder caps and defaults.
- **Important symbols/config:**  
  `SAMPLE_RATES` = `8000,16000,24000,32000,48000`; `FORMAT` = `S16LE`;  
  `FRAME_DURATION_10000US` = `10000`; `FRAME_DURATIONS` = `10000,7500`; `FRAME_BYTES_RANGE` = `20,400`.
- **Dependencies:** `glib.h` only (macro/value header).
- **Integration role:** Centralizes negotiated-cap string fragments so sink/src templates stay consistent across `lc3enc` and `lc3dec`.
- **Risks:** Hard-coded caps text can drift from actual LC3 library capabilities if lib changes or plugin adds formats.
- **Study notes:** Keep this file in sync first when adding sample rates, frame durations, or PCM formats.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/lc3/gstlc3dec.c`
- **Purpose:** `lc3dec` element implementation (`GstAudioDecoder`) converting `audio/x-lc3` to interleaved `audio/x-raw` (`S16LE` caps template).
- **Important symbols/config:**  
  `gst_lc3_dec_start/stop/set_format/handle_frame`; pad templates use shared constants; per-channel decoder handles in `dec_ch`; PLC awareness enabled via `gst_audio_decoder_set_plc_aware(TRUE)`.
- **Dependencies:** GStreamer core/audio decoder APIs, GLib allocation, external LC3 API (`lc3_setup_decoder`, `lc3_decode`, `lc3_frame_samples`, `lc3_decoder_size`).
- **Integration role:** Negotiates caps from upstream LC3 bitstream fields (`rate`, `channels`, `frame-bytes`, `frame-duration-us`, optional `channel-mask`), allocates output audio, decodes channel-by-channel, preserves clipping metadata semantics.
- **Risks:**
  - Input-size validation logic appears wrong: condition checks mismatch only when `in_map.size == 0 && !do_plc`; non-zero wrong-sized frames may slip through.
  - Latency calculation uses `frame_bytes / rate`; likely not frame-duration-accurate (expected sample/time-based latency).
  - Error paths in `handle_frame` return early after mapped buffers/allocated objects without always unmapping/freeing, risking leaks.
- **Study notes:** Verify PLC flow with zero-sized buffers and malformed frame sizes; check interleaving offset math in `lc3_decode` destination pointer and stride behavior against liblc3 expectations.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/lc3/gstlc3dec.h`
- **Purpose:** Type declaration/state for `GstLc3Dec`.
- **Important symbols/config:** `G_DECLARE_FINAL_TYPE(..., GstAudioDecoder)`; instance fields: `dec_ch`, `channels`, `rate`, `frame_duration_us`, `frame_bytes`, `frame_samples`, `format`, `bpf`.
- **Dependencies:** GStreamer audio base classes, `lc3.h`.
- **Integration role:** Defines runtime state consumed by `gstlc3dec.c`.
- **Risks:** Header includes `gstaudioencoder.h` though type derives from `GstAudioDecoder`; currently works if included transitively elsewhere, but fragile for standalone include consumers.
- **Study notes:** If refactoring headers, switch include to `gstaudiodecoder.h` to make dependency explicit.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/lc3/gstlc3enc.c`
- **Purpose:** `lc3enc` element implementation (`GstAudioEncoder`) converting raw PCM to framed LC3.
- **Important symbols/config:**  
  `DEFAULT_BITRATE_PER_CHANNEL=160000`; format mapping to `enum lc3_pcm_format`; caps negotiation via allowed caps ∩ (`rate`,`channels`) filter; fallback `frame-duration-us=10000`; computes `frame-bytes` when unset via `lc3_frame_bytes`.
- **Dependencies:** GStreamer audio encoder APIs, GLib memory/map helpers, LC3 API (`lc3_setup_encoder`, `lc3_encode`, `lc3_frame_samples`, `lc3_delay_samples`, `lc3_encoder_size`).
- **Integration role:** Fixates output LC3 caps, enforces exact frame sample counts (`set_frame_samples_min/max`), adds clipping metadata (`trim-start`/`trim-end`) to compensate algorithmic delay and end padding, outputs one encoded frame per call.
- **Risks:**
  - If one channel encode fails, loop breaks and returns flow error, but output buffer/state handling depends on later cleanup paths; behavior is correct but worth stress-testing.
  - `g_malloc` used for encoder-handle storage while decoder uses `g_new0`; uninitialized pointers are possible before all channels are set if creation fails mid-loop.
- **Study notes:** Good reference for GStreamer audio encoder negotiation patterns (allowed caps, truncate/fixate, frame-size discipline, latency setup).

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/lc3/gstlc3enc.h`
- **Purpose:** Type declaration/state for `GstLc3Enc`.
- **Important symbols/config:** `enc_ch`, `format`, `rate/channels`, `frame_duration_us`, `frame_bytes`, `bpf`, `frame_samples`, `first_frame`, `pending_bytes`.
- **Dependencies:** `gstaudioencoder.h`, `lc3.h`.
- **Integration role:** State contract for encoder lifecycle (`start`, `set_format`, `handle_frame`, `stop`).
- **Risks:** `pending_bytes`/trim logic is subtle; incorrect updates can produce boundary artifacts or clipping-meta mismatch.
- **Study notes:** Field naming is clear; useful map for tracing first-frame delay compensation.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/lc3/lc3-plugin.c`
- **Purpose:** Plugin entry point registering `lc3dec` and `lc3enc` elements.
- **Important symbols/config:** `plugin_init`, `GST_PLUGIN_DEFINE(...)` metadata (`"LC3 codec for Bluetooth LE Audio"`).
- **Dependencies:** GStreamer plugin macros; local encoder/decoder headers.
- **Integration role:** Connects both elements into one loadable `lc3` plugin module.
- **Risks:** `plugin_init` uses `ret` initialized to `FALSE` and `ret |= ...`; this reports success if either registration succeeds (not necessarily both), which can hide partial init failure.
- **Study notes:** Prefer explicit `&&` chaining or start `ret = TRUE` with `&=` semantics for stricter init correctness.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/lc3/meson.build`
- **Purpose:** Meson build wiring for LC3 plugin library.
- **Important symbols/config:**  
  `lc3_sources`, `lc3_headers`, docs source aggregation into `plugin_sources['lc3']`; optional dependency `dependency('lc3', required: get_option('lc3'))`; builds `library('gstlc3', ...)` only if found.
- **Dependencies:** Meson options system, `gstaudio_dep`, external `lc3` pkg-config dependency.
- **Integration role:** Conditional feature build: plugin compiled/installed only when liblc3 is available or option policy allows.
- **Risks:** Behavior depends on project option `lc3`; if required and missing, configuration can fail; if optional and missing, feature silently absent.
- **Study notes:** This is the control point for enabling/disabling LC3 support in distro or CI build profiles.


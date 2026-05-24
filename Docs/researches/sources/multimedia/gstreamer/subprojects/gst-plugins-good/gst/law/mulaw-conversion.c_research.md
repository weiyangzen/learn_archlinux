# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/law/mulaw-conversion.c

Source group: `group-024997-49afbf455302`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/law/alaw-decode.c`
- **Purpose:** Implements `alawdec` (`audio/x-alaw` -> `audio/x-raw` S16), i.e., G.711 A-law decode.
- **Important symbols/config:**
  - `G_DEFINE_TYPE (GstALawDec, ..., GST_TYPE_AUDIO_DECODER)`
  - `GST_ELEMENT_REGISTER_DEFINE (alawdec, ...)`
  - `GST_ALAW_DEC_USE_TABLE` toggles table-based vs arithmetic decode.
  - `alaw_to_s16_table[256]` + `alaw_to_s16()` conversion.
  - Pad templates constrain rate/channels to `[8000..192000]`, `[1..2]`.
- **Dependencies:** GStreamer core + audio decoder base classes (`GstAudioDecoder`, `GstAudioInfo`, caps/pad APIs).
- **Integration role:** Core frame handler `gst_alaw_dec_handle_frame()` maps input bytes, allocates output buffer at 2x size, converts sample-by-sample, and pushes via `gst_audio_decoder_finish_frame`.
- **Risks:** Assumes valid negotiated format and byte-to-s16 expansion only; no explicit handling for odd/corrupt input semantics beyond map failures.
- **Study notes:** Good reference for minimal `GstAudioDecoder` plugin lifecycle (`start`, `set_format`, `handle_frame`) and explicit caps-to-`GstAudioInfo` negotiation.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/law/alaw-decode.h`
- **Purpose:** Type declaration/header for `GstALawDec`.
- **Important symbols/config:** `GST_TYPE_ALAW_DEC`, cast/check macros, `struct _GstALawDec { GstAudioDecoder element; }`, `GST_ELEMENT_REGISTER_DECLARE (alawdec)`.
- **Dependencies:** `<gst/gst.h>`, `<gst/audio/audio.h>`.
- **Integration role:** Public compile-time interface used by plugin registration unit and implementation.
- **Risks:** Very low; standard GObject boilerplate.
- **Study notes:** Decoder has no custom instance state; behavior is stateless per frame.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/law/alaw-encode.c`
- **Purpose:** Implements `alawenc` (`audio/x-raw` S16 -> `audio/x-alaw`), G.711 A-law encode.
- **Important symbols/config:**
  - `G_DEFINE_TYPE (GstALawEnc, ..., GST_TYPE_AUDIO_ENCODER)`
  - `GST_ALAW_ENC_USE_TABLE` with large `alaw_encode[2049]` LUT and `s16_to_alaw()`.
  - Fallback arithmetic encoder (`val_seg`, `s16_to_alaw`) when LUT disabled.
  - Negotiation stores `rate/channels` in instance, updates output caps in `set_format`.
- **Dependencies:** GStreamer audio encoder base (`GstAudioEncoder`, `GstAudioInfo`, caps APIs).
- **Integration role:** `gst_alaw_enc_handle_frame()` converts each 16-bit sample to 8-bit output and emits frame.
- **Risks:** `gst_buffer_map()` return values are not checked in encode path; relies on even-byte PCM buffer (`linear_size / 2`) and host-endian S16 negotiation.
- **Study notes:** Contrast with decoder: encoder keeps state (`rate/channels`) to gate `NOT_NEGOTIATED`.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/law/alaw-encode.h`
- **Purpose:** Type declaration/header for `GstALawEnc`.
- **Important symbols/config:** Type macros + instance fields `gint channels; gint rate;`.
- **Dependencies:** `<gst/gst.h>`.
- **Integration role:** Declares encoder type and registration symbol for plugin module.
- **Risks:** Low; plain boilerplate.
- **Study notes:** Encoder state is minimal and only used for negotiation/validation.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/law/alaw.c`
- **Purpose:** Plugin entrypoint for A-law module.
- **Important symbols/config:**
  - `plugin_init()` registers `alawenc` and `alawdec` via `GST_ELEMENT_REGISTER`.
  - `GST_PLUGIN_DEFINE(..., alaw, "ALaw audio conversion routines", ...)`.
- **Dependencies:** `alaw-encode.h`, `alaw-decode.h`, GStreamer plugin macros.
- **Integration role:** Bridges element implementations into loadable `gstalaw` plugin.
- **Risks:** Registration logic uses `ret |= ...`; semantically fine for gboolean but non-short-circuit style can hide per-element failure source.
- **Study notes:** A-law and mu-law are split into separate plugins (comment suggests future merge consideration).

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/law/meson.build`
- **Purpose:** Build wiring for `gstalaw` and `gstmulaw` shared plugins plus doc-source indexing.
- **Important symbols/config:**
  - `alaw_sources/headers`, `mulaw_sources/headers`.
  - `plugin_sources += { 'alaw': ... }` and similarly for `mulaw` (documentation tooling integration).
  - `if get_option('law').disabled() subdir_done()`.
  - Builds `library('gstalaw', ...)` and `library('gstmulaw', ...)` with `gstbase_dep`, `gstaudio_dep`.
- **Dependencies:** Meson, project-scoped vars (`gst_plugins_good_args`, `plugins_install_dir`, `configinc`).
- **Integration role:** Defines compilation units and install targets for runtime plugin discovery.
- **Risks:** Option gating is coarse (`law` disables both A-law and mu-law together).
- **Study notes:** Useful map of source ownership: conversion helpers are only in mu-law build set.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/law/mulaw-conversion.c`
- **Purpose:** Standalone G.711 μ-law sample conversion routines used by mu-law encoder/decoder elements.
- **Important symbols/config:**
  - `mulaw_encode(gint16 *in, guint8 *out, gint numsamples)`
  - `mulaw_decode(guint8 *in, gint16 *out, gint numsamples)`
  - Constants: `BIAS 0x84`, `CLIP 32635`, optional `ZEROTRAP`.
  - Internal exponent LUTs for fast companding/expansion.
- **Dependencies:** GLib integer types; no direct GStreamer dependency.
- **Integration role:** Pure algorithmic core called from frame handlers in `mulaw-encode.c`/`mulaw-decode.c`.
- **Risks:** Pointer-based API assumes valid buffer lengths and non-overlap correctness from callers.
- **Study notes:** Cleaner separation than A-law path (A-law conversion embedded directly in element source).

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/law/mulaw-conversion.h`
- **Purpose:** Header for μ-law conversion helpers.
- **Important symbols/config:** Prototypes for `mulaw_encode` / `mulaw_decode`.
- **Dependencies:** `<glib.h>`.
- **Integration role:** Shared contract between mu-law encoder/decoder element implementations.
- **Risks:** Low; no guards for const-correctness (`in` pointers are mutable in signature).
- **Study notes:** Minimal C API, easy to unit-test independently.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/law/mulaw-decode.c`
- **Purpose:** Implements `mulawdec` (`audio/x-mulaw` -> `audio/x-raw` S16).
- **Important symbols/config:**
  - `G_DEFINE_TYPE (GstMuLawDec, ..., GST_TYPE_AUDIO_DECODER)`
  - Uses shared `mulaw_decode()` helper for frame conversion.
  - Pad templates match A-law ranges (`8000..192000`, channels `1..2`).
- **Dependencies:** GStreamer audio decoder APIs + `mulaw-conversion.h`.
- **Integration role:** Negotiates output format in `set_format`, converts each frame in `handle_frame`, outputs through decoder baseclass.
- **Risks:** Includes leftover unused enums/comments (`Stereo signals`), plus generic `GST_ERROR` usage without object context in some paths.
- **Study notes:** Functionally parallels `alaw-decode.c`, but conversion is factored out to shared helper.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/law/mulaw-decode.h`
- **Purpose:** Type declaration/header for `GstMuLawDec`.
- **Important symbols/config:** Standard GObject/GStreamer type macros and `GST_ELEMENT_REGISTER_DECLARE (mulawdec)`.
- **Dependencies:** `<gst/gst.h>`, `<gst/audio/audio.h>`, `<gst/audio/gstaudiodecoder.h>`.
- **Integration role:** Public interface consumed by implementation and plugin entrypoint.
- **Risks:** End-of-file comment says `__GST_STEREO_H__` (mismatched with actual guard), indicating copy-paste drift.
- **Study notes:** Decoder state struct has no extra fields (stateless conversion element).

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/law/mulaw-encode.c`
- **Purpose:** Implements `mulawenc` (`audio/x-raw` S16 -> `audio/x-mulaw`).
- **Important symbols/config:**
  - `G_DEFINE_TYPE (GstMuLawEnc, ..., GST_TYPE_AUDIO_ENCODER)`
  - Uses `mulaw_encode()` helper.
  - Maintains `rate/channels`; `gst_mulawenc_set_tags()` publishes fixed bitrate tags (`8 * rate * channels`).
- **Dependencies:** GStreamer audio encoder + tag APIs, `mulaw-conversion.h`.
- **Integration role:** Negotiates src caps from template with concrete rate/channels, converts frame payload, emits encoded buffers.
- **Risks:** Similar to A-law encoder, map return values are not checked; contains stale unused enum/comment scaffolding.
- **Study notes:** Adds metadata tagging unlike A-law encoder, so pipelines may expose bitrate info for μ-law but not A-law.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/law/mulaw-encode.h`
- **Purpose:** Type declaration/header for `GstMuLawEnc`.
- **Important symbols/config:** Type macros; instance fields `channels` and `rate`; registration declare.
- **Dependencies:** `<gst/gst.h>`, `<gst/audio/gstaudioencoder.h>`.
- **Integration role:** Shared declaration for encoder implementation and plugin module.
- **Risks:** End-of-file comment also mismatched (`__GST_STEREO_H__`), another copy-paste artifact.
- **Study notes:** Header mirrors A-law encoder structure, supporting symmetric plugin design.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/law/mulaw.c`
- **Purpose:** Plugin entrypoint for μ-law module.
- **Important symbols/config:** Registers `mulawenc` and `mulawdec`; `GST_PLUGIN_DEFINE(..., mulaw, "MuLaw audio conversion routines", ...)`.
- **Dependencies:** `mulaw-encode.h`, `mulaw-decode.h`, GStreamer plugin framework.
- **Integration role:** Produces runtime plugin exposing both μ-law elements.
- **Risks:** Same `ret |=` aggregation pattern as A-law plugin init; limited failure granularity.
- **Study notes:** Architectural split mirrors A-law plugin (`gstalaw` vs `gstmulaw`) despite strong similarity.


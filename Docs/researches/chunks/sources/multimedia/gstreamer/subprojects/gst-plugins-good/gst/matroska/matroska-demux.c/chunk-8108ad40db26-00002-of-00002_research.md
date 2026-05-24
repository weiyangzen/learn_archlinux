### CHUNK Notes — `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/matroska/matroska-demux.c` (bytes 262144-285824)

**Purpose**
- Implements codec-to-`GstCaps` mapping for Matroska **audio** and **subtitle** tracks, plus small demux control helpers (state transition reset, property get/set, enum-name lookups).
- Handles codec-specific initialization details (codec private parsing, stream headers, postprocess hooks, lead-in timing hints).

**Important symbols / configuration**
- Audio caps builder (function body shown, likely `gst_matroska_demux_audio_caps(...)`):
  - Branches on `codec_id` for MPEG audio, PCM int/float, AC3/EAC3/TrueHD/DTS, Vorbis/FLAC/Speex/Opus, RIFF ACM, AAC variants, TTA, WavPack, RealAudio families.
  - Sets `*codec_name`, may set `*riff_audio_fmt`, `context->alignment`, `context->postprocess_frame`, `context->stream_headers`, `context->send_stream_headers`.
  - Computes optional `lead_in_ts` from `lead_in`, `max_blocksize`, `rate`.
- `gst_matroska_demux_subtitle_caps(...)`:
  - Normalizes legacy IDs (`ASCII`→`UTF8`, `S_SSA`, `S_ASS`, `S_USF` aliases).
  - Maps to subtitle caps (`text/x-raw`, `application/x-ssa`, `x-ass`, `x-usf`, `subpicture/x-dvd`, `x-pgs`, `subtitle/x-kate`).
  - May set `context->postprocess_frame`, `subtitlecontext->check_markup`, `send_dvd_event`, `stream_headers/send_stream_headers`.
- Lifecycle/property helpers:
  - `gst_matroska_demux_change_state(...)`: resets demux on `PAUSED -> READY`.
  - `gst_matroska_demux_set_property/get_property(...)`: thread-safe access to `max_gap_time`, `max_backtrack_distance`, `min_index_interval`.
- Enum-name helpers:
  - `gst_matroska_track_encryption_algorithm_name`, `_cipher_mode_name`, `_encoding_scope_name`.

**Dependencies**
- GStreamer core/types: `GstCaps`, `GstBuffer`, `GstStateChange`, `gst_caps_*`, `gst_buffer_*`, logging macros.
- GStreamer audio/codec utilities: `gst_audio_format_build_integer`, `gst_audio_channel_get_fallback_mask`, `gst_codec_utils_opus_*`, `gst_codec_utils_aac_caps_set_level_and_profile`.
- Matroska-specific helpers/constants: many `GST_MATROSKA_CODEC_ID_*`, `gst_matroska_parse_*_stream_headers`, frame postprocess callbacks.
- RIFF helper path for ACM: `gst_riff_create_audio_caps`, `gst_riff_strf_auds`.
- GLib/GObject locking/property/enum APIs.

**Integration role**
- Central translation layer from Matroska track metadata + codec private data into downstream-negotiable caps.
- Determines whether downstream parsers/decoders receive extra headers/events and whether frames need demux-side postprocessing.
- Property/state functions integrate with GObject and pipeline lifecycle for runtime behavior and cleanup/reset.

**Risks / edge cases**
- Multiple `FIXME/TODO`s indicate incomplete handling:
  - Channel mask/reordering for raw audio.
  - Missing/broken stream header handling only warns; may continue with malformed streams.
  - Additional codec IDs not yet supported.
- AAC/Opus paths may synthesize codec data heuristically; incorrect assumptions can cause negotiation/decode mismatches.
- Potential resource concern: enum helper functions call `g_type_class_ref(...)` without visible unref in this chunk.
- Unknown codec falls back to warning + `NULL` (audio) or generic unknown subtitle caps; behavior depends on caller robustness.

**Study notes**
- Good focal point for understanding demux negotiation behavior and codec coverage gaps.
- Trace where `context->postprocess_frame`, `send_stream_headers`, and `send_dvd_event` are consumed to see end-to-end effects.
- Review how `lead_in_ts` is used by scheduling/synchronization logic elsewhere in the demux.

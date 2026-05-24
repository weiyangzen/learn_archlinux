# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/mpeghdec/gstmpeghdec.h

Source group: `group-024288-bda148384d44`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/mpeghdec/gstmpeghdec.c`

- **Purpose:** Implements `mpeghdec`, a GStreamer `GstAudioDecoder` element that decodes MPEG-H audio (`audio/x-mpeg-h`) into interleaved 32-bit PCM (`audio/x-raw`, S32).
- **Important symbols/configuration:**
  - `MAX_NUM_OUTPUT_CHANNELS` = 24, `MAX_AUDIO_FRAME_SIZE` = 3072, `MAX_OUTBUF_SIZE` controls output buffer allocation upper bound.
  - `channel_layouts[]` maps CICP target layout IDs (1..20) to `GstAudioChannelPosition` sets.
  - Properties:
    - `target-layout` (int 1..20, default 6)
    - `target-ref-level` (float -31.75..-10.0, default -24.0)
    - `drc-effect-type` (enum `GstMpeghEffectType`, default `GENERAL`)
    - `drc-cut-level` / `drc-boost-level` (float 0..1)
    - `album-mode` (bool)
  - Runtime property updates directly call `mpeghdecoder_setParam()` if decoder already exists.
- **Dependencies:**
  - GStreamer core/audio (`GstAudioDecoder`, caps/pads, channel reorder helpers).
  - `gst/pbutils`.
  - External MPEG-H decoder API (`mpeghdecoder_init/process/getSamples/flush/...`, param constants, output info struct).
- **Integration role:**
  - Lifecycle hooks wired in class init: `start`, `stop`, `set_format`, `handle_frame`, `flush`.
  - `set_format` reinitializes decoder, handles `stream-format` (`raw` with `codec_data` vs `mhas`), applies DRC-related defaults.
  - `handle_frame` feeds input data, drains on NULL input (EOS path), pulls decoded samples in a loop until `MPEGH_DEC_FEED_DATA`, updates output format when stream info changes, reorders channels if needed, then pushes frames via `gst_audio_decoder_finish_frame`.
  - Registered as plugin element name `mpeghdec` (rank `GST_RANK_PRIMARY`).
- **Risks / edge cases:**
  - `target-layout` is documented as init-time only, but setter allows runtime changes; channel mapping can fail mid-stream if changed, causing negotiation failure.
  - `set_format` assumes valid `stream-format` string and uses `g_assert_not_reached()` for unexpected values.
  - DRC float-to-int mapping (`* -4`, `*127`) relies on property ranges for validity; no extra clamping before API calls.
  - Decoder output is capped by static max constants; behavior depends on external decoder honoring expected max channel/frame sizes.
- **Study notes:**
  - This file is the behavioral core: caps negotiation, decoder API bridging, dynamic property propagation, and channel-order normalization.
  - Good follow-up is tracing `mpeghdecoder_*` API contracts to confirm error semantics and max output guarantees.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/mpeghdec/gstmpeghdec.h`

- **Purpose:** Declares the `GstMpeghDec` type, class, public type macros, and MPEG-D DRC effect enum used by properties.
- **Important symbols/configuration:**
  - `GstMpeghEffectType` enum values map directly to DRC effect IDs expected by decoder params (`OFF=-1` through `GENERAL=6`).
  - `GstMpeghDec` struct stores:
    - decoder handle `HANDLE_MPEGH_DECODER_CONTEXT dec`
    - configurable DRC/layout properties
    - current stream state (`channels`, `samplerate`)
    - channel mapping state (`positions`, `mapped_positions`, `need_reorder`)
    - negotiated `GstAudioInfo`.
- **Dependencies:**
  - GStreamer (`gst.h`, `gstaudiodecoder.h`).
  - External decoder header `mpeghdec/mpeghdecoder.h`.
- **Integration role:**
  - Defines the ABI contract between implementation and GObject type system.
  - Exposes registration declaration `GST_ELEMENT_REGISTER_DECLARE (mpeghdec)`.
- **Risks / notes:**
  - Internal arrays are sized 64, while current codec/output logic uses max 24; this is safe but indicates deliberate headroom and should stay aligned with future decoder limits.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/mpeghdec/meson.build`

- **Purpose:** Build integration for the MPEG-H decoder plugin in `gst-plugins-bad`.
- **Important symbols/configuration:**
  - Source set: `gstmpeghdec.c`, header `gstmpeghdec.h`.
  - External dep resolution: `dependency('mpeghdec', version : '>= 3.0.2', required : get_option('mpeghdec'), allow_fallback: false, static: false)`.
  - Plugin library target: `library('gstmpeghdec', ...)`, installed to `plugins_install_dir`.
- **Dependencies:**
  - `gstaudio_dep`, `gstpbutils_dep`, and external `mpeghdec_dep`.
- **Integration role:**
  - Conditional compilation: plugin is built only if `mpeghdec` dependency is found.
  - Adds docs/source paths to `plugin_sources` metadata map used by the larger build/doc tooling.
- **Risks / study notes:**
  - `allow_fallback: false` means no subproject fallback; packaging must provide compatible `mpeghdec >= 3.0.2`.
  - Feature availability is build-environment dependent via `get_option('mpeghdec')` + system dependency presence.


# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/sbc/sbc-plugin.c

Source group: `group-024314-3bf6d2bc98e1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/sbc/gstsbcdec.c`
- **Purpose**: Implements `sbcdec`, a `GstAudioDecoder` element that decodes parsed Bluetooth SBC frames (`audio/x-sbc`) into interleaved 16-bit PCM (`audio/x-raw`).
- **Important symbols/config**:
  - Type/registration: `G_DEFINE_TYPE(GstSbcDec, ...)`, `GST_ELEMENT_REGISTER_DEFINE(sbcdec, ...)`.
  - Pad caps enforce parsed SBC input: sink requires `parsed=true`, rates `{16000,32000,44100,48000}`, channels `[1,2]`.
  - Core methods: `gst_sbc_dec_start`, `gst_sbc_dec_stop`, `gst_sbc_dec_set_format`, `gst_sbc_dec_handle_frame`.
  - Frame sizing derived in `set_format` from SBC caps fields (`channel-mode`, `subbands`, `blocks`, `bitpool`).
- **Dependencies**:
  - GStreamer audio base classes (`GstAudioDecoder`).
  - `libsbc` API: `sbc_init`, `sbc_decode`, `sbc_finish`.
  - Expects upstream parser correctness (uniform frame sizes within each input buffer).
- **Integration role**:
  - Decoder side of SBC plugin; typically chained after `sbcparse`.
  - Negotiates output PCM format to match input rate/channels.
- **Risks / edge cases**:
  - Assumes homogeneous frame length per buffer; mixed/inconsistent data gets skipped.
  - No draining behavior (`buf == NULL` returns OK without flushing partial state).
  - If decode fails mid-buffer, only successfully decoded prefix is output.
  - `BUF_SIZE` is defined but unused (stale/unclear constant).
- **Study notes**:
  - Good file for understanding cap-driven frame math and buffer-per-buffer decode loops in `GstAudioDecoder`.
  - Check how strict parsed-caps guarantees are provided by upstream `sbcparse`.

---

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/sbc/gstsbcdec.h`
- **Purpose**: Declares `GstSbcDec` type and instance/class structures for the SBC decoder element.
- **Important symbols/config**:
  - GObject/GStreamer type macros (`GST_TYPE_SBC_DEC`, `GST_SBC_DEC`, etc.).
  - Instance fields: embedded `sbc_t sbc`, plus cached `frame_len` and `samples_per_frame`.
  - `GST_ELEMENT_REGISTER_DECLARE(sbcdec)` for plugin registration hookup.
- **Dependencies**:
  - `<gst/gst.h>`, `<gst/audio/audio.h>`, `<sbc/sbc.h>`.
- **Integration role**:
  - Shared contract between plugin entry (`sbc-plugin.c`) and decoder implementation (`gstsbcdec.c`).
- **Risks / edge cases**:
  - Macro typo risk: `GST_IS_SBC_DEC_CLASS(obj)` uses `klass` in expansion, which is inconsistent and likely erroneous if used.
- **Study notes**:
  - Minimal state object; most behavior is delegated to audio decoder virtuals and libsbc.

---

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/sbc/gstsbcenc.c`
- **Purpose**: Implements `sbcenc`, a `GstAudioEncoder` element that converts 16-bit PCM to SBC frames.
- **Important symbols/config**:
  - Type/registration: `G_DEFINE_TYPE(GstSbcEnc, ...)`, `GST_ELEMENT_REGISTER_DEFINE(sbcenc, ...)`.
  - Sink caps: raw S16 PCM at SBC-supported rates/channels.
  - Src caps include SBC tunables: `channel-mode`, `blocks`, `subbands`, `allocation-method`, `bitpool`.
  - `gst_sbc_enc_set_format`:
    - Intersects allowed downstream caps with input rate/channels.
    - Fixates defaults (`joint` for stereo, bitpool 64, blocks 16, subbands 8, loudness).
    - Maps negotiated fields into `enc->sbc` (`frequency`, `mode`, `allocation`, etc.).
    - Configures frame sample constraints via `gst_audio_encoder_set_frame_samples_*`.
  - `gst_sbc_enc_handle_frame`: maps input, computes frame count, encodes each frame with `sbc_encode`, outputs packed SBC frames.
- **Dependencies**:
  - GStreamer `GstAudioEncoder`.
  - `libsbc`: `sbc_init`, `sbc_get_frame_length`, `sbc_encode`, `sbc_finish`.
- **Integration role**:
  - Encoder side for Bluetooth/RTP pipelines; output caps include `parsed=true` for downstream packetizers/parsers.
- **Risks / edge cases**:
  - Explicit FIXME: leftover samples at stream end are not handled; hard-min frame policy can drop tails.
  - Negotiation fails if downstream caps conflict with input channels/rate/mode coherence rules.
  - Partial encoding errors produce truncated output (prefix only).
- **Study notes**:
  - Clear example of caps negotiation + fixate + codec-struct mapping in GStreamer encoders.
  - Good place to inspect policy decisions (quality defaults vs strict framing).

---

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/sbc/gstsbcenc.h`
- **Purpose**: Declares `GstSbcEnc` type and encoder instance/class state.
- **Important symbols/config**:
  - Type macros for cast/type-check and `gst_sbc_enc_get_type()`.
  - Instance caches negotiated params (`rate`, `channels`, `blocks`, `subbands`, `bitpool`) plus `sbc_t`.
  - `GST_ELEMENT_REGISTER_DECLARE(sbcenc)` for plugin registration linkage.
- **Dependencies**:
  - GStreamer core/audio headers and `libsbc` headers.
- **Integration role**:
  - Shared declaration used by encoder implementation and plugin bootstrap.
- **Risks / edge cases**:
  - Same macro typo pattern: `GST_IS_SBC_ENC_CLASS(obj)` references `klass` in macro body, likely incorrect if invoked.
- **Study notes**:
  - Keeps runtime state simple; negotiated caps drive nearly all encoder behavior.

---

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/sbc/meson.build`
- **Purpose**: Build integration for the SBC plugin module in `gst-plugins-bad`.
- **Important symbols/config**:
  - Source list: `sbc-plugin.c`, `gstsbcdec.c`, `gstsbcenc.c`.
  - Header/doc source aggregation into `plugin_sources` metadata map.
  - External dep: `dependency('sbc', version: '>= 1.0', required: get_option('sbc'))`.
  - Conditional build: only builds `library('gstsbc', ...)` if `sbc_dep.found()`.
- **Dependencies**:
  - `gstaudio_dep` and `sbc_dep`; uses common plugin args/include dirs/install dirs from parent build.
- **Integration role**:
  - Gates plugin availability on libsbc presence and build option.
- **Risks / edge cases**:
  - Feature can silently disappear in builds where `get_option('sbc')` is disabled or dependency missing.
- **Study notes**:
  - Useful for understanding optional plugin packaging behavior in this tree.

---

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/sbc/sbc-plugin.c`
- **Purpose**: Plugin entrypoint wiring both encoder and decoder elements into one `sbc` GStreamer plugin.
- **Important symbols/config**:
  - `plugin_init` registers `sbcdec` and `sbcenc`.
  - `GST_PLUGIN_DEFINE(...)` exposes plugin metadata: name `sbc`, description, license, package fields.
- **Dependencies**:
  - Depends on declarations from `gstsbcdec.h` and `gstsbcenc.h`.
- **Integration role**:
  - Final glue layer that makes both elements discoverable by the GStreamer registry.
- **Risks / edge cases**:
  - `ret |= GST_ELEMENT_REGISTER(...)` means init succeeds if either registration succeeds; this can mask partial registration failure.
- **Study notes**:
  - Small but critical for runtime discoverability and plugin-level health reporting.


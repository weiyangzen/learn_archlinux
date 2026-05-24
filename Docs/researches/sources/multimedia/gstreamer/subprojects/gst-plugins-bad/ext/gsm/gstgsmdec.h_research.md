# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/gsm/gstgsmdec.h

Source group: `group-024273-4ab8178c5369`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `gstgsm.c`
- **Purpose**: Plugin entrypoint for the GSM module in `gst-plugins-bad`; registers encoder and decoder elements.
- **Important symbols/config**:
  - `plugin_init(GstPlugin *plugin)` registers `gsmenc` and `gsmdec` via `GST_ELEMENT_REGISTER(...)`.
  - `GST_PLUGIN_DEFINE(...)` sets plugin metadata (`name=gsm`, description, version/license/package macros from build config).
- **Dependencies**: Local element headers `gstgsmdec.h`, `gstgsmenc.h`; GStreamer plugin macros.
- **Integration role**: Minimal glue layer that makes both elements discoverable by GStreamer.
- **Risks**: `ret |= ...` means success if either registration path contributes truthy value; if one fails, behavior may still appear partially successful.
- **Study notes**: Good first file to map runtime plugin loading flow before diving into codec logic.

### `gstgsmdec.c`
- **Purpose**: Implements `GstAudioDecoder` subclass `gsmdec` for `audio/x-gsm` and `audio/ms-gsm`.
- **Important symbols/config**:
  - Type/registration: `G_DEFINE_TYPE(GstGSMDec, ...)`, `GST_ELEMENT_REGISTER_DEFINE(gsmdec, ...)`.
  - Pad caps:
    - Sink: `audio/x-gsm` (8 kHz mono) and `audio/ms-gsm` (mono, variable rate in caps).
    - Src: `audio/x-raw` S16 interleaved mono.
  - Lifecycle: `gst_gsmdec_start/stop` create/destroy `gsm` state.
  - Format handling: `gst_gsmdec_set_format` detects plain GSM vs WAV49 (`use_wav49`), sets `GSM_OPT_WAV49`, initializes output format.
  - Framing:
    - `needed` toggles between 33 and 32 bytes for WAV49.
    - `gst_gsmdec_parse` uses adapter size and segment format to pick frame boundaries.
  - Decode path: `gst_gsmdec_handle_frame` maps input, computes frame count, decodes each frame to 160 PCM samples (`ENCODED_SAMPLES`), handles invalid frames with zero-fill/error reporting.
- **Dependencies**: GStreamer audio decoder base class, `GstAdapter`, libgsm (`gsm_create`, `gsm_option`, `gsm_decode`, `gsm_destroy`), `string.h` for `memset`.
- **Integration role**: Converts GSM bitstream packets into raw PCM for downstream audio elements.
- **Risks**:
  - `gst_audio_decoder_finish_frame(dec, outbuf, 1)` always reports one input frame consumed even when multiple internal GSM frames are decoded.
  - Parser returns `GST_FLOW_EOS` when adapter has insufficient bytes (`size < needed`), which can blur “need more data” vs true EOS semantics.
  - In TIME-segment mode, whole-buffer parse plus `needed` reset assumes packetized input and may hide boundary errors for malformed streams.
- **Study notes**: Focus on `needed` state transitions; they are central to WAV49 correctness and easy to regress.

### `gstgsmdec.h`
- **Purpose**: Public/internal type declaration for `GstGSMDec`.
- **Important symbols/config**:
  - GObject type/check macros (`GST_TYPE_GSMDEC`, `GST_GSMDEC`, etc.).
  - Struct fields:
    - `gsm state` (libgsm codec handle),
    - `gint use_wav49`,
    - `gint needed` (next expected frame bytes).
  - Conditional include path via `GSM_HEADER_IN_SUBDIR`.
  - `GST_ELEMENT_REGISTER_DECLARE(gsmdec)`.
- **Dependencies**: `gst/audio/gstaudiodecoder.h`, libgsm headers.
- **Integration role**: Contract between decoder implementation and plugin registration/build system.
- **Risks**: Mutable decode state (`needed`) persists across calls; any future reentrancy/flush handling must reset it carefully.
- **Study notes**: Header cleanly reveals decoder state machine variables used in `.c`.

### `gstgsmenc.c`
- **Purpose**: Implements `GstAudioEncoder` subclass `gsmenc` converting PCM S16 mono 8 kHz to GSM frames.
- **Important symbols/config**:
  - Type/registration: `G_DEFINE_TYPE(GstGSMEnc, ...)`, `GST_ELEMENT_REGISTER_DEFINE(gsmenc, ...)`.
  - Pad caps:
    - Sink: raw S16 interleaved mono 8 kHz.
    - Src: `audio/x-gsm` mono 8 kHz.
  - Lifecycle: `gst_gsmenc_start/stop` create/destroy gsm state; explicitly disables WAV49 (`GSM_OPT_WAV49 = 0`).
  - Format setup: `gst_gsmenc_set_format` fixes output caps and frame constraints:
    - min/max frame samples = 160,
    - max frames per buffer = 1.
  - Encode path: `gst_gsmenc_handle_frame` maps 320-byte PCM input (160 samples), emits fixed 33-byte GSM frame via `gsm_encode`.
- **Dependencies**: GStreamer audio encoder base class, libgsm encode APIs.
- **Integration role**: Upstream codec stage for telephony-style GSM transport/storage.
- **Risks**:
  - Trailing data `<320` bytes is discarded (flush/remnant handling intentionally minimal).
  - No explicit libgsm encode error path (assumes call succeeds).
  - Hard caps at 8 kHz mono; incompatible input must be converted upstream.
- **Study notes**: Encoder is simpler than decoder; most behavior is base-class framing contract plus fixed-size transform.

### `gstgsmenc.h`
- **Purpose**: Type declaration for `GstGSMEnc`.
- **Important symbols/config**:
  - GObject macros (`GST_TYPE_GSMENC`, casts/checks).
  - Struct keeps only `gsm state` beyond `GstAudioEncoder` parent.
  - Conditional libgsm header include logic (`GSM_HEADER_IN_SUBDIR`).
  - `GST_ELEMENT_REGISTER_DECLARE(gsmenc)`.
- **Dependencies**: `gst/audio/gstaudioencoder.h`, libgsm.
- **Integration role**: Declares encoder ABI surface used by implementation and plugin entrypoint.
- **Risks**: Minimal state means few internal safeguards; behavior relies heavily on base-class frame management.
- **Study notes**: Mirror structure to decoder header helps quickly compare complexity asymmetry.

### `meson.build`
- **Purpose**: Build-system wiring for optional GSM plugin compilation and installation.
- **Important symbols/config**:
  - Source/header lists: `gsm_sources`, `gsm_headers`; contributes to `plugin_sources` doc metadata.
  - Feature gate: `if get_option('gsm').disabled() subdir_done()`.
  - Dependency/header detection:
    - `gsm_dep = cc.find_library('gsm', required: get_option('gsm'))`
    - probes `gsm_create` in `gsm.h` then `gsm/gsm.h`.
    - sets `-DGSM_HEADER_IN_SUBDIR` when only subdir header layout is usable.
    - hard error if option enabled, library found, but headers unusable.
  - Target: builds shared library `gstgsm` with `gstaudio_dep` + `gsm_dep`, installs to plugin dir.
- **Dependencies**: Meson compiler checks, libgsm, GStreamer audio dependency bundle (`gstaudio_dep`), project-wide args/config include dir.
- **Integration role**: Controls whether GSM plugin participates in build based on feature option + environment capabilities.
- **Risks**:
  - Header symbol probe and library probe are separate; unusual sysroots can pass one and fail operational linkage later.
  - Behavior changes based on `get_option('gsm')` mode (auto/enabled/disabled), so CI matrix should include explicit enabled mode.
- **Study notes**: Key portability point is header path detection and `GSM_HEADER_IN_SUBDIR` propagation into C sources.


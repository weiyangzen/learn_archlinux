# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/voaacenc/gstvoaacenc.c

Source group: `group-024345-039637880707`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/voaacenc/gstvoaac.c`
- **Purpose**: Minimal plugin entrypoint that registers the `voaacenc` GStreamer element at plugin load time.
- **Important symbols/config**:
  - `plugin_init(GstPlugin *plugin)`: calls `GST_ELEMENT_REGISTER(voaacenc, plugin)`.
  - `GST_PLUGIN_DEFINE(...)`: exports plugin metadata (`name=voaacenc`, description, version, LGPL, package/origin).
- **Dependencies**:
  - GStreamer plugin macros and registration API.
  - Local `gstvoaacenc.h` for element declaration linkage.
- **Integration role**:
  - Connects the element implementation to GStreamer’s plugin discovery/registry.
- **Risks**:
  - Very low logic risk; failure mode is mainly registration failure.
- **Study notes**:
  - All runtime behavior lives in `gstvoaacenc.c`; this file is bootstrap only.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/voaacenc/gstvoaacenc.c`
- **Purpose**: Full `GstAudioEncoder`-based AAC encoder element implementation backed by `vo-aacenc`.
- **Important symbols/config**:
  - Defaults/constants: `VOAAC_ENC_DEFAULT_BITRATE=128000`, `VOAAC_ENC_DEFAULT_OUTPUTFORMAT=raw(0)`, MPEG-4, 16-bit PCM input.
  - Pads/caps:
    - Sink: `audio/x-raw`, S16 interleaved, limited sample-rate set, channels 1 or 2.
    - Src: `audio/mpeg`, `mpegversion=4`, `stream-format` `{adts, raw}`, profile `lc`.
  - Property: `bitrate` (`0..320000`, default 128k).
  - Lifecycle: `gst_voaacenc_start/stop/set_format/handle_frame`.
  - Negotiation helpers:
    - `gst_voaacenc_negotiate()` chooses ADTS vs RAW from downstream caps.
    - `gst_voaacenc_create_source_pad_caps()` builds AAC caps + `codec_data` for RAW.
  - Codec bridge:
    - `voaacenc_core_init/set_parameter/uninit`.
    - Custom VO memory callbacks (`Alloc/Free/Set/Copy/Check`).
- **Dependencies**:
  - GStreamer core/audio/pbutils (`gst_audio_encoder_*`, AAC codec-utils).
  - `vo-aacenc` API (`voGetAACEncAPI`, `VO_AUDIO_CODECAPI`, `AACENC_PARAM`).
  - GLib/GObject for type/property system.
- **Integration role**:
  - Acts as translation layer: GStreamer PCM frames in, vo-aacenc calls, AAC frames out.
  - Handles caps negotiation and exposes correct stream metadata for downstream muxers/sinks.
- **Risks**:
  - **Channel support mismatch risk**: caps advertise sink channels 1/2, but reorder table includes up to 6; frame reorder indexes by `info->channels - 1` without local guard here.
  - **Trailing data handling**: sub-frame leftovers are discarded (`finish_frame(..., NULL, -1)`), potentially dropping tail audio.
  - **Input sizing rigidity**: hard assumes one AAC frame = `channels * 2 * 1024` bytes; non-conforming upstream chunking relies on baseclass behavior.
  - **Error-path observability**: encode failure reports generic error only.
- **Study notes**:
  - Confirm in broader tree whether vo-aacenc plugin is considered legacy/deprecated.
  - Check whether `GstAudioEncoder` framing guarantees make discard path acceptable for target pipelines.
  - Verify how downstream prefers `adts` vs `raw` in common mux scenarios.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/voaacenc/gstvoaacenc.h`
- **Purpose**: Public/private header declaring `GstVoAacEnc` type and instance fields used by implementation.
- **Important symbols/config**:
  - GObject type macros: `GST_TYPE_VOAACENC`, `GST_VOAACENC(...)`, etc.
  - Struct fields include runtime state: bitrate, channels/rate/output format, input buffer size, codec API handle, VO memory operator.
  - `GST_ELEMENT_REGISTER_DECLARE(voaacenc)` for plugin registration linkage.
- **Dependencies**:
  - `gst/audio/gstaudioencoder.h`.
  - `vo-aacenc/voAAC.h` and `vo-aacenc/cmnMemory.h`.
- **Integration role**:
  - Shared contract between plugin init and element implementation; embeds `GstAudioEncoder` as parent instance.
- **Risks**:
  - Exposes internal state fields directly (no private struct), increasing coupling within C unit(s).
- **Study notes**:
  - `discont` exists but is not used in provided implementation, suggesting leftover or planned discontinuity handling.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/voaacenc/meson.build`
- **Purpose**: Build script for compiling/installing the `voaacenc` plugin when dependency is present.
- **Important symbols/config**:
  - Sources: `gstvoaac.c`, `gstvoaacenc.c`; header `gstvoaacenc.h`.
  - `plugin_sources += {'voaacenc': ...}` feeds documentation/introspection source listing.
  - Dependency gate: `dependency('vo-aacenc', required : get_option('voaacenc'))`.
  - Plugin target: `library('gstvoaacenc', ...)` with deps `[gstbase_dep, gstpbutils_dep, gstaudio_dep, voaac_dep]`.
- **Dependencies**:
  - Meson options (`get_option('voaacenc')`) and GStreamer bad-plugin shared build vars.
  - External `vo-aacenc` dev package.
- **Integration role**:
  - Conditional inclusion into `gst-plugins-bad` plugin set; installs into `plugins_install_dir`.
- **Risks**:
  - Feature availability is build-environment dependent; missing `vo-aacenc` silently removes plugin unless required option enforces failure.
- **Study notes**:
  - For distro packaging, check default value of Meson option `voaacenc` to know whether plugin is optional, auto, or forced.


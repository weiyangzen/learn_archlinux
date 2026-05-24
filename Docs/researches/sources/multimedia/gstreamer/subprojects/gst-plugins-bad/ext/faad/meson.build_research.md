# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/faad/meson.build

Source group: `group-024267-c717113a1bc8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/faad/gstfaad.c`

- **Purpose**: Implements the `faad` GStreamer audio decoder element (`GstAudioDecoder` subclass) for AAC (MPEG-2/4), handling both packetized (`codec_data`/framed) and raw ADTS/ADIF streams.
- **Important symbols / behavior**:
  - Element/type registration: `G_DEFINE_TYPE`, `GST_ELEMENT_REGISTER_DEFINE`, `GST_PLUGIN_DEFINE`.
  - Pad caps:
    - Sink: `audio/mpeg` with `mpegversion=2` and `mpegversion=4` (`stream-format` raw/adts).
    - Src: only `audio/x-raw` S16 enabled (`STATIC_CAPS`), other formats disabled by comment due to FAAD buffer issues.
  - Lifecycle vfuncs: `start`, `stop`, `set_format`, `parse`, `handle_frame`, `flush`.
  - Decoder setup: `gst_faad_open_decoder()` sets FAAD config (`LC`, `dontUpSampleImplicitSBR=1`, `FAAD_FMT_16BIT`).
  - Stream init paths:
    - `faacDecInit2()` from `codec_data` (or generated `fake_codec_data`).
    - `faacDecInit()` from bitstream headers for raw/non-packetized.
  - Raw sync parsing: `gst_faad_sync()` validates ADTS by checking next syncpoint, supports ADIF marker.
  - Channel handling: `gst_faad_chanpos_to_gst()` maps FAAD positions to GStreamer, computes reorder map with `gst_audio_get_channel_reorder_map()`.
- **Dependencies**:
  - GStreamer core/audio APIs (`gst/audio/audio.h`, `GstAudioDecoder`, `GstAudioInfo`, adapters, caps negotiation).
  - FAAD/NeAACDec API (`faacDecOpen/Init/Init2/Decode/Close/...` from `neaacdec.h`).
- **Integration role**:
  - Acts as decode stage in pipelines between demux/parser and PCM consumers.
  - Negotiates output caps dynamically on first frame / format changes, then pushes decoded PCM via `gst_audio_decoder_finish_frame`.
- **Risks / caveats**:
  - Code comments explicitly flag FAAD limitations; non-16-bit output disabled.
  - Channel-related fixed-size arrays in use (`position[6]`, struct arrays `[6]`) while caps allow up to 8 channels; potential bounds mismatch risk if decoder reports >6.
  - Raw-stream resync logic may drop/terminate on weak/partial sync conditions (`GST_FLOW_EOS` from parse when no sync).
  - Fake codec-data generation uses fixed profile assumption (`LTP` path); may be brittle for some streams.
- **Study notes**:
  - Trace critical flow: `set_format` -> `parse` -> `handle_frame` -> `update_caps` -> reorder/copy -> `finish_frame`.
  - Review error paths (`open/init/decode/negotiation/sample_overflow`) for robustness expectations.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/faad/gstfaad.h`

- **Purpose**: Declares `GstFaad` instance/class types and decoder state layout.
- **Important symbols / state**:
  - GObject type/check macros (`GST_TYPE_FAAD`, `GST_FAAD`, etc.).
  - `GstFaad` fields:
    - Format tracking: `samplerate`, `channels`, `bps`.
    - Channel mapping/reorder state: `channel_positions`, `aac_positions[6]`, `gst_positions[6]`, `need_reorder`, `reorder_map[64]`.
    - Init helpers: `fake_codec_data[2]`, `last_header`.
    - FAAD handle/state: `faacDecHandle handle`, `gboolean init`, `packetised`.
  - Registration declarations: `gst_faad_get_type()`, `GST_ELEMENT_REGISTER_DECLARE(faad)`.
- **Dependencies**:
  - GStreamer (`gst/gst.h`, `gst/audio/gstaudiodecoder.h`).
  - FAAD headers (`neaacdec.h`).
- **Integration role**:
  - Shared contract between implementation and GObject/GStreamer type system; defines all runtime decode/reconfiguration bookkeeping.
- **Risks / caveats**:
  - Struct’s channel-position arrays are fixed at 6 entries; aligns with `.c` assumptions and may constrain/high-risk for >6-channel scenarios.
- **Study notes**:
  - Use this header to map every mutable field to where it is set/reset in `gstfaad.c` (`reset`, `set_format`, `update_caps`, decode loop).

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/faad/meson.build`

- **Purpose**: Build-system definition for compiling/installing the `gstfaad` plugin in `gst-plugins-bad`.
- **Important configuration logic**:
  - GPL gating: `get_option('faad').require(gpl_allowed, ...)` enforces `-Dgpl=enabled` when explicitly requested.
  - Early exit when disabled: sets empty dependency and `subdir_done()`.
  - Capability checks:
    - `have_faad`: `neaacdec.h` has `NeAACDecOpen`.
    - `have_faad_2_7`: also requires `LATM` symbol (minimum FAAD 2.7 check).
  - Link check: `cc.find_library('faad', required: faad_opt)`.
  - Plugin build only when library found and version check passes; adds compile defines `-DFAAD2_MINOR_VERSION=7` and `-DFAAD_IS_NEAAC`.
- **Dependencies**:
  - External: system `faad` library + headers.
  - Internal GStreamer deps: `gstaudio_dep`, `gstpbutils_dep`, `gsttag_dep`.
- **Integration role**:
  - Controls whether `gstfaad` is produced and installed into the plugin directory; also registers source/header paths for plugin docs metadata map.
- **Risks / caveats**:
  - Build success depends on both symbol-level header checks and library presence; mismatched dev/runtime FAAD installations can block plugin build.
  - Strict GPL option behavior can surprise builds that enable `faad` without enabling GPL plugins.
- **Study notes**:
  - For portability/debugging, inspect Meson option values (`faad`, `gpl`) and symbol availability first when plugin is missing from build output.


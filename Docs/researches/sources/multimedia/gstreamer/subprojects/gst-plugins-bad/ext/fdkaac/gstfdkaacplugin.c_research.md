# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/fdkaac/gstfdkaacplugin.c

Source group: `group-024268-7ece597bd5ad`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `gstfdkaac.c`
- **Purpose:** Central AAC channel-layout lookup table (`channel_layouts`) shared by encoder/decoder for mapping between GStreamer channel positions and FDK AAC `CHANNEL_MODE`.
- **Important symbols/config:** `GstFdkAacChannelLayout`, `MODE_*` values, sentinel `{0, MODE_INVALID, ...}` for iteration stop.
- **Version-gated behavior:** Extra layouts are compiled only with `HAVE_FDK_AAC_0_1_4` and `HAVE_FDK_AAC_2_0_0` (7.1/6.1/top-front variants).
- **Integration role:** Decoder uses this for `channelConfig` interpretation; encoder uses it to validate input channel masks and choose `AACENC_CHANNELMODE`.
- **Risks:** Multiple “formal/informal” variants share channel count+mode; first matching entry wins, so ordering matters. Missing exotic layouts falls back to decoder’s dynamic mapping path.
- **Study notes:** Compare this table against ISO/IEC channel config definitions and FDK release notes when debugging surround mismatches.

### `gstfdkaac.h`
- **Purpose:** Shared public-private header defining cross-file channel layout struct and extern table.
- **Important symbols:** `GstFdkAacChannelLayout { channels, mode, positions[8] }`, `channel_layouts[]`.
- **Dependencies:** GStreamer audio API (`GstAudioChannelPosition`) and FDK core type (`CHANNEL_MODE` from `FDK_audio.h`).
- **Integration role:** Glue contract between `gstfdkaac.c`, encoder, and decoder.
- **Risks:** Fixed `positions[8]` assumes table-driven layouts cap at 8 channels; decoder has separate dynamic arrays up to 64.

### `gstfdkaacdec.c`
- **Purpose:** `fdkaacdec` element implementation (`GstAudioDecoder` subclass) for AAC decode via libfdk-aac.
- **Important symbols/config:** `gst_fdkaacdec_set_format`, `gst_fdkaacdec_handle_frame`, `gst_fdkaacdec_map_channels`, `gst_fdkaacdec_map_channel_config`; caps include `adts/adif/raw` and channel ranges gated by `HAVE_FDK_AAC_0_1_4`.
- **Dependencies:** FDK decoder API (`aacDecoder_*`), GStreamer audio base class, pbutils for AAC caps handling.
- **Integration role:** Negotiates output PCM `S16` interleaved, maps FDK channel metadata to GStreamer positions, and reorders channels if required.
- **Risks:** Several early-failure paths in `set_format` return `FALSE` after opening/configuring decoder without immediate close; cleanup is deferred to later lifecycle calls. TODOs indicate missing LOAS/LATM and explicit error concealment.
- **Study notes:** Channel mapping logic is the most complex part; inspect macro-driven `PUSH_CHAN`/`SHIFT_CHAN` flow and cache reuse (`channel_types/channel_indices/config`) when investigating layout bugs.

### `gstfdkaacdec.h`
- **Purpose:** Decoder type/state definition and GObject type macros.
- **Important symbols:** `GstFdkAacDec` fields for decoder handle, decode buffer, stream/channel cache (`config`, `channel_types`, `positions`), reorder flag, and negotiated `GstAudioInfo`.
- **Dependencies:** `gstaudiodecoder.h`, `aacdecoder_lib.h`.
- **Integration role:** State container used across lifecycle (`start/stop/set_format/handle_frame/flush`).
- **Risks:** Manual buffer/handle lifecycle requires strict error-path discipline to avoid leaks/stale state.

### `gstfdkaacenc.c`
- **Purpose:** `fdkaacenc` element implementation (`GstAudioEncoder` subclass) for AAC encode via libfdk-aac.
- **Important symbols/config:** properties `bitrate`, `peak-bitrate`, `afterburner`, `rate-control` (CBR/VBR), `vbr-preset`; `gst_fdkaacenc_set_format` does full encoder parameterization and output caps generation.
- **Dependencies:** FDK encoder API (`aacEnc*`, `aacEncoder_SetParam`), GStreamer audio encoder base, pbutils (`gst_codec_utils_aac_caps_set_level_and_profile`).
- **Integration role:** Converts raw S16 PCM to AAC (`raw/adif/adts`), selects AOT/profile (`lc`, `he-aac-v1`, `he-aac-v2`, `ld`), sets channel mode from shared layout table, handles channel reorder in input path.
- **Risks:** Format negotiation depends heavily on downstream allowed caps (stream-format/profile); unexpected caps may silently keep defaults. Bitrate auto-selection is heuristic and may be surprising for multichannel/high-rate inputs.
- **Study notes:** For behavior debugging, follow order: allowed caps parse -> `aacEncoder_SetParam` sequence -> `aacEncInfo` -> src caps construction (`codec_data`, `profile`, `base-profile` adjustment).

### `gstfdkaacenc.h`
- **Purpose:** Encoder type definition, property enums, and type macros.
- **Important symbols:** `GstFdkAacVbrPreset`, `GstFdkAacRateControl`, `GstFdkAacEnc` runtime fields (`enc`, `outbuf_size`, `samples_per_frame`, reorder pointers, drain state, quality/rate-control props).
- **Dependencies:** `gstaudioencoder.h`, `aacenc_lib.h`.
- **Integration role:** ABI contract for encoder implementation and plugin API enum exposure.
- **Risks:** `aac_positions` is a borrowed pointer to static layout data; safe here but relies on table lifetime/static storage.

### `gstfdkaacplugin.c`
- **Purpose:** Plugin entrypoint registering encoder and decoder elements.
- **Important symbols:** `plugin_init`, `GST_PLUGIN_DEFINE`, `GST_ELEMENT_REGISTER(fdkaacenc/fdkaacdec)`.
- **Dependencies:** GStreamer plugin framework and the two element classes.
- **Integration role:** Binds both elements into one `fdkaac` plugin module.
- **Risks:** `ret` uses `|=` with initial `FALSE`, so init can report success if only one element registers; partial registration may be masked.

### `meson.build`
- **Purpose:** Build wiring for optional `fdkaac` plugin in gst-plugins-bad.
- **Important symbols/config:** `dependency('fdk-aac', allow_fallback: true, required: get_option('fdkaac'))`, feature defines `HAVE_FDK_AAC_0_1_4` and `HAVE_FDK_AAC_2_0_0`, library target `gstfdkaac`.
- **Dependencies:** `gstaudio_dep`, `gstpbutils_dep`, `fdkaac_dep`, common plugin args/install dirs.
- **Integration role:** Controls whether plugin is built and which code paths compile based on detected FDK version.
- **Risks:** ABI/API drift across FDK versions is handled by compile-time defines only; runtime behavior still depends on negotiated caps/layout compatibility.
- **Study notes:** If channel-count/support discrepancies appear across systems, first verify resolved `fdk-aac` version and resulting preprocessor defines from this file.


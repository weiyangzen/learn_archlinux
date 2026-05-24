# Research: sources/multimedia/pipewire/spa/include/spa/param/audio/iec958-utils.h

Source group: `group-025557-a32564c3c1ab`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/pipewire/spa/include/spa/param/audio/aac-types.h`
- Purpose/integration: publishes SPA runtime type metadata for AAC stream-format enums so SPA Pods and debug/introspection layers can render symbolic names.
- Important symbols/deps: `SPA_TYPE_INFO_AudioAACStreamFormat`, `SPA_TYPE_INFO_AUDIO_AAC_STREAM_FORMAT_BASE`, `spa_type_audio_aac_stream_format[]`; depends on `spa/utils/type.h` and enum values from `aac.h`.
- Risks/study notes: enum-table drift is the main maintenance risk; table uses `0` sentinel and does not include `CUSTOM` range names.

### `sources/multimedia/pipewire/spa/include/spa/param/audio/aac-utils.h`
- Purpose/integration: inline parse/build helpers for AAC `SPA_TYPE_OBJECT_Format` Pods; used by generic audio format dispatch.
- Important symbols/deps: `spa_format_audio_aac_parse()`, `spa_format_audio_aac_build()`, fields `rate/channels/bitrate/stream_format`; depends on POD parser/builder, `format.h`, and format keys from `spa/param/format-utils.h`.
- Risks/study notes: `stream_format != 0` gates serialization (so `UNKNOWN` omitted); callers must initialize `spa_audio_info_aac` before parse to avoid stale values for absent optional fields.

### `sources/multimedia/pipewire/spa/include/spa/param/audio/aac.h`
- Purpose/integration: defines AAC-specific data model used in `spa_audio_info` union and AAC parse/build helpers.
- Important symbols/deps: `enum spa_audio_aac_stream_format`, `struct spa_audio_info_aac`, `SPA_AUDIO_INFO_AAC_INIT`; includes `raw.h` for common types.
- Risks/study notes: enum covers multiple transport/framing modes; negotiate carefully because `RAW` vs ADTS/LOAS/LATM materially affects downstream decoders.

### `sources/multimedia/pipewire/spa/include/spa/param/audio/ac3-utils.h`
- Purpose/integration: parse/build helpers for AC-3 format Pods (rate/channels only).
- Important symbols/deps: `spa_format_audio_ac3_parse/build`; uses `SPA_MEDIA_SUBTYPE_ac3` + encoded audio marker; depends on POD + audio format headers.
- Risks/study notes: sparse model means no bitrate/profile metadata; negotiation is intentionally minimal and may be insufficient for specialized AC-3 pipelines.

### `sources/multimedia/pipewire/spa/include/spa/param/audio/ac3.h`
- Purpose/integration: AC-3 info struct for union-based format negotiation.
- Important symbols/deps: `struct spa_audio_info_ac3 { rate, channels }`, `SPA_AUDIO_INFO_AC3_INIT`; includes `raw.h`.
- Risks/study notes: no extension/profile fields, so format distinction beyond subtype must happen elsewhere.

### `sources/multimedia/pipewire/spa/include/spa/param/audio/alac-utils.h`
- Purpose/integration: parse/build helpers for ALAC encoded format Pods.
- Important symbols/deps: `spa_format_audio_alac_parse/build`; keys `rate/channels`, subtype `SPA_MEDIA_SUBTYPE_alac`.
- Risks/study notes: omits ALAC codec-specific parameters; interoperability depends on external/container metadata.

### `sources/multimedia/pipewire/spa/include/spa/param/audio/alac.h`
- Purpose/integration: ALAC format info container for `spa_audio_info` union.
- Important symbols/deps: `struct spa_audio_info_alac`, init macro; depends on `raw.h`.
- Risks/study notes: minimal schema keeps ABI simple but limits detailed capability signaling.

### `sources/multimedia/pipewire/spa/include/spa/param/audio/amr-types.h`
- Purpose/integration: runtime type info table for AMR band mode enum names.
- Important symbols/deps: `spa_type_audio_amr_band_mode[]`, macros for enum namespace; depends on `type.h` and `amr.h`.
- Risks/study notes: only `NB/WB` and `UNKNOWN`; any future modes require synchronized enum and table update.

### `sources/multimedia/pipewire/spa/include/spa/param/audio/amr-utils.h`
- Purpose/integration: parse/build helpers for AMR format Pods with `band_mode`.
- Important symbols/deps: `spa_format_audio_amr_parse/build`, key `SPA_FORMAT_AUDIO_AMR_bandMode`, subtype `amr`.
- Risks/study notes: `band_mode != 0` omission behavior means unknown mode not serialized; caller-side defaults matter for deterministic negotiation.

### `sources/multimedia/pipewire/spa/include/spa/param/audio/amr.h`
- Purpose/integration: AMR info model (`rate/channels/band_mode`) used by utilities and union dispatch.
- Important symbols/deps: `enum spa_audio_amr_band_mode`, `struct spa_audio_info_amr`, init macro.
- Risks/study notes: AMR-WB typically implies different sampling regimes; code does not enforce consistency between `band_mode` and `rate`.

### `sources/multimedia/pipewire/spa/include/spa/param/audio/ape-utils.h`
- Purpose/integration: parse/build helpers for Monkey’s Audio (APE) encoded format Pods.
- Important symbols/deps: `spa_format_audio_ape_parse/build`, subtype `ape`, fields `rate/channels`.
- Risks/study notes: no compression-level/version details; this header only negotiates coarse stream properties.

### `sources/multimedia/pipewire/spa/include/spa/param/audio/ape.h`
- Purpose/integration: APE format info struct for common audio format union.
- Important symbols/deps: `spa_audio_info_ape`, init macro; depends on `raw.h`.
- Risks/study notes: strictly minimal; extensions would require ABI-conscious union growth in `format.h`.

### `sources/multimedia/pipewire/spa/include/spa/param/audio/compressed.h`
- Purpose/integration: convenience umbrella include for compressed-audio info headers.
- Important symbols/deps: aggregates codec headers (`aac/ac3/alac/.../wma`), no new types/functions.
- Risks/study notes: include-order convenience only; does not include parse/build utils, so callers still need `*-utils.h` or `format-utils.h`.

### `sources/multimedia/pipewire/spa/include/spa/param/audio/dsd-utils.h`
- Purpose/integration: parse/build helpers for DSD with bit order, interleave, rate, channels, optional channel positions.
- Important symbols/deps: `spa_format_audio_dsd_parse/build`; uses `SPA_AUDIO_FLAG_UNPOSITIONED`, `SPA_PARAM_BITORDER_unknown`, array copy helpers.
- Risks/study notes: explicit bounds check on channels vs allocated positions prevents overflow; parse sets unpositioned when position array missing/mismatched, which consumers must honor.

### `sources/multimedia/pipewire/spa/include/spa/param/audio/dsd.h`
- Purpose/integration: DSD-specific audio description including bitorder/interleave and position array.
- Important symbols/deps: `struct spa_audio_info_dsd`, DSD comments define planar/interleaved semantics; includes `param.h` and `raw.h`.
- Risks/study notes: `rate` is documented as bytes/sec (not samples/sec), easy to misinterpret; interleave sign semantics are subtle and should be tested.

### `sources/multimedia/pipewire/spa/include/spa/param/audio/dsp-utils.h`
- Purpose/integration: parse/build helpers for DSP subtype carrying only a DSP format id.
- Important symbols/deps: `spa_format_audio_dsp_parse/build`, key `SPA_FORMAT_AUDIO_format`.
- Risks/study notes: leaves all non-format properties unspecified; suitable for internal DSP-domain routing, not full stream description.

### `sources/multimedia/pipewire/spa/include/spa/param/audio/dsp.h`
- Purpose/integration: simple DSP audio info struct (`enum spa_audio_format format`).
- Important symbols/deps: `spa_audio_info_dsp`, init macro; depends on `raw.h` format enum.
- Risks/study notes: format must be one of DSP-capable values; no channel/rate fields means external agreement is required.

### `sources/multimedia/pipewire/spa/include/spa/param/audio/dts-types.h`
- Purpose/integration: runtime type metadata for DTS extension type enum (core vs HD variants).
- Important symbols/deps: `spa_type_audio_dts_ext_type[]`, macros for namespace string prefixes.
- Risks/study notes: mapping uses short names `HRA`/`MA`; keep aligned with public API docs to avoid user-facing ambiguity.

### `sources/multimedia/pipewire/spa/include/spa/param/audio/dts-utils.h`
- Purpose/integration: parse/build helpers for DTS format Pods including optional `ext_type`.
- Important symbols/deps: `spa_format_audio_dts_parse/build`, key `SPA_FORMAT_AUDIO_DTS_extType`, subtype `dts`.
- Risks/study notes: extension omitted when zero/unknown; downstream handling should treat absent ext_type as “unspecified,” not necessarily “core-only.”

### `sources/multimedia/pipewire/spa/include/spa/param/audio/dts.h`
- Purpose/integration: DTS audio schema including HD extension classification.
- Important symbols/deps: `enum spa_audio_dts_ext_type`, `struct spa_audio_info_dts`, init macro.
- Risks/study notes: model captures extension family only, not full DTS profile/bitstream details.

### `sources/multimedia/pipewire/spa/include/spa/param/audio/eac3-utils.h`
- Purpose/integration: parse/build helpers for Dolby E-AC-3 Pods.
- Important symbols/deps: `spa_format_audio_eac3_parse/build`, subtype `eac3`, fields `rate/channels`.
- Risks/study notes: no E-AC-3 dependent-substream metadata; negotiation remains high-level.

### `sources/multimedia/pipewire/spa/include/spa/param/audio/eac3.h`
- Purpose/integration: E-AC-3 info struct for union-based format representation.
- Important symbols/deps: `spa_audio_info_eac3`, init macro.
- Risks/study notes: compact schema reduces negotiation precision for advanced Dolby metadata.

### `sources/multimedia/pipewire/spa/include/spa/param/audio/flac-utils.h`
- Purpose/integration: parse/build helpers for FLAC subtype format Pods.
- Important symbols/deps: `spa_format_audio_flac_parse/build`, subtype `flac`, fields `rate/channels`.
- Risks/study notes: does not expose bits-per-sample or blocksize; assumes those are out-of-band or decoder-derived.

### `sources/multimedia/pipewire/spa/include/spa/param/audio/flac.h`
- Purpose/integration: FLAC info struct in shared audio union.
- Important symbols/deps: `spa_audio_info_flac`, init macro.
- Risks/study notes: minimal description, consistent with other compressed codecs in this layer.

### `sources/multimedia/pipewire/spa/include/spa/param/audio/format-utils.h`
- Purpose/integration: central parse/build dispatcher for all audio media subtypes; validates structure size for subtype-specific views.
- Important symbols/deps: `spa_format_audio_ext_valid_size`, `spa_format_audio_ext_parse/build`, convenience wrappers without explicit size.
- Risks/study notes: robust against undersized caller structs via `size` checks; subtype additions require edits in three places (valid-size switch, parse switch, build switch), a common source of drift.

### `sources/multimedia/pipewire/spa/include/spa/param/audio/format.h`
- Purpose/integration: canonical `spa_audio_info` tagged-union container shared by all audio format code paths.
- Important symbols/deps: `media_type`, `media_subtype`, `union info{...}` including raw/compressed variants.
- Risks/study notes: notable likely typo-risk: union member `struct spa_audio_info_ape opus;` appears inconsistent with intended `spa_audio_info_opus`; verify upstream behavior before relying on `info.opus`.

### `sources/multimedia/pipewire/spa/include/spa/param/audio/iec958-types.h`
- Purpose/integration: type table and name conversion helpers for IEC958 codec enum.
- Important symbols/deps: `spa_type_audio_iec958_codec[]`, `spa_type_audio_iec958_codec_from_short_name()`, `...to_short_name()`.
- Risks/study notes: conversions default to `UNKNOWN`; short-name stability matters for config/UI compatibility.

### `sources/multimedia/pipewire/spa/include/spa/param/audio/iec958-utils.h`
- Purpose/integration: parse/build helpers for IEC958 format Pods with codec and rate.
- Important symbols/deps: `spa_format_audio_iec958_parse/build`, key `SPA_FORMAT_AUDIO_iec958Codec`, subtype `iec958`.
- Risks/study notes: struct has `flags` but parser/builder ignore it here; any flag semantics are currently non-negotiated in these helpers.

### `sources/multimedia/pipewire/spa/include/spa/param/audio/iec958.h`
- Purpose/integration: IEC958 codec enum and info struct.
- Important symbols/deps: `enum spa_audio_iec958_codec`, `struct spa_audio_info_iec958 { codec, flags, rate }`.
- Risks/study notes: codec list blends PCM and encapsulated compressed families; ensure endpoint capability checks are codec-specific.

### `sources/multimedia/pipewire/spa/include/spa/param/audio/layout-types.h`
- Purpose/integration: name-to-layout parser for predefined channel layouts plus dynamic `AUX<n>` layouts.
- Important symbols/deps: `spa_type_audio_layout_info[]`, `spa_audio_layout_info_parse_name()`, size-aware limit via `SPA_AUDIO_LAYOUT_INFO_MAX_POSITION`.
- Risks/study notes: layout parse can return `-EINVAL` on size overflow and `-ENOTSUP` for unknown labels; `AUX` parse accepts large counts up to provided capacity.

### `sources/multimedia/pipewire/spa/include/spa/param/audio/layout.h`
- Purpose/integration: defines `spa_audio_layout_info` and a large macro catalog of named channel layouts.
- Important symbols/deps: `SPA_AUDIO_LAYOUT_*` macros, `SPA_AUDIO_LAYOUT_INFO_MAX_POSITION`.
- Risks/study notes: macro-based initialization is compact but error-prone during edits; channel-order correctness is critical because many layouts share channel counts with different ordering.

### `sources/multimedia/pipewire/spa/include/spa/param/audio/mp3-types.h`
- Purpose/integration: enum type metadata for MP3 channel modes.
- Important symbols/deps: `spa_type_audio_mp3_channel_mode[]` with `Mono/Stereo/Joint-stereo/Dual`.
- Risks/study notes: string labels are user-facing; any rename can break short-name-based parsing if used elsewhere.

### `sources/multimedia/pipewire/spa/include/spa/param/audio/mp3-utils.h`
- Purpose/integration: parse/build helpers for MP3 subtype with `channel_mode`.
- Important symbols/deps: `spa_format_audio_mp3_parse/build`, key `SPA_FORMAT_AUDIO_MP3_channelMode`, subtype `mp3`.
- Risks/study notes: channel mode omitted on zero/unknown; caller should resolve conflicts between `channels` and `channel_mode`.

### `sources/multimedia/pipewire/spa/include/spa/param/audio/mp3.h`
- Purpose/integration: MP3 channel-mode enum and info struct.
- Important symbols/deps: `enum spa_audio_mp3_channel_mode`, `struct spa_audio_info_mp3`.
- Risks/study notes: comments distinguish stereo vs dual-mono semantics; downstream channel-matrix decisions should respect this field.

### `sources/multimedia/pipewire/spa/include/spa/param/audio/mpegh-utils.h`
- Purpose/integration: parse/build helpers for MPEG-H (MHAS-assumed) format Pods.
- Important symbols/deps: `spa_format_audio_mpegh_parse/build`, currently only `rate`, subtype `mpegh`.
- Risks/study notes: intentionally no channel metadata; applications expecting channel-count negotiation must treat MPEG-H separately.

### `sources/multimedia/pipewire/spa/include/spa/param/audio/mpegh.h`
- Purpose/integration: MPEG-H info schema and explanatory spec context in comments.
- Important symbols/deps: `struct spa_audio_info_mpegh { rate }`, init macro.
- Risks/study notes: entity/object-based nature means traditional channel assumptions do not apply; this is a conceptual mismatch risk in generic audio code.

### `sources/multimedia/pipewire/spa/include/spa/param/audio/opus.h`
- Purpose/integration: Opus info struct for `rate/channels`.
- Important symbols/deps: `spa_audio_info_opus`, init macro; includes `raw.h`.
- Risks/study notes: no `opus-utils.h` in this manifest; integration likely relies on other components or currently lacks symmetric parse/build helpers.

### `sources/multimedia/pipewire/spa/include/spa/param/audio/ra-utils.h`
- Purpose/integration: parse/build helpers for RealAudio subtype.
- Important symbols/deps: `spa_format_audio_ra_parse/build`, subtype `ra`, fields `rate/channels`.
- Risks/study notes: high-level only; codec generation/profile specifics are not represented.

### `sources/multimedia/pipewire/spa/include/spa/param/audio/ra.h`
- Purpose/integration: RealAudio info struct used in global union.
- Important symbols/deps: `spa_audio_info_ra`, init macro.
- Risks/study notes: intentionally small surface; any RA flavor differentiation must occur outside this struct.

### `sources/multimedia/pipewire/spa/include/spa/param/audio/raw-json.h`
- Purpose/integration: JSON/dict-driven helpers to populate `spa_audio_info_raw` from textual config keys/values.
- Important symbols/deps: `spa_audio_parse_position_n`, `spa_audio_parse_layout`, `spa_audio_info_raw_ext_update`, `...init_dict_keys*`; depends on `dict/json/raw-types/layout-types`.
- Risks/study notes: size-aware validation prevents channel-position overflow; key processing is permissive (unknown values often leave fields unchanged), so strict validation must be layered by callers.

### `sources/multimedia/pipewire/spa/include/spa/param/audio/raw-types.h`
- Purpose/integration: large runtime type tables and short-name conversions for audio formats, flags, channels, and ramp scales.
- Important symbols/deps: `spa_type_audio_format[]`, `spa_type_audio_channel[]`, `spa_type_audio_*_from/to_short_name`, endian-conditional aliases.
- Risks/study notes: table completeness and endian sections are maintenance hotspots; AUX parsing supports up to `0x1000` offset domain and should be boundary-tested.

### `sources/multimedia/pipewire/spa/include/spa/param/audio/raw-utils.h`
- Purpose/integration: parse/build helpers for raw PCM-like audio, including variable-size position arrays.
- Important symbols/deps: `spa_format_audio_raw_ext_parse/build`, size macros `SPA_AUDIO_INFO_RAW_*`, `SPA_AUDIO_FLAG_UNPOSITIONED`.
- Risks/study notes: safe handling for oversized channel declarations and malformed position arrays; build path drops positions when structure cannot represent all channels, which can silently reduce fidelity.

### `sources/multimedia/pipewire/spa/include/spa/param/audio/raw.h`
- Purpose/integration: foundational raw-audio API: format/channel enums, flags, core `spa_audio_info_raw` struct, and key strings.
- Important symbols/deps: `SPA_AUDIO_MAX_CHANNELS`, `enum spa_audio_format`, `enum spa_audio_channel`, `SPA_AUDIO_INFO_RAW_VALID_SIZE`, `SPA_KEY_AUDIO_*`.
- Risks/study notes: design explicitly supports more than 64 channels via trailing padding; callers must allocate enough memory when `channels > SPA_AUDIO_MAX_CHANNELS` to avoid OOB access.

### `sources/multimedia/pipewire/spa/include/spa/param/audio/truehd-utils.h`
- Purpose/integration: parse/build helpers for Dolby TrueHD subtype.
- Important symbols/deps: `spa_format_audio_truehd_parse/build`, subtype `truehd`, fields `rate/channels`.
- Risks/study notes: no metadata for TrueHD substreams/object extensions; coarse negotiation only.

### `sources/multimedia/pipewire/spa/include/spa/param/audio/truehd.h`
- Purpose/integration: TrueHD info struct for union dispatch.
- Important symbols/deps: `spa_audio_info_truehd`, init macro.
- Risks/study notes: minimal field set consistent with other compressed helpers.

### `sources/multimedia/pipewire/spa/include/spa/param/audio/type-info.h`
- Purpose/integration: umbrella include for audio type-info tables (raw/layout/iec958/mp3/aac/wma/amr/dts).
- Important symbols/deps: no declarations beyond included headers.
- Risks/study notes: codec coverage depends on included `*-types.h`; newly added enums require explicit addition here for unified type-info availability.

### `sources/multimedia/pipewire/spa/include/spa/param/audio/vorbis-utils.h`
- Purpose/integration: parse/build helpers for Vorbis subtype.
- Important symbols/deps: `spa_format_audio_vorbis_parse/build`, subtype `vorbis`, fields `rate/channels`.
- Risks/study notes: lacks vorbis-specific headers metadata; interoperability assumes container/codec handles details.

### `sources/multimedia/pipewire/spa/include/spa/param/audio/vorbis.h`
- Purpose/integration: Vorbis info struct for union-based format representation.
- Important symbols/deps: `spa_audio_info_vorbis`, init macro.
- Risks/study notes: basic negotiation only.

### `sources/multimedia/pipewire/spa/include/spa/param/audio/wma-types.h`
- Purpose/integration: type metadata for WMA profile enum.
- Important symbols/deps: `spa_type_audio_wma_profile[]` with WMA7/8/9/10 and lossless/pro variants.
- Risks/study notes: table excludes custom numeric profiles by name; unknown/custom values may round-trip numerically but not symbolically.

### `sources/multimedia/pipewire/spa/include/spa/param/audio/wma-utils.h`
- Purpose/integration: parse/build helpers for WMA subtype with richer metadata than most compressed codecs.
- Important symbols/deps: `spa_format_audio_wma_parse/build`, keys `rate/channels/bitrate/blockAlign/profile`.
- Risks/study notes: optional-field omission can produce partially specified formats; ensure producer/consumer agree on required minimum key set.

### `sources/multimedia/pipewire/spa/include/spa/param/audio/wma.h`
- Purpose/integration: WMA profile enum + detailed info struct.
- Important symbols/deps: `enum spa_audio_wma_profile`, `struct spa_audio_info_wma`, init macro.
- Risks/study notes: `CUSTOM = 0x10000` leaves vendor extension space; interoperability for custom profiles depends on out-of-band agreement.


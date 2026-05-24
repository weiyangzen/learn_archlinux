# Research: sources/multimedia/ffmpeg/libavcodec/dca_sample_rate_tab.c

Source group: `group-023321-c0fb15da82a2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/ffmpeg/libavcodec/dca_core.c`
- **Purpose:** Main DTS core decoder pipeline: parse core frame headers/subframes, parse optional core extensions (XCH/XXCH/X96/XBR), dequantize subband data, run synthesis filters, and output PCM (fixed or float paths).
- **Important symbols/config:** `parse_frame_header`, `parse_frame_data`, `parse_optional_info`, `ff_dca_core_parse`, `ff_dca_core_parse_exss`, `ff_dca_core_filter_fixed`, `ff_dca_core_filter_frame`; speaker/channel maps (`prm_ch_to_spkr_map`, `audio_mode_ch_mask`); extension position markers (`xch_pos`, `xxch_pos`, `x96_pos`); `ext_audio_mask` profile signaling.
- **Dependencies:** Heavy use of `dcadata.h` lookup tables, `dcahuff.h` VLCs, `dcamath.h` fixed-point ops, `dcadsp`/`dcadct`/synthesis filter backends, `ff_dca_parse_core_frame_header`, CRC helpers, and `DCAContext` policy flags (`core_only`, `request_channel_layout`, `packet` bits, `err_recognition`).
- **Integration role:** Consumes raw core bitstream and optional EXSS-linked payload slices; feeds decoded/mixed PCM into `AVFrame`; cooperates with parser/profile detection and with XLL residual mode (including fixed-mode fallback and X96 handling).
- **Risks:** Extremely stateful bit parsing with many seek/CRC checks; extension syncword backward search can false-negative on malformed streams; multiple soft-fail paths depend on `AV_EF_EXPLODE`; channel remap/downmix undo logic is easy regression surface.
- **Study notes:** Trace lifecycle in order: `ff_dca_core_parse` -> optional `ff_dca_core_parse_exss` -> `ff_dca_core_filter_frame`; separately follow XCH/XXCH/X96 branches and fixed vs float output branches.

### `sources/multimedia/ffmpeg/libavcodec/dca_core.h`
- **Purpose:** Declares DTS core decoder constants, enums, state struct (`DCACoreDecoder`), helpers, and public core API.
- **Important symbols/config:** Limits (`DCA_CHANNELS`, `DCA_SUBBANDS`, `DCA_ABITS_MAX`), audio/ext enums (`DCACoreAudioMode`, `DCACoreExtAudioType`), `DCADSPData` history buffers, `ff_dca_core_dequantize`, `ff_dca_core_map_spkr`.
- **Dependencies:** `dca.h`, `dca_exss.h`, `dcadsp.h`, `dcadct.h`, `dcahuff.h`, `dcamath.h`, `AVTX`/DSP contexts.
- **Integration role:** Shared contract between core decoder implementation and higher-level DTS decoder context; encodes all persistent parse/filter state across frames.
- **Risks:** Many fixed-size arrays keyed by compile-time limits; any limit mismatch with bitstream features or table widths can cause subtle corruption if checks are weakened.
- **Study notes:** Map struct fields by pipeline stage (header, side info, extension metadata, sample buffers, DSP state, output metadata) before reading function bodies.

### `sources/multimedia/ffmpeg/libavcodec/dca_exss.c`
- **Purpose:** Parses DTS extension substream (EXSS) metadata and asset descriptors, including component presence/sizes for CORE/XBR/XXCH/X96/LBR/XLL.
- **Important symbols/config:** `ff_dca_exss_parse`, `parse_descriptor`, `set_exss_offsets`, `parse_xll_parameters`, `parse_lbr_parameters`; `extension_mask` drives downstream decoder selection.
- **Dependencies:** `GetBitContext`, `ff_dca_check_crc`, `ff_dca_sampling_freqs`, `ff_dca_count_chs_for_mask`, logging/request-sample helpers.
- **Integration role:** Produces `DCAExssAsset` offsets/sizes used by core/XLL/LBR decoders and parser profile logic.
- **Risks:** Descriptor-size and offset arithmetic is security-critical; unsupported multi-presentation/multi-asset paths deliberately return `AVERROR_PATCHWELCOME`; malformed mixing metadata can desync parsing.
- **Study notes:** Follow bit budget boundaries (`descr_size`, `header_size`, `exss_size`) and how each extension flag contributes to offset progression.

### `sources/multimedia/ffmpeg/libavcodec/dca_exss.h`
- **Purpose:** Defines EXSS parser and asset metadata structures.
- **Important symbols/config:** `DCAExssAsset` component offsets/sizes and stream properties (`max_sample_rate`, `nchannels_total`, mapping flags); `DCAExssParser` with `assets[1]` single-asset storage.
- **Dependencies:** `avcodec.h`, `get_bits.h`.
- **Integration role:** Shared data model between EXSS parser and decoders (core/LBR/XLL) plus parser profile detection.
- **Risks:** `assets[1]` reflects current single-asset support; extending to true multi-asset requires struct/API changes.
- **Study notes:** Keep track of which fields are mandatory for decode routing: `extension_mask`, `*_offset`, `*_size`, `hd_stream_id`.

### `sources/multimedia/ffmpeg/libavcodec/dca_lbr.c`
- **Purpose:** DTS Express (LBR) decoder: parse LBR chunked bitstream, reconstruct residual/tonal grids, synthesize time-domain output via hybrid bank + IMDCT, output FLTP.
- **Important symbols/config:** `ff_dca_lbr_parse`, `ff_dca_lbr_filter_frame`, chunk ID enums, grid/tonal parsers (`parse_grid_*`, `parse_tonal*`, `parse_ts*`), LPC prediction (`convert_lpc`, `predict`), transform path (`transform_channel`).
- **Dependencies:** `dcadata`/`dcahuff` tables, `dcadsp` kernels (`lbr_bank`, `lfe_iir`), `AVTX` IMDCT, channel layout helpers.
- **Integration role:** Activated when EXSS asset has `DCA_EXSS_LBR`; independent low-bitrate decode path (profile `AV_PROFILE_DTS_EXPRESS`) with its own init/flush/close lifecycle.
- **Risks:** Complex chunk dependency ordering (grid -> TS); many truncated-chunk tolerance paths can conceal partial corruption; random fill for missing data affects determinism/quality on damaged streams.
- **Study notes:** Start from `parse_decoder_init` (format config) then parse loop (chunk cataloging) then synth path (`decode_grid`/`filter_ts`/`transform_channel`).

### `sources/multimedia/ffmpeg/libavcodec/dca_lbr.h`
- **Purpose:** Declares LBR decoder state, constants, and API.
- **Important symbols/config:** `DCALbrDecoder` large per-frame/per-history state (grids, LPC, tonal ring, time samples, IMDCT/window); `DCA_LBR_*` limits.
- **Dependencies:** float DSP, AVTX, `dcadsp`, EXSS asset type.
- **Integration role:** Contract for parse/filter/init/flush/close in LBR decode module.
- **Risks:** High memory footprint with many fixed arrays; correctness depends on strict bounds against `nsubbands`, `nchannels`.
- **Study notes:** Understand array dimensionality by semantic layer: allocation flags, scale-factor grids, reconstructed samples, transform history.

### `sources/multimedia/ffmpeg/libavcodec/dca_parser.c`
- **Purpose:** Packet/frame boundary parser for DTS streams; finds core/EXSS sync markers, computes frame size, and extracts timing/profile metadata.
- **Important symbols/config:** `dca_find_frame_end`, marker macros (`IS_CORE_MARKER`, `IS_EXSS_MARKER`), size macros (`CORE_FRAMESIZE`, `EXSS_FRAMESIZE`), `dca_parse_params`.
- **Dependencies:** core header parser helpers (`avpriv_dca_convert_bitstream`, `avpriv_dca_parse_core_frame_header`), EXSS parser, LBR/XLL sync parsing.
- **Integration role:** Front-end parser feeding demuxed bitstream into decoder with correct frame slicing, duration, sample rate, and initial profile hints.
- **Risks:** Stateful scanner (`state64`, `lastmarker`, `startpos`) is sensitive to sync aliasing and partial input; wrong marker transitions can misframe subsequent packets.
- **Study notes:** Verify state transitions for mixed core+EXSS cadence, especially `start_found` phases and EXSS appending logic.

### `sources/multimedia/ffmpeg/libavcodec/dca_sample_rate_tab.c`
- **Purpose:** Translation unit wrapper that includes the sample-rate table definition header.
- **Important symbols/config:** No local symbols; relies on header-defined `ff_dca_sample_rates`.
- **Dependencies:** `dca_sample_rate_tab.h`.
- **Integration role:** Ensures one compilation unit emits the table symbol in this layout.
- **Risks:** Pattern is fragile if header is included elsewhere with non-`extern` definition.
- **Study notes:** Check whether this table duplicates/overlaps `ff_dca_sampling_freqs` usage in other DTS modules.

### `sources/multimedia/ffmpeg/libavcodec/dca_sample_rate_tab.h`
- **Purpose:** Defines DTS sample-rate lookup table by 4-bit code.
- **Important symbols/config:** `ff_dca_sample_rates[16]` with valid entries from 8k to 192k and reserved zeros.
- **Dependencies:** `<stdint.h>`.
- **Integration role:** Used where raw DTS sample-rate code needs quick conversion.
- **Risks:** Table is defined (not declared `extern`) in header; potential multiple-definition if included by multiple C files.
- **Study notes:** Compare with other DTS freq tables (`ff_dca_sampling_freqs`) to avoid confusion during refactors.

### `sources/multimedia/ffmpeg/libavcodec/dca_syncwords.h`
- **Purpose:** Central constants for DTS syncwords (core, extensions, EXSS, aux, DTS:X markers).
- **Important symbols/config:** `DCA_SYNCWORD_CORE_*`, `XCH`, `XXCH`, `X96`, `XBR`, `LBR`, `XLL`, `SUBSTREAM`, `REV1AUX`, `XLL_X`, `XLL_X_IMAX`.
- **Dependencies:** None.
- **Integration role:** Shared by parser and all decode modules for stream identification and resync.
- **Risks:** Any mismatch breaks framing/extension detection globally.
- **Study notes:** Keep this file as the single source of truth for marker values used in bitstream scanners.

### `sources/multimedia/ffmpeg/libavcodec/dca_xll.c`
- **Purpose:** DTS-HD Master Audio (XLL) lossless decoder: parse XLL common/sub-headers/NAVI/segment data, reconstruct channels/frequency bands, combine residuals with core, output PCM.
- **Important symbols/config:** `ff_dca_xll_parse`, `ff_dca_xll_filter_frame`; parsing stages (`parse_common_header`, `parse_sub_headers`, `parse_navi_table`, `parse_band_data`); PBR smoothing (`pbr_buffer`, `parse_frame_pbr`); hierarchical downmix undo (`undo_down_mix`, `scale_down_mix`); residual merge (`combine_residual_frame`).
- **Dependencies:** EXSS asset metadata, core decoder output/state (`DCAContext.core`), many `dcadsp` kernels, quant/downmix tables from `dcadata`.
- **Integration role:** High-fidelity path when EXSS includes XLL; can coexist with core/X96 and consume core PCM for residual channels; sets DTS-HD MA / DTS:X profile variants.
- **Risks:** Very high complexity and many unsupported feature exits (`PATCHWELCOME`); PBR state handling across packet boundaries is failure-prone; residual/core compatibility checks are critical to avoid wrong-channel output.
- **Study notes:** Study in layers: frame parse -> channel-set decode -> optional residual+hierarchical undo -> band assembly -> final format/layout output.

### `sources/multimedia/ffmpeg/libavcodec/dca_xll.h`
- **Purpose:** Declares XLL decoder structures, limits, and API.
- **Important symbols/config:** `DCAXllBand`, `DCAXllChSet`, `DCAXllDecoder`; limits (`DCA_XLL_CHSETS_MAX`, `DCA_XLL_CHANNELS_MAX`, PBR buffer caps); output routing via `output_mask`/`output_samples`.
- **Dependencies:** `dca.h`, `dcadsp.h`, `dca_exss.h`, `get_bits.h`.
- **Integration role:** Shared state contract for XLL parse/filter/flush/close and integration with core/EXSS flow.
- **Risks:** Multiple large dynamic buffers per channel set plus fixed maxima; mismanaging `sample_size`/`navi_size` or hierarchy fields can destabilize decode.
- **Study notes:** Track per-channel-set lifecycle: header fields -> band params -> allocated sample buffers -> output remap/downmix metadata.


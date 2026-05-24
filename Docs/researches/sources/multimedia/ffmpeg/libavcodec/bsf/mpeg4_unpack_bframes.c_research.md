# Research: sources/multimedia/ffmpeg/libavcodec/bsf/mpeg4_unpack_bframes.c

Source group: `group-023424-ad81c8dc7709`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/ffmpeg/libavcodec/bsf/Makefile`
- **Purpose:** Build/registration map for libavcodec bitstream filters (BSFs).
- **Key symbols/config:** `OBJS-$(CONFIG_*_BSF)` toggles each `bsf/*.o`; `clean::` removes BSF objects; `CPPFLAGS += -I$(SRC_PATH)/libavcodec/`.
- **Dependencies:** FFmpeg configure-time `CONFIG_*` flags and the parent libavcodec build system.
- **Integration role:** Central switchboard deciding which BSF sources become part of `libavcodec`.
- **Risks:** Mis-set `CONFIG_*` silently drops filters; shared source (`movsub.o`) backs two filter names.
- **Study notes:** Trace a filter from `CONFIG_FOO_BSF` here to `ff_*_bsf` symbol in its C file.

### `sources/multimedia/ffmpeg/libavcodec/bsf/aac_adtstoasc.c`
- **Purpose:** Convert AAC ADTS packets to raw AAC with MPEG-4 `AudioSpecificConfig` side data.
- **Key symbols/config:** `AACBSFContext.first_frame_done`; `aac_adtstoasc_filter`; `av_packet_new_side_data(...AV_PKT_DATA_NEW_EXTRADATA...)`.
- **Dependencies:** `adts_parser`, `mpeg4audio`, bit IO helpers (`get_bits`/`put_bits`), BSF core APIs.
- **Integration role:** Common remux pipeline step (e.g., ADTS -> MP4-compatible AAC framing).
- **Risks:** Unsupported multi-RDB+CRC path (`AVERROR_PATCHWELCOME`), PCE assumptions, pointer/size slicing of packet payload.
- **Study notes:** Focus on first-frame logic that derives and emits ASC, then strips ADTS headers for all frames.

### `sources/multimedia/ffmpeg/libavcodec/bsf/ahx_to_mp2.c`
- **Purpose:** Re-label AHX stream as MP2 and ensure minimum packet size.
- **Key symbols/config:** `init()` sets `par_out->codec_id = AV_CODEC_ID_MP2`; `filter()` pads packets to `1044` bytes.
- **Dependencies:** BSF packet APIs and `av_grow_packet`.
- **Integration role:** Format-normalization shim for downstream decoders expecting MP2-like framing length.
- **Risks:** Zero-padding may hide malformed/truncated source data semantics.
- **Study notes:** Very small filter; behavior is codec-id rewrite plus fixed-size padding only.

### `sources/multimedia/ffmpeg/libavcodec/bsf/apv_metadata.c`
- **Purpose:** Edit APV frame-header color metadata fields.
- **Key symbols/config:** `APVMetadataContext` options (`color_primaries`, `transfer_characteristics`, `matrix_coefficients`, `full_range_flag`); `apv_metadata_update_fragment`.
- **Dependencies:** CBS framework (`cbs_bsf`, `cbs_apv`) and AVOptions.
- **Integration role:** Metadata patch layer for APV elementary streams.
- **Risks:** Forces `color_description_present_flag` when any option is set; no cross-field validity checks.
- **Study notes:** Pattern is “generic CBS BSF + codec-specific per-unit mutation”.

### `sources/multimedia/ffmpeg/libavcodec/bsf/av1_frame_merge.c`
- **Purpose:** Merge AV1 packets into full Temporal Units (TU) split by Temporal Delimiter OBUs.
- **Key symbols/config:** Dual fragments `frag[2]`, buffering packets (`pkt`, `in`), `ctx->idx` swap to avoid copies.
- **Dependencies:** AV1 CBS parser/writer (`cbs_av1`), BSF pull/push flow.
- **Integration role:** Reassembles TU boundaries for muxers/filters that require complete TUs.
- **Risks:** Strict delimiter validation rejects malformed streams; timestamp buffering heuristics can affect timing propagation.
- **Study notes:** Understand EAGAIN-driven accumulation and EOF flush path (`goto eof`).

### `sources/multimedia/ffmpeg/libavcodec/bsf/av1_frame_split.c`
- **Purpose:** Split one AV1 TU packet into one-frame packets (plus legal leading/trailing OBUs).
- **Key symbols/config:** `AV1FSplitContext` tracking frame indices/counts; selective handling of `FRAME`, `FRAME_HEADER`, `TILE_GROUP`.
- **Dependencies:** AV1 CBS decomposition and packet ref semantics.
- **Integration role:** Opposite of merge; enables per-frame processing or muxing constraints.
- **Risks:** Falls back to passthrough on structure anomalies; partial split state must remain coherent across packets.
- **Study notes:** Key behavior is “best-effort split, safe passthrough on failure”.

### `sources/multimedia/ffmpeg/libavcodec/bsf/av1_metadata.c`
- **Purpose:** Update AV1 sequence metadata, TD insertion/removal, and optional padding OBU removal.
- **Key symbols/config:** Options: `td`, color fields, `color_range`, `chroma_sample_position`, `tick_rate`, `num_ticks_per_picture`, `delete_padding`.
- **Dependencies:** AV1 CBS generic BSF path and AVOptions macros (`BSF_ELEMENT_OPTIONS_PIR`).
- **Integration role:** Declarative metadata editor for AV1 stream headers/OBUs.
- **Risks:** Warn-only for invalid combinations (e.g., RGB + color_range) may leave partial updates.
- **Study notes:** TD policy is applied per fragment start; padding purge scans backward to delete safely.

### `sources/multimedia/ffmpeg/libavcodec/bsf/chomp.c`
- **Purpose:** Strip trailing zero bytes from packets.
- **Key symbols/config:** `while (pkt->size > 0 && !pkt->data[pkt->size - 1]) pkt->size--;`.
- **Dependencies:** Only BSF packet retrieval.
- **Integration role:** Generic cleanup for payloads where trailing NUL padding is non-semantic.
- **Risks:** Dangerous if trailing zeros are meaningful payload bytes.
- **Study notes:** Minimal filter; no codec restriction in descriptor.

### `sources/multimedia/ffmpeg/libavcodec/bsf/dca_core.c`
- **Purpose:** Keep only DTS core substream from DTS packets.
- **Key symbols/config:** Syncword check `DCA_SYNCWORD_CORE_BE`; derive `core_size`.
- **Dependencies:** `bytestream2`, DTS syncword definitions.
- **Integration role:** Extracts baseline DTS core for compatibility.
- **Risks:** Only big-endian core syncword path handled here; invalid headers pass through unchanged size.
- **Study notes:** Packet is truncated in-place when core length is valid.

### `sources/multimedia/ffmpeg/libavcodec/bsf/dovi_rpu.c`
- **Purpose:** Strip or recompress Dolby Vision RPU metadata in HEVC/AV1 bitstreams.
- **Key symbols/config:** `DoviRpuContext` (`strip`, `compression`, `dec/enc` contexts); `update_rpu`; HEVC and AV1 fragment handlers.
- **Dependencies:** Dolby Vision parser/generator (`dovi_rpu.h`), CBS for AV1/HEVC, ITU-T T.35 parsing.
- **Integration role:** Dolby Vision metadata normalization/editing in transcoding/remux chains.
- **Risks:** Profile/compression compatibility checks can hard-fail; side-data config absence falls back to inferred config with warning.
- **Study notes:** Separate handling for HEVC NAL 62/63 vs AV1 ITU-T T.35 metadata OBUs is the core design split.

### `sources/multimedia/ffmpeg/libavcodec/bsf/dts2pts.c`
- **Purpose:** Derive PTS from DTS by reordering according to decoded picture order (H.264/HEVC).
- **Key symbols/config:** `DTS2PTSContext` with AVTree (`root`) + FIFO, codec-specific init/filter/flush table, node pool.
- **Dependencies:** CBS parsers (`cbs_h264`, `cbs_h265`), H.264 POC logic, HEVC POC computation, `av_fifo`, `av_tree`.
- **Integration role:** Timestamp repair for streams lacking correct PTS.
- **Risks:** Complex state machine (GOP resets, POC wrap, EOF synthesis) is error-prone; malformed AU parsing aborts pipeline.
- **Study notes:** Read as two layers: codec-specific POC extraction enqueues nodes, generic layer maps queued frame->PTS via tree lookup.

### `sources/multimedia/ffmpeg/libavcodec/bsf/dump_extradata.c`
- **Purpose:** Prepend codec extradata to packets (keyframes or all packets).
- **Key symbols/config:** Option `freq` (`keyframe`/`all`); filter name `"dump_extra"`.
- **Dependencies:** packet alloc/copy APIs and `memcmp` against existing prefix.
- **Integration role:** Makes in-band headers explicit for consumers needing repeated config.
- **Risks:** Packet growth overhead; duplicate prevention only checks prefix equality.
- **Study notes:** Simple conditional prepend with safe overflow check (`INT_MAX` bound).

### `sources/multimedia/ffmpeg/libavcodec/bsf/dv_error_marker.c`
- **Purpose:** Visually mark DV blocks flagged with error/concealment status by writing colored macroblock payload.
- **Key symbols/config:** `color`, `sta` flags; `marked_block[76]`; 80-byte DIF block scanning.
- **Dependencies:** DV layout assumptions, colorspace macros, packet writability API.
- **Integration role:** Debug/analysis aid for DV error regions.
- **Risks:** Tight coupling to SMPTE DV block structure; wrong assumptions can corrupt payload.
- **Study notes:** `setdc()` precomputes replacement coefficients for selected color.

### `sources/multimedia/ffmpeg/libavcodec/bsf/eac3_core.c`
- **Purpose:** Keep independent/AC3-convert E-AC-3 core frame and drop dependent-only data.
- **Key symbols/config:** Parses `AC3HeaderInfo.frame_type`; may shift packet pointer to second frame.
- **Dependencies:** `ff_ac3_parse_header`, bitreader helpers.
- **Integration role:** Produces core-compatible payload for legacy decoders.
- **Risks:** Sets `pkt->size = 0` for unsupported/dependent-only situations; callers must tolerate empty packets.
- **Study notes:** Two-stage parse handles first frame dependent + second frame independent case.

### `sources/multimedia/ffmpeg/libavcodec/bsf/eia608_to_smpte436m.c`
- **Purpose:** Convert EIA-608 caption triplets into SMPTE-436M ANC data packets.
- **Key symbols/config:** Options: `line_number`, `wrapping_type`, `sample_coding`, `initial_cdp_sequence_cntr`, `cdp_frame_rate`; CDP construction in filter.
- **Dependencies:** `smpte_291m`/`smpte_436m` encode helpers, AVOptions/rational utilities.
- **Integration role:** Bridges caption elementary data into MXF ANC carriage format.
- **Risks:** Supports only known `cdp_frame_rate` table values; truncates oversized caption counts with log error.
- **Study notes:** Good reference for building CDP checksum and wrapping into ANC then 436M payload.

### `sources/multimedia/ffmpeg/libavcodec/bsf/evc_frame_merge.c`
- **Purpose:** Merge EVC NAL units into complete access units.
- **Key symbols/config:** `AccessUnitBuffer`, parser state (`EVCParamSets`, `EVCParserPoc`), `end_of_access_unit_found`.
- **Dependencies:** EVC parser/POC derivation (`evc_parse`, `evc_ps`), packet buffering.
- **Integration role:** Reconstructs AU framing from length-prefixed NAL stream.
- **Risks:** Depends on SPS/PPS availability (`av_assert0` in AU boundary logic); malformed lengths/headers fail hard.
- **Study notes:** Streaming loop keeps consuming current packet until AU boundary condition triggers output.

### `sources/multimedia/ffmpeg/libavcodec/bsf/extract_extradata.c`
- **Purpose:** Extract global headers/metadata from bitstream into `AV_PKT_DATA_NEW_EXTRADATA`, optionally removing them from payload.
- **Key symbols/config:** Per-codec extractors (`AV1`, `H264/HEVC/VVC`, `LCEVC`, `VC1`, `MPEG*`); option `remove`.
- **Dependencies:** AV1 parser, H2645 parser, startcode scanning, LCEVC block parser.
- **Integration role:** Normalizes in-band config into side data for muxers/decoders.
- **Risks:** Many codec-specific branches with subtle rules; LCEVC emulation-byte accounting is particularly fragile.
- **Study notes:** `extract_tab` dispatch is the map of supported codecs and behavior.

### `sources/multimedia/ffmpeg/libavcodec/bsf/filter_units.c`
- **Purpose:** Generic coded-unit filtering by unit type lists and discard policy.
- **Key symbols/config:** Options `pass_types`, `remove_types`, `discard`, `discard_flags`; parser `filter_units_make_type_list`.
- **Dependencies:** CBS read/write/delete APIs and discard helpers.
- **Integration role:** Swiss-army filter for removing/keeping specific NAL/OBU unit types across codecs.
- **Risks:** Type-list parser uses range syntax and is easy to misconfigure; can yield empty fragments (`EAGAIN`).
- **Study notes:** `passthrough` shortcut when no filtering/discard requested avoids CBS overhead.

### `sources/multimedia/ffmpeg/libavcodec/bsf/h264_metadata.c`
- **Purpose:** Rich H.264 metadata editor (AUD, VUI, crop, SEI user-data, display orientation, level).
- **Key symbols/config:** `H264MetadataContext` options; helpers `h264_metadata_update_sps`, `h264_metadata_handle_display_orientation`.
- **Dependencies:** CBS H.264 + SEI utilities, level guesser, display matrix helpers.
- **Integration role:** Main configurable H.264 bitstream metadata manipulation layer.
- **Risks:** Many coupled fields (crop units, level inference, orientation roundtrips); mis-set options can produce nonconformant streams.
- **Study notes:** `seek_point` gating controls when insertions occur to avoid redundant metadata spam.

### `sources/multimedia/ffmpeg/libavcodec/bsf/h264_mp4toannexb.c`
- **Purpose:** Convert length-prefixed H.264 (AVCC/MP4) to Annex B startcode stream and manage SPS/PPS injection.
- **Key symbols/config:** `H264BSFContext` (`length_size`, SPS/PPS caches, IDR tracking flags); `h264_extradata_to_annexb`.
- **Dependencies:** bytestream readers/writers, H.264 NAL typing, side-data extradata updates.
- **Integration role:** Essential remux path for TS/raw Annex B outputs.
- **Risks:** Complex state around IDR/SPS/PPS presence; malformed length fields can invalidate packet processing.
- **Study notes:** Two-pass `count_or_copy` pattern computes output size then writes payload.

### `sources/multimedia/ffmpeg/libavcodec/bsf/h264_redundant_pps.c`
- **Purpose:** Normalize streams with changing/redundant PPS by rewriting PPS and compensating slice QP deltas.
- **Key symbols/config:** `NEW_GLOBAL_PIC_INIT_QP`; `h264_redundant_pps_fixup_pps` and `_fixup_slice`.
- **Dependencies:** CBS H.264 parser with writable unit conversion.
- **Integration role:** Repair filter for problematic H.264 streams with PPS variability.
- **Risks:** Assumes specific normalization strategy (global QP, weighted pred enabled) that may not suit all bitstreams.
- **Study notes:** Important detail: PPS must be made writable before mutation to keep parser state consistent.

### `sources/multimedia/ffmpeg/libavcodec/bsf/h265_metadata.c`
- **Purpose:** HEVC metadata editor (AUD, VUI/VPS timing, crop/size, level set/auto).
- **Key symbols/config:** `H265MetadataContext`; level inference (`h265_metadata_guess_level`); crop deduction with `width`/`height`.
- **Dependencies:** CBS HEVC, HEVC profile/level helpers, AVOptions.
- **Integration role:** HEVC counterpart to `h264_metadata` for stream-header patching.
- **Risks:** Crop inference over resolution changes can be brittle; auto-level may fail and fallback to 8.5 warning path.
- **Study notes:** `SET_OR_INFER` macro preserves defaults when writing partial VUI updates.

### `sources/multimedia/ffmpeg/libavcodec/bsf/h266_metadata.c`
- **Purpose:** Current VVC metadata support mainly for AUD insertion/removal.
- **Key symbols/config:** `IS_H266_SLICE` macro; `aud` option; derives `aud_pic_type` and `aud_irap_or_gdr_flag`.
- **Dependencies:** CBS H.266 parser.
- **Integration role:** Basic VVC stream conformance helper; scaffolds future metadata editing.
- **Risks:** Limited functionality (explicit TODO); requires available picture header context for AUD insertion.
- **Study notes:** Good minimal example of VVC CBS mutation with mixed PH/slice sources.

### `sources/multimedia/ffmpeg/libavcodec/bsf/hapqa_extract.c`
- **Purpose:** Extract selected texture (color or alpha) from HAPQA packets.
- **Key symbols/config:** Option `texture` (`color`/`alpha`); `check_texture`; section header parsing.
- **Dependencies:** HAP section parser and bytestream cursor utilities.
- **Integration role:** Converts dual-texture HAPQA payload into single-texture output stream.
- **Risks:** Assumes section ordering and typing; invalid structures lead to hard failure.
- **Study notes:** Works by retargeting `pkt->data`/`pkt->size` into chosen section.

### `sources/multimedia/ffmpeg/libavcodec/bsf/hevc_mp4toannexb.c`
- **Purpose:** Convert length-prefixed HEVC (hvcC/MP4) to Annex B and prepend parameter sets to IRAP frames.
- **Key symbols/config:** `HEVCBSFContext.length_size`; `hevc_extradata_to_annexb`; IRAP/PS detection.
- **Dependencies:** bytestream APIs, HEVC NAL type classification.
- **Integration role:** Standard remux step for HEVC TS/raw Annex B consumers.
- **Risks:** Strict extradata parsing; repeated packet growth loop may be costly on many small NALUs.
- **Study notes:** `seen_irap_ps` logic avoids duplicate prepend when IRAP already carries PS in-band.

### `sources/multimedia/ffmpeg/libavcodec/bsf/imx_dump_header.c`
- **Purpose:** Prefix MPEG-2 packet with IMX/MXF essence key + BER length.
- **Key symbols/config:** Static 16-byte `imx_header`; appends `0x83` + 24-bit size.
- **Dependencies:** bytestream writer helpers.
- **Integration role:** Makes packets compatible with workflows expecting IMX-style wrapped payload.
- **Risks:** Adds fixed wrapper regardless of existing wrapping; assumes size fits 24-bit field.
- **Study notes:** Straight packet-copy wrapper with `+20` bytes overhead.

### `sources/multimedia/ffmpeg/libavcodec/bsf/lcevc_metadata.c`
- **Purpose:** Insert/update LCEVC VUI-like additional-info process block and optionally remove filler blocks.
- **Key symbols/config:** Metadata options + `delete_filler`; `lcevc_metadata_handle_vui`.
- **Dependencies:** CBS LCEVC helpers (`ff_cbs_lcevc_find_process_block`, add/delete process block).
- **Integration role:** Declarative metadata patch filter for LCEVC enhancement stream.
- **Risks:** Injects additional-info after global-config only when found; absent config yields no-op.
- **Study notes:** Defaults inferred to MPEG-like values when explicit options are unset.

### `sources/multimedia/ffmpeg/libavcodec/bsf/media100_to_mjpegb.c`
- **Purpose:** Convert Media100 payload to MJPEGB wrapped two-field structure.
- **Key symbols/config:** Rewrites headers/offset tables (`dqt/dht/sof/sos/sod` per field); output codec set to `AV_CODEC_ID_MJPEGB`.
- **Dependencies:** bytestream read/write and packet property copy.
- **Integration role:** Legacy interoperability bridge for Media100 encoded assets.
- **Risks:** Highly format-specific offsets and sentinel scanning (`0x00000001`); fixed `+1024` headroom may be fragile for edge inputs.
- **Study notes:** Core is building container-style index fields then copying both interlaced fields.

### `sources/multimedia/ffmpeg/libavcodec/bsf/mjpeg2jpeg.c`
- **Purpose:** Turn AVI-style MJPEG into standard JFIF JPEG by adding APP0 JFIF and DHT segment.
- **Key symbols/config:** `jpeg_header`, `append_dht_segment()`, `dht_segment_size`.
- **Dependencies:** MJPEG table constants (`ff_mjpeg_*`), packet APIs.
- **Integration role:** Enables generic JPEG decoders/tools to consume MJPEG frames.
- **Risks:** Assumes missing/replaceable headers; malformed/truncated MJPEG rejected.
- **Study notes:** Skips existing APP0 when present and prepends canonical headers/tables.

### `sources/multimedia/ffmpeg/libavcodec/bsf/mjpega_dump_header.c`
- **Purpose:** Add MJPEG-A (QuickTime-oriented) APP1 wrapper with offsets to JPEG markers.
- **Key symbols/config:** Scans for `DQT/DHT/SOF0/SOS`; writes `"mjpg"` metadata block.
- **Dependencies:** bytestream + MJPEG marker constants.
- **Integration role:** Compatibility patch for QuickTime-style MJPEG-A decoding.
- **Risks:** Fails if SOS missing; final `fail` path returns `AVERROR_INVALIDDATA` even when earlier failure reason differed.
- **Study notes:** Detects already-formatted streams via APP1 `"mjpg"` signature.

### `sources/multimedia/ffmpeg/libavcodec/bsf/movsub.c`
- **Purpose:** Two subtitle converters: plain text <-> MOV text sample format.
- **Key symbols/config:** `ff_text2movsub_bsf` prepends 16-bit length; `ff_mov2textsub_bsf` strips it.
- **Dependencies:** basic packet APIs and `AV_RB16`.
- **Integration role:** Subtitle mux/demux compatibility between MOV container samples and raw text payloads.
- **Risks:** 16-bit size limit (`> 0xffff` invalid); trusting encoded length may truncate packet view.
- **Study notes:** Both filters are tiny inverses using in-place pointer/size adjustments or copy+prefix.

### `sources/multimedia/ffmpeg/libavcodec/bsf/mpeg2_metadata.c`
- **Purpose:** Edit MPEG-2 sequence metadata (DAR, frame rate, sequence display extension color/video fields).
- **Key symbols/config:** `MPEG2MetadataContext` options and injected `sequence_display_extension`.
- **Dependencies:** CBS MPEG-2 parser/writer, frame-rate helper.
- **Integration role:** Stream-header metadata adjustment for MPEG-2 elementary streams.
- **Risks:** No-op on MPEG-1-like streams (warn once); invalid color value `0` explicitly rejected in init.
- **Study notes:** Handles extension insertion when absent, then patches fields.

### `sources/multimedia/ffmpeg/libavcodec/bsf/mpeg4_unpack_bframes.c`
- **Purpose:** Unpack DivX-style packed B-frames into separate output timing order.
- **Key symbols/config:** `UnpackBFramesBSFContext.b_frame_ref`; `scan_buffer` detects userdata `p` marker and VOP boundaries.
- **Dependencies:** startcode scanner and MPEG-4 VOP markers.
- **Integration role:** Fixes legacy packed MPEG-4 ASP streams for normal decoders/muxers.
- **Risks:** Heuristic parsing of userdata/VOP layout; handling of missing N-VOPs can drop buffered B-frame with warning.
- **Study notes:** Maintains one buffered B-frame reference and swaps packet payload on subsequent frame.


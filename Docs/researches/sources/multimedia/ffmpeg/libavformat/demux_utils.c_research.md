# Research: sources/multimedia/ffmpeg/libavformat/demux_utils.c

Source group: `group-023551-ff7f5cbb0efb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/ffmpeg/libavformat/demux.c`
- Purpose: Core libavformat demux pipeline implementation (`avformat_open_input`, `av_read_frame`, `avformat_find_stream_info`) plus timestamp normalization, parser queueing, probing, and duration/frame-rate estimation.
- Important symbols/configuration: `wrap_timestamp`/`update_wrap_reference`; `ff_read_packet` + `handle_new_packet`; `read_frame_internal`; `compute_pkt_fields`; `parse_packet`; `estimate_timings_*`; `try_decode_frame`; `ff_rfps_add_frame`/`ff_rfps_calculate`; `extract_extradata`; `parameters_from_context`.
- Dependencies: heavy coupling to `avformat_internal.h` (`FormatContextInternal`, packet lists), `libavcodec` parser/decoder/bsf APIs, ID3v2 helpers, AVIO, codec descriptors, and timestamp/math utilities.
- Integration role: Sits between format-specific demuxers (`FFInputFormat.read_*`) and public API callers, enforcing consistent packet metadata, buffering, probing, stream info synthesis, and final codecpar updates.
- Risks: very stateful and order-sensitive (packet queues, parser lifetime, decoder reopen); timestamp wrap/reorder heuristics can regress edge formats; many conditional paths (`AVFMT_FLAG_*`, probing limits, eof behavior) make subtle bugs likely.
- Study notes: trace control flow in this order: open input -> `ff_read_packet` loop -> `read_frame_internal` parse path -> `av_read_frame` genpts path -> `avformat_find_stream_info` analyze loop.

### FILE: `sources/multimedia/ffmpeg/libavformat/demux.h`
- Purpose: Internal demux interface contract and shared declarations for libavformat demux core + format modules.
- Important symbols/configuration: `FFInputFormat` (internal vtable superset), `FF_INFMT_FLAG_*` internal flags, `FFStreamInfo`, `FFERROR_REDO`, helper prototypes (`ff_read_packet`, `ff_rfps_add_frame`, seek/index utilities).
- Dependencies: `avformat.h`, `libavcodec/packet.h`, `libavutil/rational.h`; consumed by core (`demux.c`) and individual demuxers.
- Integration role: Defines how demuxers expose read/probe/seek/command behavior and how core logic accesses internal-only capabilities.
- Risks: API/ABI-sensitive internal struct layout; mis-set `flags_internal` or callback semantics can break cleanup, probing, or command flow.
- Study notes: map each `FFInputFormat` callback to where demux.c invokes it (`read_header`, `read_packet`, `read_close`, seek paths).

### FILE: `sources/multimedia/ffmpeg/libavformat/demux_utils.c`
- Purpose: Shared demux utility helpers (chapter creation, attached pictures, stream parsing flags, command wrappers, AVC-Intra extradata generation, extradata reading).
- Important symbols/configuration: `avpriv_new_chapter`, `avformat_queue_attached_pictures`, `ff_add_attached_pic`, `ff_add_param_change`, `av_read_play/pause`, `avformat_send_command`, `ff_generate_avci_extradata`, `ff_get_extradata`.
- Dependencies: packet-list internals, bytestream helpers, AVIO, format internals.
- Integration role: Common helpers used by both demux core and format-specific demuxers to avoid duplication.
- Risks: attached-picture queueing and stream lifecycle can leak or double-handle packets if callers misuse ownership; hardcoded AVCI tables are brittle if profile variants expand.
- Study notes: useful companion when reading `demux.c` open/metadata/attached-pic paths.

### FILE: `sources/multimedia/ffmpeg/libavformat/derf.c`
- Purpose: Minimal demuxer for Xilam DERF ADP audio files.
- Important symbols/configuration: `derf_probe` checks `"DERF"` + version 1/2; `derf_read_header` sets `AV_CODEC_ID_DERF_DPCM`, mono/stereo validation, fixed 22050 Hz; packet IO delegated to PCM helpers.
- Dependencies: `pcm.h` (`ff_pcm_read_packet`, `ff_pcm_read_seek`), channel layout utility, AVIO.
- Integration role: Raw-like demuxer that only defines stream params and relies on shared PCM packet reading.
- Risks: sparse validation (assumes simple header), fixed sample rate; malformed `data_size` could skew duration.
- Study notes: good example of compact FFInputFormat implementation.

### FILE: `sources/multimedia/ffmpeg/libavformat/dfa.c`
- Purpose: Demuxer for Chronomaster DFA video.
- Important symbols/configuration: probe checks `DFIA` and probable padding marker; header parses dimensions, frame count, ms-per-frame; stores version in 2-byte extradata; packet reader concatenates chunked frame payload until `EOFR`.
- Dependencies: AVIO packet append APIs, generic index flag.
- Integration role: Supplies complete frame packets to DFA decoder with per-frame chunk reconstruction.
- Risks: chunk loop depends on correct markers/sizes; oversized chunk protection exists but malformed streams may still trigger partial-frame outputs.
- Study notes: inspect `dfa_read_packet` for chunked container framing pattern.

### FILE: `sources/multimedia/ffmpeg/libavformat/dfpwmdec.c`
- Purpose: Raw DFPWM demuxer with user-configurable audio parameters.
- Important symbols/configuration: private context with `sample_rate` and `ch_layout` AVOptions; `dfpwm_read_header` sets codec `AV_CODEC_ID_DFPWM`, 1-bit coded sample, block_align=1.
- Dependencies: AVOption/AVClass, PCM helper read/seek path.
- Integration role: Bridges raw bytestream and decoder by exposing codecpar from CLI/API options.
- Risks: no intrinsic stream validation (raw format); wrong user options produce plausible but incorrect decode timing.
- Study notes: demonstrates demuxer private options wiring via `.priv_class`.

### FILE: `sources/multimedia/ffmpeg/libavformat/dhav.c`
- Purpose: Demuxer for Dahua DAV/DHAV surveillance recordings with on-the-fly stream discovery.
- Important symbols/configuration: `read_chunk` parses per-chunk headers/ext fields; `parse_ext` updates codec/geometry/audio params; dynamic stream creation in `dhav_read_packet`; timestamp reconstruction via `get_timeinfo` + `get_pts`; custom seek using index entries.
- Dependencies: AVIO seek/read, parse utils, demux internals, `AVFMTCTX_NOHEADER` behavior.
- Integration role: Handles multiplexed chunk stream where stream metadata appears in-band, then emits audio/video packets with reconstructed millisecond PTS.
- Risks: many magic subtype values; partial unknown-extension handling; timestamp wrap logic (`dhav->timestamp` 16-bit) is heuristic; nonstandard tail markers (`dhav`) increase parser fragility.
- Study notes: key path is `dhav_read_header` (positioning) -> repeated `read_chunk` -> conditional stream creation.

### FILE: `sources/multimedia/ffmpeg/libavformat/diracdec.c`
- Purpose: Raw Dirac probe + macro-instantiated demuxer.
- Important symbols/configuration: `dirac_probe` validates `BBCD` sync and next-frame consistency using declared size; `FF_DEF_RAWVIDEO_DEMUXER(...)` generates boilerplate demuxer.
- Dependencies: `rawdec.h` macro framework.
- Integration role: Adds raw Dirac input support with minimal custom logic.
- Risks: probe relies on sufficient buffer and header integrity; short probes may under-score valid files.
- Study notes: macro-based demuxers hide most behavior in shared raw demux code.

### FILE: `sources/multimedia/ffmpeg/libavformat/dnxhddec.c`
- Purpose: Raw DNxHD (VC-3) probe + macro demuxer definition.
- Important symbols/configuration: `dnxhd_probe` checks header prefix, dimensions, compression ID whitelist (1235–1260, 1270–1274); uses `FF_DEF_RAWVIDEO_DEMUXER`.
- Dependencies: `libavcodec/dnxhddata.h` for header-prefix parser and raw demux macro infra.
- Integration role: Enables direct DNxHD elementary stream ingestion.
- Risks: strict compression-id ranges may reject uncommon/unsupported variants by design.
- Study notes: another compact probe-only demuxer pattern.

### FILE: `sources/multimedia/ffmpeg/libavformat/dovi_isom.c`
- Purpose: Common Dolby Vision ISOBMFF (`dvcC`/`dvvC`/`dvwC`) parse/serialize helpers.
- Important symbols/configuration: `ff_isom_parse_dvcc_dvvc` decodes profile/level/flags into `AVDOVIDecoderConfigurationRecord` side data; `ff_isom_put_dvcc_dvvc` bit-packs 24-byte config.
- Dependencies: `libavutil/dovi_meta`, packet side-data APIs, `put_bits`.
- Integration role: Shared by muxers/demuxers handling Dolby Vision metadata boxes.
- Risks: bitfield parsing is exacting; size checks are minimal but present; incorrect side-data ownership handling would leak (guarded here).
- Study notes: verify mapping between bit positions and Dolby Vision spec when modifying.

### FILE: `sources/multimedia/ffmpeg/libavformat/dovi_isom.h`
- Purpose: Header for DOVI ISOM helper API and fixed config record size constant.
- Important symbols/configuration: `ISOM_DVCC_DVVC_SIZE` (24), parse/put function declarations.
- Dependencies: `libavutil/dovi_meta.h`, `avformat.h`.
- Integration role: Small interface surface used by container modules needing DV config conversion.
- Risks: constant size ties callers to current record layout.
- Study notes: keep in sync with serializer in `dovi_isom.c`.

### FILE: `sources/multimedia/ffmpeg/libavformat/dsfdec.c`
- Purpose: Demuxer for DSF (DSD Stream File) with optional embedded ID3 parsing.
- Important symbols/configuration: `dsf_probe`; `dsf_read_header` parses `"fmt "` and `"data"` chunks, channel layout map, DSD bit order -> codec id, block align/bitrate; `read_id3` parses APIC/chapters; `dsf_read_packet` handles padded-tail case when `data_size > audio_size`.
- Dependencies: ID3v2 helpers, channel layout tables, AVIO seeking, demux internals (`si->data_offset`).
- Integration role: Converts DSF chunk metadata into accurate codecpar/timestamps and emits audio packets.
- Risks: chunk strictness may reject malformed-but-playable files; tail-packet logic is complex and seeks to correct overreported data sizes.
- Study notes: inspect `audio_size` vs `data_size` handling for end-of-stream correctness.

### FILE: `sources/multimedia/ffmpeg/libavformat/dsicin.c`
- Purpose: Demuxer for Delphine CIN game-video format with interleaved video+audio frame structure.
- Important symbols/configuration: file header magic `0x55AA0000`; fixed audio assumptions (22050 Hz, 16-bit mono source); frame header marker `0xAA55AA55`; video packet prepends small synthetic header (`palette_type`, color count, frame type).
- Dependencies: AVIO helpers, `ffio_limit`, demux core APIs.
- Integration role: Emits alternating video and audio packets while preserving per-stream PTS counters.
- Risks: strong format assumptions; palette/frame size arithmetic guarded but still sensitive to corrupt headers.
- Study notes: audio `duration = audio_frame_size - (pts==0)` is a format-specific quirk worth verifying against decoder expectations.

### FILE: `sources/multimedia/ffmpeg/libavformat/dss.c`
- Purpose: Demuxer for DSS dictation files supporting DSS-SP and G.723.1 modes plus metadata extraction.
- Important symbols/configuration: fixed header offsets for author/date/comment/codec; block model (`512` bytes with `6`-byte audio block header); codec-specific packet readers `dss_sp_read_packet` and `dss_723_1_read_packet`; custom seek computes byte offsets from timestamp.
- Dependencies: AVIO seek/read, metadata dict APIs, demux internals (`ffio_read_size`), channel layout.
- Integration role: Parses container metadata and converts framed block payloads into codec frames with durations.
- Risks: many hardcoded offsets and frame-size tables; byte-swap state machine for DSS-SP is fragile; seek depends on previously observed `packet_size` for G.723 path.
- Study notes: trace `counter/swap/dss_sp_swap_byte` state transitions for packetization bugs.

### FILE: `sources/multimedia/ffmpeg/libavformat/dtsdec.c`
- Purpose: Probe logic for raw DTS/DTS core and EXSS streams, then raw-demux registration.
- Important symbols/configuration: syncword/state scanning, endian/14-bit variants, EXSS header CRC validation, marker histogram + PCM-diff heuristic for confidence score.
- Dependencies: DCA parser helpers (`avpriv_dca_convert_bitstream`, `avpriv_dca_parse_core_frame_header`), CRC, raw demux framework.
- Integration role: Robust identification step before generic raw audio packet reading.
- Risks: heuristic thresholds can false-negative unusual streams or false-positive noisy data.
- Study notes: probe is significantly more complex than typical raw demuxers due to DTS bitstream variants.

### FILE: `sources/multimedia/ffmpeg/libavformat/dtshddec.c`
- Purpose: Demuxer for raw DTS-HD files with chunked metadata/header blocks and stream payload section.
- Important symbols/configuration: chunk IDs (`DTSHDHDR`, `AUPR_HDR`, `STRMDATA`, etc.); parses sample rate, duration, channel mask, padding from `AUPR_HDR`; `raw_read_packet` reads payload up to `data_end`.
- Dependencies: AVIO chunk scanning, DTS channel-mask helper, demux internals for skip-sample/discard-sample fields.
- Integration role: Converts DTS-HD containerized metadata into a single DTS audio stream and supplies raw payload packets.
- Risks: chunk-size trust boundaries are checked but malformed metadata can still degrade stream params; non-seekable inputs stop early once `STRMDATA` found.
- Study notes: padding/start-skip fields integration with generic skip-samples side data is key for gapless behavior.

### FILE: `sources/multimedia/ffmpeg/libavformat/dump.c`
- Purpose: Human-readable dump/diagnostic output for packets, streams, side data, programs, stream groups, and container metadata (`av_dump_format`, `av_pkt_dump*`, `av_hex_dump*`).
- Important symbols/configuration: `dump_sidedata` switch over many `AV_PKT_DATA_*` types; `dump_stream_format`; `dump_stream_group` (IAMF, tile grid, LCEVC, tref); FPS formatting helper; disposition printer.
- Dependencies: broad libavutil/libavcodec metadata structs (DOVI, mastering display, spherical, IAMF, CPB, timecode, etc.).
- Integration role: Debug/inspection layer used by tools like ffprobe/ffmpeg CLI logging paths.
- Risks: output correctness depends on side-data size checks and keeping new side-data types wired; primarily observability risk, not decode pipeline risk.
- Study notes: useful map of which metadata FFmpeg currently exposes and how it is interpreted for logs.


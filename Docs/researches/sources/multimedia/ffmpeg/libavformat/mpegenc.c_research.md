# Research: sources/multimedia/ffmpeg/libavformat/mpegenc.c

Source group: `group-023563-cabb2acfb2ca`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/ffmpeg/libavformat/mpegenc.c`

- **Purpose**: MPEG Program Stream muxer implementation for MPEG-1 system PS and MPEG-2 variants (`vcd`, `svcd`, `vob`, `dvd`), including pack/system/PES header writing, buffering, stream scheduling, and format-specific compliance behavior.
- **Core state**:
  - `MpegMuxContext`: mux-wide timing/rate/format flags (`is_vcd`, `is_svcd`, `is_dvd`, `is_mpeg2`), packet sizing, SCR tracking, header frequencies.
  - `StreamInfo`: per-stream FIFO + packet timeline queues (`predecode_packet`, `premux_packet`) and codec-specific extras (LPCM header/alignment, DVD iframe alignment fields).
  - `PacketDesc`: queued PTS/DTS and byte accounting for partial writes.
- **Important write path**:
  - `mpeg_mux_init()` validates stream codecs, assigns stream IDs, computes buffer sizes and mux rate, configures VCD/SVCD/DVD-specific behavior.
  - `mpeg_mux_write_packet()` enqueues data/timestamps, adjusts preload/SCR origin, repeatedly calls `output_packet()` until no further packet can be emitted.
  - `output_packet()` picks next stream based on buffer pressure and delay constraints, then `flush_packet()` writes one PS pack (pack header/system header/PES/padding).
  - `mpeg_mux_end()` drains remaining packets.
- **Headers/config logic**:
  - `put_pack_header()` and `put_system_header()` emit MPEG-1/2-compliant structures; DVD branch writes fixed-style stream bound entries and NAV packets (`PRIVATE_STREAM_2`) near iframe boundaries.
  - AVOptions: `muxrate` (bits/s override) and `preload` (initial decode delay).
- **Dependencies**: FFmpeg core mux interfaces (`AVFormatContext`, `FFOutputFormat`), `libavcodec/put_bits`, `avio`, FIFO/memory/logging/time helpers from `libavutil`, MPEG constants from `mpeg.h`.
- **Integration role**: Backend for `ff_mpeg1system_muxer`, `ff_mpeg1vcd_muxer`, `ff_mpeg2vob_muxer`, `ff_mpeg2svcd_muxer`, `ff_mpeg2dvd_muxer`; selected by output format name/extensions.
- **Key risks / technical debt**:
  - Multiple `FIXME` markers around SCR/rounding/padding correctness and VCD padding timestamp basis.
  - Nontrivial constraints interaction (`ignore_delay`, `ignore_constraints`) can force “packet too large” fallback behavior.
  - Strict codec/sample-rate/channel validation paths can hard-fail late if upstream config is off.
  - DVD NAV pack and iframe alignment behavior is specialized and brittle if timing assumptions differ.
- **Study notes**:
  - Trace stream selection in `output_packet()` together with `remove_decoded_packets()` to understand underflow/overflow control.
  - Compare MPEG-1 vs MPEG-2 PES header paths in `flush_packet()`; timestamp/stuffing behavior diverges significantly.
  - For compliance debugging, inspect `pack_header_freq`, `system_header_freq`, and first-pack special cases (VCD/SVCD/DVD).

## FILE: `sources/multimedia/ffmpeg/libavformat/mpegts.c`

- **Purpose**: Full MPEG-TS demuxer (plus raw TS mode and parser API), handling TS packet sync/resync, PAT/PMT/SDT/EIT sections, PES reassembly, descriptor-driven codec detection, and stream/program lifecycle.
- **Core architecture**:
  - `MpegTSContext`: global demux state (packet size autodetect, PID filter table, program map, parse flags/options, packet buffer pools).
  - `MpegTSFilter`: per-PID dispatch object (`MPEGTS_SECTION`, `MPEGTS_PES`, `MPEGTS_PCR`) with continuity and PCR tracking.
  - `PESContext`: per elementary stream reassembly state machine (`MPEGTS_HEADER` → `PESHEADER` → `PAYLOAD`).
  - Program model: `Program`, `Stream`, `StreamGroup` for PMT-derived PID/stream/group mapping.
- **Important symbols/configuration**:
  - Options in `mpegts_class`: `resync_size`, `fix_teletext_pts`, `scan_all_pmts`, `skip_unknown_pmt`, `merge_pmt_versions`, `max_packet_size`, etc.
  - Raw-mode option `compute_pcr` in `mpegtsraw_class`.
  - Stream-type mapping tables (`ISO_types`, `HDMV_types`, `SCTE_types`, `MISC_types`, `REGD_types`, `DESC_types`) drive codec assignment.
- **Critical data flow**:
  - `mpegts_read_header()` probes packet size (188/192/204), opens PAT/SDT/EIT filters, scans packets for initial program discovery.
  - `handle_packets()` loops `read_packet()` + `handle_packet()`.
  - `handle_packet()` checks continuity/TEI, parses adaptation/PCR, routes payload to section assembly (`write_section_data`) or PES assembly (`mpegts_push_data`).
  - `mpegts_push_data()` builds complete PES payload and emits AVPackets via `new_pes_packet()`.
- **Section/parsing integration**:
  - `pat_cb()` discovers programs and opens PMT filters.
  - `pmt_cb()` creates/reuses streams, parses descriptors (`ff_parse_mpeg2_descriptor`), opens PES/PCR/section filters, tracks PMT version changes.
  - `sdt_cb()` populates service metadata; `eit_cb()` exports EPG data stream; `scte_data_cb()` emits SCTE-35 sections as packets.
  - MP4 descriptor parsing (`mp4_read_iods`, `mp4_read_od`, `m4sl_cb`) integrates MPEG-4 Systems signaling and extradata.
- **Dependencies**: `libavutil` (CRC, buffers, metadata, logging, dovi), `libavcodec` bit/bytestream helpers, FFmpeg demux internals, constants/types from `mpegts.h`, optional `iconv` for DVB string conversion.
- **Integration role**:
  - Registers `ff_mpegts_demuxer` and `ff_mpegtsraw_demuxer`.
  - Exposes parser helpers for other demuxers/protocols: `avpriv_mpegts_parse_open/packet/close` (used e.g. RTP ingestion paths).
- **Key risks / edge cases**:
  - Continuity errors mark packets corrupt but data may still flow; downstream must tolerate partial damage.
  - Resync logic can recover but may degrade on heavily corrupted streams.
  - Dynamic PMT changes are complex; `merge_pmt_versions` and `skip_changes` alter stream stability and can surprise consumers.
  - Descriptor parsing is broad and partially best-effort; malformed descriptors can cause fallback codec typing or dropped metadata.
  - Teletext/subtitle PTS repair is heuristic and PCR-dependent.
- **Study notes**:
  - Start with `pmt_cb()` + `ff_parse_mpeg2_descriptor()` to understand how codec identity is established.
  - Trace packet corruption signaling from continuity/TEI into `PESContext.flags` and final `AVPacket.flags`.
  - Compare normal vs raw demux mode behavior (`mpegts_read_packet` vs `mpegts_raw_read_packet`) for tooling decisions.

## FILE: `sources/multimedia/ffmpeg/libavformat/mpegts.h`

- **Purpose**: Shared MPEG-TS constants, stream/table/descriptor IDs, descriptor parsing structs, and parser API declarations used by TS demux/parsers.
- **Important symbols**:
  - Packet/PID constants: `TS_PACKET_SIZE`, `TS_DVHS_PACKET_SIZE`, `TS_FEC_PACKET_SIZE`, `NB_PID_MAX`, `PAT_PID`, `PMT_TID`, `NULL_PID`, `SYNC_BYTE`.
  - Stream type constants for ISO/DVB/ATSC/Blu-ray/HLS private values (`STREAM_TYPE_*`).
  - Descriptor tag constants (`REGISTRATION_DESCRIPTOR`, `TELETEXT_DESCRIPTOR`, `DOVI_VIDEO_STREAM_DESCRIPTOR`, `EXTENSION_DESCRIPTOR`, etc.).
  - PES stream IDs (`STREAM_ID_*`) and timing conversion divisor `SYSTEM_CLOCK_FREQUENCY_DIVISOR`.
- **Data structures**:
  - `SLConfigDescr` and `Mp4Descr` for MPEG-4 Systems/SL descriptor handling in PMT paths.
  - `DVBAC3Descriptor` layout for AC-3 descriptor interpretation.
- **Exposed interfaces**:
  - Parser lifecycle: `avpriv_mpegts_parse_open`, `avpriv_mpegts_parse_packet`, `avpriv_mpegts_parse_close`.
  - Descriptor parser entrypoint: `ff_parse_mpeg2_descriptor(...)`.
  - Utility declaration: `ff_check_h264_startcode(...)`.
- **Dependencies/integration role**:
  - Included by `mpegts.c` and other TS-related demux/parser units; centralizes spec mappings to avoid magic numbers in implementation.
- **Risks / maintenance notes**:
  - Large constant surface must track evolving standards/private assignments (risk of collisions or stale mapping).
  - Descriptor/tag updates require synchronized changes in parsing logic (`mpegts.c`) or constants become dead/incorrect.
- **Study notes**:
  - Treat this file as the TS “dictionary”; when reading parser code, map numeric fields back here first.
  - Use it to validate whether behavior differences are spec-based vs implementation heuristics.


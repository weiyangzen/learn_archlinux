# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/mpegtsdemux/pesparse.c

Source group: `group-024472-7ed34532b7d8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/mpegtsdemux/pesparse.c`

**Purpose**
- Implements `mpegts_parse_pes_header()` to parse MPEG PES headers from raw bytes and return `PES_PARSING_OK`, `PES_PARSING_BAD`, or `PES_PARSING_NEED_MORE`.
- Implements `init_pes_parser()` for the debug category.

**Important symbols / config**
- `mpegts_parse_pes_header(const guint8 *data, gsize length, PESHeader *res)`.
- Validates start code prefix `0x000001xx`, required markers, and optional fields controlled by PES flags.
- Fills `PESHeader` core fields (`stream_id`, `packet_length`, `header_size`) plus optional timing and extension fields (`PTS`, `DTS`, `ESCR`, `ES_rate`, trick mode, extension data pointers).
- Uses `READ_TS` and endian read macros (`GST_READ_UINT*_BE`) plus MPEG/GST time conversion macros.

**Dependencies**
- GLib (`g_assert`, alloc/memory helpers).
- GStreamer debug/logging and byte-read macros.
- Local contract from `pesparse.h` and MPEG defs (`gstmpegdefs.h` via header).

**Integration role**
- Called by `tsdemux.c` (`gst_ts_demux_parse_pes_header`) before PES payload assembly and timestamp recording.
- Provides parser-level validation gate that decides whether demux continues, waits for more bytes, or drops/discontinuities.

**Risks**
- `PESHeader` stores raw pointers (`private_data`, `pack_header`, `stream_id_extension_data`) into caller buffer; caller must keep backing data alive.
- `PTS_DTS_flags == 0x01` is logged as invalid but not hard-failed, which is tolerant but may propagate malformed timing.
- Header-size/offset arithmetic is robustly checked, but behavior depends on strict marker validation; unusual broken streams may be dropped.

**Study notes**
- Trace field parsing in spec order: base header → optional flags → PES extension → extension2.
- Compare stream IDs that skip optional header parsing (`0xbc`, `0xbe`, `0xbf`, `0xf0..0xf2`, `0xff`, `0xf8`) with ISO/IEC 13818-1 semantics.

---

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/mpegtsdemux/pesparse.h`

**Purpose**
- Defines PES constants, enums, `PESHeader` schema, and parser API used by MPEG-TS demux code.

**Important symbols / configuration**
- Stream ID constants (`ID_*`) and extension IDs (`EXT_ID_*`).
- `PESHeaderFlags`, `PESTrickModeControl`, `PESFieldID`, `PESParsingResult`.
- `PESHeader` struct: mandatory header fields plus optional timing, trick mode, extension, and raw-pointer payload fields.
- Public internal APIs: `mpegts_parse_pes_header()`, `init_pes_parser()`.

**Dependencies**
- GStreamer core types and macros (`gst/gst.h`).
- MPEG time/bit helpers from `gstmpegdefs.h`.

**Integration role**
- Shared contract between parser implementation and demux pipeline logic.
- `tsdemux` relies on `PESHeaderFlags` (notably data-alignment) and parsed PTS/DTS/extension fields.

**Risks**
- Some enum encodings (e.g., trick mode / field ID values) are bit-pattern oriented, not ordinal; misuse as linear enums can cause bugs.
- Pointer fields in `PESHeader` are non-owning and lifetime-sensitive.

**Study notes**
- Use this file as the authoritative map for stream IDs and extension semantics while reading demux decisions in `tsdemux.c`.

---

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/mpegtsdemux/tsdemux.c`

**Purpose**
- Main MPEG-TS demux element implementation (`tsdemux`): program/stream management, PES reassembly, timestamp handling, seeking, caps/pad creation, and output pushing.

**Important symbols / configuration**
- Core structs: `TSDemuxStream`, `PendingBuffer`, parsing info structs for H264/JP2K/ADTS.
- State machine: `PendingPacketState` (`EMPTY`, `HEADER`, `BUFFER`).
- Key constants: `MAX_PES_PAYLOAD` (32MB cap), `IGNORE_PCR_THRESHOLD` (PCR fallback trigger), `DEFAULT_LATENCY` (700ms), seek rewind behavior.
- High-impact functions:
  - Lifecycle/class wiring: `gst_ts_demux_class_init`, `gst_ts_demux_init`, `gst_ts_demux_reset`.
  - Stream plumbing: `create_pad_for_stream`, `gst_ts_demux_stream_added/removed`.
  - PES flow: `gst_ts_demux_handle_packet` → `gst_ts_demux_queue_data` → `gst_ts_demux_parse_pes_header` → `gst_ts_demux_push_pending_data`.
  - Timing/segment: `gst_ts_demux_record_pts/dts`, `check_pending_buffers`, `calculate_and_push_newsegment`.
  - Access-unit adaptation: Opus/JP2K/JPEG-XS/AAC ADTS/metadata parsers.
  - Seek/event/query handling and SCTE-35 forwarding.

**Dependencies**
- GStreamer core/base/tag/pbutils/audio/video-color + codecparsers (`h264`, `mpegvideo`).
- MPEG-TS base/packetizer infrastructure (`mpegtsbase`, `mpegtspacketizer`).
- PES parser module (`pesparse.h`).

**Integration role**
- Registered as `tsdemux` element and subclasses `GstMpegTSBase`.
- Converts TS packets into typed output pads/caps and timestamped buffers/events for downstream decoders/muxers.
- Bridges PSI/SI metadata (including optional SCTE-35 events with running-time mapping).

**Risks**
- High complexity in codec detection heuristics/descriptors; mis-signaled PMTs can lead to wrong caps or dropped streams.
- Continuity mismatch handling intentionally drops in-flight PES data; good for integrity, but may cause visible artifacts on damaged inputs.
- Seek keyframe rewind path (pull mode/H264) can repeatedly rewind; performance-sensitive and offset-dependent.
- Some format support is explicitly partial (e.g., JP2K interlaced disabled), and malformed AU parsing can discard payload.
- Timestamp synchronization when PCR is missing falls back to `ignore_pcr`; correctness depends on inferred offsets.

**Study notes**
- Best reading path: packet ingress (`gst_ts_demux_push`) to egress (`gst_pad_push/push_list`) with attention to `state`, `expected_size`, and `pending_ts`.
- Track ownership of `stream->data`: many parsers wrap and transfer it; cleanup paths are explicit but easy to regress.
- Review `create_pad_for_stream` as the stream-type decision matrix (DVB/ATSC/Blu-ray/private registrations).

---

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/mpegtsdemux/tsdemux.h`

**Purpose**
- Declares `GstTSDemux`/`GstTSDemuxClass`, type macros, and demux instance state shared with `tsdemux.c`.

**Important symbols / configuration**
- `GstMpegTsDemuxJpeg2000ColorSpec` enum for JP2K color signaling.
- `GstTSDemux` fields for program selection (`requested_program_number`), runtime program pointers, segment/tag state, flow combiner, seek tracking, and `mpeg_pts_offset`.
- `GMutex lock` used for `segment_event` synchronization.
- Type/API declarations: `gst_ts_demux_get_type()`, element register declaration.

**Dependencies**
- GStreamer base types plus `gstbytereader`, `gstflowcombiner`.
- Local MPEG-TS base/packetizer headers.

**Integration role**
- Structural contract for the `tsdemux` element implementation and base-class callbacks.
- Holds cross-thread state used by event/seek/streaming paths.

**Risks**
- Concurrency sensitivity around shared segment/program fields; locking discipline must stay consistent with implementation.
- Header comments mention object lock semantics; implementation primarily uses explicit mutex for `segment_event`, so future edits must avoid lock-model drift.

**Study notes**
- Read this header first to map runtime state, then follow mutating sites in `tsdemux.c` (`reset`, `flush`, seek path, segment calculation).


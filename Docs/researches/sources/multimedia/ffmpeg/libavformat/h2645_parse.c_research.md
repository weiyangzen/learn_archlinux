# Research: sources/multimedia/ffmpeg/libavformat/h2645_parse.c

Source group: `group-023554-72fbe64bca87`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/ffmpeg/libavformat/g726.c`
- **Purpose:** Raw G.726 audio demuxers for big-endian (`g726`) and little-endian (`g726le`) packet alignment variants.
- **Important symbols/configuration:** `G726Context` (`code_size`, `sample_rate`); `g726_read_header`; `g726_read_packet` (fixed `1020` bytes); AVOptions `code_size` (2..5), `sample_rate`; `raw_codec_id` selected from `FFInputFormat`.
- **Dependencies and integration role:** Uses `avformat_new_stream`, `av_get_packet`, `ffifmt(s->iformat)->raw_codec_id`; compiled via `CONFIG_G726_DEMUXER` / `CONFIG_G726LE_DEMUXER`.
- **Risks:** Bitrate derives from an indexed literal array keyed by `code_size`; correctness relies on option bounds. No explicit PTS setup; timing is inferred downstream.
- **Study notes:** Useful pattern for “raw codec + option-provided stream params” demuxers with minimal framing logic.

### `sources/multimedia/ffmpeg/libavformat/g728dec.c`
- **Purpose:** Raw G.728 demuxer with fixed codec parameters.
- **Important symbols/configuration:** `g728_read_header` sets mono, 8 kHz, 16 kbps, `block_align=5`, timebase `1/8000`; `g728_read_packet` reads `1020` bytes and sets duration as `(size/5)*20`.
- **Dependencies and integration role:** Simple `FFInputFormat` raw demuxer (`ff_g728_demuxer`) with extension `g728`; packet timing normalized for decoder consumption.
- **Risks:** Duration truncates on partial final block; clears `AV_PKT_FLAG_CORRUPT` unconditionally, which may hide upstream corruption hints.
- **Study notes:** Demonstrates fixed-block speech codec demuxing where packet duration is derived from bytes-per-frame.

### `sources/multimedia/ffmpeg/libavformat/g729dec.c`
- **Purpose:** Raw G.729 demuxer supporting 6.4 kbps and 8 kbps framing.
- **Important symbols/configuration:** `G729DemuxerContext.bit_rate` AVOption; `g729_read_header` validates bitrate and maps to `block_align` (`8` or `10` bytes); PTS base `80/8000` (10 ms units).
- **Dependencies and integration role:** `AVClass`-backed options; `g729_read_packet` emits one codec frame per packet, sets `pts/dts` from byte position.
- **Risks:** Any bitrate outside {6400, 8000} hard-fails with `EINVAL`; tightly assumes file framing matches selected bitrate.
- **Study notes:** Good example of exposing framing-critical raw demux parameters via AVOptions.

### `sources/multimedia/ffmpeg/libavformat/gdv.c`
- **Purpose:** Demuxer for Gremlin Digital Video container with interleaved video/audio and optional palette.
- **Important symbols/configuration:** `GDVContext` state toggles audio/video reads; `gdv_read_probe` magic check; `FixedSize[]` fallback dimensions; first video packet attaches `AV_PKT_DATA_PALETTE`.
- **Dependencies and integration role:** Uses `avio_*`, `av_get_packet`, side-data APIs; emits stream 0 video and optional stream 1 audio based on header flags.
- **Risks:** Complex header-derived sizes (audio chunk, fallback resolution) can desync on malformed inputs; strict frame marker check `0x1305` rejects deviations.
- **Study notes:** Palette side-data-on-first-frame pattern is key for 8-bit indexed video demuxers.

### `sources/multimedia/ffmpeg/libavformat/genh.c`
- **Purpose:** Demuxer for “GENH” game audio headers, mapping many codec IDs and channel/interleave layouts.
- **Important symbols/configuration:** `GENHDemuxContext` (`dsp_int_type`, `interleave_size`); large codec switch in `genh_read_header`; THP-specific extradata loading from coefficient offsets.
- **Dependencies and integration role:** Depends on `ff_alloc_extradata`, `avpriv_request_sample`, `avio_seek/read`; integrates varied console/game ADPCM/PCM formats into one demux path.
- **Risks:** Many format branches and offset-based reads increase malformed-file risk; unsupported variants return `PATCHWELCOME`; THP path has strict channel/interleave constraints.
- **Study notes:** This file is a central “format adapter” and worth studying alongside individual codec decoders.

### `sources/multimedia/ffmpeg/libavformat/gif.c`
- **Purpose:** Animated GIF muxer that rewrites per-frame delay and loop metadata while streaming packets.
- **Important symbols/configuration:** `GIFContext` with buffered `prev_pkt`; options `loop` and `final_delay`; `gif_parse_packet` locates GCE delay field; `gif_write_trailer` flushes last packet/trailer.
- **Dependencies and integration role:** Uses bytestream helpers and GIF constants from `libavcodec/gif.h`; inserts NETSCAPE loop extension when configured.
- **Risks:** Relies on packetized GIF chunks from encoder and careful offset checks; malformed packet structures return `EINVAL`.
- **Study notes:** “Delay determined by next frame PTS” logic is the main muxing nuance.

### `sources/multimedia/ffmpeg/libavformat/gifdec.c`
- **Purpose:** GIF demuxer with header scan for frame count/duration and optional loop emulation.
- **Important symbols/configuration:** `GIFDemuxContext` options (`min_delay`, `max_delay`, `default_delay`, `ignore_loop`); `resync`; `gif_read_header` parses extensions/comments/Netscape loop count.
- **Dependencies and integration role:** Uses `avio_read_to_bprint` for comment metadata, `AVSTREAM_PARSE_FULL_RAW`, and chunked `gif_read_packet` (`1024` bytes).
- **Risks:** Full-file metadata scan only when seekable; large/odd GIFs can be costly. Loop replay seeks to start on EOF unless `ignore_loop`.
- **Study notes:** Timebase is fixed at `1/100` (hundredths of a second), matching GIF semantics.

### `sources/multimedia/ffmpeg/libavformat/golomb_tab.c`
- **Purpose:** Build-time glue unit that includes `libavcodec/golomb.c` into `libavformat`.
- **Important symbols/configuration:** No local symbols; pure `#include` translation-unit reuse.
- **Dependencies and integration role:** Hard-couples to codec-side Golomb implementation for shared bit parsing utilities/tables.
- **Risks:** Include-a-`.c` pattern is fragile across refactors and can hide linkage ownership.
- **Study notes:** Treat as infrastructure, not format logic.

### `sources/multimedia/ffmpeg/libavformat/gopher.c`
- **Purpose:** URLProtocol implementation for `gopher://` and `gophers://`.
- **Important symbols/configuration:** `GopherContext.hd`; `gopher_open/connect/read/write/close`; protocol selection `tcp` vs `tls`; default port `70`.
- **Dependencies and integration role:** Wraps lower-level `ffurl_*`; registered under `CONFIG_GOPHER_PROTOCOL` and `CONFIG_GOPHERS_PROTOCOL`.
- **Risks:** Supports only a subset of gopher item types (`; < 5 9 s`); strict path parsing and fixed buffer sizes may reject edge URIs.
- **Study notes:** Good reference for lightweight protocol adapters layered on `URLContext`.

### `sources/multimedia/ffmpeg/libavformat/gsmdec.c`
- **Purpose:** Raw GSM demuxer with block-based probing and packetization.
- **Important symbols/configuration:** Constants `GSM_BLOCK_SIZE=33`, `GSM_BLOCK_SAMPLES=160`; AVOption `sample_rate`; probe checks block headers (`0xD?` nibble).
- **Dependencies and integration role:** Emits one GSM frame per packet with `pts=pos/33`, duration `1`, and stream timebase of `160/8000`.
- **Risks:** Probe is heuristic and can false-match short/random data; custom sample rate modifies bitrate metadata but not intrinsic codec framing.
- **Study notes:** Canonical small raw-audio demuxer pattern with tunable metadata.

### `sources/multimedia/ffmpeg/libavformat/gxf.c`
- **Purpose:** Full GXF demuxer: parses MAP/FLT/UMF/media packets, creates streams, index/seek support, and timecode metadata.
- **Important symbols/configuration:** `parse_packet_header`, `get_sindex`, `gxf_header`, `gxf_packet`, `gxf_resync_media`, `gxf_seek`, `gxf_read_timestamp`; shared tag enums from `gxf.h`.
- **Dependencies and integration role:** Heavy `avio_*` parser, dynamic stream typing (MPEG/DV/DNXHD/PCM/AC3/etc), uses `ffstream(...)->need_parsing` for codec-side parsing.
- **Risks:** Complex binary parsing/state machine; malformed lengths/tags can desync. FPS/timebase fallback logic (`UMF` vs track tags) may be approximate for odd files.
- **Study notes:** Key file for understanding FFmpeg’s legacy broadcast container handling and custom seek resynchronization.

### `sources/multimedia/ffmpeg/libavformat/gxf.h`
- **Purpose:** Shared internal constants for GXF packet and tag IDs.
- **Important symbols/configuration:** `GXFPktType`, `GXFMatTag`, `GXFTrackTag` enums.
- **Dependencies and integration role:** Included by both demuxer (`gxf.c`) and muxer (`gxfenc.c`) to keep packet/tag vocabulary consistent.
- **Risks:** Any enum drift breaks read/write interoperability.
- **Study notes:** Read this first before diving into GXF packet parsers/writers.

### `sources/multimedia/ffmpeg/libavformat/gxfenc.c`
- **Purpose:** GXF muxer generating MAP/FLT/UMF/media/EOS packets with field-based interleaving and metadata.
- **Important symbols/configuration:** `GXFContext`/`GXFStreamContext`; `gxf_write_map_packet`, `gxf_write_flt_packet`, `gxf_write_umf_packet`, `gxf_write_media_preamble`, `gxf_interleave_packet`; strict input constraints in `gxf_write_header`.
- **Dependencies and integration role:** Uses `gxf.h` tags; relies on seekable output to rewrite header packets/trailer metadata; adds `pcm_rechunk` BSF for audio alignment.
- **Risks:** Narrow codec/profile support (video first, mono 48k PCM audio only, PAL/NTSC-based expectations); many rewrites and realloc paths.
- **Study notes:** Field-number timeline and periodic map packet insertion are core design points.

### `sources/multimedia/ffmpeg/libavformat/h261dec.c`
- **Purpose:** Raw H.261 probe/demux registration.
- **Important symbols/configuration:** `h261_probe` scans PSC/GOB sequencing and source format transitions; `FF_DEF_RAWVIDEO_DEMUXER`.
- **Dependencies and integration role:** Uses `rawdec.h` macro-based raw demuxer framework.
- **Risks:** Heuristic confidence only; unusual bitstreams may be under/over-detected.
- **Study notes:** Useful for probe-score tuning patterns on legacy codecs.

### `sources/multimedia/ffmpeg/libavformat/h263dec.c`
- **Purpose:** Raw H.263 probe/demux registration.
- **Important symbols/configuration:** `h263_probe` validates PSC structure, temporal reference progression, and source-format consistency.
- **Dependencies and integration role:** Macro-based raw demuxer path via `rawdec.h`.
- **Risks:** Probe can misclassify streams with frequent resolution changes or damaged temporal references.
- **Study notes:** Similar strategy to H.261 but adds stronger TR/src_fmt checks.

### `sources/multimedia/ffmpeg/libavformat/h2645_parse.c`
- **Purpose:** Build shim exposing shared H.264/H.265 parse implementation to libavformat.
- **Important symbols/configuration:** Single include of `libavcodec/h2645_parse.c`.
- **Dependencies and integration role:** Centralizes parser logic reuse between codec and container layers.
- **Risks:** Tight source-level coupling to codec internals.
- **Study notes:** Like `golomb_tab.c`, this is an infrastructure include unit, not standalone format behavior.

### `sources/multimedia/ffmpeg/libavformat/h264dec.c`
- **Purpose:** Raw H.264 demux probe.
- **Important symbols/configuration:** `h264_probe` checks NAL header legality, parses SPS/PPS/slice IDs with Golomb, counts SPS/PPS/IDR/slice signals, and scores accordingly.
- **Dependencies and integration role:** Uses `get_bits`/`golomb` parsing; exported via `FF_DEF_RAWVIDEO_DEMUXER`.
- **Risks:** Probe complexity is high; malformed data can trigger early rejection; fixed SPS/PPS ID bounds (`32/256`).
- **Study notes:** Strong example of semantic probing beyond start-code matching.

### `sources/multimedia/ffmpeg/libavformat/hashenc.c`
- **Purpose:** Testing muxers producing stream/frame hashes (`hash`, `md5`, `streamhash`, `framehash`, `framemd5`).
- **Important symbols/configuration:** `HashContext`; options `hash` algorithm and `format_version`; init variants (`hash_init`, `streamhash_init`, `framehash_init`); per-packet hash writers.
- **Dependencies and integration role:** Depends on `libavutil/hash`; integrates with regression/testing workflows to verify mux/codec determinism.
- **Risks:** Output compatibility depends on `format_version`; side-data hashing (palette endian handling) can surprise cross-platform comparisons.
- **Study notes:** Distinguish whole-stream hash muxers vs per-frame textual checksum muxers.

### `sources/multimedia/ffmpeg/libavformat/hca.c`
- **Purpose:** CRI HCA demuxer with optional key/subkey metadata for decryption-aware decoders.
- **Important symbols/configuration:** `HCADemuxContext` keys (`keyl`, `keyh`, `subkey`) AVOptions; `hca_read_header` parses header chunks and writes extended extradata.
- **Dependencies and integration role:** Uses bytestream parsing and `ff_alloc_extradata`; packetizer reads fixed `block_align`, sets duration `1024` samples per block.
- **Risks:** Assumes specific chunk ordering (`fmt` then `comp`/`dec`); malformed offsets/sizes fail hard.
- **Study notes:** Key insertion into extradata tail is the format-specific integration detail.

### `sources/multimedia/ffmpeg/libavformat/hcom.c`
- **Purpose:** Macintosh HCOM audio demuxer.
- **Important symbols/configuration:** `hcom_probe` checks `FSSD` and `HCOM` signatures at fixed offsets; header extracts compression type/divisor/dictionary and builds codec extradata.
- **Dependencies and integration role:** Uses `ff_pcm_read_packet` for payload reads after header parsing; codec set to `AV_CODEC_ID_HCOM`.
- **Risks:** Offset-based parsing is brittle; limited validation of resource/data size coherence.
- **Study notes:** Compact legacy format demuxer where most complexity is dictionary extradata setup.

### `sources/multimedia/ffmpeg/libavformat/hdsenc.c`
- **Purpose:** Live Adobe HDS fragmenting muxer (`.f4m` manifest + `.abst` bootstrap + fragmented media files).
- **Important symbols/configuration:** `HDSContext` options (`window_size`, `extra_window_size`, `min_frag_duration`, `remove_at_exit`); `OutputStream` state; `hds_write_header/packet/trailer`; `write_manifest`, `write_abst`, `hds_flush`.
- **Dependencies and integration role:** Internally chains FLV muxer output via custom `AVIOContext` callback; heavy filesystem operations (`mkdir`, rename, unlink, rmdir`).
- **Risks:** Requires valid stream bitrates and directory writeability; live rotation/deletion can leave partial state on failures; timestamp assumptions per grouped output stream.
- **Study notes:** Good reference for segmenter-style muxers that maintain rolling manifests and fragment windows.

### `sources/multimedia/ffmpeg/libavformat/hevc.c`
- **Purpose:** HEVC utility layer for Annex-B-to-MP4 conversion and writing `hvcC`/`lhvC` decoder configuration records.
- **Important symbols/configuration:** `HEVCDecoderConfigurationRecord` + NAL array structs; parsers `hvcc_parse_vps/sps/pps/vui/ptl`; writers `hvcc_write`, `ff_isom_write_hvcc`, `ff_isom_write_lhvc`; converter `ff_hevc_annexb2mp4`.
- **Dependencies and integration role:** Uses bit readers, Golomb parsing, HEVC NAL constants, and NAL RBSP extraction; shared by MP4/ISOBMFF-related mux paths.
- **Risks:** Very parser-heavy; edge bitstreams/layering can fail with `INVALIDDATA`; behavior differs for `hvcC` vs `lhvC` and parameter-set completeness flags.
- **Study notes:** Core area for HEVC container interoperability and multilayer handling.

### `sources/multimedia/ffmpeg/libavformat/hevc.h`
- **Purpose:** Internal API declarations/docs for HEVC conversion/config-record helpers.
- **Important symbols/configuration:** Function contracts for `ff_hevc_annexb2mp4*`, `ff_isom_write_hvcc`, `ff_isom_write_lhvc`.
- **Dependencies and integration role:** Used by other libavformat units needing HEVC extradata normalization for container writing.
- **Risks:** Callers must pass correctly formatted buffers (Annex B vs hvcC expectations) and handle returned allocated buffers correctly.
- **Study notes:** Documentation here is unusually explicit; read alongside `hevc.c` to understand guarantees and failure modes.

### `sources/multimedia/ffmpeg/libavformat/hevcdec.c`
- **Purpose:** Raw HEVC demux probe/registration.
- **Important symbols/configuration:** `hevc_probe` checks start-code NALs, reserved bits, and counts VPS/SPS/PPS + IRAP; `FF_DEF_RAWVIDEO_DEMUXER` binds extensions (`hevc,h265,265`).
- **Dependencies and integration role:** Leverages HEVC NAL type constants from codec headers; integrates with generic raw video demux framework.
- **Risks:** Probe is heuristic and can miss unconventional but valid streams or reject damaged captures.
- **Study notes:** Pairs with `h264dec.c` as the HEVC-era raw detection counterpart.


# Research: sources/multimedia/ffmpeg/libavformat/dca_sample_rate_tab.c

Source group: `group-023550-6a4b61568fad`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/ffmpeg/libavformat/dashdec.c`
- **Purpose:** MPEG-DASH demuxer implementation (`ff_dash_demuxer`) for MPD parsing, representation selection, live/VOD segment resolution, and packetized readout through nested per-representation demuxers.
- **Important symbols/configuration:** `struct representation`, `struct fragment`, `struct timeline`, `DASHContext`; manifest parsers (`parse_manifest*`), live numbering (`calc_cur_seg_no`, `calc_min_seg_no`, `calc_max_seg_no`), segment acquisition (`get_current_fragment`, `open_input`, `read_data`), stream lifecycle (`open_demux_for_component`, `reopen_demux_for_component`), options `allowed_extensions`, `cenc_decryption_key`, `cenc_decryption_keys`.
- **Dependencies:** `libxml2` for MPD XML traversal; FFmpeg URL/AVIO/format internals (`url.h`, `avio_internal.h`, `dash.h`, `demux.h`), time/parse utilities, and template substitution (`ff_dash_fill_tmpl_params`).
- **Integration role:** Bridges MPD metadata into real `AVStream`s, creates one sub-demuxer per representation, interleaves packets by lowest current timestamp, supports live manifest refresh and limited seek for non-live.
- **Risks:** High state complexity around live refresh/restart; sequence-number math sensitive to timeline edge cases (`r=-1`, offsets/timescales); representation matching on refresh is positional (count/order mismatch hard-fails); security policy only permits `http(s)`/`file` with extension filtering; heavy parser/state paths increase regression surface.
- **Study notes:** Trace flow `dash_read_header -> parse_manifest -> open_demux_for_component -> dash_read_packet`; then inspect live update path `refresh_manifest` and restart path via `is_restart_needed` for discontinuity behavior.

## `sources/multimedia/ffmpeg/libavformat/dashenc.c`
- **Purpose:** DASH muxer (`ff_dash_muxer`) that segments incoming streams into MP4/WebM chunks, writes MPD, and optionally emits HLS playlists alongside DASH.
- **Important symbols/configuration:** `Segment`, `AdaptationSet`, `OutputStream`, `DASHContext`; segmentation control in `dash_write_packet`/`dash_flush`; MPD generation in `write_manifest`/`write_adaptation_set`; mapping parser `parse_adaptation_sets`; key options include `seg_duration`, `frag_duration`, `frag_type`, `use_template`, `use_timeline`, `single_file`, `streaming`, `ldash`, `lhls`, `hls_playlist`, `global_sidx`, `window_size`, `index_correction`, `mpd_profile`.
- **Dependencies:** FFmpeg mux core and chained muxers (`mp4`/`webm`), HTTP I/O (`http.h` path), HLS helpers (`hlsplaylist.h`), codec parser APIs for P-frame fragmentation/coding dependency inference.
- **Integration role:** Central output orchestrator for DASH packaging modes (on-demand/live/low-latency), adaptation set modeling, segment retention/deletion, and periodic manifest publishing.
- **Risks:** Many interacting mode flags can create subtle behavior changes; non-file outputs skip atomic rename (partial/racy manifest visibility); `ignore_io_errors` can mask data loss; index correction is heuristic; profile constraints (DVB, LDASH) depend on strict option combinations.
- **Study notes:** Start with `dash_init` validation/normalization, then follow segment lifecycle in `dash_write_packet` and `dash_flush`; separately review MPD/HLS dual-output branches for publish timing and consistency.

## `sources/multimedia/ffmpeg/libavformat/data_uri.c`
- **Purpose:** Implements `data:` URL protocol reader (`ff_data_protocol`) for inline payload access.
- **Important symbols/configuration:** `DataContext` (`data`, `size`, `pos`, `tofree`); `data_open` parses `data:content/type[;base64],payload`; optional base64 decode via `av_base64_decode`; `data_read` is sequential, EOF-based.
- **Dependencies:** `libavutil` string helpers, memory, base64, and URL protocol interface (`url.h`).
- **Integration role:** Lets demuxers/protocol users consume in-memory URI payloads through standard AVIO URL abstraction.
- **Risks:** Strict delimiter/content-type validation may reject malformed-but-seen-in-wild URIs; non-base64 branch uses raw payload bytes as-is; large payloads allocate decoded buffer in one shot.
- **Study notes:** Verify callers’ expectations for URI escaping/decoding and whether they rely on this protocol for trusted-only inputs.

## `sources/multimedia/ffmpeg/libavformat/dauddec.c`
- **Purpose:** Demuxer for D-Cinema audio elementary format (`ff_daud_demuxer`).
- **Important symbols/configuration:** `daud_header` hardcodes PCM_S24DAUD, 5.1 channels, 96 kHz, 24-bit, fixed block align; `daud_packet` reads packet length prefix (`rb16`) plus an unknown 16-bit field.
- **Dependencies:** Core demux APIs (`avformat.h`, `demux.h`, `internal.h`), channel layout definitions.
- **Integration role:** Converts simple framed DAUD stream into one audio `AVStream` with predictable timing (`1/sample_rate` time base).
- **Risks:** Minimal framing validation; “unknown” header field ignored; malformed packet sizes can propagate read errors downstream.
- **Study notes:** Compare with muxer counterpart for symmetry of framing and constraints.

## `sources/multimedia/ffmpeg/libavformat/daudenc.c`
- **Purpose:** Muxer for D-Cinema audio (`ff_daud_muxer`) writing DAUD framed packets.
- **Important symbols/configuration:** `daud_init` enforces exactly 6 channels and 96 kHz; attaches `pcm_rechunk` BSF (`n=2000:pad=0`); `daud_write_packet` writes 16-bit size, constant marker `0x8010`, then payload.
- **Dependencies:** FFmpeg mux core plus bitstream filter hookup (`ff_stream_add_bitstream_filter`).
- **Integration role:** Produces DAUD-compliant packetization from PCM_S24DAUD streams with strict format guardrails.
- **Risks:** Hard format constraints; assumes packet size fits 16-bit field; nonconforming input fails at init.
- **Study notes:** Validate interplay of rechunked frame sizing with downstream DAUD consumers.

## `sources/multimedia/ffmpeg/libavformat/dca_sample_rate_tab.c`
- **Purpose:** Translation-unit shim including `libavcodec/dca_sample_rate_tab.h`.
- **Important symbols/configuration:** No local functions; behavior depends entirely on definitions/macros in included header.
- **Dependencies:** `libavcodec` DCA sample-rate table header.
- **Integration role:** Keeps DCA sample-rate table symbol availability on libavformat side where needed by build/link organization.
- **Risks:** Hidden coupling to header-side definition style; easy to overlook because file has no explicit logic.
- **Study notes:** Check included header to confirm whether it provides definitions vs extern declarations for this TU.

## `sources/multimedia/ffmpeg/libavformat/dcstr.c`
- **Purpose:** Demuxer for Sega Dreamcast STR audio (`ff_dcstr_demuxer`).
- **Important symbols/configuration:** `dcstr_probe` signature check (`"Sega Stream"` at fixed offset); `dcstr_read_header` parses channels/sample rate/codec/alignment/multiplier/duration and maps codec IDs (`ADPCM_AICA`, `PCM_S16LE_PLANAR`); `dcstr_read_packet` reads fixed `block_align` packets.
- **Dependencies:** Core demux/internal helpers and AVIO readers.
- **Integration role:** Converts STR container header metadata into one audio stream and packetizes frame reads accordingly.
- **Risks:** Limited codec map (others return `AVERROR_PATCHWELCOME`); strict integer validations prevent overflow but may reject odd files; non-seekable/index flags constrain random access behavior.
- **Study notes:** Header math around channel multiplier and block alignment is key for robustness; fuzzing should target those fields.


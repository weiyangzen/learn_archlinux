# Research: sources/multimedia/ffmpeg/libavcodec/packet_internal.h

Source group: `group-023366-a15bc9d79add`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/ffmpeg/libavcodec/options_table.h`
- **Purpose:** Central static `AVOption avcodec_options[]` table mapping user-facing codec options to `AVCodecContext` fields/constants for encode/decode/video/audio/subtitle flows.
- **Important symbols/config:** `OFFSET(x)` (field binding), option-flag aliases (`V/A/S/E/D/CC`), `AR` for flag arrays, many `.unit` namespaces (`flags`, `flags2`, `bug`, `strict`, `cmp_func`, etc.), and compatibility aliases (`unknown`, `unspecified`, duplicate names in different units).
- **Dependencies:** `libavutil/opt.h` option system, `avcodec.h` enums/flags (`AV_CODEC_FLAG*`, color enums, discard enums, packet side-data enums), compile-time toggles like `FF_API_INTRA_DC_PRECISION`, `CONFIG_SNOW_ENCODER`.
- **Integration role:** This is the option surface consumed by CLI/API option parsing; effectively defines what can be configured on `AVCodecContext` and how textual constants map to numeric flags.
- **Risks:** Very large table with duplicated token names across units; mistakes in ranges/defaults/flags can silently alter behavior; backward-compat entries increase maintenance complexity.
- **Study notes:** Trace any runtime option by matching name + `.unit`; distinguish similarly named constants by unit scope. Useful anchor for diagnosing “option accepted but ineffective” cases.

### `sources/multimedia/ffmpeg/libavcodec/osq.c`
- **Purpose:** Decoder implementation for `AV_CODEC_ID_OSQ` (“Original Sound Quality”) audio.
- **Important symbols/config:** `OSQContext`, per-channel `OSQChannel` predictor/Rice state, `OFFSET` history window trick, `coding_mode` paths (0/1/2/3), decorrelation toggle, `factor` scaling for 20/24-bit, bitstream staging buffer across packets.
- **Dependencies:** FFmpeg bitreader (`get_bits.h`, unary Rice helpers), packet pull model (`ff_decode_get_packet`), frame allocation (`ff_get_buffer`), codec registration via `FFCodec`.
- **Integration role:** Pull-based decoder (`receive_frame`) that accumulates packet bytes until enough for a frame block, decodes to planar U8/S16/S32 samples, handles stream flush/close.
- **Risks:** Stateful decode math is fragile (comment notes `count` growth vs moving-average logic), overread handling relies on strict bit accounting, and unsupported mode 2 behavior is only “request_sample” flagged.
- **Study notes:** Focus on `osq_channel_parameters` + `do_decode` predictor switch; these define format semantics and likely bug surface.

### `sources/multimedia/ffmpeg/libavcodec/packet.c`
- **Purpose:** Core `AVPacket` lifecycle, memory ownership, side-data management, copying/refcounting, and packet-list utilities.
- **Important symbols/config:** `get_packet_defaults`, `packet_alloc`, `av_packet_ref/unref/move_ref/make_writable`, side-data add/get/remove/free, dictionary pack/unpack, `avpriv_packet_list_*`, container-fifo adapters.
- **Dependencies:** `libavutil` buffers, allocators, rationals, dictionary APIs, container FIFO utilities; public contracts declared in `packet.h` and internals in `packet_internal.h`.
- **Integration role:** Foundation used by demuxers, decoders, encoders, muxers, bitstream filters; packet semantics (copy vs ref) depend on `buf` presence.
- **Risks:** Ownership transfer APIs are easy to misuse; side-data replacement by type can overwrite prior payload unexpectedly; integer-bound checks are present but complex growth paths still need care.
- **Study notes:** Keep mental model: `buf` controls payload ownership/refcount; side data is always separately allocated/copied on ref.

### `sources/multimedia/ffmpeg/libavcodec/packet.h`
- **Purpose:** Public API/ABI surface for `AVPacket` and `AVPacketSideData`.
- **Important symbols/config:** `enum AVPacketSideDataType`, `AVPacketSideData` struct, `AVPacket` struct fields and flags (`KEY/CORRUPT/DISCARD/TRUSTED/DISPOSABLE`), allocation/ref/writable/rescale APIs.
- **Dependencies:** `libavutil` buffer/dict/rational/version headers; `version_major.h` compatibility macros.
- **Integration role:** External contract for all packet producers/consumers in FFmpeg and downstream applications.
- **Risks:** ABI sensitivity (notably deprecation around `av_init_packet`/`sizeof(AVPacket)`); callers must follow ownership requirements for side-data buffers.
- **Study notes:** Side-data docs here are authoritative format descriptions for many metadata payloads.

### `sources/multimedia/ffmpeg/libavcodec/packet_internal.h`
- **Purpose:** Internal packet helper declarations not meant as stable public API.
- **Important symbols/config:** `AVPACKET_IS_EMPTY`, `PacketListEntry`, `PacketList`, `FF_PACKETLIST_FLAG_PREPEND`, `avpriv_packet_list_put/get/free`, `ff_side_data_set_prft`.
- **Dependencies:** `packet.h`.
- **Integration role:** Used by internal buffering queues and transport of packet metadata between components.
- **Risks:** Internal-only contracts can change; external use would be brittle.
- **Study notes:** Packet-list helpers encapsulate queue semantics and ownership transfer.

### `sources/multimedia/ffmpeg/libavcodec/paf.h`
- **Purpose:** Shared constants for Packed Animation File audio/video handling.
- **Important symbols/config:** `PAF_SOUND_SAMPLES` (`2205`) and derived `PAF_SOUND_FRAME_SIZE`.
- **Dependencies:** None beyond preprocessor.
- **Integration role:** Keeps decoder/demuxer math consistent for fixed-size PAF audio framing.
- **Risks:** Hardcoded format constants; changing requires coordinated updates.
- **Study notes:** Tiny but critical for packet-size-to-sample conversion in `pafaudio.c`.

### `sources/multimedia/ffmpeg/libavcodec/pafaudio.c`
- **Purpose:** Decoder for Amazing Studio PAF audio.
- **Important symbols/config:** Stereo-only init enforcement, per-frame 256-entry codebook + index stream decode, `PAF_SOUND_FRAME_SIZE` chunking.
- **Dependencies:** `paf.h`, buffer allocation (`ff_get_buffer`), channel layout API.
- **Integration role:** Converts packed codebook/index audio packets into interleaved `S16` PCM output.
- **Risks:** Assumes strict packet framing; non-multiple packet sizes or non-stereo input rejected.
- **Study notes:** Decode is simple table lookup; no entropy coding/state across packets.

### `sources/multimedia/ffmpeg/libavcodec/pafvideo.c`
- **Purpose:** Decoder for Amazing Studio PAF video (palette-based, block/motion/RLE modes).
- **Important symbols/config:** `PAFVideoDecContext` with 4 frame pages and dirty flags, `block_sequences` opcode expansion table, mode handlers (`decode_0`, raw copy, frame copy, RLE), palette update parsing.
- **Dependencies:** bytestream helpers, block copy utility, `ff_reget_buffer`, palette image handling (`AV_PIX_FMT_PAL8`).
- **Integration role:** Stateful decoder using ring of reference frames; outputs paletted frames and palette side plane.
- **Risks:** Complex bounds logic in `decode_0` and source-position indirection is corruption-sensitive; many early invalid-data exits.
- **Study notes:** `code` bitfields drive keyframe/palette/mode behavior; understanding those is key to format reverse-engineering.

### `sources/multimedia/ffmpeg/libavcodec/pamenc.c`
- **Purpose:** Encoder for PAM (Portable AnyMap) image format.
- **Important symbols/config:** Pixel-format switch defines `DEPTH/MAXVAL/TUPLTYPE`; emits ASCII `P7` header then raw raster; special mono bit-unpack path.
- **Dependencies:** encode buffer API (`ff_get_encode_buffer`), codec registration macros.
- **Integration role:** Stateless intra-frame image encoder for selected grayscale/RGB(+alpha) formats.
- **Risks:** Unsupported pix_fmt returns generic error (`-1`); assumes one-plane layout for accepted formats.
- **Study notes:** Header generation is straightforward and useful reference for PAM field mapping from FFmpeg pix_fmts.

### `sources/multimedia/ffmpeg/libavcodec/parser.c`
- **Purpose:** Generic parser framework glue: parser lookup/init, parse dispatch, timestamp tracking, partial-frame combination utilities.
- **Important symbols/config:** `av_parser_init/close`, `av_parser_parse2`, `ff_fetch_timestamp`, `ff_combine_frame`, `PARSER_FLAG_FETCHED_OFFSET`.
- **Dependencies:** parser registry (`av_parser_iterate`), parser internals (`ffcodecparser`), codec descriptors.
- **Integration role:** Feeds decoders with access-unit-aligned chunks while preserving pts/dts/pos mapping across fragmented input.
- **Risks:** Timestamp bookkeeping and `next/index` handling are subtle; parser callbacks cannot return AVERROR directly (asserted constraint).
- **Study notes:** `ff_combine_frame` is the main utility for parsers that need buffering until frame end markers appear.

### `sources/multimedia/ffmpeg/libavcodec/parser.h`
- **Purpose:** Internal/public-ish parser helper declarations used by concrete parser implementations.
- **Important symbols/config:** `ParseContext` buffering/overread state, `END_NOT_FOUND`, `ff_combine_frame`, `ff_parse_close`, `ff_fetch_timestamp`.
- **Dependencies:** `avcodec.h`.
- **Integration role:** Shared utility interface across codec-specific parser modules.
- **Risks:** `ParseContext` fields are low-level and easy to misuse if invariants aren’t respected.
- **Study notes:** Understand `overread` semantics before modifying parser frame-boundary logic.

### `sources/multimedia/ffmpeg/libavcodec/parser_internal.h`
- **Purpose:** Internal type/layout bridge between public `AVCodecParser` and private `FFCodecParser`.
- **Important symbols/config:** `FFCodecParser` definition (conditional union/struct for API transition), `ffcodecparser()` cast helper, `PARSER_CODEC_LIST(...)` macros with compile-time arg-count guard.
- **Dependencies:** `codec_id.h`, macro utilities.
- **Integration role:** Lets parser definitions include private callbacks/size while still exposing public-facing parser object.
- **Risks:** Compatibility macros are intricate; parser ID list macro relies on preprocessor tricks that can be brittle across compilers.
- **Study notes:** This file mainly serves ABI-transition and parser declaration ergonomics.

### `sources/multimedia/ffmpeg/libavcodec/parsers.c`
- **Purpose:** Central parser registry and iterator implementation.
- **Important symbols/config:** external declarations for all parser objects, generated include `parser_list.c`, `av_parser_iterate`.
- **Dependencies:** parser objects from many codec modules; `parser_internal.h`.
- **Integration role:** Discovery mechanism used by `av_parser_init` to find parser by supported codec IDs.
- **Risks:** Registry completeness/order depends on generated list and build config; missing entries break parser init silently (returns NULL).
- **Study notes:** Good map of available parsers in build; list is compile-time assembled.

### `sources/multimedia/ffmpeg/libavcodec/pcm-bluray.c`
- **Purpose:** Decoder for Blu-ray LPCM framing and channel mapping.
- **Important symbols/config:** `pcm_bluray_parse_header` interprets 4-byte header (depth/rate/layout), per-layout remap logic (notably 5.1/7.x reorder), 16-bit vs 24-bit decode paths.
- **Dependencies:** channel layout macros, bytestream readers, frame buffer API.
- **Integration role:** Converts Blu-ray transport LPCM packet format to standard FFmpeg PCM frame layout.
- **Risks:** Strict dependence on permitted header values; incorrect remap handling would swap channels audibly.
- **Study notes:** Decoder and encoder counterparts should be studied together for mapping symmetry.

### `sources/multimedia/ffmpeg/libavcodec/pcm-blurayenc.c`
- **Purpose:** Encoder for Blu-ray LPCM packet format.
- **Important symbols/config:** `BlurayPCMEncContext.header`, init mapping from FFmpeg layout/rate/sample_fmt to Blu-ray header codes, channel reorder and padding for even channel count.
- **Dependencies:** channel-layout subset API, bytestream writers, encode buffer API.
- **Integration role:** Produces framed Blu-ray-compatible LPCM payloads from raw PCM samples.
- **Risks:** Layout/rate support is whitelist-based; unsupported input paths hit `AVERROR_BUG` assumptions.
- **Study notes:** Verify 7.1 S32 path carefully (`put_be24u` usage) when auditing for endian/sample-width correctness.

### `sources/multimedia/ffmpeg/libavcodec/pcm-dvd.c`
- **Purpose:** Decoder for DVD LPCM framing (16/20/24-bit, variable group/block packing).
- **Important symbols/config:** `PCMDVDContext` with cached header and leftover sample buffering, `pcm_dvd_parse_header`, `pcm_dvd_decode_samples` grouping logic.
- **Dependencies:** bytestream API, channel layout defaulting, decode buffer API.
- **Integration role:** Handles DVD packet headers plus non-byte-aligned sample grouping and cross-packet remainder stitching.
- **Risks:** Block-size changes midstream trigger warning/reset; leftover buffering paths are correctness-critical for non-aligned packets.
- **Study notes:** 20/24-bit grouped decode logic is format-specific and worth targeted tests per channel count.

### `sources/multimedia/ffmpeg/libavcodec/pcm-dvdenc.c`
- **Purpose:** Encoder for DVD LPCM framing with bitrate/frame-size constraints.
- **Important symbols/config:** `PCMDVDContext` header + block/group config, init computes `frame_size`, bitrate cap check (`<= 9.8 Mbps`), 16-bit and packed 24-bit write paths.
- **Dependencies:** channel layout and encode APIs, bytestream writers.
- **Integration role:** Generates DVD LPCM packets matching decoder’s expected block/group organization.
- **Risks:** Uses `av_unreachable` for supposedly prevalidated formats/rates; relies on codec constraints to prevent invalid runtime configs.
- **Study notes:** Frame-size derivation (`2008` payload budget) is core DVD mux compatibility detail.

### `sources/multimedia/ffmpeg/libavcodec/pcm.c`
- **Purpose:** Generic PCM encode/decode implementation for many PCM codec IDs, including planar, floating, μ-law/A-law/VIDC, DAUD, LXF.
- **Important symbols/config:** macro-driven `ENCODE/DECODE` families, init tables mapping codec ID to sample format/size, optional table init for x-law encoders, codec registration macros (`PCM_CODEC*`).
- **Dependencies:** compile-time component config, bytestream helpers, float DSP scaling, tablegen headers.
- **Integration role:** Bulk of FFmpeg PCM codec implementations; centralizes behavior and reduces duplication via macros.
- **Risks:** Macro-heavy control flow is hard to audit; endian-conditional cases and codec-ID switches are large and error-prone.
- **Study notes:** For bug hunts, first locate codec ID in `pcm_decode_init` mapping, then in encode/decode switch arms.

### `sources/multimedia/ffmpeg/libavcodec/pcm_tablegen.c`
- **Purpose:** Build-time generator for hardcoded PCM lookup tables.
- **Important symbols/config:** forces `CONFIG_HARDCODED_TABLES 0`, calls `pcm_*_tableinit`, emits arrays via `WRITE_ARRAY`.
- **Dependencies:** `pcm_tablegen.h`, table printing utility.
- **Integration role:** Produces static table source for builds that prefer hardcoded lookup tables.
- **Risks:** Generator correctness directly affects A-law/μ-law/VIDC encode mappings when hardcoded tables are used.
- **Study notes:** Primarily tooling code; runtime path is in `pcm_tablegen.h`/`pcm.c`.

### `sources/multimedia/ffmpeg/libavcodec/pcm_tablegen.h`
- **Purpose:** Shared x-law conversion logic and table init infrastructure (runtime or hardcoded).
- **Important symbols/config:** `alaw2linear`, `ulaw2linear`, `vidc2linear`, `build_xlaw_table`, conditional static table storage, `CONFIG_HARDCODED_TABLES` split.
- **Dependencies:** component config flags and optional generated `pcm_tables.h`.
- **Integration role:** Provides encode LUTs and decode conversion helpers used by PCM codecs.
- **Risks:** Bit-manipulation correctness is essential; config-guard combinations can hide dead/untested paths.
- **Study notes:** Good reference for G.711/VIDC conversion math used across encoder/decoder paths.

### `sources/multimedia/ffmpeg/libavcodec/pcx.c`
- **Purpose:** PCX image decoder with support for paletted/packed/planar and RGB24 variants.
- **Important symbols/config:** `pcx_rle_decode`, `pcx_palette`, header parsing (dimensions/aspect/planes/bpp), mode-specific pixel unpack logic.
- **Dependencies:** bytestream and get_bits helpers, frame dimension/buffer helpers.
- **Integration role:** Converts `.pcx` compressed or raw scanlines into FFmpeg frames (`PAL8` or `RGB24`) with palette setup.
- **Risks:** Corrupt files can trigger many boundary conditions; relies on strict scanline-size validation and palette position heuristics.
- **Study notes:** 8-bit paletted path expects 769-byte trailer with marker `12`; mismatch handling depends on error-recognition flags.

### `sources/multimedia/ffmpeg/libavcodec/pcxenc.c`
- **Purpose:** PCX image encoder with RLE compression.
- **Important symbols/config:** `pcx_rle_encode`, pixel-format-to-`bpp/nplanes` mapping, 128-byte header emission, optional 256-color palette trailer.
- **Dependencies:** image utility palette helpers, bytestream writers, packet allocation.
- **Integration role:** Emits PCX-compliant packet stream from supported FFmpeg pixel formats.
- **Risks:** Internal RLE helper documents bug for `nplanes != 1 && bpp != 8`; constrained format support and max packet sizing assumptions.
- **Study notes:** Validate multi-plane edge cases carefully if extending format coverage.

### `sources/multimedia/ffmpeg/libavcodec/pdvdec.c`
- **Purpose:** Decoder for PDV (PlayDate Video), monochrome zlib-compressed frames with delta-from-previous support.
- **Important symbols/config:** `PDVContext` (`previous_frame`, `FFZStream`), per-packet `inflateReset` + row-wise inflate, XOR against prior frame for non-key packets, flush clears previous frame.
- **Dependencies:** zlib wrapper (`ff_inflate_*`), `AV_PKT_FLAG_KEY`, frame buffer APIs.
- **Integration role:** Stateful video decoder producing `AV_PIX_FMT_MONOBLACK`; supports inter-frame differencing using cached previous frame.
- **Risks:** Corrupt compressed data or malformed non-key sequence can break decode; safety check uses asymptotic deflate ratio heuristic.
- **Study notes:** Key/non-key semantics are central: non-key frames are decoded deltas via XOR with prior output.


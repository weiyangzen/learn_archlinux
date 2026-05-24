# Research: sources/multimedia/ffmpeg/libavformat/avio_internal.h

Source group: `group-023548-315270273032`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/ffmpeg/libavformat/avio.c`
- **Purpose:** Implements FFmpeg’s URL/protocol-facing unbuffered I/O layer (`URLContext`) and bridges it to buffered `AVIOContext`.
- **Important symbols/config:** `url_find_protocol()`, `ffurl_alloc()/ffurl_open_whitelist()/ffurl_connect()`, `ffio_fdopen()`, `retry_transfer_wrapper()` (EINTR/EAGAIN/retry/timeout handling), protocol whitelist/blacklist AVOptions, `IO_BUFFER_SIZE=32768`.
- **Dependencies:** `url.h` protocol vtable (`url_open/read/write/seek/...`), `libavutil` opts/dict/time/mem, optional `network.h` under `CONFIG_NETWORK`, `avio_internal.h`.
- **Integration role:** Central entry path for `avio_open2()`, `avio_check()`, directory APIs, move/delete/rename helpers, fd handle queries, interrupt callback plumbing.
- **Risks:** Protocol option parsing for `subfile` is fragile; whitelist misconfiguration hard-fails; retry loop behavior depends on `rw_timeout`; network init/close symmetry must hold on all error paths.
- **Study notes:** Track ownership/lifetime transitions `URLContext -> AVIOContext -> close`; read `ffurl_connect()` and `ffio_fdopen()` together to understand policy propagation.

## `sources/multimedia/ffmpeg/libavformat/avio.h`
- **Purpose:** Public API/ABI contract for FFmpeg buffered I/O (`AVIOContext`) and related open/read/write/seek/directory operations.
- **Important symbols/config:** `AVIOContext` layout, `AVIOInterruptCB`, seek flags (`AVSEEK_SIZE`, `AVSEEK_FORCE`), open flags (`AVIO_FLAG_*`), marker types (`AVIODataMarkerType`), directory APIs.
- **Dependencies:** `libavutil` attributes/log/dict; consumed by demuxers/muxers/protocol wrappers.
- **Integration role:** Defines stable surface used by nearly all container code and custom user I/O.
- **Risks:** ABI-sensitive struct fields; direct invocation of function pointers is discouraged; misuse of `protocol_whitelist/blacklist` can silently change behavior.
- **Study notes:** Use this as canonical semantics reference before diving into `aviobuf.c` implementation details.

## `sources/multimedia/ffmpeg/libavformat/avio_internal.h`
- **Purpose:** Internal extensions around `AVIOContext`, especially `FFIOContext` stats/state and non-public helpers.
- **Important symbols/config:** `FFIOContext` fields (`short_seek_threshold`, marker state, byte/seek/writeout stats, `orig_buffer_size`, `maxsize`), `ffiocontext()` cast helper, internal read/rewind/realloc/dynbuf APIs.
- **Dependencies:** `avio.h`, `libavutil/log.h`.
- **Integration role:** Shared internal contract for `aviobuf.c` and other lavf internals needing advanced buffer control.
- **Risks:** Type-punning `AVIOContext*` to `FFIOContext*` assumes allocation by FFmpeg internals; external allocators must not fake this layout.
- **Study notes:** Understand this file before reasoning about seekback/probing behavior in demuxers.

## `sources/multimedia/ffmpeg/libavformat/aviobuf.c`
- **Purpose:** Core buffered I/O engine backing public AVIO reads/writes/seeks, dynamic buffers, checksums, and marker-aware output.
- **Important symbols/config:** `fill_buffer()`, `flush_buffer()`, `avio_seek()` short-seek heuristics, `ffio_ensure_seekback()`, `ffio_rewind_with_probe_data()`, dyn buffer stack (`avio_open_dyn_buf`, `ffio_open_null_buf`), `SHORT_SEEK_THRESHOLD`.
- **Dependencies:** `avio_internal.h`, `libavutil` bprint/crc/opt/mem, codec defs/macros.
- **Integration role:** Runtime data-path for almost every demuxer/muxer packet read/write and metadata text read helpers.
- **Risks:** Seek logic is complex (direct mode, non-seekable, partial backseek); buffer resize/rewind paths are error-prone; checksum pointer maintenance must stay in sync with buffer movement.
- **Study notes:** For debugging I/O bugs, inspect transitions of `pos`, `buf_ptr`, `buf_end`, `eof_reached`, and `error` first.

## `sources/multimedia/ffmpeg/libavformat/avisynth.c`
- **Purpose:** AviSynth/AviSynth+ script demuxer with runtime-loaded C API and frame/audio extraction.
- **Important symbols/config:** `AviSynthLibrary` dynamic symbol table (`dlopen/dlsym`), `AviSynthContext`, frame-property flags (`avisynth_flags` AVOption set), large colorspace-to-`AV_PIX_FMT` mapping, packet readers for video/audio.
- **Dependencies:** `avisynth_c.h`, platform-specific dynamic loader (`w32dlfcn`/`dlfcn`), lavf demux core.
- **Integration role:** Exposes `.avs` scripts as FFmpeg demux input; creates one or two streams depending on script content.
- **Risks:** Runtime API version compatibility and optional symbols; extensive format mapping surface; alternating audio/video packet scheduling can desync if counters are mishandled.
- **Study notes:** Validate version gating around frame properties (`>=9`) and old fallback field-order logic when investigating metadata mismatches.

## `sources/multimedia/ffmpeg/libavformat/avlanguage.c`
- **Purpose:** Converts language tags across ISO 639-2 bibliographic/terminologic and ISO 639-1 via static lookup tables.
- **Important symbols/config:** `LangEntry {str,next_equivalent}`, `lang_table_*` partitioning by codespace, `ff_convert_lang_to()` with `bsearch` and chain traversal.
- **Dependencies:** `avlanguage.h`, `libavutil/macros.h`, libc `bsearch/strcmp`.
- **Integration role:** Utility for metadata normalization in container mux/demux paths.
- **Risks:** Table correctness is critical; wrong `next_equivalent` links can mis-map or loop conceptually (though bounded by codespace iterations).
- **Study notes:** Fallback behavior for target TERM -> BIBL is explicit; deprecated 2-char aliases are included in table.

## `sources/multimedia/ffmpeg/libavformat/avlanguage.h`
- **Purpose:** Public declaration for language code conversion and `AVLangCodespace` enum.
- **Important symbols/config:** `enum AVLangCodespace`, `ff_convert_lang_to()`.
- **Dependencies:** Used by lavf internals needing language-code conversion.
- **Integration role:** Thin API boundary over `avlanguage.c`.
- **Risks:** Caller must handle NULL for invalid/unknown input.
- **Study notes:** Source codespace is guessed, not explicitly specified by caller.

## `sources/multimedia/ffmpeg/libavformat/avr.c`
- **Purpose:** Demuxer for AVR (Audio Visual Research) audio files.
- **Important symbols/config:** `avr_probe()`, `avr_read_header()`, channel/sign/bps parsing, `ff_get_pcm_codec_id()`, `ff_pcm_read_packet/seek`.
- **Dependencies:** PCM helpers (`pcm.h`), lavf demux framework, intreadwrite macros.
- **Integration role:** Creates single audio stream and hands packet reading/seeking to generic PCM routines.
- **Risks:** Limited channel encoding handling (`0`, `0xFFFF`, else unsupported); strict header assumptions may reject variants.
- **Study notes:** Good example of thin demuxer delegating data path to shared PCM infrastructure.

## `sources/multimedia/ffmpeg/libavformat/avs.c`
- **Purpose:** Demuxer for Argonaut Creature Shock AVS container (not AviSynth scripts).
- **Important symbols/config:** `AvsFormat` state with pending frame/audio sizes, block parser (`AVS_VIDEO/AUDIO/PALETTE/...`), VOC audio sub-demux via `VocDecContext`.
- **Dependencies:** `voc.h`, `avio_internal.h`, lavf demux core.
- **Integration role:** Interleaves legacy video packets (with optional palette prepended) and VOC-derived audio packets.
- **Risks:** Stateful parsing of frame/audio residues; malformed block sizes can desync; lazy stream creation requires careful first-packet handling.
- **Study notes:** Distinguish from `avisynth.c`; probe intentionally outranks extension to avoid confusion.

## `sources/multimedia/ffmpeg/libavformat/avs2dec.c`
- **Purpose:** Raw AVS2 elementary video stream probe/demux wrapper.
- **Important symbols/config:** Start-code macros (`AVS2_IS*`), `avs2_probe()` sequence/profile/picture heuristics, `FF_DEF_RAWVIDEO_DEMUXER`.
- **Dependencies:** `rawdec.h`, `libavcodec/startcode.h`, `intreadwrite`.
- **Integration role:** Detection + raw packet pass-through for AVS2.
- **Risks:** Probe heuristic sensitivity; false negatives if streams are truncated/nonstandard.
- **Study notes:** Requires valid sequence header/profile and picture presence; returns score slightly above CAVS ambiguity.

## `sources/multimedia/ffmpeg/libavformat/avs3dec.c`
- **Purpose:** Raw AVS3 elementary video demuxer probe.
- **Important symbols/config:** Uses `AVS3_*` start-code constants/macros, checks profile byte and slice/startcode ordering, extension preference for `.avs3`.
- **Dependencies:** `libavcodec/avs3.h`, startcode scanner, raw demux macro.
- **Integration role:** Gatekeeper probe for AVS3 raw streams before handing to generic rawvideo demux behavior.
- **Risks:** Probe depends on extension for max confidence; unusual bytestream ordering rejected.
- **Study notes:** Watch the `slice_pos` monotonicity guard when debugging custom encoders.

## `sources/multimedia/ffmpeg/libavformat/bethsoftvid.c`
- **Purpose:** Demuxer for Bethesda `.vid` (Bethsoft VID) with mixed block types.
- **Important symbols/config:** `BVID_DemuxContext`, block switch (`PALETTE_BLOCK`, audio/video frame types, EOF), `read_frame()` RLE/plain decode packetizer and palette side data injection.
- **Dependencies:** `libavcodec/bethsoftvideo.h`, `avio_internal.h`, image-size validation.
- **Integration role:** On-demand stream creation; emits video packets in codec-specific bytestream form and PCM-U8 mono audio.
- **Risks:** RLE decode accounting (`bytes_copied`) must match frame pixels; malformed frame data can overflow logic or force invaliddata.
- **Study notes:** Video packet contains container framing bytes expected by decoder; palette changes travel via packet side data.

## `sources/multimedia/ffmpeg/libavformat/bfi.c`
- **Purpose:** Demuxer for Brute Force & Ignorance (`.bfi`) container with alternating audio/video chunks.
- **Important symbols/config:** `BFIContext` (`avflag`, frame counters), header parsing with embedded palette extradata, chunk search for `"SAVI"`.
- **Dependencies:** lavf demux core, `intreadwrite`, channel-layout utilities.
- **Integration role:** Emits mono PCM-U8 audio and pal8 BFI video packets, toggling stream output per chunk.
- **Risks:** Offset validation is present but parsing still fragile to malformed chunk structures; `pkt->stream_index = avflag` depends on strict alternation assumptions.
- **Study notes:** Good candidate for fuzzing because it scans bytewise for chunk signature and trusts several size fields.

## `sources/multimedia/ffmpeg/libavformat/bink.c`
- **Purpose:** Full Bink container demuxer (video + multiple audio tracks, including SMUSH-wrapped cases).
- **Important symbols/config:** `BinkDemuxContext`, probe for `BIK*/KB2*`, header parsing incl. frame index table, per-frame interleaving logic in `read_packet()`, `BINK_AUD_*` flags.
- **Dependencies:** lavf indexing (`av_add_index_entry`, `ffstream`), channel layout utilities, `intreadwrite`.
- **Integration role:** Produces indexed video stream plus per-track Bink audio; supports seeking reset.
- **Risks:** Heavy reliance on index table correctness; many header sanity checks but malformed files can still stress packet-size arithmetic.
- **Study notes:** Audio PTS increments from decompressed-sample count stored in packet payload, not packet byte size.

## `sources/multimedia/ffmpeg/libavformat/binka.c`
- **Purpose:** Demuxer for standalone Bink audio files (`1FCB`).
- **Important symbols/config:** `binka_probe()`, header parsing to stream params, entry table skip, packet rebuild with 4-byte size prefix.
- **Dependencies:** lavf demux core, `intreadwrite`.
- **Integration role:** Emits raw Bink audio packets for decoder consumption.
- **Risks:** Minimal validation of packet payload reads (`avio_read` return ignored beyond allocation path); malformed sizes can still cause decode-side failures.
- **Study notes:** Packet duration is derived via `av_get_audio_frame_duration2()` each packet.

## `sources/multimedia/ffmpeg/libavformat/bintext.c`
- **Purpose:** Multi-format text-art demuxers (`bin`, `xbin`, `adf`, `idf`) that map files to video frames with optional font/palette metadata.
- **Important symbols/config:** `BinDemuxContext` options (`linespeed`, `video_size`, `framerate`), per-format probes/headers, SAUCE/NEXT metadata handling, single `read_packet()` logic.
- **Dependencies:** `libavcodec/bintext.h`, SAUCE parser (`sauce.h`), `avio_internal.h`, AVOptions parsing.
- **Integration role:** Converts ANSI/art text files into codec packets with synthetic timing and embedded font/palette extradata.
- **Risks:** Width/height inference from file size can mis-detect; some branches require seekable input; metadata tail parsing depends on strict trailer layout.
- **Study notes:** `chars_per_frame` is transformed from bytes/sec into per-frame chunking at init, affecting playback pacing.

## `sources/multimedia/ffmpeg/libavformat/bit.c`
- **Purpose:** G.729 BIT file demuxer and muxer (bitstream represented as 16-bit bit-symbol words).
- **Important symbols/config:** `SYNC_WORD`, `BIT_0/BIT_1`, demux probe/header/packet bit-unpack, mux init/write bit-pack via `GetBitContext/PutBitContext`.
- **Dependencies:** `avio_internal.h`, `libavcodec/get_bits.h` and `put_bits.h`, lavf mux/demux framework.
- **Integration role:** Niche interop format for G.729 framed data.
- **Risks:** Strict fixed-size packet expectation (`10` bytes for mux path); weak tolerance for partial corruption (sync/length checks hard-fail).
- **Study notes:** Demux outputs duration `1` in 1/100 timebase; encoded symbolic bit representation is container-specific, not codec-native bytes.

## `sources/multimedia/ffmpeg/libavformat/bluray.c`
- **Purpose:** `bluray:` URLProtocol adapter over `libbluray` for reading BD playlists/titles as byte streams.
- **Important symbols/config:** `BlurayContext` options (`playlist`, `angle`, `chapter`), `check_disc_info()` (AACS/BD+ checks), `bluray_open/read/seek/close`.
- **Dependencies:** external `libbluray`, lavf URL protocol interface, `libavutil/opt`.
- **Integration role:** Protocol-level source that other demuxers can open through AVIO as regular input.
- **Risks:** External decryption/library availability; playlist auto-selection chooses longest relevant title, which may not match user intent.
- **Study notes:** `MIN_PLAYLIST_LENGTH=180s` filters titles; failed AACS/BD+ handling surfaces explicit user-facing errors.

## `sources/multimedia/ffmpeg/libavformat/bmv.c`
- **Purpose:** Demuxer for Discworld II BMV, interleaving custom video chunks and embedded audio chunks.
- **Important symbols/config:** `BMVContext` buffered packet reuse, type flags (`BMV_AUDIO`, `BMV_INTRA/...`), fixed stream params (video 640x429 pal8, audio stereo 22050).
- **Dependencies:** `avio_internal.h`, lavf demux API.
- **Integration role:** Emits decoder-ready packet payloads for `AV_CODEC_ID_BMV_VIDEO` and `AV_CODEC_ID_BMV_AUDIO`.
- **Risks:** Audio size derivation from payload header (`packet[1] * 65 + 1`) is format-specific and brittle; realloc each chunk may be stress point.
- **Study notes:** `get_next` toggles whether a loaded mixed chunk yields audio first then video.

## `sources/multimedia/ffmpeg/libavformat/boadec.c`
- **Purpose:** Demuxer for Black Ops Audio (`boa`) container carrying ADPCM MS blocks.
- **Important symbols/config:** Probe validates multiple header offsets/constants; header sets `data_offset`, sample rate/channels, and computes `block_align * channels`.
- **Dependencies:** lavf demux core, `libavcodec/internal.h` for sane channel limits.
- **Integration role:** Single-stream demuxer that reads fixed-size ADPCM blocks from declared data offset.
- **Risks:** Limited format flexibility; malformed `block_align`/channel fields can overflow without sanity checks (some checks are present).
- **Study notes:** `ffformatcontext(s)->data_offset` is stored but main path just seeks once and performs block reads.

## `sources/multimedia/ffmpeg/libavformat/bonk.c`
- **Purpose:** Raw Bonk audio demuxer with optional leading ID3v2 handling and BONK signature scan.
- **Important symbols/config:** `bonk_probe()`, header scanner handling `' ID3'` blocks, 17-byte codec extradata parse, `FFRawDemuxerContext` usage.
- **Dependencies:** `id3v2.h`, `rawdec.h`, `avio_internal.h`, lavf raw packet reader (`ff_raw_read_partial_packet`).
- **Integration role:** Lightweight wrapper that establishes stream metadata then delegates packet reads to generic raw path.
- **Risks:** Header scan loop is permissive and may fail on odd padding/layouts; channel count 0 hard-fails; timestamping disabled flags limit seeking/analysis.
- **Study notes:** Duration is inferred from extradata fields (`samples/channels`), so malformed extradata directly impacts timeline.


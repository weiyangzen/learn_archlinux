# Research: sources/multimedia/ffmpeg/libavformat/aqtitledec.c

Source group: `group-023545-c4b136a37521`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/ffmpeg/libavformat/ape.c`
- **Purpose:** Monkey’s Audio (APE) demuxer: probes, parses headers/seek tables, emits audio packets, and supports seeking.
- **Important symbols/config:** `APE_MIN_VERSION`/`APE_MAX_VERSION` (3800–3990), `APEContext`, `APEFrame`, legacy `MAC_FORMAT_FLAG_*`, `APE_EXTRADATA_SIZE`.
- **Dependencies:** Core lavf I/O/index APIs (`AVIOContext`, `avformat_new_stream`, `av_add_index_entry`), plus `ff_ape_parse_tag`.
- **Integration role:** Registers `ff_ape_demuxer`; prepares `AV_CODEC_ID_APE` stream params and per-frame packet preamble (`nblocks`, `skip`).
- **Risks:** Complex version-conditional parsing; seektable/bittable truncation handling; integer bounds on frame sizes; last-frame size guessed from file length can be imperfect.
- **Study notes:** Focus on frame table construction (`firstframe`, alignment/`skip`, old `<3810` bittable path) and how `pts`/index entries are derived.

## `sources/multimedia/ffmpeg/libavformat/apetag.c`
- **Purpose:** Read/write APE tags, including text metadata and binary fields (attachments/cover art).
- **Important symbols/config:** `APE_TAG_FLAG_*`, `ape_tag_read_field`, `ff_ape_parse_tag`, `ff_ape_write_tag`.
- **Dependencies:** Dict APIs, attachment helpers (`ff_add_attached_pic`, `ff_guess_image2_codec`), extradata read helpers.
- **Integration role:** Called by demuxers/muxers (e.g., APE demuxer) to expose tags and embedded assets.
- **Risks:** Tag size/field count abuse mitigated by caps; malformed keys rejected; binary payload parsing can fail mid-field.
- **Study notes:** Footer-first discovery model (`APETAGEX` at EOF), tag start offset return value, and ASCII-only key enforcement on write.

## `sources/multimedia/ffmpeg/libavformat/apetag.h`
- **Purpose:** Public interface/constants for APE tag handling.
- **Important symbols/config:** `APE_TAG_PREAMBLE`, `APE_TAG_VERSION`, footer/header byte sizes, `ff_ape_parse_tag`, `ff_ape_write_tag`.
- **Dependencies:** `AVFormatContext` via `avformat.h`.
- **Integration role:** Shared contract between APE tag parser/writer users in lavf.
- **Risks:** Small API surface; correctness relies on callers preserving seek state and stream context.
- **Study notes:** Use as spec anchor for tag framing sizes and version value (`2000`).

## `sources/multimedia/ffmpeg/libavformat/apm.c`
- **Purpose:** Demuxer and muxer for Ubisoft Rayman 2 APM audio (ADPCM IMA APM).
- **Important symbols/config:** `APM_FILE_HEADER_SIZE`, `APM_FILE_EXTRADATA_SIZE` (80), `APM_EXTRADATA_SIZE` (28), `APM_TAG_*`, `APMState`/`APMExtraData`.
- **Dependencies:** lavf demux/mux/raw write path, channel layout helpers, internal I/O helpers.
- **Integration role:** Registers `ff_apm_demuxer` and `ff_apm_muxer` under `CONFIG_APM_*`.
- **Risks:** Strict header assumptions; rejects `has_saved` samples (`AVERROR_PATCHWELCOME`); requires seekable output for mux trailer patch-up.
- **Study notes:** Extradata is manually interpreted/copied rather than generic WAV header parsing; trailer seeks back to fix file/data sizes.

## `sources/multimedia/ffmpeg/libavformat/apngdec.c`
- **Purpose:** APNG demuxer that validates APNG structure and outputs per-frame packets with timing/loop semantics.
- **Important symbols/config:** `APNGDemuxContext` options (`ignore_loop`, `max_fps`, `default_fps`), `decode_fctl_chunk`, `append_extradata`.
- **Dependencies:** PNG/APNG constants (`PNGSIG`, `APNG_FCTL_CHUNK_SIZE`), seekback utilities, packet append helpers.
- **Integration role:** Registers `ff_apng_demuxer`; stores pre-frame chunks in stream extradata and packetizes `fcTL`+data chunk groups.
- **Risks:** Looping requires seekability; nonstandard chunk order/invalid frame geometry rejected; unsupported in-stream chunk patterns return patch-welcome.
- **Study notes:** Keyframe determination depends on `dispose_op`/`blend_op`; duration comes from fcTL delay with optional FPS clamping.

## `sources/multimedia/ffmpeg/libavformat/apngenc.c`
- **Purpose:** APNG muxer that assembles PNG/APNG chunks and handles frame timing normalization.
- **Important symbols/config:** `APNGMuxContext` (`plays`, `final_delay`, `acTL_offset`, delayed `prev_packet` flush), `apng_find_chunk`, `apng_write_chunk`.
- **Dependencies:** CRC utilities, packet side-data for updated extradata, PNG/APNG chunk constants.
- **Integration role:** Registers `ff_apng_muxer`; writes PNG signature, headers/chunks, and final `IEND`.
- **Risks:** Stateful delayed write (off-by-one timing bugs if altered); high-precision frame timing may be reduced to 16-bit rationals; acTL rewrite requires seekable output.
- **Study notes:** Understand `flush_packet()` path split: single-frame fallback to plain PNG vs multi-frame APNG with synthesized/rewritten `acTL`/`fcTL`.

## `sources/multimedia/ffmpeg/libavformat/aptxdec.c`
- **Purpose:** Raw aptX / aptX HD demuxers with fixed packetization.
- **Important symbols/config:** Block/packet sizes (`APTX_*`, `APTX_HD_*`), `sample_rate` AVOption, shared `aptx_read_header_common`.
- **Dependencies:** Basic lavf demux APIs and option class wiring.
- **Integration role:** Registers `ff_aptx_demuxer` and `ff_aptx_hd_demuxer`.
- **Risks:** No format probe; relies on extension/manual format selection; timing metadata minimal.
- **Study notes:** Packet validity is mostly “multiple of block size”; stream params are hardcoded (stereo, planar S32 output format descriptor).

## `sources/multimedia/ffmpeg/libavformat/apv.c`
- **Purpose:** APV ISOBMFF helper logic: build/serialize `apvC` decoder configuration from APV packet bitstream content.
- **Important symbols/config:** `APVDecoderConfigurationRecord` and nested entry/frame structs; `ff_isom_init_apvc`, `ff_isom_parse_apvc`, `ff_isom_write_apvc`, `ff_isom_close_apvc`.
- **Dependencies:** CBS (`ff_lavf_cbs_*`), APV raw syntax types (`cbs_apv.h`), packet buffer parsing.
- **Integration role:** Shared utility for muxers needing APV sample-entry metadata.
- **Risks:** Dynamic table growth and dedup logic must stay consistent; rejects invalid/odd bit-depth patterns; partial PBU coverage by explicit allowed unit types.
- **Study notes:** Central behavior is per-PBU-type aggregation of distinct frame-info tuples; defaults `capture_time_distance_ignored=1`.

## `sources/multimedia/ffmpeg/libavformat/apv.h`
- **Purpose:** Public API for APV configuration-record lifecycle and writing.
- **Important symbols/config:** Opaque `APVDecoderConfigurationRecord`, init/parse/close/write function prototypes.
- **Dependencies:** `AVIOContext`, `AVPacket`.
- **Integration role:** Lets container muxers call APV helper code without exposing internal structs in headers.
- **Risks:** Caller must maintain lifecycle discipline (init/parse/close).
- **Study notes:** `ff_isom_write_apvc` is write-only serializer; parse state is accumulated via repeated packet parsing.

## `sources/multimedia/ffmpeg/libavformat/apvdec.c`
- **Purpose:** Raw APV demuxer for AU-framed bitstreams.
- **Important symbols/config:** `APVDemuxerContext` option `framerate`; `apv_probe`, `apv_extract_header_info`, `apv_read_packet`.
- **Dependencies:** APV codec constants (`APV_SIGNATURE`, PBU types), bytestream helpers, generic demux plumbing.
- **Integration role:** Registers `ff_apv_demuxer`; outputs APV packets with synthetic timing from configured frame rate.
- **Risks:** Strict header validation may reject edge-case valid streams; timestamps are container-synthesized (`AVFMT_NOTIMESTAMPS`).
- **Study notes:** Probe/read both enforce AU size and signature sanity; parser is requested at stream level (`AVSTREAM_PARSE_HEADERS`).

## `sources/multimedia/ffmpeg/libavformat/apvenc.c`
- **Purpose:** Minimal APV raw muxer.
- **Important symbols/config:** `apv_write_packet` writes big-endian size prefix then payload.
- **Dependencies:** Basic lavf mux interface.
- **Integration role:** Registers `ff_apv_muxer`.
- **Risks:** No additional validation of packet content; assumes input packets already form valid APV AUs.
- **Study notes:** Symmetric with `apvdec` packet format expectation (`[u32 size][AU bytes]`).

## `sources/multimedia/ffmpeg/libavformat/aqtitledec.c`
- **Purpose:** AQTitle subtitle demuxer that parses frame-based cue markers and builds a subtitle packet queue.
- **Important symbols/config:** `AQTitleContext`, `subfps` option (`frame_rate`), `ff_subtitles_queue_*` helpers.
- **Dependencies:** Subtitle queue framework, generic text-line reading.
- **Integration role:** Registers `ff_aqtitle_demuxer` with seek support via subtitle queue indexing.
- **Risks:** Format is permissive text parsing; malformed timing markers can produce odd durations.
- **Study notes:** Cue start lines are `-->> <frame>`; multi-line subtitle text is concatenated with `\n`, duration resolved when next cue marker is seen.

## `sources/multimedia/ffmpeg/libavformat/argo_asf.c`
- **Purpose:** Argonaut Games ASF parser utilities plus demuxer/muxer for ADPCM_ARGO audio files.
- **Important symbols/config:** `ArgoASFFileHeader`/`ArgoASFChunkHeader` parsing/validation helpers; known version handling (1.1/1.2/2.1); muxer options (`version_major`, `version_minor`, `name`).
- **Dependencies:** Shared header `argo_asf.h`, channel layout helpers, raw packet writer for mux path.
- **Integration role:** Common fill-stream routine reused by BRP demuxer BASF handling and standalone ASF demux/mux registration.
- **Risks:** Strong assumptions (`num_chunks==1` in standalone demux); nonstandard flags and non-16-bit variants are unsupported (`PATCHWELCOME`).
- **Study notes:** Notable compatibility quirk: v1.1 marked 44100 but decoded as 22050 in demux fill logic.

## `sources/multimedia/ffmpeg/libavformat/argo_asf.h`
- **Purpose:** Type/constants contract for Argonaut ASF handling.
- **Important symbols/config:** `ASF_TAG`, header sizes, `ASF_SAMPLE_COUNT`, stream flag bits (`ASF_CF_*`), parse/fill function declarations.
- **Dependencies:** `avformat.h`, lavu macros.
- **Integration role:** Shared by `argo_asf.c` and `argo_brp.c`.
- **Risks:** `ASF_CF_ALWAYS0` is a mask with inverse bits; consumers must apply carefully.
- **Study notes:** `ASF_NAME_SIZE` fixed at 8 bytes, reflected in mux metadata truncation logic.

## `sources/multimedia/ffmpeg/libavformat/argo_brp.c`
- **Purpose:** Demuxer for Argonaut BRP container with multiplexed BVID video, BASF audio, and MASK data streams.
- **Important symbols/config:** BRP header/block/stream structs, codec IDs (`BVID`/`BASF`/`MASK`), BASF lookahead (`BRP_BASF_LOOKAHEAD`).
- **Dependencies:** Reuses Argonaut ASF helpers for BASF validation/stream setup.
- **Integration role:** Registers `ff_argo_brp_demuxer`; maps per-block payloads to FFmpeg streams with ms-based timestamps.
- **Risks:** Limited unsupported handling (>32 streams, multiple BASF streams); BASF consistency checks can hard-fail on variant files.
- **Study notes:** Special-case version bump hack for certain Alien Odyssey assets where BASF isn’t first block.

## `sources/multimedia/ffmpeg/libavformat/argo_cvg.c`
- **Purpose:** Demux/mux for Argonaut CVG (PSX ADPCM wrapper with size/flags/checksum).
- **Important symbols/config:** Header fields (`size`, `loop`, `reverb`), block geometry (`0x10` align, 28 samples/block), override table for known files with non-22050 rates.
- **Dependencies:** lavf I/O/metadata/options, ADPCM_PSX codec parameters.
- **Integration role:** Registers `ff_argo_cvg_demuxer` and `ff_argo_cvg_muxer`.
- **Risks:** Probe confidence is low (extension-driven); mux checksum/size fixups require seekable output; non-default sample rate normally rejected unless override flag used.
- **Study notes:** Demux exports loop/reverb/checksum as metadata; mux computes checksum as byte-sum plus size-byte contribution.

## `sources/multimedia/ffmpeg/libavformat/asf.c`
- **Purpose:** ASF shared metadata and byte-array handling utilities.
- **Important symbols/config:** `ff_asf_metadata_conv` mapping table; `ff_asf_handle_byte_array`; internal picture parser (`asf_read_picture`) and ID3 passthrough parser.
- **Dependencies:** ID3v2 parsing utilities and attachment APIs.
- **Integration role:** Used by ASF demuxer when reading metadata objects.
- **Risks:** Picture parsing depends on consistent MIME/length fields; unknown MIME types are skipped.
- **Study notes:** `WM/Picture` and `ID3` are special-cased; metadata keys are normalized through conversion table.

## `sources/multimedia/ffmpeg/libavformat/asf.h`
- **Purpose:** ASF core type and constant definitions shared across ASF modules.
- **Important symbols/config:** `ASFDataType`, `ASFMainHeader`, `ASFIndex`, extern GUID declarations, packet/PPI/payload bitfield masks, `ff_asf_handle_byte_array` prototype.
- **Dependencies:** `riff.h` GUID type, metadata utilities.
- **Integration role:** Central protocol/header contract for ASF parsing and mux/demux helpers.
- **Risks:** Heavy bitmask surface; parser bugs often come from misinterpreting size-selector bits.
- **Study notes:** Packet structure comments are useful orientation for `asfdec_f.c` parsing logic.

## `sources/multimedia/ffmpeg/libavformat/asf_tags.c`
- **Purpose:** Static definitions of known ASF GUID constants.
- **Important symbols/config:** Dozens of `ff_asf_*` GUID values for top-level objects, stream types, metadata objects, DRM-related objects.
- **Dependencies:** `asf.h` declarations.
- **Integration role:** Runtime GUID matching table for ASF header/object parsing.
- **Risks:** Low algorithmic risk; correctness is value fidelity.
- **Study notes:** Any GUID mismatch in parsing should first be cross-checked against this file.

## `sources/multimedia/ffmpeg/libavformat/asfcrypt.c`
- **Purpose:** ASF payload decryption routine for DRM-related content handling.
- **Important symbols/config:** `ff_asfcrypt_dec`, internal MultiSwap math (`inverse`, `multiswap_*`), DES+RC4 key schedule flow.
- **Dependencies:** lavu crypto helpers (`des`, `rc4`), endian helpers.
- **Integration role:** Called from ASF packet parser when a 20-byte key is provided.
- **Risks:** Crypto/state code is brittle; malformed lengths or allocation failures degrade behavior; no authenticity checks.
- **Study notes:** Decrypt path differs for `len < 16` (simple XOR) vs full DES/RC4/MultiSwap transform for larger payloads.

## `sources/multimedia/ffmpeg/libavformat/asfcrypt.h`
- **Purpose:** Header for ASF decryption API.
- **Important symbols/config:** `ff_asfcrypt_dec(const uint8_t key[20], uint8_t *data, int len)`.
- **Dependencies:** standard integer types.
- **Integration role:** Imported by ASF demux implementation.
- **Risks:** Small API; caller must supply exact key length semantics.
- **Study notes:** Pair with `asfcrypt.c` to understand expected key material layout (20 bytes).

## `sources/multimedia/ffmpeg/libavformat/asfdec_f.c`
- **Purpose:** Full ASF demuxer implementation: object graph parsing, metadata extraction, packet reassembly/descrambling/decryption, seeking/indexing.
- **Important symbols/config:** `ASFContext`, `ASFStream`, `ASFPayload`; options `no_resync_search`, `export_xmp`; core routines `asf_get_packet`, `asf_read_frame_header`, `asf_parse_packet`, `asf_read_seek`.
- **Dependencies:** ASF GUID/constants (`asf.h`, `asf_tags.c`), optional decrypt (`asfcrypt`), language conversion, WAV header parsing, metadata helpers.
- **Integration role:** Registers `ff_asf_demuxer`; main consumer of ASF shared definitions and metadata/byte-array handlers.
- **Risks:** Very high complexity and many edge-case branches (fragmented payloads, ECC resync, descrambling, DRM, malformed size fields); seek/index behavior depends on packet alignment and optional simple index presence.
- **Study notes:** Best study path is: header object loop -> stream property parsing -> packet loading (`asf_get_packet`) -> per-fragment assembly (`asf_parse_packet`) -> seek/index fallback strategy.


# Research: sources/multimedia/ffmpeg/libavcodec/mjpegenc_huffman.h

Source group: `group-023355-3ca36bcd03e2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/ffmpeg/libavcodec/mjpeg_parser.c`
- **Purpose:** Packet parser that finds MJPEG/JPEGLS frame boundaries in raw byte streams for decoder-ready frame chunks.
- **Important symbols/config:** `MJPEGParserContext` (`ParseContext pc`, `size`), `find_frame_end()`, `jpeg_parse()`, `PARSER_FLAG_COMPLETE_FRAMES`, parser registration `ff_mjpeg_parser`.
- **Dependencies:** `parser.h`, `parser_internal.h`, `ff_combine_frame()`, `FFMIN`, parser state machine fields (`frame_start_found`, `state`).
- **Integration role:** Sits before decode; tolerates segmented input and tracks marker-based starts/ends while skipping declared marker payload sizes.
- **Risks:** Marker heuristics may mis-detect on malformed streams; length-derived skipping (`m->size`) depends on sane marker lengths; frame split logic is stateful across calls.
- **Study notes:** Trace transitions around `FFD8` (SOI) and `FFD9` handling, plus EOF behavior (`buf_size == 0`) to understand flush semantics.

## `sources/multimedia/ffmpeg/libavcodec/mjpegbdec.c`
- **Purpose:** Decoder front-end for Apple MJPEG-B / Media100 wrapper format; maps offset table fields to core MJPEG marker decoders.
- **Important symbols/config:** `read_offs()`, `mjpegb_decode_frame()`, offsets (`dqt_offs`, `dht_offs`, `sof_offs`, `sos_offs`, `sod_offs`, `second_field_offs`), codec defs `ff_mjpegb_decoder`, `ff_media100_decoder` (`.bsfs = "media100_to_mjpegb"`).
- **Dependencies:** `MJpegDecodeContext` and helpers from `mjpegdec.c` (`ff_mjpeg_decode_dqt/dht/sof/sos`), `bytestream2`, `GetBitContext`.
- **Integration role:** Parses container-like field header, selectively feeds marker segments into shared MJPEG decoder core, handles interlaced two-field sequencing.
- **Risks:** Offset validation is defensive but permissive (`0` fallback); malformed field sizes/offsets can lead to partial decode; interlaced field toggling is format-specific and brittle.
- **Study notes:** Compare this path with generic marker scan path in `mjpegdec.c` to see how wrapped MJPEG avoids full marker search.

## `sources/multimedia/ffmpeg/libavcodec/mjpegdec.c`
- **Purpose:** Main MJPEG family decoder engine (baseline/progressive/lossless/JPEG-LS variants, plus format quirks like THP, MJPEGB, SMVJPEG).
- **Important symbols/config:** Init/teardown (`ff_mjpeg_decode_init/end`), segment decoders (`ff_mjpeg_decode_dqt/dht/sof/sos`), scan decoders (`mjpeg_decode_scan`, progressive AC/DC/refinement paths, lossless RGB/YUV paths), marker parser loop (`ff_mjpeg_decode_frame_from_buf`), marker utilities (`ff_mjpeg_find_marker`, `ff_mjpeg_unescape_sos`), codec defs (`ff_mjpeg_decoder`, `ff_thp_decoder`, `ff_smvjpeg_decoder`).
- **Dependencies:** Extensive `libavcodec`/`libavutil` infra: bitstream/bytestream, VLC, IDCT, block DSP, hwaccel hooks, EXIF/ICC handling, pixel format negotiation.
- **Integration role:** Central decode state machine from markers to frame allocation/output, including metadata side data attachment and special-case postprocessing (upscale/flip/adobe transforms).
- **Risks:** Very high complexity and many legacy quirks; many conditional paths (`lossless`, `progressive`, `ls`, interlaced, hwaccel) raise regression risk; malformed marker/length handling and restart logic are frequent fuzzing targets.
- **Study notes:** Best entry points are `ff_mjpeg_decode_frame_from_buf()` and `ff_mjpeg_decode_sof()`; then follow one path at a time (baseline DCT, progressive, lossless) to reduce cognitive load.

## `sources/multimedia/ffmpeg/libavcodec/mjpegdec.h`
- **Purpose:** Shared decoder context/API contract for MJPEG decode implementation.
- **Important symbols/config:** `MJpegDecodeContext` (quant/VLC tables, scan params, component geometry, metadata caches, hwaccel state), restart helpers `ff_mjpeg_should_restart()` / `ff_mjpeg_handle_restart()`, exported decode functions.
- **Dependencies:** `AVCodecContext`, `AVFrame`, `GetBitContext`, `GetByteContext`, DSP contexts, EXIF/stereo3d/pixdesc types.
- **Integration role:** Defines persistent per-decoder mutable state used across marker parsing and scan decode calls.
- **Risks:** Large mutable struct increases coupling; subtle invariants (component counts, restart counters, interlace flags) are easy to break.
- **Study notes:** Map fields by lifecycle bucket: stream-global, frame-level, scan-level, metadata/hwaccel; this clarifies which functions may legally mutate each field.

## `sources/multimedia/ffmpeg/libavcodec/mjpegdec_common.c`
- **Purpose:** Shared Huffman VLC construction for MJPEG decoding.
- **Important symbols/config:** `build_huffman_codes()`, `ff_mjpeg_build_vlc()`, AC zero-symbol remap (`16 * 256` special handling).
- **Dependencies:** `VLC` API (`ff_vlc_init_from_lengths`), assertions, `mjpegdec.h`.
- **Integration role:** Used by default-table init and DHT parsing to build fast VLC decode tables.
- **Risks:** Wrong code-length accounting or symbol remap would corrupt all entropy decode paths.
- **Study notes:** Verify consistency against encoder-side table generation (`ff_mjpeg_build_huffman_codes` in `mjpegenc_common.c`).

## `sources/multimedia/ffmpeg/libavcodec/mjpegenc.c`
- **Purpose:** MJPEG/AMV encoder implementation, including optional optimal Huffman-table generation.
- **Important symbols/config:** `MJPEGEncContext`, `MJpegHuffmanCode` buffer model, `mjpeg_encode_init/close`, block encode paths (`encode_block`, `record_block`, `mjpeg_encode_mb`, `mjpeg_record_mb`), optimal-table pipeline (`mjpeg_build_optimal_huffman`, `mjpeg_encode_picture_frame`), options (`huffman`, `force_duplicated_matrix`), codec defs (`ff_mjpeg_encoder`, `ff_amv_encoder`).
- **Dependencies:** MPV encoder framework (`mpegvideo*`), shared MJPEG header/stuffing helpers, Huffman builder module, pixel-format checks.
- **Integration role:** Bridges generic MPV macroblock pipeline to JPEG bitstream emission; swaps between direct emission and buffered optimal-Huffman second pass.
- **Risks:** Optimal mode needs large per-frame buffer sizing (`alloc_huffman`); threading constraints disable optimal mode with slice threading; bitstream escaping/reallocation correctness is critical.
- **Study notes:** Follow init decision tree around `HUFFMAN_TABLE_OPTIMAL` and how `encode_mb` function pointer is switched.

## `sources/multimedia/ffmpeg/libavcodec/mjpegenc.h`
- **Purpose:** Public/private encoder context definitions and small helpers for MJPEG encoder.
- **Important symbols/config:** `MJpegContext` (default/optimal Huffman tables, VLC length caches, buffered symbol list), `HuffmanTableOption`, `put_marker()`, `ff_mjpeg_encode_stuffing()`.
- **Dependencies:** `put_bits.h`, `mjpeg.h`.
- **Integration role:** Shared state contract between encoder core and common header-writing/stuffing logic.
- **Risks:** `huff_buffer` ownership/capacity must match frame complexity; option defaults influence standard compliance/size trade-offs.
- **Study notes:** Treat this as the encoder “state schema” parallel to `MJpegDecodeContext`.

## `sources/multimedia/ffmpeg/libavcodec/mjpegenc_common.c`
- **Purpose:** Shared JPEG bitstream construction utilities for MJPEG/LJPEG/AMV encode paths.
- **Important symbols/config:** Marker/table writers (`put_huffman_table`, `jpeg_table_header`), metadata emitters (`jpeg_put_comments`, ICC chunking), frame header/trailer (`ff_mjpeg_encode_picture_header`, `ff_mjpeg_encode_picture_trailer`), byte-stuffing (`ff_mjpeg_escape_FF`), Huffman code builder (`ff_mjpeg_build_huffman_codes`), compliance check (`ff_mjpeg_encode_check_pix_fmt`).
- **Dependencies:** `PutBitContext`, pixel format/channel-range APIs, frame side data APIs.
- **Integration role:** Centralizes standard JPEG syntax emission and avoids duplication across codecs/paths.
- **Risks:** Header field correctness is interoperability-critical; ICC chunk math and packet size planning (`ff_mjpeg_add_icc_profile_size`) must avoid overflow.
- **Study notes:** For protocol/debug work, inspect emitted marker order: SOI -> comments/APP -> DQT/DRI/DHT -> SOF -> SOS -> entropy -> EOI.

## `sources/multimedia/ffmpeg/libavcodec/mjpegenc_common.h`
- **Purpose:** Declarations for shared MJPEG encoding helpers.
- **Important symbols/config:** Function prototypes for ICC sizing, header/trailer emission, escaping, Huffman-code build, sampling init, DC encode, pixfmt check.
- **Dependencies:** `AVCodecContext`, `AVFrame`, `PutBitContext`.
- **Integration role:** Interface boundary between codec-specific encoder files and shared JPEG writing logic.
- **Risks:** Minimal; mostly ABI/prototype consistency.
- **Study notes:** Useful quick index of encoding pipeline primitives.

## `sources/multimedia/ffmpeg/libavcodec/mjpegenc_huffman.c`
- **Purpose:** Optimal Huffman table generation via package-merge algorithm for length-limited (max 16-bit) JPEG codes.
- **Important symbols/config:** `PTable`, `PackageMergerList`, `mjpegenc_huffman_compute_bits()`, lifecycle API `ff_mjpeg_encode_huffman_init/increment/close`.
- **Dependencies:** `AV_QSORT`, assertions, encoder Huffman header.
- **Integration role:** Consumes collected symbol frequencies and produces `bits[]`/`val[]` tables used by encoder optimal mode.
- **Risks:** Algorithmic correctness directly affects decodability; array bounds and fake-symbol handling (`value=256`) are subtle.
- **Study notes:** Validate generated table against JPEG constraints (`sum(bits[1..16]) == number_of_symbols`) when debugging.

## `sources/multimedia/ffmpeg/libavcodec/mjpegenc_huffman.h`
- **Purpose:** API and state for encoder Huffman table generation.
- **Important symbols/config:** `MJpegEncHuffmanContext { val_count[256] }`, inline increment helper, close/init prototypes.
- **Dependencies:** Standard integer types.
- **Integration role:** Small abstraction used by `mjpegenc.c` optimal-table code.
- **Risks:** Counter overflow is unlikely but theoretically possible on extreme aggregated stats.
- **Study notes:** Straightforward; mostly scaffolding around `mjpegenc_huffman.c`.

## `sources/multimedia/ffmpeg/libavcodec/mlp.c`
- **Purpose:** Common constants/tables and checksum/parity utilities for MLP/TrueHD family.
- **Important symbols/config:** Static Huffman tables `ff_mlp_huffman_tables`, channel mapping tables (`ff_mlp_ch_info`, `ff_mlp_ch_layouts`), CRC init/check routines (`ff_mlp_init_crc`, `ff_mlp_checksum8/16`, `ff_mlp_restart_checksum`), parity (`ff_mlp_calculate_parity`).
- **Dependencies:** `libavutil` CRC/channel-layout/thread helpers.
- **Integration role:** Foundation used by MLP parsers/decoders for validation and channel interpretation.
- **Risks:** CRC/polynomial mismatch would break sync validation; static-once init must remain thread-safe.
- **Study notes:** Distinguish normal frame checksum vs restart-header checksum (bit-aligned, non-byte-aligned logic).

## `sources/multimedia/ffmpeg/libavcodec/mlp.h`
- **Purpose:** Core MLP/TrueHD shared definitions: limits, structures, constants, utility declarations.
- **Important symbols/config:** stream sync bytes (`SYNC_MLP`, `SYNC_TRUEHD`), channel/matrix/filter limits, `ChannelParams`/`FilterParams`, channel tables externs, checksum APIs, THD modifier enum.
- **Dependencies:** channel layout types and fixed-size integer types.
- **Integration role:** Shared contract across parser/decoder components.
- **Risks:** Compile-time limits (channels/substreams/matrices) must match bitstream reality; overflow bugs often emerge near these bounds.
- **Study notes:** Reference first when interpreting parser/decoder assumptions about max topology and rates.

## `sources/multimedia/ffmpeg/libavcodec/mlp_parse.c`
- **Purpose:** Parses MLP/TrueHD major sync header into a structured `MLPHeaderInfo`.
- **Important symbols/config:** lookup tables (`mlp_quants`, `mlp_channels`, `mlp_layout`), `mlp_get_major_sync_size()`, `ff_mlp_read_major_sync()`.
- **Dependencies:** `GetBitContext`, `ff_mlp_checksum16`, samplerate/layout helpers from `mlp_parse.h`.
- **Integration role:** Extracts stream-level playback params (bit depth, sample rate, channel layout, AU size, bitrate mode, substreams) used by parser/decoder setup.
- **Risks:** Header-size extension parsing and checksum validation are strict failure points; malformed channel maps can produce invalid layout/count combos.
- **Study notes:** Compare MLP (`0xBB`) and TrueHD (`0xBA`) branches; field semantics differ significantly.

## `sources/multimedia/ffmpeg/libavcodec/mlp_parse.h`
- **Purpose:** Header model and helper conversions for MLP/TrueHD major-sync parsing.
- **Important symbols/config:** `MLPHeaderInfo`, `thd_chancount`, `thd_layout`, helpers `mlp_samplerate()`, `truehd_channels()`, `truehd_layout()`, `layout_truehd()`.
- **Dependencies:** channel layout bit masks and `GetBitContext`.
- **Integration role:** Shared parser-facing schema; supports mapping between TrueHD bitmaps and FFmpeg channel layouts.
- **Risks:** Legacy mask macros (`AV_CH_*`) require consistency with modern layout APIs.
- **Study notes:** Use helpers to sanity-check round-trip mapping between layout and chanmap.

## `sources/multimedia/ffmpeg/libavcodec/mlp_parser.c`
- **Purpose:** Stream parser for MLP/TrueHD access units; frame boundary detection, sync recovery, and context parameter updates.
- **Important symbols/config:** `MLPParseContext` (`bytes_left`, `in_sync`, `num_substreams`), `mlp_init()` (CRC init), `mlp_parse()` sync/parity flow, parser registration `ff_mlp_parser`.
- **Dependencies:** `ff_mlp_read_major_sync`, parser core (`ff_combine_frame`), checksum/parity logic from `mlp.c`.
- **Integration role:** Pre-decode framing and metadata propagation (`sample_fmt`, `sample_rate`, `frame_size`, `ch_layout`, `bit_rate`) into `AVCodecContext`.
- **Risks:** Lost-sync handling returns 1-byte advance; on noisy data this can be expensive; parity assumptions depend on valid substream header structure.
- **Study notes:** Key control split is “major sync frame” vs regular frame parity check; this governs both keyframe marking and context refresh.


# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/codecparsers/gstmpegvideoparser.h

Source group: `group-024377-e5bff1a9aab0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/codecparsers/gstmpeg4parser.c`
- **Purpose:** MPEG-4 Part 2 / H.263 bitstream parsing implementation: packet boundary discovery plus parsing of VOS/VO/VOL/VOP/GOV/video-packet headers.
- **Important symbols/config:** `gst_mpeg4_parse()`, `gst_h263_parse()`, `gst_mpeg4_parse_*()` family, resync logic via `compute_resync_marker_size()`, parsing helpers/macros (`CHECK_MARKER`, `CHECK_REMAINING`, `READ_UINT*`), quant defaults + zigzag tables, profile/level mapping table in `gst_mpeg4_parse_visual_object_sequence()`.
- **Dependencies:** `gstbitreader`, `gstbytereader`, `parserutils.h` (`decode_vlc`, macros), GStreamer debug/logging.
- **Integration role:** Core codecparser backend used by demuxers/parsers/decoders to extract syntax fields and frame/packet boundaries without full decode.
- **Risks:** static `first_resync_marker` in `gst_mpeg4_parse()` is global state (cross-stream/thread coupling risk); unsupported branches intentionally fail (grayscale, binary-only, static sprite, complexity estimation); suspicious assignment in condition (`vop->coding_type = GST_MPEG4_P_VOP ...`) likely logic bug; `gst_mpeg4_parse_video_packet_header()` ends via `failed:` return path only (appears to always return `NO_PACKET`); minor debug typo prints `par_width/par_width`.
- **Study notes:** Read alongside ISO/IEC 14496-2 clause refs in comments; trace call sequence `parse -> parse VOL -> parse VOP -> parse video packet header`.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/codecparsers/gstmpeg4parser.h`
- **Purpose:** Public unstable API for MPEG-4 Part 2 parser types and entry points.
- **Important symbols/config:** `GstMpeg4StartCode`, profile/level enums, `GstMpeg4VideoObjectLayer`, `GstMpeg4VideoObjectPlane`, `GstMpeg4Packet`, parse result enum, all `gst_mpeg4_parse_*()` prototypes.
- **Dependencies:** `gst/gst.h`, codecparsers prelude export macros; compile-time warning unless `GST_USE_UNSTABLE_API`.
- **Integration role:** Contract layer shared by parser implementation and downstream elements consuming parsed headers/packet offsets.
- **Risks:** ABI/API marked unstable; many fields are conditional/partially valid by syntax flags, so consumers must gate reads correctly.
- **Study notes:** Use as field-validity map while reading `.c`; comments document which bits conditionally populate each field.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/codecparsers/gstmpegvideometa.c`
- **Purpose:** Implements `GstMpegVideoMeta` lifecycle and copy semantics for MPEG-1/2 parsed header metadata attached to `GstBuffer`.
- **Important symbols/config:** `gst_mpeg_video_meta_init/free/transform`, `gst_mpeg_video_meta_api_get_type()`, `gst_mpeg_video_meta_get_info()`, `gst_buffer_add_mpeg_video_meta()`.
- **Dependencies:** GStreamer `GstMeta` API, GLib alloc/free (`g_memdup2`, `g_free`).
- **Integration role:** Lets upstream parser attach parsed sequence/picture/quant headers so downstream can skip reparsing.
- **Risks:** transform copies only on full-buffer copy (`!copy->region`); pointer ownership depends on deep-copy path; `pichdr` duplication is unconditional while docs allow nullable inputs, so null-handling expectations should be verified.
- **Study notes:** Pair with `gstmpegvideometa.h` and `gstmpegvideoparser` outputs to see producer/consumer flow.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/codecparsers/gstmpegvideometa.h`
- **Purpose:** Declares MPEG video `GstMeta` structure/API for carrying parsed MPEG-1/2 headers on buffers.
- **Important symbols/config:** `GstMpegVideoMeta` fields (`sequencehdr`, `sequenceext`, `pichdr`, etc.), `gst_buffer_get_mpeg_video_meta()`, `gst_buffer_add_mpeg_video_meta()`.
- **Dependencies:** `gstmpegvideoparser.h` data structures, GStreamer meta API.
- **Integration role:** Stable handoff object between parser stage and decoder/accelerator elements.
- **Risks:** Unstable API warning; lifetime tied to buffer/meta lifetime, so external consumers must copy if persisting.
- **Study notes:** Treat as transport container, not parser logic.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/codecparsers/gstmpegvideoparser.c`
- **Purpose:** MPEG-1/2 packet scanner and header parser (sequence, extensions, picture, GOP, slice) plus quant-matrix conversions.
- **Important symbols/config:** `gst_mpeg_video_parse()`, `scan_for_start_codes()`, `gst_mpeg_video_packet_parse_*()` family, `gst_mpeg_video_finalise_mpeg2_sequence_header()`, zigzag/raster conversion helpers.
- **Dependencies:** `gstbitreader`, `gstbytereader`, `parserutils` (`READ_UINT`, `decode_vlc`), VLC table for macroblock increment.
- **Integration role:** Supplies lightweight syntax parsing used by parser elements and metadata writers (`GstMpegVideoMeta`).
- **Risks:** Defaults/fallbacks can hide malformed input (e.g., fallback framerate); partial parsing by packet size checks may fail on truncated buffers; callers must sequence extensions correctly before `finalise_*`.
- **Study notes:** Distinguish MPEG-1 interpretation in initial sequence parse vs MPEG-2 corrections in `finalise_mpeg2_sequence_header()`.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/codecparsers/gstmpegvideoparser.h`
- **Purpose:** Public unstable API for MPEG-1/2 packet/header parsing and exposed syntax structs.
- **Important symbols/config:** packet type enums, extension enums, profile/level/chroma/picture enums, core structs (`GstMpegVideoSequenceHdr`, `...PictureHdr`, `...SliceHdr`), parser prototypes.
- **Dependencies:** GStreamer core + codecparsers export prelude.
- **Integration role:** Shared type system for parsers, metas, and downstream hardware/software decoders.
- **Risks:** Some fields are computed helpers, not raw syntax; comments imply conditional validity that callers must respect.
- **Study notes:** Keep this open as schema reference when inspecting parser outputs.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/codecparsers/gstvc1parser.c`
- **Purpose:** VC-1 parser implementation across simple/main/advanced profiles, including sequence/entry/frame/slice layers and bitplane decoding.
- **Important symbols/config:** `gst_vc1_identify_next_bdu()`, `gst_vc1_parse_sequence_header()`, `gst_vc1_parse_entry_point_header()`, `gst_vc1_parse_frame_header()/field_header()`, bitplane decode pipeline (`bitplane_decoding`, IMODE VLC tables), HRD parsing, BDU scanning.
- **Dependencies:** `gstbitreader`, `gstbytereader`, `gstbytewriter`, `parserutils` VLC helpers; extensive static tables from SMPTE 421M mappings.
- **Integration role:** Provides parsed VC-1 syntax to decoder stages and optional macroblock-level side data (`GstVC1BitPlanes`).
- **Risks:** High branch complexity and many profile-conditional paths; numerous unsupported/assumed paths can return parser errors; endianness conversion in sequence-layer struct A/B is nontrivial and easy to regress; caller must ensure `bitplanes` sizing matches sequence/entrypoint-derived MB geometry.
- **Study notes:** Follow parse order strictly: sequence header -> entrypoint (advanced) -> frame/field/slice; inspect `bitplanes_ensure_size()` before enabling bitplane outputs.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/codecparsers/gstvc1parser.h`
- **Purpose:** Public unstable VC-1 parser API, enums, and syntax structures.
- **Important symbols/config:** `GstVC1ParserResult`, profile/level/picture/mv enums, major structs (`GstVC1SeqHdr`, `GstVC1EntryPointHdr`, `GstVC1FrameHdr`, `GstVC1BitPlanes`, `GstVC1BDU`), parser/allocator/free prototypes.
- **Dependencies:** GStreamer + codecparsers prelude.
- **Integration role:** Defines data contracts for VC-1 parse outputs and consumer components.
- **Risks:** Many fields are profile-specific unions/conditionals; consumers must branch by `profile`/`ptype` before field use.
- **Study notes:** Use with `.c` to map “raw syntax” vs “computed convenience” fields (`mb_*`, `pquant`, etc.).

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/codecparsers/gstvp8parser.c`
- **Purpose:** VP8 frame header parser with persistent entropy/probability state across frames.
- **Important symbols/config:** `gst_vp8_parser_init()`, `gst_vp8_parser_parse_frame_header()`, uncompressed chunk parse, segmentation/LF/quant parsing, token+MV probability updates, partition size calculation, range-decoder state export.
- **Dependencies:** `gstvp8rangedecoder`, `vp8utils` probability initializers, `gstbytereader`.
- **Integration role:** Produces per-frame header plus decoder context deltas needed by VP8 decode pipelines.
- **Risks:** Requires full frame buffer (no start-code resync); parser context must persist correctly between frames or probabilities drift; malformed partition sizes are common failure point.
- **Study notes:** Understand parser state mutation rules (`refresh_entropy_probs`, keyframe reset) before reusing parser instance across streams.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/codecparsers/gstvp8parser.h`
- **Purpose:** Public unstable VP8 parser API and state/header data structures.
- **Important symbols/config:** `GstVp8FrameHdr`, `GstVp8Parser` persistent context, segmentation/LF/probability structs, parse result enum.
- **Dependencies:** GStreamer + codecparsers export prelude.
- **Integration role:** Defines exactly what metadata downstream decoders need from VP8 header parse.
- **Risks:** Several fields are meaningful only for keyframe/interframe branches; parser struct is stateful, so per-stream isolation is required.
- **Study notes:** Pair with `.c` to see which fields are copied from parser state vs parsed fresh.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/codecparsers/gstvp8rangedecoder.c`
- **Purpose:** Thin adapter exposing VP8 boolean/range decoder operations through GStreamer API.
- **Important symbols/config:** `gst_vp8_range_decoder_init/read/read_literal/get_pos/get_state`, internal cast macro `BOOL_DECODER_CAST`, dependence on `dboolhuff.h`.
- **Dependencies:** Underlying VP8 bool-decoder implementation (`vp8dx_*`, `vp8_decode_value`).
- **Integration role:** Low-level entropy reader used by `gstvp8parser.c`.
- **Risks:** ABI coupling via reserved storage cast; `get_pos()`/`get_state()` correctness depends on underlying decoder internals.
- **Study notes:** Useful for debugging header bit offsets (`get_pos`) and checkpointing decode state.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/codecparsers/gstvp8rangedecoder.h`
- **Purpose:** Declares VP8 range-decoder wrapper types and functions.
- **Important symbols/config:** `GstVp8RangeDecoder`, `GstVp8RangeDecoderState`, init/read/read_literal/position/state APIs.
- **Dependencies:** GLib, GStreamer config/padding macros.
- **Integration role:** Public interface boundary between parser code and bool-decoder backend.
- **Risks:** `_gst_reserved` hides private decoder state; misuse outside API functions can break portability.
- **Study notes:** Keep state struct semantics in mind (`range/value/count`) when diagnosing parser desync.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/codecparsers/gstvp9bitwriter.c`
- **Purpose:** VP9 header bitstream writer utilities (frame header and superframe index emission).
- **Important symbols/config:** `gst_vp9_bit_writer_frame_header()`, `gst_vp9_bit_writer_superframe_info()`, `WRITE_BITS` macro wrappers around `GstBitWriter`.
- **Dependencies:** `gstbitwriter`, `gstvp9parser.h` constants/types.
- **Integration role:** Used when synthesizing or repackaging VP9 streams (not parsing).
- **Risks:** Frame-header writer currently implements only `show_existing_frame` path; other frame types explicitly unimplemented and return invalid/error; superframe helper assumes 4-byte frame-size fields and does limited validation on `frame_size` values.
- **Study notes:** If extending VP9 writing, this file is a skeleton rather than complete encoder-side header generator.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/codecparsers/gstvp9bitwriter.h`
- **Purpose:** Public unstable API for VP9 bitwriter result enum and writer entry points.
- **Important symbols/config:** `GstVp9BitWriterResult`, `gst_vp9_bit_writer_frame_header()`, `gst_vp9_bit_writer_superframe_info()`.
- **Dependencies:** `gstvp9parser.h`, codecparsers prelude.
- **Integration role:** Declares external contract for VP9 bitstream emission helpers.
- **Risks:** API surface is small and functionality incomplete relative to full VP9 header space.
- **Study notes:** Consumers should treat non-`OK` results distinctly (`INVALID_DATA` vs `NO_MORE_SPACE`) for recoverable handling.


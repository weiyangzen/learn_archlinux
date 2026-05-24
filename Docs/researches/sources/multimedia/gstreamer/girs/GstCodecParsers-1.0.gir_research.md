# Research: sources/multimedia/gstreamer/girs/GstCodecParsers-1.0.gir

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/multimedia/gstreamer/girs/GstCodecParsers-1.0.gir`
Chunk count: 6

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/multimedia/gstreamer/girs/GstCodecParsers-1.0.gir/chunk-3cb4a64dc38c-00001-of-00006_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/multimedia/gstreamer/girs/GstCodecParsers-1.0.gir/chunk-3cb4a64dc38c-00002-of-00006_research.md` |
| 3 | 524288-786432 | `Docs/researches/chunks/sources/multimedia/gstreamer/girs/GstCodecParsers-1.0.gir/chunk-3cb4a64dc38c-00003-of-00006_research.md` |
| 4 | 786432-1048576 | `Docs/researches/chunks/sources/multimedia/gstreamer/girs/GstCodecParsers-1.0.gir/chunk-3cb4a64dc38c-00004-of-00006_research.md` |
| 5 | 1048576-1310720 | `Docs/researches/chunks/sources/multimedia/gstreamer/girs/GstCodecParsers-1.0.gir/chunk-3cb4a64dc38c-00005-of-00006_research.md` |
| 6 | 1310720-1425203 | `Docs/researches/chunks/sources/multimedia/gstreamer/girs/GstCodecParsers-1.0.gir/chunk-3cb4a64dc38c-00006-of-00006_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-3cb4a64dc38c-00001-of-00006`

## `sources/multimedia/gstreamer/girs/GstCodecParsers-1.0.gir` (chunk 1/6)

### Purpose
This is an auto-generated GObject Introspection Repository (`.gir`) for `GstCodecParsers` (`libgstcodecparsers-1.0.so.0`).  
It describes API surface (types, enums, constants, methods, ownership annotations, versions) so language bindings can call codec parser/writer functionality from C libraries.

### Important symbols and configuration
- Namespace/package wiring:
  - `<namespace name="GstCodecParsers" version="1.0">`
  - Depends on `Gst-1.0`, `GstBase-1.0`
  - Pulls headers for AV1/H264/H265/H266/VP8/VP9/MPEG/JPEG/VC1/LCEVC metadata.
- Major AV1 surface in this chunk:
  - Stateful parser object: `GstAV1Parser` with workflow APIs (`identify_one_obu`, `parse_*_obu`, `reference_frame_update`, `reset`, `set_operating_point`).
  - Core data models: `AV1SequenceHeaderOBU`, `AV1FrameHeaderOBU`, `AV1TileInfo`, `AV1FilmGrainParams`, `AV1ColorConfig`, `AV1Metadata*`.
  - Container mapping helpers: `AV1DecoderConfigRecord` + parse/create/free methods (ISOBMFF AV1 config record).
  - Result enums: `AV1ParserResult`, `AV1BitWriterResult`.
  - Many AV1 limits/constants (`AV1_MAX_TILE_*`, `AV1_MAX_NUM_*`, `AV1_LEB128_*`, etc.).
- H264 surface begins in this chunk:
  - `H264BitWriterResult`, `H264NalParser`, `H264NalUnit`, `H264DecoderConfigRecord`, HRD/timestamp/SEI-related records.
  - Chunk ends mid-`H264PPS`, so H264 coverage here is partial.

### Dependencies
- Runtime: `libgstcodecparsers-1.0.so.0`, GStreamer core/base, GLib types (`guint*`, `gboolean`, `GArray*`, pointers).
- Source provenance is `gst-plugins-bad/gst-libs/gst/codecparsers/*` headers/C files.
- Introspection relies on annotation metadata (ownership, nullable, version tags).

### Integration role
- Acts as ABI/FFI contract for bindings (Python, JS, Rust via GI ecosystem).
- Encodes parser state expectations for AV1 decode pipelines:
  1. Identify OBU
  2. Parse OBU by type
  3. Update parser reference state after frame handling
  4. Reset mode/state as needed (Annex B vs low-overhead stream)

### Risks / caveats
- Auto-generated file: direct edits are overwritten.
- Memory-lifetime hazards are explicit:
  - Several APIs return structs referencing caller-provided buffers.
  - `*_free` must be called where ownership is transferred.
- Stateful parser misuse risk:
  - Parsing frame/header without required prior sequence/reference context can yield `MISSING_OBU_REFERENCE` / errors.
- Binding accuracy risk:
  - Fixed-size arrays and raw pointers (`guint8*`, `GArray*`) are easy to mis-handle in higher-level languages.
- Potential introspection oddities to verify later:
  - Some constants appear suspicious in GIR rendering (e.g., `AV1_MAX_OPERATING_POINTS` shown as `0`).

### Study notes
- Treat this GIR as interface metadata, not implementation logic.
- For behavior, cross-read corresponding C files (`gstav1parser.c`, `gsth264parser.c`).
- Track API evolution via `version=` tags (notable additions in 1.20/1.22/1.24/1.30).
- Because this is chunk 1/6, complete type/method coverage (especially H264+) requires later chunks.

### Chunk 2: `chunk-3cb4a64dc38c-00002-of-00006`

## CHUNK Notes: `sources/multimedia/gstreamer/girs/GstCodecParsers-1.0.gir` (bytes 262144-524288)

### Purpose
This chunk is GObject-Introspection metadata for `GstCodecParsers`, mostly covering H.264 and H.265 parser data models and parser APIs. It defines ABI-facing structs/enums/constants/methods used by C and introspected language bindings.

### Important symbols and configuration
- H.264 model coverage:
  - Core structs: `GstH264SPS`, `GstH264PPS`, `GstH264SliceHdr`, `GstH264VUIParams`, `GstH264PicTiming`, `GstH264SEIMessage`.
  - Capability enums/constants: `GstH264Profile`, `GstH264SliceType`, `GstH264SEIPayloadType`, parser result enum, max counts (`GST_H264_MAX_*`).
  - Utility macros: `GST_H264_IS_*_SLICE`, MVC/SVC NAL checks.
- H.265 model coverage (large portion):
  - Bitstream/header records: `GstH265NalUnit`, `GstH265SPS`, `GstH265PPS`, `GstH265SliceHdr`, `GstH265ProfileTierLevel`, `GstH265HRDParams`, `GstH265ScalingList`, short-term RPS structs.
  - SEI records/enums: buffering period, pic timing, mastering display, content light level, time code, registered/unregistered user data.
  - Decoder config record support: `GstH265DecoderConfigRecord` + `...NalUnitArray`.
  - Rich profile/level taxonomy: `GstH265Profile`, `GstH265ProfileIDC`, `GstH265Level`.
- Stateful parser object:
  - `GstH265Parser` stores internal VPS/SPS/PPS caches and exposes identify/parse/update/link methods.
  - Distinguishes byte-stream vs packetized HEVC paths (`identify_nalu` vs `identify_nalu_hevc`, SEI insertion variants).

### Dependencies
- Depends on GLib/GObject types (`guint8`, `gboolean`, `GArray*`) and GStreamer core memory/buffer types (`GstBuffer`, `GstMemory`).
- Declared source positions point to `gst-plugins-bad/gst-libs/gst/codecparsers/gsth264parser.*` and `gsth265parser.*` (this GIR mirrors those headers/impls).

### Integration role
- Acts as the binding contract between codec parser C APIs and introspected consumers.
- Encodes ownership/lifecycle expectations (`free`, `clear`, caller-allocated arrays/out params).
- Enables upstream elements/demuxers/parsers to parse NAL units, manage parameter-set state, parse SEI/VUI, and map profile/level for negotiation/metadata.

### Risks and pitfalls
- Memory ownership hazards:
  - Multiple pointer fields (`const guint8*`, heap-backed arrays, `GArray*`) require strict lifetime handling.
  - Some outputs are caller-freed (`GstH265DecoderConfigRecord`, SEI arrays, slice header free/copy APIs).
- Parser state consistency:
  - Docs explicitly require calling generic `parse_nal()` when skipping specific parse paths to keep internal parser state current.
- Format mismatch risk:
  - Byte-stream and packetized HEVC APIs are separate; wrong `nal_length_size` or wrong input framing can yield broken parsing.
- Large fixed-size arrays and many flags increase chance of bounds/semantic misuse in bindings.
- This is a partial chunk; some referenced types/methods are defined outside this byte range.

### Study notes
- Best reading path for H.265 flow:
  - `GstH265Parser` methods -> `GstH265NalUnit` -> SPS/PPS/Slice/SEI structs -> result enums.
- Pay special attention to:
  - Parser result handling (`BROKEN_LINK`, `NO_NAL_END` semantics).
  - Link/update APIs (`link_slice_hdr`, `update_sps/pps/vps`) for cross-NAL dependency correctness.
  - Version-gated additions (`Since: 1.18/1.22/1.24/1.28/1.30`) if targeting mixed GStreamer versions.

### Chunk 3: `chunk-3cb4a64dc38c-00003-of-00006`

### `sources/multimedia/gstreamer/girs/GstCodecParsers-1.0.gir` (chunk `3cb4a64dc38c-00003-of-00006`)

**Purpose**
- This chunk is GIR API metadata for GStreamer codec parser types, mainly:
  - Late H.265 (`GstH265*`) parameter records/macros/constants.
  - A large H.266/VVC parser surface (`GstH266*`) with structs, enums, parser methods, and parser result codes.
- It describes ABI-visible fields, versioning, and callable parser entry points for language bindings.

**Important symbols/configuration**
- H.265:
  - `GstH265VPS`, `GstH265VPSExtensionParams` (Since `1.30`), `GstH265VUIParams`.
  - Constants/macros: `GST_H265_MAX_*`, NAL/slice classifier macros (`GST_H265_IS_*`), aux layer constants (`GST_H265_AUX_ALPHA/DEPTH`, since `1.30`).
- H.266 core types/enums:
  - Records such as `GstH266NalUnit`, `GstH266PPS`, `GstH266PicHdr`, `GstH266APS`, `GstH266ALF`, `GstH266LMCS`, `GstH266PTLRecord`, `GstH266DecoderConfigRecord`.
  - Enums: `GstH266NalUnitType`, `GstH266ParserResult`, `GstH266Profile`, `GstH266Level`, `GstH266APSType`.
- Parser lifecycle/API (`GstH266Parser`):
  - Create/free: `gst_h266_parser_new`, `gst_h266_parser_free`.
  - NAL identification: `identify_nalu*`, including packetized VVC helpers and split recovery.
  - Per-NAL parsing: `parse_vps/sps/pps/aps/slice_hdr/picture_hdr/sei/opi/dci/aud`.
  - Config record handling: `parse_decoder_config_record` + `gst_h266_decoder_config_record_free`.
  - SEI insertion helpers for byte-stream vs packetized formats (`insert_sei`, `insert_sei_vvc`).

**Dependencies**
- GLib base types (`guint*`, `gint*`, `gboolean`, `gsize`), `GArray`.
- GStreamer memory/buffer types (`GstBuffer`, `GstMemory`).
- Cross-type links between parameter sets and runtime parser state (`vps/sps/pps/aps`, active/last pointers).

**Integration role**
- Acts as the typed contract between codec bitstream parsing internals (`gsth26xparser.h/.c`) and downstream users/bindings.
- Encodes parser statefulness and call sequencing expectations, especially for VVC streams with mixed NAL classes and transport formats.

**Risks / sharp edges**
- Many large fixed-size arrays (CTU/tile/slice maps, SEI timing arrays) imply bounds-sensitive parsing and memory footprint concerns.
- Stateful parser contract: docs explicitly require `parse_nal()` even when not extracting specific structs, or parser state may drift.
- Transport-format mismatch risk:
  - Byte-stream vs packetized APIs are distinct.
  - `nal_length_size` validity is critical for `*_vvc` paths.
- Ownership/lifetime traps:
  - `parse_decoder_config_record` allocates output; caller must free with dedicated free function.
  - SEI insertion returns new buffers and can return `NULL` if insertion position cannot be determined.
- Chunk ends mid-`GstH266RefPicListStruct`; full field set is incomplete in this view.

**Study notes**
- Learn parse flow first: identify NAL -> dispatch by `GstH266NalUnitType` -> keep parser state synchronized.
- Track version gates (`1.26`, `1.28`, `1.30`) to avoid using unavailable fields/methods.
- Treat `valid` flags in structs as parse-success indicators, not implicit initialization guarantees.

### Chunk 4: `chunk-3cb4a64dc38c-00004-of-00006`

## CHUNK Notes: `sources/multimedia/gstreamer/girs/GstCodecParsers-1.0.gir` (bytes 786432-1048576)

### Purpose
This chunk is a GIR API-description segment for `gst-codecparsers`, mainly exposing:
- H.266/VVC parser data models (`GstH266*`) for SPS/VPS/slice/SEI/HRD/VUI parsing.
- JPEG/JPEG2000 parser enums/records and segment parsing methods.
- MPEG-4 and MPEG-1/2 parser enums/records and packet parsing methods.
- Metadata carriers like `GstLcevcMeta` and `GstMpegVideoMeta`.

It is schema/introspection metadata, not parser implementation logic.

### Important symbols and configuration
- H.266 core structs: `GstH266SPS`, `GstH266VPS`, `GstH266SliceHdr`, `GstH266RefPicLists`, `GstH266SEIMessage`.
- H.266 enums/constants: `GstH266SEIPayloadType`, `GstH266SliceType`, many `GST_H266_MAX_*` limits.
- H.266 helper macros: `GST_H266_IS_*` (slice/nal-type predicates), marked `introspectable="0"`.
- JPEG segment API: `GstJpegSegment` methods (`parse_frame_header`, `parse_huffman_table`, `parse_quantization_table`, `parse_scan_header`, etc.).
- MPEG packet API: `GstMpegVideoPacket` parse methods and MPEG4 packet/type enums.
- Version gating is explicit on many symbols (`version="1.26"`, `1.30`, etc.), relevant for binding compatibility.

### Dependencies
- Heavy GLib/GStreamer type usage: `guint8/guint16/guint32/gboolean/gpointer`, `GstMeta`, `GstBuffer`.
- Cross-struct references to other parser models: `GstH266ProfileTierLevel`, `GstH266DPBParameters`, `GstH266OLSHRDParameters`, etc.
- H.266 SEI payload union references H.274 digital-signature structures (`GstH274*`), showing inter-parser coupling.
- Methods rely on C parser backends (`gstjpegparser.c`, `gstmpegvideoparser.c`) and caller-managed buffers.

### Integration role
- Serves as the ABI/introspection contract consumed by C users and GIR-based language bindings.
- Encodes parser outputs as typed records so demuxers/decoders can exchange parsed headers/metadata without reparsing.
- Bridges multiple codec families in one namespace, useful for generic multimedia pipelines/tools.

### Risks and sharp edges
- Very large fixed-size arrays (e.g., subpicture arrays up to 1000, ref-level arrays up to 56000) imply memory footprint and bounds-safety sensitivity.
- Multiple pointer fields (`const guint8*`, struct pointers) require strict lifetime management; GIR alone does not enforce ownership safety.
- Some fields/macros are non-introspectable or private padding, so binding behavior may differ from C API expectations.
- Minor doc inconsistencies/typos and odd constants (e.g., `H266_MAX_ENTRY_POINTS = 0` while slice arrays are large) warrant validation against source headers/spec intent.
- Parse methods repeatedly state caller must ensure full segment availability; misuse leads to partial-parse/invalid-data paths.

### Study notes
- Treat this as generated API surface from headers under `gst-libs/gst/codecparsers/*`.
- For deep understanding, follow referenced headers/c files: `gsth266parser.h`, `gstjpegparser.h/.c`, `gstmpegvideoparser.h/.c`.
- When reviewing behavior, focus on:
  - version-added symbols (`since 1.26/1.30`),
  - ownership/transfer annotations,
  - array limit constants vs actual parse loops in C implementation.

### Chunk 5: `chunk-3cb4a64dc38c-00005-of-00006`

### `sources/multimedia/gstreamer/girs/GstCodecParsers-1.0.gir` (chunk `3cb4a64dc38c-00005-of-00006`, partial)

**Purpose**
- This chunk is GI metadata exposing codecparser C APIs from `gst-plugins-bad` into introspectable types/functions.
- It mostly defines parser data structures, enums, constants, and bitstream writer/parser entry points for MPEG-2, VC-1, VP8, VP9, AV1, H.264, and H.265.

**Important symbols / configuration**
- MPEG-2:
  - `GstMpegVideo*` records: `SequenceHdr`, `SequenceExt`, `SequenceDisplayExt`, `QuantMatrixExt`, `SliceHdr`, scalable extension/mode enums.
  - Key semantics: zigzag quant matrices, profile/level, progressive/interlaced flags, derived PAR/FPS/bitrate fields.
- VC-1:
  - `GstVC1*` records for sequence/frame/slice/entrypoint parsing (`VC1SeqHdr`, `VC1FrameHdr`, `VC1PicAdvanced`, etc.).
  - Enums/constants: `VC1Profile`, `VC1Level`, `VC1StartCode`, `VC1ParserResult`, HRD limits and `BFRACTION` basis.
- VP8:
  - Stateful parser object `GstVp8Parser` + `init`, `parse_frame_header`.
  - Rich header/state structs: `Vp8FrameHdr`, segmentation, loop-filter adjustments, probability tables, range decoder APIs.
- VP9:
  - `GstVp9Parser` + `new/free`, `parse_frame_header`, `parse_superframe_info`.
  - Frame/loopfilter/quant/segmentation structs and enums for profile, bit depth, color space/range, frame/ref/interpolation types.
- AV1:
  - Bitwriter functions for sequence/frame/metadata/temporal-delimiter OBUs.
  - Utility builders: `gst_av1_build_obu_buffer`, decoder config record creation, LEB128 writer.
- Buffer metadata helpers:
  - `gst_buffer_add_mpeg_video_meta`, `gst_buffer_add_lcevc_meta`, and LCEVC getters.
- H.264/H.265:
  - Extensive parser + bitwriter API surface (identify NAL units, parse SPS/PPS/SEI/slice, write AUD/SPS/PPS/SEI/slice, convert raw RBSP to NAL formats).

**Dependencies**
- Core GLib/GObject scalar/container types: `guint*`, `gint*`, `gboolean`, `gsize`, `GArray`.
- GStreamer core memory/buffer abstractions: `GstBuffer`, `GstMemory`, metadata types.
- Backing headers in `gst-libs/gst/codecparsers/*.h` and implementations in corresponding `.c`.
- Version-gated API additions (`version="1.2"` through `1.30` in this chunk).

**Integration role**
- Serves as the ABI/API contract for language bindings and for C callers using typed parser outputs.
- Centralizes cross-codec parsing/writing primitives used by demuxers, parsers, muxers, and encoder/decoder glue in pipelines.
- Encodes format-mode switches (Annex B vs AVC/HEVC packetized, start-code insertion, OBU size-field policy) that affect downstream interoperability.

**Risks**
- Stateful parser misuse:
  - H.264 docs explicitly require parsing every NAL (or `parse_nal`) to keep internal state coherent.
- Ownership/lifetime pitfalls:
  - Many out params are `transfer-ownership="full"` and require caller-managed frees.
- Format-mode mismatch:
  - Wrong `nal_length_size`, `start_code`, or packetized/raw assumptions can corrupt stream output.
- Semantic traps:
  - Quant matrices in zigzag vs raster order; several helpers exist specifically to convert.
  - Conditional validity fields (e.g., color description flags) must gate field usage.
- Enum ambiguity:
  - Some VC-1 level values overlap aliases (`low`/`l0`, etc.), so consumer logic should not assume unique symbolic names.
- This is a partial chunk; some referenced types/functions are declared elsewhere and not visible here.

### Chunk 6: `chunk-3cb4a64dc38c-00006-of-00006`

## Chunk Notes: `sources/multimedia/gstreamer/girs/GstCodecParsers-1.0.gir` (chunk `...00006-of-00006`)

### Purpose
This tail chunk is the GIR API surface for `GstCodecParsers` helper functions across multiple codecs (H.265/H.266/H.274, JPEG/JPEG2000, MPEG-4, MPEG-1/2 video, VC-1, VP9, LCEVC metadata). It primarily exposes parsing/writing utilities, enum/string conversion helpers, matrix scan-order transforms, and parser/meta lifecycle entry points.

### Important Symbols / Configuration
- Introspection/language binding metadata:
  - `moved-to="Type.method"` appears on constructors/meta getters (e.g. `h266_parser_new`, `lcevc_meta_get_info`), indicating preferred OO binding entry points.
  - `introspectable="0"` marks APIs hidden from GI consumers (notably some constructors and low-level SEI/H274 helpers).
- Version gating is explicit per function (`version="1.2"`, `1.6`, `1.26`, `1.30`, etc.), useful for compatibility checks.
- Memory/ownership semantics are critical and explicit:
  - `transfer-ownership="full"` for allocated outputs (`GstMemory*`, output arrays/pointers).
  - Caller-allocated structs for many parse functions (`caller-allocates="1"`).
- Format constraints encoded in docs:
  - H266 SEI constructors require `start_code_prefix_length` in `{3,4}` and `nal_length_size` in `[1,4]`.
  - Quant matrix conversion APIs forbid in-place input/output aliasing.

### Dependencies
- Core GLib/GObject/GStreamer types: `GArray`, `guint8`, `gsize`, `gboolean`, `GType`, `GstMemory`, `GstMetaInfo`.
- Codec-specific parser structs/enums (e.g. `GstH266Parser`, `GstMpeg4VideoObjectLayer`, `GstVC1SeqHdr`).
- Internal bitstream utilities are referenced by signature (`NalReader`, `NalWriter`) for H274-related SEI parsing/writing.

### Integration Role
- Serves as stable ABI contract for plugins/elements that need:
  - Bitstream parsing (`*_parse_*`) from Annex-B or packetized payloads.
  - Header/SEI construction (`jpeg_bit_writer_*`, `h266_create_sei_memory*`, `h274_write_*`).
  - Metadata registration/query (`*_meta_api_get_type`, `*_meta_get_info`).
  - Utility transforms (quant matrix scan conversions, enum/string conversions).
- This chunk suggests the GIR namespace centralizes codec parser APIs rather than one codec-specific GIR file per family.

### Risks / Footguns
- Ownership mistakes can leak or double-free (especially `transfer full` outputs and SEI copy/free/clear APIs).
- Aliasing `quant` and `out_quant` in matrix transforms is explicitly invalid.
- Parse APIs often depend on previously parsed state (`seqhdr`, `vop`, `vol`, `bitplanes`); wrong call ordering can yield bad parse results.
- Some docs/signatures need careful verification in consumers:
  - `vc1_parse_entry_point_header` return doc text appears inconsistent with return type (`VC1ParserResult`).
  - `h266_parse_vps` signature differs from APS/PPS/SPS forms (no parser parameter in snippet), so callers must follow exact API, not assumptions.

### Study Notes
- Helpful grouping for follow-up reading:
  - H265/H266: parser lifecycle + profile string mapping + SEI handling.
  - H274: specialized digitally-signed-content/user-data SEI parse/write helpers.
  - JPEG/JPEG2000: segment parse/bit-writer plus default table helpers.
  - MPEG4/MPEG video/VC1: layered parser model with strong inter-struct dependencies.
- For binding generation or wrapper work, prioritize:
  1. Version availability checks.
  2. Transfer/caller-allocation rules.
  3. `introspectable=0` exclusions and `moved-to` remapping.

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

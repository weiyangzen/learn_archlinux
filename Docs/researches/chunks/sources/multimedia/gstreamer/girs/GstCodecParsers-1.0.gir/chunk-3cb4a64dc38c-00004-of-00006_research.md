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

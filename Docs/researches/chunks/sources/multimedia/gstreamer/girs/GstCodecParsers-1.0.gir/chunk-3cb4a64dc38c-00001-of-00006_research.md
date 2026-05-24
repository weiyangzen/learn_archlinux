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

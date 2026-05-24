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

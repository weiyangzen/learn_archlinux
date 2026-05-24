## Chunk Notes: `sources/gaming/proton/fonts/source-han-sans/UniSourceHanSansCN-UTF32-H`

### Purpose
This chunk is the tail of an Adobe CMap resource (`UTF32-H`) mapping UTF-32 code points to internal CIDs for Source Han Sans CN. It defines how Unicode characters resolve to glyph IDs in this font subset.

### Important Symbols / Configuration
- Uses repeated `begincidrange ... endcidrange` blocks with `<start> <end> <cid_start>` triples.
- Mapping style is mostly range-based and CID-incremental (compact, deterministic).
- Ends with CMap trailer markers:
  - `endcmap`
  - `CMapName currentdict /CMap defineresource pop`
  - `%%EndResource`, `%%EOF`
- Includes broad script coverage in this segment:
  - CJK Unified/Extensions and compatibility ranges.
  - Hangul syllable and jamo blocks (`AC00` onward, etc.).
  - Fullwidth/compatibility forms (`FFxx`, `FExx`).
  - Enclosed/symbol blocks (`1F1xx`, etc.).
  - Supplementary ideographs (many `2xxxx` code points).

### Dependencies
- Depends on CMap-capable font/text rendering components that consume Adobe CMap syntax (e.g., Type0/CID workflows in font/PDF/text engines).
- Depends on consistent CID ordering in the companion font program; this file only maps code points, it does not define outlines.

### Integration Role
- Acts as the Unicode-to-glyph routing table for Proton’s bundled Source Han Sans CN asset.
- Critical for fallback rendering correctness for East Asian text and compatibility forms in games/UI.

### Risks
- Any off-by-one or broken range boundary silently remaps characters to wrong glyphs.
- Non-monotonic CID jumps (present in this chunk) are valid but fragile if edited manually.
- Truncation/corruption near trailer (`endcmap`/resource footer) would invalidate the entire map.
- Encoding mismatch (using wrong CMap for text stream encoding) causes large-scale mojibake.

### Study Notes
- This is clearly chunk 2/end-of-file content: high-plane mappings plus resource footer.
- The large contiguous range design suggests generated data, not hand-maintained mappings.
- If auditing, prioritize:
  - Range continuity and overlaps.
  - Expected coverage for known problematic blocks (fullwidth punctuation, compatibility ideographs, supplementary CJK).
  - Parser validation with a CMap-aware tool before/after any edits.

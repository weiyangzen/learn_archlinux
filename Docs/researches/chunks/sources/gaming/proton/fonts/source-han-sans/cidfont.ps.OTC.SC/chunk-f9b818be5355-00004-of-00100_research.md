## CHUNK `chunk-f9b818be5355-00004-of-00100`  
**Source:** `sources/gaming/proton/fonts/source-han-sans/cidfont.ps.OTC.SC`  
**Range:** bytes `786432–1048576` (inside binary payload)

### Purpose
This chunk is not human-readable PostScript logic; it is part of the large embedded binary `StartData` section of a CID-keyed Type 0 font resource (`SourceHanSansSC-Regular`) used by Proton’s Source Han Sans packaging.

### Important symbols/config (from surrounding file context)
- Header declares: `%!PS-Adobe-3.0 Resource-CIDFont`
- Font identity/config nearby:
  - `/CIDFontName /SourceHanSansSC-Regular`
  - `/CIDFontType 0`
  - `/CIDSystemInfo` = Adobe / Identity / 0
  - `/CIDCount 65535`
  - `/FDArray 18 array`
  - `%%BeginData: 26132298 Binary Bytes`
  - `(Binary) ... StartData`
- This chunk sits well after `StartData` begins, so bytes are expected to appear high-entropy/compressed/encrypted.

### Dependencies
- Requires a PostScript interpreter/font stack that supports:
  - CID fonts (`CIDInit` procset)
  - Adobe Type 1/CID structures with binary font data blocks
- Build/runtime consumers likely include font conversion/render tooling in the Proton font pipeline (not inferable beyond this file).

### Integration role
- Acts as a raw segment of the font program data backing glyph/subroutines/mappings.
- Not intended for direct editing; interpreted as part of the full binary stream after the textual dictionary setup.

### Risks
- Any byte-level modification here will likely corrupt the font and can cause parse/render failures.
- Chunk-level analysis is limited: no semantic glyph/program boundaries are visible without full decoder tooling.
- Binary-in-PostScript format is fragile for diff/merge; accidental line-ending or encoding changes are dangerous.

### Study notes
- Treat this file as a generated artifact.
- For meaningful analysis, inspect:
  - pre-`StartData` dictionary/setup (FDArray/Private/Subr metadata),
  - tooling that generated `cidfont.ps.OTC.SC`,
  - or decode the payload with dedicated Type1/CID font utilities.
- The chunk’s leading bytes (`95 14 b5 1d 39 54 ...`) confirm opaque binary content, consistent with the expected `StartData` block.

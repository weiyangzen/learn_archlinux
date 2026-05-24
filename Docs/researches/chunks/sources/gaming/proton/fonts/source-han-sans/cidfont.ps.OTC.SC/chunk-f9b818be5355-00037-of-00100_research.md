### CHUNK: `sources/gaming/proton/fonts/source-han-sans/cidfont.ps.OTC.SC` (offset `9437184-9699328`, size `262,144` bytes)

**Purpose**
- This chunk is binary payload inside a PostScript CIDFont resource for Source Han Sans SC.
- It contributes encoded font program/glyph data, not human-readable logic.

**Important symbols/configuration (from file context)**
- File header identifies `PS-Adobe-3.0 Resource-CIDFont`.
- Resource name and core identity:
  - `%%BeginResource: CIDFont (SourceHanSansSC-Regular)`
  - `/CIDFontName /SourceHanSansSC-Regular`
  - `/CIDSystemInfo ...`
  - `/CIDCount 65535`
- Large embedded data section:
  - `%%BeginData: 26132298 Binary Bytes`
  - `(Binary) ... StartData`
- This chunk lies within that `StartData` binary block.

**Dependencies**
- Depends on PostScript/CID font consumers (renderer/interpreter) that can parse this binary-embedded font data.
- Tied to surrounding font dictionaries and ProcSet usage (e.g., CID init/resource declarations) in earlier textual sections.

**Integration role**
- Part of a monolithic font asset used by Proton’s Source Han Sans packaging.
- Supports CJK rendering coverage and style variants referenced by internal font names in the same file (Alphabetic, Ideographs, Kana, etc.).

**Risks**
- High corruption sensitivity: any byte change can break glyph decoding or cause rendering failures.
- Low reviewability in plain diffs due to binary-like content.
- Potential licensing/compliance risk if modified/repacked without preserving upstream attribution/terms.

**Study notes**
- Treat this as generated/vendor font data; avoid manual edits.
- For research: focus on metadata and resource structure around `%%BeginResource`, `CIDSystemInfo`, `CIDCount`, and `BeginData/StartData`.
- If validation is needed after updates, use font tooling/render smoke tests rather than textual inspection.

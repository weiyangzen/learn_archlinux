## CHUNK Research Notes — `sources/gaming/proton/fonts/source-han-sans/cidfont.ps.OTC.SC` (bytes `1048576–1310720`)

### Purpose
This file is a PostScript CIDFont resource for **Source Han Sans Simplified Chinese Regular** used in the repository’s Proton font assets.  
`file` identifies it as `PostScript document text conforming DSC level 3.0`.

### What this chunk contains
- This byte range is inside the file’s large binary payload, not human-readable PostScript operators.
- The payload begins at:
  - `%%BeginData: 26132298 Binary Bytes`
  - `(Binary) 26132269 StartData ...`
- The chunk bytes look high-entropy/binary (few meaningful strings; mostly non-printable), consistent with encoded glyph/program data sections.

### Important symbols/configuration (from surrounding file metadata)
- `%%BeginResource: CIDFont (SourceHanSansSC-Regular)`
- `/CIDFontName /SourceHanSansSC-Regular`
- `/CIDFontVersion 2.004`
- `/CIDFontType 0`
- `/CIDSystemInfo`:
  - `/Registry (Adobe)`
  - `/Ordering (Identity)`
  - `/Supplement 0`
- `/CIDMapOffset 57`
- `/FDBytes 1`
- `/GDBytes 4`
- `/CIDCount 65535`
- `/FDArray 18 array`
- `%%DocumentNeededResources: ProcSet (CIDInit)`

### Dependencies
- Requires PostScript `ProcSet (CIDInit)` (`/CIDInit /ProcSet findresource begin`).
- Generated with Adobe tooling marker: `%ADOt1write: (1.0.35)`.

### Integration role
- Acts as a core CJK font resource in Proton’s font bundle.
- Expected to be consumed by font/rendering stacks that can load CIDFont PostScript resources.

### Risks
- Chunk is opaque binary; code-style review is not meaningful at this offset.
- Any byte-level corruption can break font loading or glyph mapping.
- Large embedded binary makes diffs/noise high and provenance checks important.
- Font parser attack surface exists generally; treat untrusted font modifications cautiously.

### Study notes
- For this file, structural validation should focus on container integrity:
  - `%%BeginData`/`%%EndData` presence.
  - Declared binary byte counts vs actual payload size.
  - Header dictionaries (`CIDSystemInfo`, `FDArray`, CID count) consistency.
- Deep analysis requires font-aware tooling (CID/CFF-aware), not plain text inspection.

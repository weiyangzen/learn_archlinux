### CHUNK Notes — `sources/gaming/proton/fonts/source-han-sans/cidfont.ps.OTC.SC` (bytes `8650752–8912896`)

**Purpose (inferred from file + structure)**
- The file is a **PostScript CIDFont resource** (`%!PS-Adobe-3.0 Resource-CIDFont`) for **`SourceHanSansSC-Regular`**.
- This chunk is inside the large embedded font data section (`%%BeginData` … `%%EndData`), and appears to be **opaque/encrypted/compressed glyph program data**, not human-readable PostScript logic.

**Important symbols/configuration visible from file header context**
- `/CIDFontName /SourceHanSansSC-Regular`
- `/CIDFontType 0`
- `/CIDSystemInfo` with `(Adobe, Identity, 0)`
- `/CIDCount 65535`
- `/FDBytes 1`, `/GDBytes 4`, `/FDArray 18 array`
- `/CIDMapOffset 57`
- Multiple FontDict/private-dict entries (blue values, stem snaps, subr metadata)

**Chunk-local observations**
- Byte pattern is high-entropy binary-like throughout; no stable ASCII operators or DSC markers inside this range.
- Hex at chunk start/end confirms continuous binary payload, consistent with the middle of a large embedded data stream.
- No independent boundary markers in this slice; interpretation depends on outer file structure.

**Dependencies**
- Depends on PostScript/CID font interpreters and `CIDInit` ProcSet expectations.
- Runtime consumers are likely font rendering stacks used by Proton/Wine game text pipelines that ingest this CID font resource.

**Integration role**
- Acts as part of the Simplified Chinese CJK font payload used for glyph lookup/rendering.
- This region likely contributes directly to glyph outlines/charstrings/subrs or related encoded font tables.

**Risks**
- **High edit risk:** arbitrary modification of bytes here can corrupt font decoding/rendering globally.
- **Debugging opacity:** failures from this region are hard to triage without font-specific tooling.
- **Large blast radius:** because CID fonts map many glyphs, corruption may affect many UI/game text code points.

**Study notes**
- Treat this chunk as **binary font internals**, not source-like PostScript.
- For deeper analysis, inspect with font tooling rather than text readers (e.g., convert/extract via AFDKO/fonttools workflows if available in repo process).
- If reviewing correctness, focus on surrounding metadata and generation pipeline provenance; chunk-level semantic review is not practical from raw bytes alone.

## Chunk: `sources/gaming/proton/fonts/ume/ume-ugo4.ttf` (bytes `3407872-3670016`)

### Purpose
This is a partial binary slice of a TrueType font (`.ttf`) used under Proton’s font assets (`ume` family). In repository context, it is likely for CJK text fallback/coverage in games running through Wine/Proton.

### Important symbols / configuration visible in this chunk
- No human-readable table names are present in this slice (expected for a mid-file chunk without headers).
- Repeating structured byte patterns (e.g., short integer-like sequences and many opcode-like bytes) suggest internal font table payload, likely from one or more of:
  - glyph data (`glyf`)
  - glyph offsets (`loca`)
  - hinting/program data
  - OpenType layout subtables
- The chunk appears data-dense and non-textual, consistent with compiled font outlines/instructions rather than metadata.

### Dependencies
- Runtime consumers: FreeType stack, fontconfig, and Wine/Proton text rendering path.
- Build/research tooling typically needed to inspect this safely:
  - `fonttools/ttx`
  - `otfinfo` / `ftdump`
  - checksum/validation tools for SFNT structure integrity.

### Integration role
- Acts as a static resource artifact, not executable source.
- Integrated by packaging/runtime lookup for font fallback when target titles request unavailable fonts or complex scripts.

### Risks
- Binary corruption risk: single-byte changes can break table offsets/checksums and cause rendering failures.
- Reviewability risk: raw diffs are low-signal; semantic changes are hard to verify without font tooling.
- Legal/licensing risk: font redistribution terms must remain validated.
- Performance/size risk: large font assets can affect package size and startup I/O.

### Study notes
- Treat this chunk as opaque unless parsed with font-aware tools.
- Recommended follow-up for precise table attribution:
  1. Dump table directory (`ttx -l ume-ugo4.ttf`).
  2. Extract likely tables (`ttx -t glyf -t loca -t cmap ...`).
  3. Validate checksums and loadability in FreeType/Wine path.
- For future diffs, prefer table-level XML (`ttx`) comparison over raw binary diff.

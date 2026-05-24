## `sources/gaming/wine/fonts/tahomabd.sfd` (CHUNK `chunk-efd3abb6d637-00002-of-00003`)

### Purpose
This chunk is the middle of a FontForge `.sfd` source for a bold Tahoma-compatible font. It defines a large script-coverage block, especially:
- Cyrillic extended glyphs (`uni04xx`, `afii10xxx`)
- Arabic base letters, marks, contextual forms, and presentation forms (`uni06xx`, `uniFExx`, `uniFBxx`)
- Small helper glyph components (`arabic_dot`, `arabic_2dots`, `arabic_ring`, `arabic_gaf_bar`)
- Embedded bitmap strikes (`BitmapFont` + many `BDFChar` entries)

### Important Symbols / Configuration
- `StartChar`/`EndChar` blocks: per-glyph outlines and metadata.
- `Encoding`, `Width`, `Flags`, `HStem`, `VStem`: Unicode mapping, metrics, hinting.
- `AnchorPoint`: mark/base attachment anchors for Arabic combining behavior.
- `Refer`: heavy composite reuse (builds many glyphs from base + dot/mark components).
- `Ligature2` / `Substitution2`: contextual shaping mappings for Arabic (`init`, `medi`, `fina`, `liga`, `rlig`) and presentation forms (FE/FB ranges).
- Named helper glyphs with non-standard encodings (e.g., `65537+`) used as reusable components.
- Two bitmap font blocks begin in this chunk, with per-size `BDFChar`/`BDFRefChar` definitions.

### Dependencies
- Intra-file dependencies are strong:
  - Many glyphs reference others by glyph index (`Refer: <glyph-id> ...`), including IDs outside this chunk.
  - Substitutions point to lookup names/subtables that are likely declared in other file regions.
- Arabic shaping behavior depends on consistent lookup graph and complete anchor topology across all related glyphs.

### Integration Role
- Provides script completeness and shaping fidelity for Wine-distributed Tahoma Bold source.
- Composite strategy reduces duplication and keeps dot/mark variants consistent.
- Embedded bitmap strikes support low-size rendering fallback/readability.

### Risks
- High coupling via numeric glyph references: reordering/removal can silently break composites.
- Lookup/subtable name mismatches can break Arabic shaping without obvious outline errors.
- Anchor misalignment risks incorrect diacritic placement.
- FE/FB presentation-form coverage is broad; regressions are easy when editing shared components.
- Chunk ends mid-bitmap section, so verification requires adjacent chunks for completeness.

### Study Notes
- Verify where lookups/subtables are declared and ensure names used here resolve.
- Map key Arabic base glyphs to their `.init/.medi/.fina` and FE/FB outputs to validate shaping graph.
- Audit shared components (`arabic_dot*`, `arabic_ring`, etc.) before any edits; they fan out to many glyphs.
- Confirm bitmap strike consistency with outline metrics (advance widths, baseline/vertical offsets).


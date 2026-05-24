## `sources/gaming/wine/fonts/tahoma.sfd` (chunk `00002/00003`)

### Purpose
This chunk is the core glyph-definition body of a FontForge `.sfd` source for Tahoma, covering many script blocks and shaping forms. It encodes vector outlines, composited glyph construction, OpenType shaping links, and a later transition into embedded bitmap glyph data (`BitmapFont` / `BDFChar`).

### Important symbols / configuration seen
- `StartChar` / `EndChar`: per-glyph records (e.g., Cyrillic, Arabic, presentation forms, punctuation, math/symbols).
- `Encoding`, `Width`, `Flags`: Unicode (and some private/custom `-1`) mapping + metrics + behavior flags (`W`, `HW`).
- `HStem` / `VStem`: hinting/stem definitions.
- `LayerCount`, `Fore`, `SplineSet`: vector outline layers and contour geometry.
- `Refer`: component reuse/composite glyph assembly by glyph index.
- `AnchorPoint`: mark/base attachment points (critical for Arabic marks).
- `Ligature2`, `Substitution2`, `LCarets2`: shaping/ligature behavior tied to lookup names like `'init'`, `'medi'`, `'fina'`, `'liga'`, `'rlig'`.
- `EndChars` then `BitmapFont` + many `BDFChar`: embedded bitmap strikes for small sizes/fallback rendering.

### Dependencies and internal coupling
- Heavy intra-file dependency via `Refer` numeric indices (e.g., dot/ring components and Arabic base forms reused widely).
- Shaping data depends on named lookup tables (`lookup 8/10/12/14/15/16/18` references in text), implying related lookup declarations exist elsewhere in the full file.
- Arabic mark behavior depends on consistent anchor naming (`Anchor-1`, `Anchor-7`, `Anchor-9`, `Anchor-10`, etc.).

### Integration role
- Supplies a compatibility font source for Wine’s Tahoma implementation with broad script coverage.
- This chunk specifically carries:
  - Extended Cyrillic/Latin diacritic glyphs.
  - Large Arabic shaping system (base forms + init/medi/fina variants + ligatures + marks).
  - Transition to bitmap glyph table for small-size raster output.

### Risks / maintenance concerns
- `Refer` index fragility: reordering glyphs can silently break composites.
- Arabic shaping is high-coupling: anchor misplacement or wrong substitution target can break joining/mark placement.
- Mixed vector + bitmap sections increase risk of visual mismatch across sizes.
- Chunk begins/ends mid-context (starts in spline data, ends mid-`BDFChar` list), so full validation requires adjacent chunks.

### Study notes
- Useful pattern: many Arabic variants are constructed from a smaller set of base glyphs (`Refer`), dots (`arabic_dot`, `arabic_2dots`, etc.), and lookup substitutions.
- To reason safely about edits, track three layers together: outline (`SplineSet`), attachment (`AnchorPoint`), and shaping mapping (`Substitution2`/`Ligature2`).
- For script QA, prioritize Arabic presentation forms and mark ligatures first; they are the densest and most interdependent region in this chunk.

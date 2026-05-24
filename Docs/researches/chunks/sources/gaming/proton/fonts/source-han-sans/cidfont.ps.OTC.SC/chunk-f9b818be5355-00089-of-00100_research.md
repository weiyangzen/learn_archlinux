## Chunk Notes: `sources/gaming/proton/fonts/source-han-sans/cidfont.ps.OTC.SC` (bytes `23068672-23330816`)

- **Purpose (inferred):** This chunk is binary font payload from the Source Han Sans SC CIDFont asset used in Proton’s bundled CJK font set.
- **What this chunk contains:** The data is high-entropy binary with no readable PostScript directives, names, or config fields in this slice. This strongly suggests encoded/compressed glyph-program data (or similar internal font table content), not human-editable metadata.
- **Important symbols/configuration:** None are directly extractable from this chunk. No visible keys, font dict entries, charset declarations, or mapping blocks appear in this range.
- **Dependencies:** Consumed by font/rendering stacks (for example FreeType/HarfBuzz/Wine text rendering paths) rather than by repo code parsing text config.
- **Integration role:** Provides glyph resources for Simplified Chinese text fallback/rendering in Proton environments; this specific slice appears to be mid-stream data content, not integration glue.
- **Risks:**
  - Binary corruption here can silently break subsets of glyph rendering.
  - Treating this as text in tooling/diffs can cause false positives and unsafe edits.
  - Large binary blobs increase patch size and make review/audit difficult.
- **Study notes:**
  - Analyze with font-aware tools (`file`, `otfinfo`, `ttx`, AFDKO `tx`) instead of text inspection.
  - Use checksums and font-table validation before/after any modification.
  - For future research notes, pair chunk-level inspection with table-level extraction to map byte ranges to specific font structures.

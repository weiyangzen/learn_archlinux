## `sources/gaming/proton/fonts/source-han-sans/features.OTC.SC` (chunk `00002/00006`)

**Purpose**
- This chunk is a large OpenType GSUB substitution table segment for CJK variant conversion.
- It ends part of `lookup cn2jp;` and starts `lookup cn2kr useExtension { ... }`, indicating CN-form glyphs are remapped to JP/KR-preferred glyph forms.

**Important symbols/configuration**
- Repeated pattern: `substitute \NNNNN by \MMMMM;` (single-glyph substitutions using escaped numeric glyph IDs/CIDs).
- `lookup cn2kr useExtension { ... }`:
  - `cn2kr` is a named lookup for Chinese-to-Korean glyph-form remapping.
  - `useExtension` means GSUB Extension Lookup is used (needed for very large lookup data).
- Many substitutions are near-neighbor CID swaps, but some map to far IDs/private ranges (for example `\58xxx`, `\62xxx`, `\63xxx`), implying curated exceptions/compatibility mappings.

**Dependencies**
- Depends on stable glyph ID/CID ordering in the font source; these rules are ID-based, not semantic names.
- Depends on OpenType GSUB support (including Extension lookups) in shaping/rendering engines.
- Depends on surrounding feature/language wiring (not visible in this chunk) that activates `cn2jp`/`cn2kr` for the right locales.

**Integration role**
- This is core locale-shaping data for Source Han Sans SC OTC build artifacts used in Proton font packaging.
- It ensures region-appropriate Han glyph forms without changing Unicode text, by substituting glyph variants at shaping time.

**Risks**
- Extremely high maintenance risk: massive manual/auto-generated mapping lists are easy to corrupt.
- High regression risk if glyph ordering changes upstream; numeric mappings can silently become wrong.
- Hard to audit by eye; subtle one-off exceptions are difficult to validate.
- Chunk is partial (starts mid-token and ends mid-line), so rule boundaries/completeness cannot be fully confirmed here.

**Study notes**
- Verify where `cn2jp`/`cn2kr` are invoked (likely via locale features such as `locl`, but not shown in this chunk).
- Treat this as generated data; prefer regeneration pipelines over hand edits.
- For future review, diff by lookup name and count rules, then spot-check known contentious ideographs across SC/JP/KR render tests.

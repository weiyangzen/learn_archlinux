## CHUNK: `sources/gaming/proton/fonts/source-han-sans/features.OTC.SC` (bytes 786432–1048576)

**Purpose**
This chunk is a large OpenType GSUB substitution table segment for Chinese locale variants. It finishes part of a `cn2tw` mapping block and begins `lookup cn2hk useExtension { ... }`, indicating per-locale glyph form conversion.

**Important symbols/configuration**
- `substitute \N by \M;`: one-glyph-to-one-glyph remap rules (glyph IDs, not readable names here).
- `lookup cn2hk useExtension { ... }`: Hong Kong-targeted lookup using GSUB extension format (`useExtension`) to hold very large rule sets.
- Presence of IDs like `62xxx`, `63xxx`, `655xx`: likely private/special glyph slots or compatibility placeholders in this font build.
- A few many-to-one mappings appear (for example two different source IDs mapping to one destination), suggesting normalization/unification behavior.

**Dependencies**
- Depends on stable glyph ID ordering in this Source Han Sans SC OTC source.
- Depends on OpenType feature compilation tooling that supports extension lookups.
- Depends on upstream locale feature wiring (likely via `locl`/language-system rules elsewhere in file).

**Integration role**
- Provides the core data used by shaping/layout engines to switch SC glyph forms into TW/HK forms when locale-specific features are activated.
- This is data-heavy infrastructure: correctness here directly affects rendered CJK text appearance in apps/games using the font.

**Risks**
- Extremely high maintenance risk: huge numeric tables are hard to review manually.
- Mapping collisions and accidental wrong targets are easy to introduce.
- Uses many opaque/private IDs, so regressions are difficult to detect without rendering tests.
- Chunk ends mid-statement (`sub...`), so this is only a partial view; final validity depends on adjacent chunks.

**Study notes**
- Treat this as generated/reference mapping data, not hand-edited logic.
- Verify with shaping tests (same text under SC/TW/HK locales) rather than line-by-line inspection.
- Audit for duplicate/conflicting source mappings and unexpected many-to-one conversions when debugging locale rendering issues.

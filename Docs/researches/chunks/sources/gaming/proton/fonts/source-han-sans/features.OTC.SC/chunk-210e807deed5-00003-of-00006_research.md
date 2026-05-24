### `sources/gaming/proton/fonts/source-han-sans/features.OTC.SC` (chunk `210e807deed5-00003-of-00006`)

**Purpose (in this chunk)**
- Defines large OpenType GSUB substitution tables for region-specific Han variants.
- Finishes `cn2kr` lookup and starts `lookup cn2tw useExtension`, both using thousands of explicit one-to-one glyph remaps (`substitute \A by \B;`).

**Important symbols / configuration**
- `cn2kr` closes in this chunk (`} cn2kr;`), indicating prior rules in earlier chunks.
- `lookup cn2tw useExtension { ... }` begins here.
- `useExtension` is significant: this forces Extension Lookup format to bypass GSUB size limits for very large lookup tables.
- Glyph references are numeric escaped IDs (`\12345`), not human-readable names, so correctness depends on stable CID/glyph ordering.

**Dependencies**
- Depends on OpenType feature compilation tooling (AFDKO-style syntax).
- Depends on the font’s glyph inventory/CID mapping and on higher-level feature wiring that activates `cn2kr`/`cn2tw`.
- Runtime dependency is the shaping/layout engine applying GSUB features in the expected script/language context.

**Integration role**
- This chunk is data-heavy core mapping logic for locale conversion behavior (CN-centric forms mapped to KR/TW forms).
- It is likely part of language-specific typography behavior in Source Han Sans assets used by Proton/gaming packaging.

**Risks / quality concerns**
- Extremely high manual-table risk: typo, duplicate LHS, conflicting remaps, or accidental non-bijective mapping.
- Some entries map to PUA-like/high IDs (`62xxx`, `63xxx`), increasing fragility across font rebuilds.
- Because this chunk starts/ends mid-stream, context-dependent conflicts (ordering/prior lookups) cannot be validated here alone.
- Rule-order sensitivity: earlier substitutions can shadow later expectations.

**Study notes**
- Verify full-file feature blocks to see how `cn2kr`/`cn2tw` are invoked (language system + feature tags).
- Run automated checks for duplicate source glyph IDs and conflicting targets across lookups.
- Diff against upstream Source Han Sans feature files to confirm this is intended vendor patching rather than drift.
- Keep a generated audit table (`source_gid -> target_gid -> Unicode if known`) to make reviews tractable.

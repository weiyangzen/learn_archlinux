# Research: sources/base-system/glibc/localedata/locales/translit_cjk_variants

Source group: `group-002394-ca9a26485d16`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/glibc/localedata/locales/translit_cjk_compat`

- **Purpose:** Defines transliteration fallbacks for CJK *compatibility* and enclosed/squared forms into more standard Unicode sequences.
- **Key configuration/symbols:** Uses locale source syntax: `escape_char /`, `comment_char %`, `LC_CTYPE`, `translit_start`/`translit_end`.
- **Data shape:** Massive `<Uxxxx> -> replacement` table, with single or multiple candidates (`;`-separated). Some replacements are multi-codepoint strings in quotes.
- **Notable mapping classes:**
  - Enclosed/squared units and abbreviations (`U+3300` block, e.g. katakana unit words).
  - Squared Latin/emoji-style letters (`U+1F130..`).
  - CJK compatibility ideographs (`U+F900..`, `U+FAxx`, `U+2F800..`) to unified ideographs.
  - ASCII/math fallbacks for superscripts and fractions (e.g., `dm²` and `dm^2` alternatives).
- **Dependencies:** Generated from `UnicodeData.txt` via `gen_translit_cjk_compat.py` (timestamped in-file: 2025-08-18, Unicode 17.0.0); consumed by glibc locale tooling.
- **Integration role:** Normalizes compatibility glyphs during transliteration so locale conversions/search/sort operations can fall back to canonical forms.
- **Risks:** Generation quality is script/data-dependent; compatibility mappings may lose stylistic distinctions; multi-candidate entries can create non-obvious output choices.
- **Study notes:** Treat this as machine-generated canonicalization data, not human-curated semantics; verify behavior by testing actual transliteration selection order in locale processing.

## FILE: `sources/base-system/glibc/localedata/locales/translit_cjk_variants`

- **Purpose:** Provides transliteration across CJK character variants (simplified/traditional/alternate forms), not just compatibility codepoints.
- **Key configuration/symbols:** Same locale translit structure (`LC_CTYPE`, `translit_start/end`), with dense many-to-many variant lists per codepoint.
- **Provenance:** Generated from the historical **UniVariants** table (dated 1997-12-25, Koichi/Motoko Yasuoka) using the `grep|sed` pipeline documented in comments.
- **Data shape:** Extremely large bidirectional-ish graph of variant relations (e.g., `<U4E07> <U842C>`, many reciprocal lines, multi-target expansions).
- **Dependencies:** External UniVariants source dataset and transformation command; then consumed as glibc locale transliteration data.
- **Integration role:** Enables fallback between equivalent/near-equivalent CJK forms during locale transliteration where exact codepoint preservation is not possible.
- **Risks:** Source is old; modern Unihan/IVD distinctions may be missing. Variant links can be semantically broad, causing precision loss. Cycles and large equivalence sets can make mapping outcomes context-insensitive.
- **Study notes:** Model as a variant graph rather than strict 1:1 normalization; for quality-sensitive use, validate high-impact mappings against current Unicode/CLDR expectations.


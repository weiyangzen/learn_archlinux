### `sources/base-system/glibc/localedata/unicode-gen/UnicodeData.txt` (chunk `00007/00009`)

**Purpose**
- This chunk is raw Unicode Character Database payload used by glibc’s `unicode-gen` pipeline to derive locale/ctype-related Unicode tables.
- It is data-only: one record per code point (or range marker), semicolon-delimited UCD fields.

**Important symbols/configuration observed**
- Broad coverage of SMP blocks: Anatolian Hieroglyphs, Gurung Khema, Bamum (phases A–F), Mro, Tangsa, Bassa Vah, Pahawh Hmong, Kirat Rai, Medefaidrin, Beria Erfe, Miao, Tangut/Tangut Components, Khitan Small Script, Nushu, Duployan, Znamenny/Byzantine/Musical notation, Kaktovik numerals.
- Category and behavior fields heavily used:
  - `General_Category`: `Lo`, `Mn`, `Mc`, `Nd`, `No`, `So`, `Po`, `Lm`, `Cf`, etc.
  - `Canonical_Combining_Class`: e.g., `Mn` entries with classes `1`, `6`, `9`, `216`, `220`, `226`, `230`.
  - `Bidi_Class`: mostly `L`, also `ON`, `NSM`, `BN`, `EN`.
- Case mappings appear explicitly for cased scripts (e.g., Medefaidrin/Beria Erfe `Lu`/`Ll` pairs with uppercase/lowercase mapping fields).
- Range markers are present (`<... First>`, `<... Last>`) for large contiguous blocks (e.g., Tangut ideographs).
- Canonical decompositions appear for some signs (e.g., Gurung Khema/Kirat Rai composites), and many numeric fields are populated for `Nd`/`No`.

**Dependencies and integration role**
- Downstream generators depend on this file’s exact field order/semantics to build:
  - character classification tables (letters, marks, digits, punctuation, symbols),
  - case conversion mappings,
  - combining/normalization-related metadata,
  - numeric value handling.
- It likely integrates with other UCD inputs in the same pipeline (e.g., specialized casing/normalization/property files), while this file is the core per-code-point base.

**Risks**
- Chunk boundaries cut records: first visible line is truncated (`ATOLIAN...`), and the tail is cut mid-entry (`KAKTOVIK NUMERAL EIGHT...`), so this view is not safe for exact counts or final-line validation.
- Very large scripted/symbol ranges increase parser fragility risk if code assumes BMP-only ranges, fixed block sizes, or no `<First>/<Last>` records.
- Nonspacing/spacing marks and `Cf` controls in this chunk can cause subtle bugs if consumers collapse categories too aggressively.

**Study notes**
- For tooling review, prioritize parser correctness on:
  - semicolon field indexing,
  - `<First>/<Last>` range expansion,
  - decomposition field parsing,
  - case mapping field parsing,
  - numeric value extraction for both `Nd` and `No`.
- This segment is a stress-test slice for “modern Unicode breadth” rather than a simple alphabetic subset.

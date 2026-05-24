## CHUNK: `sources/desktop/qtbase/util/unicode/data/DerivedNormalizationProps.txt` (`chunk-f5d6c0169a55-00006-of-00006`)

### Purpose
This chunk is the tail of the Unicode derived-property dataset for `Changes_When_NFKC_Casefolded`: code points that change under NFKC + casefold. It is data (not executable logic) used to drive normalization/casefold behavior.

### Important symbols / configuration
- Property key: `Changes_When_NFKC_Casefolded`.
- Record format:  
  `CODEPOINT_OR_RANGE ; PROPERTY # General_Category  NAME/RANGE_NAME`
- Mixed singletons and ranges (e.g., `1E00`, `FF21..FF3A`).
- Ends with summary metadata:
  - `# Total code points: 10583`
  - `# EOF`
- Chunk starts mid-stream (`LETTER SMALL THETA`), indicating boundary continuation from prior chunk.

### What this chunk covers (notable content)
- Large uppercase/compatibility-heavy ranges across many scripts:
  - Latin extended/case variants, Greek polytonic, Cyrillic, Cherokee, Adlam, Deseret, Old Hungarian, etc.
- Compatibility and presentation forms:
  - Fullwidth/halfwidth forms (`FF00` block), Arabic presentation forms (`FB..FE` ranges), CJK compatibility ideographs (`F900..`, `2F800..`).
- Math/styled alphabets and digits (`1D400..1D7FF`).
- Spacing/format/control-like entries (e.g., zero-width chars, isolates, tags, variation selectors).
- Includes some reserved code points marked `Cn` where property membership is still listed.

### Dependencies
- Depends on Unicode Character Database conventions and versioned property definitions.
- Consumed by Qt Unicode tooling/tables in `qtbase/util/unicode` (generation/parsing pipeline), then by runtime text processing that relies on normalization/casefold correctness.

### Integration role
This file is an authoritative input table: downstream generators likely compile it into compact lookup tables/tries/bitsets used by normalization and case-insensitive matching logic. Incorrect parsing here propagates to all text handling that uses NFKC casefold semantics.

### Risks
- Parser fragility:
  - Must handle ranges, singletons, comments, and category/name tails correctly.
  - Must tolerate chunk/file boundaries (start line here is partial context).
- Unicode-version drift:
  - Regeneration mismatches can cause silent behavior changes.
- Security/canonicalization risk:
  - NFKC-casefold differences affect identifier comparison, filtering, and spoof-resistance.
- Reserved code point handling:
  - `Cn` entries require intentional behavior in generators (not accidental rejection).

### Study notes
- Verify generator logic against:
  - Range expansion correctness.
  - Stable handling of `Cf/Mn/Cn` entries in this property.
  - Final count consistency (`10583`) as a regression check.
- Focus review/tests on high-impact blocks in this chunk:
  - Fullwidth/halfwidth mappings.
  - Arabic presentation/ligature ranges.
  - Mathematical alphanumeric symbols.
  - Tag/variation selector ranges.

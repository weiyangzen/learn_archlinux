## `sources/desktop/qtbase/util/unicode/data/IdnaMappingTable.txt` (chunk `ee400824d4ac-00002-of-00004`)

### Purpose
This chunk is a large middle slice of Qt’s IDNA mapping data table: per-code-point rules for Unicode-to-IDNA preprocessing (status + optional replacement mapping). It primarily covers East Asian compatibility blocks, Arabic presentation forms/ligatures, fullwidth/halfwidth forms, and many SMP script ranges.

### Important symbols / configuration in this chunk
- Record shape is consistently `codepoint-or-range ; status ; mapping ; optional-flag # version + name`.
- Observed statuses in this slice: `valid`, `mapped`, `disallowed`, `ignored`.
- `NV8` appears as a recurring optional flag field on many `valid` entries.
- `mapped` entries include:
  - Case folding (e.g., many capital letters -> lowercase).
  - Compatibility decomposition (e.g., circled/parenthesized/fullwidth/presentation forms -> base sequences).
  - Multi-codepoint outputs (including non-BMP targets and space-prefixed sequences).
- `disallowed` is heavily used for:
  - Reserved ranges (`<reserved-...>`).
  - Surrogates (`D800..DFFF`), private-use (`E000..F8FF`), noncharacters (`FDD0..FDEF`, `FFFE..FFFF`), replacement/object replacement, etc.
- `ignored` appears for specific formatting code points (e.g., variation selectors, BOM, some fillers).

### Dependencies
- Depends on Unicode code point assignments and version annotations embedded in comments.
- Depends on parser correctness for:
  - Ranges (`XXXX..YYYY`)
  - Variable-length mapping sequences
  - Optional 4th field (`NV8`) and comment metadata.
- This chunk alone shows no executable logic; it is data consumed by generator/runtime IDNA logic elsewhere.

### Integration role
- Acts as authoritative normalization/policy input for domain-label processing:
  - Decide accept/reject (`valid`/`disallowed`)
  - Canonicalize (`mapped`)
  - Remove ignorable code points (`ignored`)
- Critical for consistent internationalized domain handling across scripts and compatibility glyphs.

### Risks
- Parser bugs can silently corrupt behavior (especially multi-codepoint mappings and optional fields).
- Security risk if compatibility/presentation forms are mishandled (spoofing/confusable surface increases).
- Unicode table updates can shift dispositions/mappings; stale table vs runtime expectations can cause behavioral drift.
- Non-BMP mappings and huge range coverage require robust test coverage for boundary cases.

### Study notes
- High-signal regions in this chunk:
  - `2F00..2FD5` (Kangxi radicals mapped to unified ideographs)
  - `F900..FAFF` (CJK compatibility ideographs)
  - `FB00..FEFF` (ligatures, Arabic presentation forms, variation selectors/BOM)
  - `FF01..FFEE` (fullwidth/halfwidth normalization)
- For follow-up validation, focus on representative paths:
  - one-to-one map, one-to-many map, ignored removal, disallowed rejection, and reserved-range boundaries.

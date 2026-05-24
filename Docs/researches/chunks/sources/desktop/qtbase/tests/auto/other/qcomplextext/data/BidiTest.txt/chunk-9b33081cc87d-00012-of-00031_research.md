## CHUNK: `sources/desktop/qtbase/tests/auto/other/qcomplextext/data/BidiTest.txt` (bytes 2883584–3145728)

### Purpose
This chunk is a large, table-driven expected-results dataset for Unicode Bidirectional Algorithm conformance in Qt’s complex text tests.  
Each row encodes a bidi-class token sequence and an expected resolved level (mostly `2` or `3` here).

### Important symbols / configuration
- Bidi classes used heavily: `L R AL EN AN ES ET CS NSM ON WS S B`.
- Directional controls and isolates: `LRE RLE LRO RLO PDF BN LRI RLI FSI PDI`.
- Group metadata lines:
  - `#Count: ...` = number of cases in the group.
  - `@Levels: ...` = expected embedding-level pattern template (with `x` placeholders).
  - `@Reorder: ...` = expected visual reorder indices.
- Case format pattern: `token token ...; expectedLevel`.

### Dependencies
- Depends on Unicode UAX #9 bidi class semantics and control behavior.
- Consumed by Qt test code in `qcomplextext` auto tests (parser + assertion logic external to this chunk).

### Integration role
- Acts as golden test vectors for regression/conformance checks.
- Validates interactions between isolates (`LRI/RLI/FSI/PDI`), embeddings/overrides (`LRE/RLE/LRO/RLO/PDF`), and neutrals/number classes under many combinations.

### Risks
- Very high maintenance cost if edited manually (combinatorial volume).
- Easy to introduce subtle corruption (missing tokens, wrong separator, wrong count).
- Potential drift if Unicode bidi rules/version change but dataset is not regenerated.
- Chunk ends mid-entry (`FSI ...`), so this view is incomplete and should not be interpreted as a full logical block boundary.

### Study notes
- Treat this as generated/reference data, not hand-authored logic.
- For analysis, pivot on `@Levels` / `@Reorder` sections first, then inspect representative rows.
- Verify parser assumptions around:
  - Semicolon-separated expected levels.
  - Comment/metadata handling.
  - Control-token vocabulary and ordering.
- If debugging failures, map failing row to its nearest `@Levels` block to infer the intended bidi rule family.

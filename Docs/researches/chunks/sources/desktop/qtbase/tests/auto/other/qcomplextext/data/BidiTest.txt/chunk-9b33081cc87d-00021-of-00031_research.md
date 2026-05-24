## CHUNK: `sources/desktop/qtbase/tests/auto/other/qcomplextext/data/BidiTest.txt` (bytes 5,242,880–5,505,024)

### Purpose
This chunk is conformance test data for Unicode bidirectional (BiDi) handling in Qt’s complex text tests.  
It enumerates many class-sequence cases (not executable code) to validate resolved levels/reordering behavior.

### Important symbols/configuration in this chunk
- BiDi classes used heavily: `L`, `R`, `AL`, `EN`, `AN`, `ES`, `ET`, `CS`, `NSM`, `ON`, `WS`, `S`, `B`, `BN`.
- Formatting/isolation controls appear as tokens: `LRE`, `RLE`, `LRO`, `RLO`, `PDF`, `LRI`, `RLI`, `FSI`, `PDI`.
- Entry format is mostly:
  - `<class sequence>; <numeric mask>`
  - Example shape: `RLO CS EN L; 3`
- Section metadata appears repeatedly:
  - `#Count: ...`
  - `@Levels: ...`
  - `@Reorder: ...`
- Numeric suffixes in lines are mostly `2/3/4/5/7`, matching BiDi test-mask style encoding for which paragraph-level scenarios the case applies to.

### Dependencies
- Depends on a parser in the Qt test harness that understands:
  - class-token sequences,
  - section directives (`@Levels`, `@Reorder`),
  - and per-line numeric masks.
- Semantically tied to Unicode UAX #9 style BiDi class behavior and control/isolate interactions.

### Integration role
- Acts as a high-volume truth table for `qcomplextext` auto-tests.
- This specific slice focuses on dense combinations involving:
  - override/embedding controls (`RLO`, `PDF`, `BN`),
  - isolate boundaries (`LRI/RLI/FSI/PDI`),
  - and separator/number/neutral interactions (`ES/ET/CS/NSM/ON/WS/S/B`).

### Risks / fragility
- Very sensitive to parser correctness; small tokenization mistakes can invalidate many cases.
- Hard to review manually due to combinatorial density and repetitive structure.
- If Unicode BiDi spec/test format revisions occur, this dataset may drift from expected behavior.
- Large data volume can increase test runtime and make failures harder to triage.

### Study notes
- Treat this as structured data blocks, not standalone logic.
- Read per-block in this order: `@Levels/@Reorder` defaults → many masked test lines → next block.
- Focus debugging on one control family at a time (`RLE/RLO/PDF/BN`) plus isolate transitions (`... LRI/RLI/FSI/PDI ...`), since that is where most edge-case coverage is concentrated.

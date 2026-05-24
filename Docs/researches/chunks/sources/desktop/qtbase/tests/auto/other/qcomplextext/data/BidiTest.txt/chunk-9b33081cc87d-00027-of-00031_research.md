## `sources/desktop/qtbase/tests/auto/other/qcomplextext/data/BidiTest.txt` (CHUNK `00027/00031`)

### Purpose
This chunk is part of the Unicode BiDi conformance test corpus used by Qt text-layout tests (`qcomplextext`). It enumerates large numbers of directional-class sequences and expected outcomes, especially around:
- isolate controls: `LRI`, `RLI`, `FSI`, `PDI`
- weak/neutral classes: `ES`, `ET`, `CS`, `NSM`, `S`, `WS`, `ON`
- strong RTL classes: `R`, `AL`

### Important symbols / format seen here
- Test rows mostly follow:  
  `class class class ...; N`
- A later section introduces block-level expectations:
  - `#Count: 18704`
  - `@Levels: 1 1 1 2`
  - `@Reorder: 3 2 1 0`
  - followed by many lines like `R R R L; 5`
- The trailing number (`4`, `5`, `7`, etc.) is a compact expected-condition selector/bitmask in this test format (exact bit mapping is defined elsewhere in the file/spec, not in this chunk).

### Dependencies
- Consumed by Qt’s BiDi/complex-text auto tests under `qtbase/tests/auto/other/qcomplextext`.
- Semantics depend on Unicode Bidirectional Algorithm classes and the official BidiTest data format (UAX #9 ecosystem).

### Integration role
- Acts as a data-driven oracle: the Qt test runner parses these lines, runs BiDi resolution/reordering, and compares against expected level/reorder behavior.
- This chunk specifically stresses isolate-boundary handling and weak/neutral resolution interactions in RTL-heavy contexts.

### Risks / maintenance concerns
- Very high density and repetitive matrix-style coverage: manual edits are error-prone.
- Numeric expectation codes are opaque without format mapping; accidental changes can silently invalidate many scenarios.
- Any parser mismatch with `@Levels/@Reorder` block semantics can cause broad false failures.

### Study notes
- Treat this file as generated/authoritative conformance data, not handwritten logic.
- When debugging failures, isolate one failing row and reconstruct its context with current `@Levels/@Reorder` headers.
- Prioritize understanding isolate behavior (`LRI/RLI/FSI/PDI`) plus weak-type transitions (`ES/ET/CS/NSM`) since this chunk heavily exercises those edges.

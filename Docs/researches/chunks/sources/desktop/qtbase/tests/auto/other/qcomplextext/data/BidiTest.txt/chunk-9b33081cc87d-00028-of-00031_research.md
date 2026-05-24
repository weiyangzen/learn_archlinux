### `sources/desktop/qtbase/tests/auto/other/qcomplextext/data/BidiTest.txt` (chunk `chunk-9b33081cc87d-00028-of-00031`)

**Purpose**
- This chunk is conformance test data for Unicode Bidirectional Algorithm behavior used by Qt’s complex text tests.
- It enumerates many bidi-class sequences and expected outcomes, especially around isolates (`LRI/RLI/FSI`) and `PDI`.

**Important symbols / configuration visible in this chunk**
- **Bidi classes** used as tokens: `R`, `AL`, `L`, `EN`, `AN`, `ES`, `ET`, `CS`, `NSM`, `S`, `WS`, `ON`, plus isolate controls `LRI`, `RLI`, `FSI`, `PDI`.
- **Line form**: `<class sequence>; <bitset>`, e.g. `ET CS R L; 5`.
- **Grouped expectations**:
  - `@Levels: ...` gives resolved embedding levels for the group.
  - `@Reorder: ...` gives expected visual reordering index mapping.
  - `#Count: N` indicates how many following test lines share the group expectations.
- This chunk includes many groups such as `@Levels: 1 1 1 3`, `1 1 1 4`, `1 1 2 0..6`, `1 1 3 1..6`, `1 1 4 1`, etc.

**Dependencies**
- Depends on Unicode bidi class semantics and UAX #9 test format conventions.
- Parsed/consumed by Qt autotest code in the `qcomplextext` test suite (not shown in this chunk).

**Integration role**
- Acts as a golden reference dataset: Qt’s bidi implementation is run against these sequences and compared with `@Levels/@Reorder`.
- Heavy coverage here targets isolate nesting/closure behavior and mixed weak/neutral types under different paragraph-level modes (bitset values like `4`, `5`, `7`).

**Risks / maintenance concerns**
- Very large, repetitive, machine-generated data: easy to corrupt with manual edits.
- Parser/test harness can fail if whitespace, separators, or group boundaries are mishandled.
- The semicolon value is a **bitset selector**, not the resolved level itself; misreading this causes false debugging paths.
- Unicode version skew between engine behavior and test data can create noisy regressions.

**Study notes**
- This chunk is mid-file and starts in the middle of an existing block (no local header at top), so interpretation relies on known BidiTest conventions.
- Practical reading strategy:
  1. Treat each `@Levels/@Reorder/#Count` block as one expectation template.
  2. Treat each test line as input class sequence + paragraph-level mask.
  3. Focus on isolate transitions (`LRI/RLI/FSI` ... `PDI`) and weak/neutral neighbors (`ES/ET/CS/NSM/ON`) where most edge cases live.

### FILE: `ibm03v01.xml`
- **Purpose:** Golden output fixture for a valid XML 1.1 case in IBM XML Test Suite set `P03`.
- **Important symbols/config:** `<?xml version="1.1"?>`, root `<doc>`, content `Data&#10;` (numeric LF character reference).
- **Dependencies:** Used by Qt `qxmlstream` conformance tests; interpreted by test harness as expected serialized/parsed output.
- **Integration role:** Baseline for newline handling and character-reference preservation/normalization in XML 1.1 mode.
- **Risks:** Whitespace/newline handling regressions can fail exact-output comparisons.
- **Study notes:** Same payload as `ibm03v02.xml`, likely validating equivalent input variants map to one canonical expected result.

### FILE: `ibm03v02.xml`
- **Purpose:** Companion golden fixture for another valid `P03` scenario.
- **Important symbols/config:** XML version `1.1`; text `Data&#10;`.
- **Dependencies:** XML-Test-Suite driver + Qt auto test comparison logic.
- **Integration role:** Confirms parser consistency across alternate source encodings/forms that should produce identical text.
- **Risks:** Divergence between entity expansion and normalized text output.
- **Study notes:** Intentionally duplicates v01 expected output; useful for cross-case equivalence checks.

### FILE: `ibm03v03.xml`
- **Purpose:** Expected output where resulting document text is only a line feed.
- **Important symbols/config:** `<doc>&#10;</doc>` under XML 1.1 declaration.
- **Dependencies:** Same test harness path as other fixtures.
- **Integration role:** Isolates LF-only content behavior in parser/serializer pipeline.
- **Risks:** Empty-vs-newline confusion in tokenization or trimming logic.
- **Study notes:** Mirrors `ibm03v04.xml`; suggests multiple inputs collapsing to LF-only result.

### FILE: `ibm03v04.xml`
- **Purpose:** Duplicate LF-only expected fixture for a second valid case.
- **Important symbols/config:** XML 1.1 + numeric char ref `&#10;`.
- **Dependencies:** qxmlstream XML conformance tests.
- **Integration role:** Reinforces canonical handling of newline-related source differences.
- **Risks:** False negatives if harness normalizes output differently than fixture encoding form.
- **Study notes:** Pair with v03 to inspect what distinct inputs are being normalized.

### FILE: `ibm03v05.xml`
- **Purpose:** Expected output containing embedded LF between characters.
- **Important symbols/config:** `<doc>x&#10;y</doc>`.
- **Dependencies:** XML parser behavior around line-end normalization and entity references.
- **Integration role:** Checks preservation of intra-text line break semantics (`x` newline `y`).
- **Risks:** Accidental collapse to `xy` or platform newline conversion issues.
- **Study notes:** Start of a triplet (v05/v06/v07) with identical expected canonical text.

### FILE: `ibm03v06.xml`
- **Purpose:** Companion expected output for another input form producing `x\ny`.
- **Important symbols/config:** XML 1.1 declaration; `x&#10;y`.
- **Dependencies:** Same conformance harness and comparison path.
- **Integration role:** Verifies equivalence across input variants that should parse identically.
- **Risks:** Inconsistent treatment of literal newlines vs character refs.
- **Study notes:** Compare with v05/v07 to understand parser normalization guarantees.

### FILE: `ibm03v07.xml`
- **Purpose:** Third expected fixture for `x` + LF + `y` outcome.
- **Important symbols/config:** `<doc>x&#10;y</doc>`.
- **Dependencies:** Qt XML stream test framework.
- **Integration role:** Adds redundancy for robustness in conformance matrix coverage.
- **Risks:** Overly strict byte-for-byte checks could mask semantically equivalent output forms if harness design changes.
- **Study notes:** Useful for regression triage: failures across all three usually indicate shared newline logic break.

### FILE: `ibm03v08.xml`
- **Purpose:** Expected output for plain text content without newline/entity complexity.
- **Important symbols/config:** `<doc>Test</doc>` with XML 1.1 prolog.
- **Dependencies:** Same test infrastructure; simplest baseline text case.
- **Integration role:** Control case to ensure ordinary character data path still passes within same test subset.
- **Risks:** Low; mainly guards against broad parser regressions.
- **Study notes:** Paired with v09, likely confirming equivalent source representations yield identical plain text.

### FILE: `ibm03v09.xml`
- **Purpose:** Duplicate plain-text expected fixture (`Test`) for another valid input.
- **Important symbols/config:** XML 1.1 + `<doc>Test</doc>`.
- **Dependencies:** XML-Test-Suite expected-output matching in Qt tests.
- **Integration role:** Confirms deterministic output for non-newline text across multiple input cases.
- **Risks:** Minimal; failures here can indicate systemic parsing/output issues rather than newline-specific bugs.
- **Study notes:** Use alongside v08 as sanity baseline when diagnosing failures in newline-heavy fixtures.

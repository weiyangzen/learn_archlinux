### `ibm62v01.xml`
- **Purpose:** Golden output for IBM XML Test Suite valid case P62 pattern1 (`includeSect` “Normal Pattern”).
- **Important symbols/configuration:** Root `<animal>`, empty `<tiger></tiger>`, text content includes escaped newlines (`&#10;`). Mentions `includeSect` pattern1 in payload text.
- **Dependencies:** Likely paired with a source test document + DTD/conditional section setup from the XML conformance suite; consumed by Qt `qxmlstream` auto-test comparison logic.
- **Integration role:** Baseline expected parse/expansion result for a valid conditional section form.
- **Risks:** If newline/entity normalization differs, byte-level comparison may fail despite semantically correct parsing.
- **Study notes:** Use as the reference “no extra spacing around `INCLUDE`” variant.

### `ibm62v02.xml`
- **Purpose:** Golden output for P62 pattern2 (space before `INCLUDE`).
- **Important symbols/configuration:** Same structural output as v01; distinguishing detail is descriptive text: “space included before INCLUDE”.
- **Dependencies:** Same test harness path and conformance corpus dependencies as other P62 outputs.
- **Integration role:** Verifies parser accepts/normalizes conditional-section syntax variant with leading space.
- **Risks:** Test can hide parser bugs if only final expanded text is checked and tokenization edge cases are not separately asserted.
- **Study notes:** Compare with v01/v03/v04 to isolate whitespace-tolerance behavior around `INCLUDE`.

### `ibm62v03.xml`
- **Purpose:** Golden output for P62 pattern3 (space after `INCLUDE`).
- **Important symbols/configuration:** Same `<animal>`/`<tiger>` structure; text declares “space included after INCLUDE”.
- **Dependencies:** External P62 input fixture(s) and Qt XML stream conformance runner.
- **Integration role:** Confirms valid handling of alternate conditional-section spacing form.
- **Risks:** Whitespace handling in parser state machine may regress without obvious structural differences in output.
- **Study notes:** Best studied alongside v02 to confirm symmetry (before vs after spacing).

### `ibm62v04.xml`
- **Purpose:** Golden output for P62 pattern4 (spaces before and after `INCLUDE`).
- **Important symbols/configuration:** Identical output skeleton; descriptive text: “space included before and after INCLUDE”.
- **Dependencies:** Same XML conformance test chain (input + expected output comparator).
- **Integration role:** Completes whitespace-variation coverage for valid `includeSect` syntax.
- **Risks:** Near-duplicate expected files can make maintenance error-prone (copy/paste mismatches in labels/content).
- **Study notes:** Treat v01–v04 as a matrix of lexical spacing variants with same semantic expansion target.

### `ibm62v05.xml`
- **Purpose:** Golden output for positive case labeled “Missing external subset declaration.”
- **Important symbols/configuration:** `<animal>` root, `<tiger>` element, payload text notes missing external subset declaration; still marked as valid output fixture.
- **Dependencies:** Depends on corresponding input case semantics (not shown) and how test harness defines “positive” for this scenario.
- **Integration role:** Exercises parser behavior when external subset declaration is absent yet document should still produce this normalized result in suite expectations.
- **Risks:** Without source fixture context, this case can be misread as contradictory; interpretation relies on XML-Test-Suite intent.
- **Study notes:** Cross-check with the paired input file to understand why absence of external subset is accepted in this specific conformance test.

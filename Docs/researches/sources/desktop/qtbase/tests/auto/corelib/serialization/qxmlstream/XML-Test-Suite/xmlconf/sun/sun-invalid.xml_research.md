# Research: sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/sun/sun-invalid.xml

Source group: `group-015950-7b4bd5de5405`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/sun/cxml.html`

- **Purpose**: Human-readable spec note describing three XML canonicalization forms used by Sun’s XML test materials.
- **Important symbols/configuration**:
  - `CanonXML` grammar: base canonical form (UTF-8, lexicographically sorted attributes, escaped data chars).
  - `CanonXML2`: adds DTD notation reporting via `<!NOTATION ...>` entries.
  - `CanonXML3`: adds unparsed entity reporting via `<!ENTITY ... NDATA ...>`, and excludes ignorable whitespace.
  - URI/public/system literal normalization rules are explicitly described.
- **Dependencies**:
  - Relies on XML 1.0 spec sections (2.10, 4.2.2, 4.4.6, 4.7).
  - References James Clark canonical XML description.
- **Integration role**:
  - Serves as background/semantic contract for expected canonical outputs in related test cases, especially notation/entity-reporting behavior.
- **Risks**:
  - Marked “DRAFT 1”; may diverge from later standard Canonical XML interpretations.
  - Potential mismatch between this document and parser behavior if test harness assumes different canonicalization conventions.
- **Study notes**:
  - Focus on differences between form 1/2/3; tests likely hinge on notation and unparsed entity visibility, not just byte normalization.

---

## FILE: `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/sun/sun-error.xml`

- **Purpose**: Manifest of parser tests expected to produce `TYPE="error"` outcomes.
- **Important symbols/configuration**:
  - Single `<TEST>` entry: `URI="not-wf/uri01.xml"`, `ID="uri01"`, `SECTIONS="4.2.2 [75]"`.
  - Semantic target: system identifiers must not contain URI fragments.
- **Dependencies**:
  - Depends on referenced payload file under `not-wf/`.
  - Depends on harness interpreting `TYPE="error"` distinctly from `not-wf`/`invalid`.
- **Integration role**:
  - Adds a focused conformance check for external identifier syntax handling.
- **Risks**:
  - Category ambiguity if harness conflates `error` with `not-wf`.
- **Study notes**:
  - Verify how qxmlstream test runner maps `error` vs `not-wf` expectation classes.

---

## FILE: `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/sun/sun-invalid.xml`

- **Purpose**: Large manifest of tests expected to be **well-formed but invalid** per XML validity constraints.
- **Important symbols/configuration**:
  - Repeated `<TEST ... TYPE="invalid">` entries with:
    - `URI` to concrete case file.
    - `ID` stable case identifier.
    - `SECTIONS` XML spec references.
    - Optional `ENTITIES="parameter"` metadata.
  - Coverage spans VC areas: element validity, attribute defaults/types, ID/IDREF rules, notation declarations, standalone constraints, required attrs, root element constraints, encoding edge cases.
- **Dependencies**:
  - Depends on many files in `invalid/`.
  - Requires validating parser mode and DTD processing to trigger expected failures.
- **Integration role**:
  - Core negative-validity suite for `qxmlstream` conformance regression checks.
- **Risks**:
  - If validator features are partial/disabled, many cases may produce false pass/fail.
  - Historical test text includes minor typos; metadata parsing must not depend on prose quality.
- **Study notes**:
  - Group by spec section (`2.9`, `3.3.x`, `4.x`) when triaging failures to isolate parser subsystem defects quickly.

---

## FILE: `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/sun/sun-not-wf.xml`

- **Purpose**: Manifest of tests expected to fail **well-formedness** checks.
- **Important symbols/configuration**:
  - `<TEST ... TYPE="not-wf">` entries targeting syntax/grammar violations:
    - DTD/tokenization errors, conditional section keywords, markup errors, encoding-name syntax, PI syntax, public ID character rules, SGML-isms disallowed in XML.
  - Uses `SECTIONS` with XML production references (`[nn]`) and optional `ENTITIES="parameter"`.
- **Dependencies**:
  - Depends on `not-wf/*.xml` payloads.
  - Depends on non-validating well-formedness error reporting behavior.
- **Integration role**:
  - Exercises parser front-end strictness and XML-vs-SGML boundary compliance.
- **Risks**:
  - Some cases overlap with external-entity handling; behavior can vary if entity loading policy differs.
  - Error-location/timing may vary by parser, so harness should assert class/failure, not exact diagnostics.
- **Study notes**:
  - Useful first-pass suite when debugging tokenizer/parser regressions before validity-layer analysis.

---

## FILE: `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/sun/sun-valid.xml`

- **Purpose**: Manifest of positive tests expected to be valid documents.
- **Important symbols/configuration**:
  - `<TEST ... TYPE="valid">` entries with optional:
    - `ENTITIES` (`general`/`parameter`) to indicate entity-feature dependency.
    - `OUTPUT="valid/out/*.xml"` expected canonicalized output target.
    - `SECTIONS` for spec traceability.
  - Scenarios include standalone/non-standalone behavior, mixed content declarations, external entities across encodings, notation handling, content-model optionality, `xml:lang`, internal replacement text construction.
- **Dependencies**:
  - Depends on `valid/*.xml` inputs and `valid/out/*.xml` expected outputs.
  - Requires output comparison support in harness for canonical result checks.
- **Integration role**:
  - Positive conformance and normalization baseline complementing invalid/not-wf negatives.
- **Risks**:
  - Output-based assertions can be brittle if canonicalization mode differs (ties back to `cxml.html` forms).
  - Entity loading/security defaults may alter behavior for external entity cases.
- **Study notes**:
  - For failures, separate “parse-validity” failures from “output mismatch” failures; they indicate different defect layers.


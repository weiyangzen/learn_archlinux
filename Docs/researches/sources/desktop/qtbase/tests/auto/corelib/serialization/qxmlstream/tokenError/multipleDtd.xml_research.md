# Research: sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/tokenError/multipleDtd.xml

Source group: `group-015963-5913f8a5802a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/tokenError/dtdInBody.xml`

- **Purpose**: Negative XML fixture to verify tokenization/error handling when a `<!DOCTYPE ...>` appears inside the document body (after root content has started).
- **Important symbols/config**:
  - Initial valid top-level DTD for `TEST`, `CASE`, `CLASS`, plus entity `unite`.
  - Deliberate invalid in-body declaration: `<!DOCTYPE DTDTEST [...]>`.
- **Dependencies**: Consumed by Qt `QXmlStream*` token-error tests (`qxmlstream/tokenError`); depends on XML well-formedness rules enforced by parser.
- **Integration role**: Ensures parser reports a structural/token error at the correct phase/location, not silently accepting second/in-body DTDs.
- **Risks**:
  - If parser behavior changes (lenient mode, recovery mode), expected error token/type could drift.
  - Declared but unused element/attribute forms can distract from the true failure trigger (in-body DTD).
- **Study notes**:
  - Primary fault is placement of DOCTYPE, not DTD content semantics.
  - Useful for validating strict conformance and deterministic error reporting.

## `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/tokenError/multipleDtd.xml`

- **Purpose**: Negative fixture for detecting multiple top-level DTD declarations.
- **Important symbols/config**:
  - First valid `<!DOCTYPE TEST [...]>`.
  - Explicit second invalid top-level `<!DOCTYPE SECOND [...]>` before `<TEST>`.
  - Entity examples (`iff`, `on`) included as realistic DTD noise.
- **Dependencies**: Used by qxmlstream token-error test cases expecting rejection of multiple DOCTYPE declarations in one XML document.
- **Integration role**: Guards against regressions where parser accepts or misclassifies duplicate DTD prologs.
- **Risks**:
  - Error-position expectations may be brittle across parser refactors.
  - Presence of undeclared entities in literal text would add confounders, but here they are only declarations.
- **Study notes**:
  - Canonical “single DOCTYPE only” well-formedness violation.
  - Good pair with `dtdInBody.xml` to cover both placement and multiplicity failures.

## `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/tokenError/wellFormed.xml`

- **Purpose**: Positive control fixture: same style as invalid cases but fully well-formed.
- **Important symbols/config**:
  - Single top-level `<!DOCTYPE TEST [...]>`.
  - Elements: `<TEST><CASE><CLASS>tst_QXmlStream</CLASS></CASE></TEST>`.
  - Entity declaration `unite` present but not required in body text.
- **Dependencies**: Baseline input for tokenization path in qxmlstream tests; validates no error token for comparable structure.
- **Integration role**: Regression anchor to distinguish parser breakage from intended failures in neighboring negative fixtures.
- **Risks**:
  - If tests overfit to entity usage, this file may not exercise entity expansion paths.
  - DTD declares more structure than instance uses; semantic validation depth depends on test harness behavior.
- **Study notes**:
  - Best read as control sample for `tokenError` suite.
  - Structural similarity to failing fixtures improves A/B diagnosis of failure causes.


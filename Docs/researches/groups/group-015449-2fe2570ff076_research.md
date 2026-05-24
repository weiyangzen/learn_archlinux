## FILE: `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/invalid/P59/ibm59i01.xml`

### Purpose
Negative XML validity fixture for **Production 59** (enumerated attribute values). It is designed to ensure validators reject an attribute value not listed in the declared enumeration.

### Important symbols / configuration
- Internal DTD subset declares:
  - `<!ELEMENT test ANY>`
  - `<!ELEMENT one EMPTY>`
  - `<!ELEMENT two EMPTY>`
  - `<!ELEMENT num EMPTY>`
  - `<!ATTLIST num value (one|two) #IMPLIED>`
- Instance under test:
  - `<num value = "ONE"></num>`
- Key mismatch: declared tokens are `one|two`, but document uses `ONE` (case-sensitive mismatch).

### Dependencies
- Depends on XML processor behavior for:
  - DTD parsing (internal subset).
  - Validity checking of `Enumeration` attribute types against `Nmtoken` candidates.
- No external entities or external DTD references.

### Integration role
- Part of Qt’s bundled XML conformance corpus (`qxmlstream` test suite path).
- Serves as a regression/conformance case for “invalid” classification: parser/validator should flag validity error for enumerated attribute mismatch.

### Risks
- If test harness only checks well-formedness (not validity), this case may falsely pass.
- Case-sensitivity handling is the critical edge: permissive or non-validating modes can hide failure.
- Mixed content text around `<num>` is irrelevant to the core rule and could distract superficial analyzers.

### Study notes
- Production 59 focus: enumerated attribute values must exactly match one declared token.
- `#IMPLIED` means optional presence, but **when present** value constraints still apply.
- Useful as a minimal repro for validator-mode differences (well-formed vs validating behavior).

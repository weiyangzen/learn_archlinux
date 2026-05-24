## FILE: `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P26/ibm26n01.xml`

### Purpose
Negative XML conformance test case: verifies parser rejection of an invalid XML declaration version token.

### Important symbols / configuration
- XML declaration: `<?xml version='_#1.0' ?>`
  - Deliberately malformed `VersionNum` (`_#1.0` includes illegal `#`, and does not match XML version grammar).
- Internal DTD subset:
  - `<!ELEMENT doc EMPTY>`
- Document body:
  - `<doc/>`
- Inline expectation comment:
  - “illegal character '#' in VersionNum”

### Dependencies
- Consumed by Qt’s `qxmlstream` test harness via XML Test Suite fixtures.
- Semantics depend on XML spec rules for `VersionNum` in XML declaration (well-formedness constraint).

### Integration role
- Classified under `not-wf/P26`, so this file should trigger a well-formedness failure path.
- Helps ensure `QXmlStreamReader` (or related parser path under test) reports declaration-level syntax errors early, before normal document parsing proceeds.

### Risks / edge cases
- Parser implementations sometimes differ in recovery behavior for malformed declarations; test expectations must assert failure, not recovery output.
- If harness only checks parsed tree and not exact error class/location, regressions in diagnostics quality may go unnoticed.

### Study notes
- This is a declaration-grammar failure, not a DTD/element-content failure.
- Useful for validating strict XML 1.x declaration tokenization and character-class enforcement.

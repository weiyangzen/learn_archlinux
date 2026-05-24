## FILE: `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P61/ibm61n01.dtd`

### Purpose
Negative test fixture for XML Production 61 behavior (conditional sections in DTD). It is intentionally malformed.

### Important symbols / configuration
- XML declaration: `<?xml version="1.0" encoding='UTF-8'?>`
- Conditional section opener: `<![NOTINCLUDE[`  
  - Key point: `NOTINCLUDE` is invalid in XML; conditional sections use `INCLUDE` or `IGNORE`.
- Declarations inside section:
  - `<!ELEMENT tiger EMPTY>`
  - `<!ELEMENT animal ANY>`

### Dependencies
- Consumed by `ibm61n01.xml` as external DTD via `SYSTEM "ibm61n01.dtd"`.
- Parsed by Qt XML test harness (`qxmlstream` test suite path indicates parser conformance checks).

### Integration role
Acts as the failure trigger in a conformance test under `not-wf/P61`, verifying parser rejection/error handling for malformed DTD conditional-section syntax.

### Risks
- If parser incorrectly accepts `NOTINCLUDE`, conformance regression may go unnoticed.
- Relative DTD path sensitivity (`SYSTEM` resolution) can cause false negatives if harness CWD/base URI handling is wrong.

### Study notes
- Production 61 context here is about conditional sections; this file isolates keyword-level syntax failure rather than element-structure complexity.

---

## FILE: `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P61/ibm61n01.xml`

### Purpose
Driver XML document that pulls in the malformed external DTD to ensure the document is treated as not well-formed in this test scenario.

### Important symbols / configuration
- DOCTYPE: `<!DOCTYPE animal SYSTEM "ibm61n01.dtd">`
- Root/content:
  - `<animal>`
  - `<tiger/>`
- No internal subset; all problematic syntax is externalized in referenced DTD.

### Dependencies
- Hard dependency on sibling DTD file `ibm61n01.dtd`.
- Depends on XML parser behavior for external subset loading and DTD syntax validation.

### Integration role
Provides the runtime entry point for the test harness: parser reads XML, resolves external DTD, then should fail on invalid conditional-section markup from the DTD.

### Risks
- If external entities/DTDs are disabled in a test mode, expected failure may not occur (test may become meaningless or produce different failure reason).
- Network/security settings are not relevant here because `SYSTEM` points to local file, but resolver policy still matters.

### Study notes
- This pair is a classic “well-formed document body + malformed DTD” pattern to test error propagation from external subset parsing.

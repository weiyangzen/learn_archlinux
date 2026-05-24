### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P64/ibm64n01.dtd`

- **Purpose**: Negative DTD fixture for XML 1.0 production 64 (conditional sections), intentionally malformed.
- **Important symbols/configuration**:
  - Uses `<![IGNORE[` conditional section opener.
  - Contains invalid token sequence `<?[` where `<![` is expected.
  - Declares `<!ELEMENT animal EMPTY>` inside the malformed area.
- **Dependencies**: Referenced by `ibm64n01.xml` as external DTD (`SYSTEM "ibm64n01.dtd"`).
- **Integration role**: Feeds qxmlstream not-well-formed test coverage; parser should reject this DTD syntax.
- **Risks**:
  - Parser error-position handling may vary (wrong-char detection point).
  - Some parsers might recover differently, affecting strict conformance checks.
- **Study notes**: Focus on conditional-section lexical rules: exact `<![` tokenization is mandatory.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P64/ibm64n01.xml`

- **Purpose**: XML driver document that loads malformed external DTD `ibm64n01.dtd`.
- **Important symbols/configuration**:
  - `<!DOCTYPE animal SYSTEM "ibm64n01.dtd" [ <!ELEMENT animal ANY> ]>`.
  - Root element `<animal>...</animal>`.
- **Dependencies**: Depends on external DTD parse path; internal subset declares `animal ANY` but does not negate external well-formedness failure.
- **Integration role**: Ensures failure is triggered through normal document parsing flow, not standalone DTD parsing only.
- **Risks**:
  - If external entity loading is disabled in harness, expected failure may not occur.
- **Study notes**: Validate test harness settings for external DTD resolution when interpreting expected outcomes.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P64/ibm64n02.dtd`

- **Purpose**: Negative DTD for production 64 with unclosed conditional section.
- **Important symbols/configuration**:
  - Starts `<![IGNORE[` then nested-looking `<![` content.
  - Missing proper conditional-section close structure (comment notes “Missing closing sequence”).
- **Dependencies**: Referenced by `ibm64n02.xml`.
- **Integration role**: Tests parser detection of unterminated/mismatched conditional section boundaries.
- **Risks**:
  - End-of-file error classification may differ (unterminated section vs generic syntax error).
- **Study notes**: Compare behavior for EOF-in-conditional-section across parser implementations.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P64/ibm64n02.xml`

- **Purpose**: Carrier XML that imports malformed DTD `ibm64n02.dtd`.
- **Important symbols/configuration**:
  - External `SYSTEM` DTD reference plus internal `<!ELEMENT animal ANY>`.
- **Dependencies**: Requires external DTD parse to surface the intended failure.
- **Integration role**: Confirms qxmlstream propagates DTD structural errors during document parse.
- **Risks**:
  - Same as other external-DTD tests: behavior depends on resolver/security settings.
- **Study notes**: Useful for distinguishing internal-subset validity from external-subset well-formedness.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P64/ibm64n03.dtd`

- **Purpose**: Negative DTD for production 64 with malformed structure indicating missing opening sequence.
- **Important symbols/configuration**:
  - Contains `<![IGNORE[` and later stray `]]>`/`end` ordering inconsistent with proper conditional-section framing.
  - `<!ELEMENT animal EMPTY>` appears outside intended balanced delimiters.
- **Dependencies**: Referenced by `ibm64n03.xml`.
- **Integration role**: Exercises parser checks for required opening delimiter/section framing correctness.
- **Risks**:
  - Error may be reported at first stray close token rather than “missing opening” semantic.
- **Study notes**: Track whether parser diagnostics are grammar-semantic or token-stream-local.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P64/ibm64n03.xml`

- **Purpose**: XML harness file that triggers parse of malformed `ibm64n03.dtd`.
- **Important symbols/configuration**:
  - Standard DOCTYPE with external subset and internal fallback element declaration.
- **Dependencies**: External DTD loading path is essential for this negative case.
- **Integration role**: Completes production-64 negative-pattern set (`n01` wrong char, `n02` missing close, `n03` missing open).
- **Risks**:
  - If test infra shortcuts DTD parsing, this case may incorrectly pass.
- **Study notes**: Treat this trio as boundary-condition coverage for conditional-section delimiter correctness in qxmlstream.

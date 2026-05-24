### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P79/ibm79n01.ent`

- **Purpose**: External entity payload intended to be **not well-formed** for P79-case coverage.
- **Important symbols/configuration**:
  - XML declaration-like line: `<?xml encoding="UTF8"?>`
  - File comment says: `TextDecl in wrong position`.
- **Dependencies**: Loaded as an external parameter entity by `ibm79n01.xml`.
- **Integration role**: Supplies malformed external entity content so the qxmlstream test harness can verify parser error detection in external-entity/TextDecl handling.
- **Risks**:
  - Encoding token `UTF8` (without hyphen) may exercise parser tolerance differently across implementations.
  - Leading blank line plus declaration placement is the key malformed condition; subtle parser normalization differences could affect diagnostics.
- **Study notes**: Focus on how the parser reports failure location when malformed markup is inside externally referenced entity text.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P79/ibm79n01.xml`

- **Purpose**: Driver document that injects `ibm79n01.ent` through a parameter entity in the internal subset.
- **Important symbols/configuration**:
  - `<!DOCTYPE root [...]>`
  - `<!ENTITY % pExternal SYSTEM "ibm79n01.ent">`
  - `%pExternal;` expansion point.
  - Minimal root grammar: `<!ELEMENT root (#PCDATA)>`, optional attribute `att`.
- **Dependencies**:
  - Directly depends on sibling file `ibm79n01.ent`.
  - Parsed by Qt’s XML stream test infrastructure.
- **Integration role**: Ensures malformed external entity content is encountered during DTD processing, not in document body.
- **Risks**:
  - Relative-system-identifier resolution must be correct in test runner; path issues can look like I/O failures instead of WF failures.
- **Study notes**: Verify expected failure class is WF/DTD-related from entity expansion, not element-content validation.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P79/ibm79n02.ent`

- **Purpose**: Second malformed external-entity sample for P79; targets whitespace-before-TextDecl behavior.
- **Important symbols/configuration**:
  - Starts with blank line(s), then `<?xml version="1.0" encoding="UTF8"?>`.
  - Comment: `Extra white space before TextDecl`.
- **Dependencies**: Consumed by `ibm79n02.xml` via external parameter entity.
- **Integration role**: Negative test data for parser strictness around TextDecl placement in external parsed entities.
- **Risks**:
  - Same `UTF8` spelling caveat as above.
  - Because content is mostly declaration + whitespace, parsers with permissive preprocessing may diverge.
- **Study notes**: Compare behavior against `ibm79n01.ent`; both are declaration-placement cases, but this one isolates leading-whitespace sensitivity.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P79/ibm79n02.xml`

- **Purpose**: Companion driver for `ibm79n02.ent`, structurally identical to `ibm79n01.xml` except referenced entity file.
- **Important symbols/configuration**:
  - DTD with `%pExternal` declaration and immediate expansion.
  - Same root element/attribute declarations as baseline harness structure.
- **Dependencies**:
  - External entity `ibm79n02.ent`.
  - qxmlstream XML conformance test execution pipeline.
- **Integration role**: Provides controlled reproduction of one specific malformed external-entity condition while keeping document scaffold constant.
- **Risks**:
  - Test may be misread as duplicate; value is in differing `.ent` payload semantics.
- **Study notes**: Treat this pair (`n01`/`n02`) as a differential test set for TextDecl-position edge cases in external entity parsing.

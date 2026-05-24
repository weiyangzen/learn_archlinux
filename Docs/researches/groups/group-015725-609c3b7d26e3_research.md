### FILE: `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/valid/P30/ibm30v01.dtd`

**Purpose**
- Minimal external DTD subset used to validate parsing of an external subset containing only declarations.

**Important symbols/configuration**
- `<!ELEMENT animal EMPTY>`: declares `animal` as an empty element (no content, no children/text).

**Dependencies**
- Referenced by `ibm30v01.xml` via `SYSTEM "ibm30v01.dtd"`.

**Integration role**
- Part of XML conformance test data (`ibm/valid/P30`) used by Qt `qxmlstream` test suite to verify DTD handling.

**Risks**
- Extremely minimal fixture; regressions in broader DTD features won’t be covered by this case.
- If external DTD loading is disabled in test configuration, intent of this case is bypassed.

**Study notes**
- Baseline for “extSubsetDecl only” behavior; compare directly with `ibm30v02.dtd` (which adds XML text declaration).

---

### FILE: `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/valid/P30/ibm30v01.xml`

**Purpose**
- XML document that exercises external subset resolution with declaration-only DTD content.

**Important symbols/configuration**
- `<!DOCTYPE animal SYSTEM "ibm30v01.dtd">`: binds root element to external DTD.
- `<animal/>`: must satisfy `EMPTY` content model from DTD.
- Inline comment explicitly states test intent.

**Dependencies**
- Requires local sibling file `ibm30v01.dtd`.

**Integration role**
- Input fixture for parser conformance; expected to be valid when external subset is read correctly.

**Risks**
- Relative `SYSTEM` path assumptions can break if harness changes working directory semantics.
- If parser skips DTD fetch/processing, this test may not exercise intended code path.

**Study notes**
- Use as control case before testing variant with DTD text declaration (`ibm30v02.xml`).

---

### FILE: `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/valid/P30/ibm30v02.dtd`

**Purpose**
- External DTD subset variant that starts with XML text declaration before element declaration.

**Important symbols/configuration**
- `<?xml version='1.0' encoding='UTF-8'?>`: text declaration at top of external entity.
- `<!ELEMENT animal EMPTY>`: same structural rule as v01.

**Dependencies**
- Referenced by `ibm30v02.xml`.

**Integration role**
- Validates parser acceptance of external subset containing both text declaration and DTD declarations.

**Risks**
- Encoding/version declaration handling can be parser-sensitive; strict or non-compliant implementations may fail this case.
- Fixture assumes UTF-8 compatibility with file bytes.

**Study notes**
- Differential test against `ibm30v01.dtd`; only meaningful delta is presence of XML declaration.

---

### FILE: `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/valid/P30/ibm30v02.xml`

**Purpose**
- XML fixture paired with v02 DTD to test external subset parsing when DTD begins with text declaration.

**Important symbols/configuration**
- `<!DOCTYPE animal SYSTEM "ibm30v02.dtd">`
- `<animal/>`
- Comment documents “TextDecl + extSubsetDecl” intent.

**Dependencies**
- Requires `ibm30v02.dtd`.

**Integration role**
- Complements v01 case in same conformance bucket; isolates TextDecl handling in external DTD path.

**Risks**
- Same path-resolution/loading risks as v01.
- If test harness normalizes or ignores DTD text declarations, this scenario’s coverage is reduced.

**Study notes**
- Pairwise comparison with `ibm30v01.xml` is the key analysis method; instance document is identical, external subset header differs.

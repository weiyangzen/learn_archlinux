### FILE: `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/invalid/P28/ibm28i01.xml`

**Purpose**
- Negative XML conformance test case (`invalid/P28`) for `QXmlStream`/XML parser behavior.
- Verifies that a parser flags a validity error when the DOCTYPE-declared root element name does not match the actual document root.

**Important Symbols / Configuration**
- XML declaration: `<?xml version="1.0" encoding='UTF-8'?>`
- Internal DTD subset:
  - `<!DOCTYPE tiger [ ... ]>` declares document type/root name as `tiger`.
  - `<!ELEMENT tiger EMPTY>` defines `tiger` as an empty element.
- Actual root element: `<animal/>` (mismatch with `tiger`).

**Dependencies**
- Relies on XML 1.0 validity rules for DOCTYPE/root-name consistency.
- Used by Qt test infrastructure under `qtbase/tests/auto/corelib/serialization/qxmlstream`.
- No runtime code dependencies in the file itself; dependency is on parser validation mode/test harness expectations.

**Integration Role**
- Part of IBM XML conformance corpus mirrored into Qt tests.
- Helps ensure parser/test harness distinguishes well-formedness from validity constraints and reports invalid documents correctly.

**Risks / Edge Cases**
- If tests run in non-validating mode, this file may be accepted as well-formed, causing false negatives unless harness explicitly checks validity semantics.
- Error classification can vary by parser (message text/offset), so assertions should target category/condition rather than exact wording.

**Study Notes**
- Core rule exercised: document type name must match root element type.
- Good anchor case when tracing validation-related regressions in `QXmlStream` test behavior.

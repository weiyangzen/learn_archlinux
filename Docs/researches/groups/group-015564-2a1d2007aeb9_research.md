### FILE: `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P57/ibm57n01.xml`

**Purpose**
- Negative XML conformance test targeting XML Production 57 (attribute type grammar in DTD).
- Intended to ensure parser rejects illegal attribute type declarations.

**Important symbols / configuration**
- XML declaration: `<?xml version="1.0"?>`.
- Internal DTD subset:
  - `<!ELEMENT root EMPTY>`
  - `<!ATTLIST root att NMTOKEN (a|b) #IMPLIED>`
- Instance document body:
  - `<root> ...text... </root>`

**Why this is invalid**
- `att NMTOKEN (a|b)` is illegal DTD syntax: `NMTOKEN` and enumeration are different attribute-type forms and cannot be combined like this.
- Also, `root` is declared `EMPTY` but contains character data, which is another conformance failure (validity-level mismatch in content model).

**Dependencies**
- Requires a parser path that reads `DOCTYPE` internal subset and enforces DTD grammar checks.
- In Qt context, relevant to `qxmlstream` test coverage against XML conformance corpus behavior.

**Integration role**
- Acts as a regression/guard test in the `not-wf/P57` bucket: parser should fail rather than accept malformed DTD attribute-type syntax.
- Helps verify strict standards compliance instead of permissive parsing.

**Risks / edge concerns**
- Parsers that ignore DTDs or run in non-validating/permissive modes may miss the intended failure.
- Because document also violates `EMPTY`, failure reason can differ by implementation (DTD syntax error vs element-content violation), so assertions should focus on “must fail,” not exact diagnostic text.

**Study notes**
- Compare with sibling P57 cases to map exact Production 57 boundaries.
- When triaging failures, separate:
  1. DTD parse-time grammar rejection (primary target here),
  2. Content-model validity rejection (`EMPTY` with text).

# Research: sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/p28a/ibm28an01.dtd

Source group: `group-015626-b5bee78928a1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/p28a/ibm28an01.dtd`

- **Purpose**: Negative XML conformance fixture (`not-wf`) for XML 1.0 production **[28a]** (“PE Between Declarations”). It is intentionally malformed.
- **Important symbols/config**:
  - Parameter entity: `<!ENTITY % make_leopard_element "<!ELEMENT leopard ">`
  - Expansion: `%make_leopard_element;ANY>`
  - The declaration start (`<!ELEMENT leopard `) is injected via PE, while the end (`ANY>`) is outside, violating the WFC constraint described in the comment.
- **Dependencies**: Consumed by `ibm28an01.xml` as external DTD (`SYSTEM "ibm28an01.dtd"`).
- **Integration role**: Validates that Qt XML stream parsing rejects DTD constructs where a markup declaration boundary is split across PE replacement text.
- **Risks/edge cases**:
  - Easy to misread as syntactically harmless string composition; the invalidity is specifically about declaration-boundary placement rules.
  - Parser differences may appear if a parser is lenient or skips external subset processing.
- **Study notes**:
  - This file is about **well-formedness**, not validity.
  - Keep focus on PE expansion semantics in DTD parsing, not element content model logic.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/p28a/ibm28an01.xml`

- **Purpose**: Driver XML document for the malformed DTD test; exercises parser behavior when loading `ibm28an01.dtd`.
- **Important symbols/config**:
  - External DOCTYPE: `<!DOCTYPE animal SYSTEM "ibm28an01.dtd" [...]>`
  - Internal subset includes element/entity/ATTLIST/PI/comment declarations to provide realistic DTD context.
  - Uses `<leopard>` element in instance content, relying on the external DTD’s problematic declaration path.
- **Dependencies**:
  - Hard dependency: `ibm28an01.dtd` (core failure trigger).
  - Declares notation system identifier `ibm29v01.txt` (additional external reference in DTD metadata context).
- **Integration role**: End-to-end conformance input for `qxmlstream` test suite; expected outcome is parse failure due to DTD well-formedness violation from external subset processing.
- **Risks/edge cases**:
  - If test harness disables/ignores external DTD loading, expected failure may not occur.
  - Presence of valid-looking document body can obscure that failure is expected during DTD parsing stage.
- **Study notes**:
  - Treat as a “document + malformed grammar” pair; analyze with DTD parsing enabled.
  - Useful for distinguishing parser behavior between internal subset declarations (mostly normal here) and external subset PE boundary rules.


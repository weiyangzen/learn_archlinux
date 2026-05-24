# Research: sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/data/spaceBracket.ref

Source group: `group-015962-81524edb52dd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/data/org_module.ref`

**Purpose**
- Golden reference of `QXmlStreamReader` event output for a complex SVG document.
- Captures exact tokenization order: document start, DTD, comments, namespaced elements/attributes, whitespace `Characters`, edges/nodes, and document end.

**Important symbols/configuration**
- Event forms: `StartDocument`, `DTD`, `StartElement`, `Attribute`, `NamespaceDeclaration`, `Characters`, `Comment`, `EndElement`, `EndDocument`.
- Namespace-sensitive fields are explicit (`namespaceUri`, `qualifiedName`, `prefix`).
- Includes duplicate `NamespaceDeclaration(prefix="xlink", ...)` on root `svg` (important parser-behavior detail under DTD + explicit xmlns).

**Dependencies**
- Paired input fixture: `org_module.xml`.
- Depends on stable qxmlstream formatting semantics for whitespace and namespace emission.

**Integration role**
- Baseline for serialization/parser regression tests in `corelib/serialization/qxmlstream`.
- Verifies that rich XML (SVG + DTD + comments + many nested elements) is reproduced as expected stream events.

**Risks**
- Highly brittle to intentional parser changes (namespace handling, whitespace behavior, DTD reporting format).
- Large fixture size raises maintenance cost and review difficulty.
- Typos in domain labels (`highlightner`, `hml`) may be intentional test data; “fixing” them could break expectations.

**Study notes**
- Treat as canonical expected-output snapshot, not source logic.
- When failures occur, diff should be interpreted as parser contract shift vs. fixture drift.

---

### FILE: `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/data/org_module.xml`

**Purpose**
- Source XML fixture (SVG dependency graph) that drives the `org_module.ref` expected stream output.

**Important symbols/configuration**
- XML declaration with encoding and `standalone="no"`.
- External SVG 1.0 DTD + internal `ATTLIST` fixing `xmlns:xlink`.
- Root `<svg>` with default SVG namespace and `xmlns:xlink`.
- Graph structure uses `<g>`, `<polygon>`, `<text>`, `<path>`, `<title>`, comments, and HTML-escaped edge labels.

**Dependencies**
- Depends on SVG DTD reference and namespace semantics.
- Consumed by qxmlstream tests that compare produced events to `.ref`.

**Integration role**
- Stress fixture for namespace, DTD, comment, and whitespace-sensitive parsing in one file.
- Provides realistic, non-trivial hierarchy for regression coverage.

**Risks**
- External DTD/system ID can create environment-sensitive behavior if resolver/network policy changes.
- Formatting/whitespace edits can change expected `Characters( whitespace text=...)` events.
- Encoded edge labels (`&#45;`) and dense graph data can hide accidental fixture edits.

**Study notes**
- `.xml` and `.ref` should be updated together.
- Keep exact spacing and namespace declarations unless test intent is to change parser expectations.

---

### FILE: `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/data/spaceBracket.ref`

**Purpose**
- Minimal expected event stream for a tiny text-content edge case.

**Important symbols/configuration**
- `StartElement("p")` then `Characters(text=" ]")` then `EndElement("p")`.
- Confirms leading space + bracket character are preserved as plain character data.

**Dependencies**
- Paired input fixture: `spaceBracket.xml`.

**Integration role**
- Guards against regressions in tokenization of simple character content with bracket-like punctuation.

**Risks**
- Small but strict: any whitespace normalization change can fail this test.

**Study notes**
- Useful sanity fixture when debugging text-node trimming/collapsing behavior.

---

### FILE: `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/data/spaceBracket.xml`

**Purpose**
- Input XML for the `spaceBracket.ref` expected stream.

**Important symbols/configuration**
- Content is exactly `<p> ]</p>` (single leading space before `]`).

**Dependencies**
- Directly mapped to `spaceBracket.ref` expectations.

**Integration role**
- Low-complexity fixture for precise character-data preservation tests.

**Risks**
- Editors/formatters that trim or normalize inline whitespace can silently invalidate the test.

**Study notes**
- Keep byte-level text content stable; this fixture exists specifically for that nuance.


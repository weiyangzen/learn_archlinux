# Research: sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/matrix.html

Source group: `group-015376-17c2f8b18147`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/matrix.html`

**Purpose**
- Static coverage matrix for XML conformance cases used by Qt’s `qxmlstream` test corpus.
- Maps XML spec rules to concrete test IDs (well-formedness, validity, DTD, entities, character classes, etc.).

**Important symbols / configuration**
- Table schema: `Section | Type | Purpose | Level | XML Test(s)`.
- `Level` mostly uses `one` and `one-errata` (likely XML 1.0 + errata targeting).
- Test ID families indicate provenance/scope, e.g. `ibm-*`, `o-*`, `sun-*`, `valid-*`, `not-wf-*`, `valid-not-sa-*`, `valid-ext-sa-*`.
- Many rows contain `????`, indicating unmapped or missing test references.
- Content quality is legacy/hand-maintained: frequent typos, duplicate statements, inconsistent naming.

**Dependencies**
- Direct: none beyond static HTML rendering.
- Indirect: depends on availability of referenced XML test files in the XML Test Suite tree; this page is only an index, not executable test logic.

**Integration role**
- Human-oriented spec-to-test traceability artifact inside Qt test sources.
- Useful for auditing parser coverage and locating which files test a specific XML grammar rule.
- Likely not authoritative for execution; actual pass/fail behavior comes from test harness and underlying XML files.

**Risks**
- Drift risk: matrix can become inconsistent with real test files.
- `????` entries represent explicit coverage/documentation gaps.
- Inconsistent IDs/typos may mislead maintainers during gap analysis.
- HTML is non-strict (e.g., `<br></br>` usage), fine in browsers but brittle for strict machine parsing.

**Study notes**
- Treat this file as a navigation/coverage map, not ground truth for parser behavior.
- For any rule, verify by opening the referenced XML case(s) and corresponding Qt test driver expectations.
- High-value follow-up: enumerate `????` rows and reconcile against existing corpus filenames to find missing mappings or missing tests.


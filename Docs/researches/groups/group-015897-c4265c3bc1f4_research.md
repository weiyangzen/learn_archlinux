### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/valid/P87/ibm87v01.xml`

**Purpose**
- Conformance input for XML-Test-Suite (IBM case) under `valid/P87`.
- Explicitly exercises XML 1.0 production **87** (historically `CombiningChar`) by placing many legal combining-character code points/ranges in a **PI target name**.
- Expected behavior: parser accepts document as well-formed/valid for this rule set.

**Important symbols / configuration**
- XML declaration: `version="1.0" encoding="UTF-8"`.
- Internal DTD subset declares `book` as `ANY`, then includes a processing instruction:
  - `<?NAME_... This is a PI target ?>`
  - The target token encodes many range markers like `300-̀`, `345-ͅ`, etc., covering legal chars for P87.
- Root instance is minimal: `<book/>`.

**Dependencies**
- Depends on UTF-8 decoding correctness.
- Depends on XML name-character classification logic (especially combining chars allowed in `NameChar` contexts).
- In Qt context, this is consumed by qxmlstream/xml conformance test harness from bundled XML-Test-Suite files.

**Integration role**
- Acts as a positive test vector: should parse successfully without name-token errors.
- Helps guard against regressions in Unicode category tables and XML-name validation in stream parsing.

**Risks / edge cases**
- Easy to break if parser uses outdated or mismatched XML Unicode tables.
- Combining marks are visually subtle; debugging failures from logs can be hard.
- Any normalization or accidental text rewriting of this file can invalidate the test intent.
- The case appears tightly tied to specific XML-Test-Suite production numbering; misreading spec edition can cause false assumptions.

**Study notes**
- If this test fails, inspect PI target tokenization and `NameChar` checks first.
- Compare behavior against nearby `P87` valid/invalid corpus cases to isolate table vs lexer issues.
- Preserve file bytes exactly (no editor normalization) when modifying or migrating tests.

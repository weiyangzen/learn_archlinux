### FILE: `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/valid/P03/ibm03v01.xml`

**Purpose**
- Valid XML conformance sample targeting XML production `03` (whitespace class), from IBM XML Test Suite data used by Qt’s `qxmlstream` tests.
- Verifies that a document remains valid when specific legal whitespace characters appear in DTD/PI context.

**Important symbols/configuration**
- XML declaration: `version="1.0"`, `encoding="UTF-8"`.
- Internal DTD subset with:
  - `<!ELEMENT book ANY>`
  - A PI-like construct with target `NAME_20-` and payload containing markers/literals for whitespace code points (`#x20`, `#x09`, `#x0D`, `#x0A`), matching the comment.
- Root instance: `<book/>`.

**Dependencies**
- XML parser behavior for:
  - DTD internal subset parsing.
  - Processing-instruction tokenization.
  - XML 1.0 whitespace rules (production 03).
- Correct preservation/interpretation of control whitespace characters and line endings.

**Integration role**
- Acts as a “known-valid” fixture in the XML conformance corpus under QtBase auto tests.
- Helps ensure `QXmlStreamReader`-related parsing logic accepts legal whitespace characters in specification-sensitive locations.

**Risks**
- Line-ending normalization (especially CR `#x0D`) can silently change test semantics across platforms or tooling.
- Editors/formatters may replace tabs or normalize whitespace, invalidating the intended conformance signal.
- If DTD handling is disabled in a test path, this case may provide reduced coverage.

**Study notes**
- Treat this file as whitespace-sensitive test data; avoid reformatting.
- When debugging failures, inspect raw bytes/line endings rather than rendered text.
- Cross-check expected behavior against XML 1.0 production 03 (`S`) constraints.

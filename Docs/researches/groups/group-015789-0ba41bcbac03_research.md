## FILE: `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/valid/P47/ibm47v01.xml`

**Purpose**
- Valid XML conformance fixture (IBM test suite, “valid/P47”) for DTD content-model grammar coverage.
- Exercises XML content model constructs tied to productions noted in comment (`P47,P48,P49,P50`) via many `<!ELEMENT ...>` declarations.

**Important symbols / configuration**
- Internal DTD declares:
  - `root (a,b)`, `a EMPTY`, `b (#PCDATA|c)*`
  - `c/d/e/f ANY`
  - `child0`…`child8` with varied patterns: sequence `,`, choice `|`, grouping `()`, and quantifiers `? * +`.
- Instance document body is minimal:
  - `<root><a/><b><c></c>content...</b></root>`
- Comment marks file as a valid test case.

**Dependencies**
- Depends on XML 1.0 parser support for internal subset DTD syntax and well-formedness.
- For full intended value, requires validation-capable behavior (or test harness logic that inspects DTD-related parser handling).

**Integration role**
- Acts as a static input artifact in Qt `qxmlstream` XML test suite.
- Primarily a regression/conformance sample to ensure parser/test infrastructure accepts complex content-model declarations without rejecting a valid document.

**Risks / edge points**
- Many `child*` declarations are not instantiated in the document body; coverage is declaration parsing, not runtime element-instance matching for those patterns.
- If running in non-validating mode, semantic DTD validity checks may be limited, reducing coverage to syntax acceptance.
- Mixed content in `b` (`#PCDATA|c` with text + `<c>`) is intentional and should remain preserved.

**Study notes**
- Useful as a compact reference for DTD content-model operator combinations.
- Good companion case when comparing parser behavior between:
  1. DTD declaration parsing,
  2. validating vs non-validating modes,
  3. mixed-content handling in `(#PCDATA|name)*`.

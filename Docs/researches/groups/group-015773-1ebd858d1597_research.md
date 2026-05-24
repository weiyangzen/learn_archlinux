## FILE: `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/valid/P42/ibm42v01.xml`

### Purpose
Valid-conformance XML sample for `qxmlstream` test suite (IBM XML test set, case `P42`).  
It exercises acceptance of an end tag written with internal whitespace: `</c >`.

### Important symbols / configuration
- XML declaration: `<?xml version="1.0"?>`
- Internal DTD:
  - `root` must contain `(a,b)`
  - `a` is `EMPTY`
  - `b` allows mixed content `(#PCDATA|c)*`
  - `c` is `ANY`
- Instance content:
  - `<root><a/><b> ... <c></c > ... text ... </b></root>`
  - Includes indentation/newlines and inline text after `</c >`.

### Dependencies
- Depends on XML 1.0 parsing rules and DTD-aware validity checks in the test harness.
- No code-level dependencies inside the file; consumed by Qt’s XML conformance test runner.

### Integration role
- Acts as a **valid** fixture in `qtbase` XML stream parser regression/conformance coverage.
- Ensures parser behavior aligns with XML grammar tolerance for whitespace before `>` in end tags.

### Risks / edge cases
- Parsers that incorrectly reject `</c >` as malformed will fail this valid test.
- Mixed content and formatting whitespace can affect token/text-node expectations if tests assert exact text events.
- DTD-validity assumptions matter; running in non-validating mode may change what is actually being checked.

### Study notes
- Useful when debugging strictness around end-tag lexing.
- Pair with neighboring `P42` invalid/variant cases (if present) to confirm boundary between valid and invalid end-tag forms.
- When tracing failures, inspect both tokenizer behavior and higher-level stream event normalization of whitespace.

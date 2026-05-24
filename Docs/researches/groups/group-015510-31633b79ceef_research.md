### [ibm24n01.xml](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P24/ibm24n01.xml)
- **Purpose:** Negative XML well-formedness case for XML declaration `VersionInfo` (missing `VersionNum` after `version=`).
- **Important symbols/config:** `<?xml version= ?>`, minimal internal DTD `<!ELEMENT doc EMPTY>`, root `<doc/>`.
- **Dependencies:** XML parser must implement XML declaration grammar; test harness that expects parse failure for `not-wf/P24`.
- **Integration role:** Conformance input for Qt `qxmlstream` regression/compat checks against malformed prolog handling.
- **Risks:** Parser might recover too leniently and accept empty/missing version value.
- **Study notes:** Validate emitted error position near declaration; ensure failure occurs before/independent of DTD/root parsing.

### [ibm24n02.xml](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P24/ibm24n02.xml)
- **Purpose:** Tests missing required whitespace `S` between `<?xml` and `version`.
- **Important symbols/config:** `<?xmlversion='1.0' ?>` (token run-together).
- **Dependencies:** Lexer/tokenizer correctness for XML declaration start.
- **Integration role:** Guards strict token boundary enforcement in `qxmlstream` XML decl parser.
- **Risks:** Implementations that normalize/auto-split tokens may wrongly pass.
- **Study notes:** Compare behavior with permissive parsers; expected hard failure at declaration start.

### [ibm24n03.xml](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P24/ibm24n03.xml)
- **Purpose:** Tests missing `Eq` in `VersionInfo`.
- **Important symbols/config:** `<?xml version'1.0' ?>` (no `=`).
- **Dependencies:** Attribute-like assignment parsing in XML declaration.
- **Integration role:** Ensures parser rejects malformed `version` assignment syntax.
- **Risks:** If parser tolerates omitted `=`, this weakens standards compliance.
- **Study notes:** Check error classification/message for malformed declaration vs generic prolog error.

### [ibm24n04.xml](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P24/ibm24n04.xml)
- **Purpose:** Tests incorrect component order in `VersionInfo`.
- **Important symbols/config:** `<?xml '1.0'=version ?>` (value and name reversed).
- **Dependencies:** Strict grammar ordering enforcement (`version` keyword first, then `=` then literal).
- **Integration role:** Regression guard against loose/procedural parsing of declaration fields.
- **Risks:** Naive parser might parse by pattern matching quoted literal + identifier and misaccept.
- **Study notes:** Confirm parser does not attempt “reordering fixups.”

### [ibm24n05.xml](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P24/ibm24n05.xml)
- **Purpose:** Another wrong-order case for `VersionInfo`.
- **Important symbols/config:** `<?xml version'1.0'= ?>` (`version`, then literal, then `=`).
- **Dependencies:** Same declaration grammar checks as above.
- **Integration role:** Broadens malformed-order coverage for parser robustness.
- **Risks:** Parser with weak state transitions could consume tokens incorrectly and continue.
- **Study notes:** Useful to test deterministic fail point after `version` token.

### [ibm24n06.xml](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P24/ibm24n06.xml)
- **Purpose:** Verifies case sensitivity of `version` pseudo-attribute name.
- **Important symbols/config:** `<?xml Version='1.0' ?>` (capital `V`).
- **Dependencies:** XML declaration keyword matching must be exact/lowercase.
- **Integration role:** Prevents accidental case-insensitive handling in `qxmlstream`.
- **Risks:** Locale/casefold bugs may allow invalid capitalization.
- **Study notes:** Cross-check with XML name case rules; declaration keyword here is fixed-form.

### [ibm24n07.xml](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P24/ibm24n07.xml)
- **Purpose:** Additional case-sensitivity negative test.
- **Important symbols/config:** `<?xml versioN='1.0' ?>` (capital `N` at end).
- **Dependencies:** Exact token comparison for `version`.
- **Integration role:** Complements previous file to ensure no partial/case-insensitive acceptance.
- **Risks:** Parsers doing prefix-only checks (`versio`) could mis-handle this.
- **Study notes:** Helps validate full-token validation path, not just first-character check.

### [ibm24n08.xml](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P24/ibm24n08.xml)
- **Purpose:** Tests mismatched quote delimiters in version literal.
- **Important symbols/config:** `<?xml version='1.0" ?>` (opens `'`, closes `"`).
- **Dependencies:** Quoted literal scanner in declaration parsing.
- **Integration role:** Ensures strict quote pairing before entering document body.
- **Risks:** Lenient scanners may terminate on first quote of any type.
- **Study notes:** Confirm precise lexical error and no cascading parse of DTD/root.

### [ibm24n09.xml](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P24/ibm24n09.xml)
- **Purpose:** Tests unterminated quoted version literal.
- **Important symbols/config:** `<?xml version='1.0 ?>` (missing closing `'`).
- **Dependencies:** End-of-token/end-of-PI handling in prolog scanner.
- **Integration role:** Detects declaration unterminated-literal failures in `qxmlstream` conformance runs.
- **Risks:** Parser may over-read into subsequent markup, causing misleading downstream errors.
- **Study notes:** Verify first reported fault is unclosed quote in declaration, not DTD/root syntax.

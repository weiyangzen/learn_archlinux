### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/valid/P64/ibm64v01.dtd`
- **Purpose:** External DTD fixture for IBM XML Conformance **valid** test of XML Production 64 (`ignoreSectContents` / ignored conditional sections).
- **Important symbols/config:**
  - `<![IGNORE[ ... ]]>` ignored conditional section.
  - Internal ignored text includes `<!ok` to ensure non-delimiter markup-like text is ignored.
  - `<!ELEMENT doc EMPTY>` exists before ignore section but is not used by paired XML.
- **Dependencies:** Consumed via `SYSTEM "ibm64v01.dtd"` from `ibm64v01.xml`; requires DTD-aware parser behavior.
- **Integration role:** Verifies parser balances `<![` / `]]>` inside ignored sections and does not mis-parse ignored content.
- **Risks:** Over-eager tokenization inside `IGNORE` may produce false syntax errors; element decl mismatch (`doc` vs `animal`) would matter only if XML lacked its own `animal` declaration.
- **Study notes:** This is a positive conformance case: syntactically tricky ignored content must still parse successfully.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/valid/P64/ibm64v01.xml`
- **Purpose:** Driver XML document for Pattern 1 of Production 64 valid tests.
- **Important symbols/config:**
  - `<!DOCTYPE animal SYSTEM "ibm64v01.dtd" [ <!ELEMENT animal ANY> ]>`
  - Internal subset declares `animal`, ensuring document validity independent of external `doc` declaration.
- **Dependencies:** External DTD file `ibm64v01.dtd`; XML parser with DOCTYPE/external subset support.
- **Integration role:** Asserts that loading a DTD containing ignored conditional content does not break normal document parse.
- **Risks:** Non-validating parsers or disabled external DTD loading may reduce coverage of the intended edge case.
- **Study notes:** The internal subset is the stabilizer; the test focus is external ignored-section parsing, not content model strictness.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/valid/P64/ibm64v02.dtd`
- **Purpose:** External DTD fixture for Pattern 2, testing nested ignore-section delimiters within an `IGNORE` block.
- **Important symbols/config:**
  - Starts with XML declaration-like header (`version`, `encoding='UTF-8'`).
  - Outer `<![IGNORE[ ... ]]>` contains nested `<![ ... ]]>` pair.
  - Nested section contains `<!ELEMENT animal EMPTY>` but remains ignored.
- **Dependencies:** Referenced by `ibm64v02.xml`.
- **Integration role:** Exercises parser handling of balanced nested ignore delimiters (`<![` / `]]>`) required by Production 64.
- **Risks:** Incorrect nesting depth tracking can cause premature section termination or parse failure.
- **Study notes:** Key assertion is delimiter balancing logic, not declaration semantics inside ignored content.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/valid/P64/ibm64v02.xml`
- **Purpose:** Driver XML for Pattern 2 valid test.
- **Important symbols/config:**
  - External subset: `SYSTEM "ibm64v02.dtd"`.
  - Internal subset: `<!ELEMENT animal ANY>` to guarantee usable root declaration.
- **Dependencies:** `ibm64v02.dtd`.
- **Integration role:** Confirms qxmlstream/XML parser accepts document when external DTD contains nested ignored delimiters.
- **Risks:** If external subset is skipped, parser may “pass” without truly testing Production 64 behavior.
- **Study notes:** Same harness pattern as v01, with a more complex ignored-section structure in DTD.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/valid/P64/ibm64v03.dtd`
- **Purpose:** External DTD fixture for Pattern 3, extending nested ignored-section complexity.
- **Important symbols/config:**
  - XML declaration-like header with UTF-8 encoding.
  - One outer `<![IGNORE[` block containing multiple nested `<![ ... ]]>` segments.
  - Ignored declarations include `animal`, `tiger`, `abc` element declarations.
- **Dependencies:** Referenced by `ibm64v03.xml`.
- **Integration role:** Stress-tests repeated nested delimiter balancing in ignored conditional content.
- **Risks:** Parser state-machine bugs (stack under/overflow, incorrect resume after nested block) can surface here.
- **Study notes:** Text markers (`begin`, `nesting`, `end`) are inert; only delimiter structure is semantically important.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/valid/P64/ibm64v03.xml`
- **Purpose:** Driver XML for Pattern 3 valid case.
- **Important symbols/config:**
  - `<!DOCTYPE animal SYSTEM "ibm64v03.dtd" [ <!ELEMENT animal ANY> ]>`.
  - Simple `<animal>` instance body to keep focus on DTD parsing.
- **Dependencies:** `ibm64v03.dtd`.
- **Integration role:** End-to-end confirmation that even heavily nested ignored sections in external DTD do not invalidate parse.
- **Risks:** Test value depends on parser being configured to read/process external DTD subsets.
- **Study notes:** Minimal instance content is intentional; this is a grammar conformance probe, not a data-model test.

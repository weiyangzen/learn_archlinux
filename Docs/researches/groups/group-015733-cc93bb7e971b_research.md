### FILE: `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/valid/P32/ibm32v01.dtd`
- **Purpose**: Defines a minimal external DTD used to test defaulted/fixed attribute behavior under `standalone="no"`.
- **Important symbols/configuration**:
  - `<!ELEMENT animal EMPTY>`
  - `<!ATTLIST animal color CDATA #FIXED "yellow">` (`color` is fixed and externally declared)
- **Dependencies**: Consumed by `ibm32v01.xml` via external SYSTEM identifier.
- **Integration role**: Supplies external default/fixed attribute metadata that a validating/DTD-aware parser may apply to `<animal/>`.
- **Risks**: Non-validating or limited DTD processing may skip fixed attribute defaulting, causing behavioral differences across parser modes.
- **Study notes**: Good probe for whether attribute augmentation from external subset is performed when standalone is explicitly `no`.

### FILE: `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/valid/P32/ibm32v01.xml`
- **Purpose**: Valid XML instance for VC (Validity Constraint) around standalone declaration with absent externally defaulted attribute.
- **Important symbols/configuration**:
  - XML declaration: `standalone="no"`
  - DOCTYPE: `SYSTEM "ibm32v01.dtd"`
  - Instance: `<animal/>` (no explicit `color`)
- **Dependencies**: Requires `ibm32v01.dtd` for fixed/default attribute declaration.
- **Integration role**: Confirms this case is valid when external declarations may affect infoset and standalone is `no`.
- **Risks**: If test harness compares raw lexical form rather than post-DTD infoset, expected outcomes can be misread.
- **Study notes**: Focus on parser reporting/normalization of implicit `color="yellow"` if exposed.

### FILE: `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/valid/P32/ibm32v02.dtd`
- **Purpose**: External DTD defining content model and general entity for external entity substitution test.
- **Important symbols/configuration**:
  - `<!ELEMENT animal (#PCDATA)>`
  - `<!ENTITY animal_content "This is a yellow tiger">`
- **Dependencies**: Referenced by `ibm32v02.xml`.
- **Integration role**: Provides external general entity used inside element character content.
- **Risks**: Entity expansion policy differences (security settings, non-expansion mode) may alter observed output.
- **Study notes**: Distinguish between well-formed parsing and full entity replacement behavior in qxmlstream test mode.

### FILE: `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/valid/P32/ibm32v02.xml`
- **Purpose**: Validates external entity reference usage with `standalone="no"`.
- **Important symbols/configuration**:
  - `standalone="no"`
  - `<!DOCTYPE animal SYSTEM "ibm32v02.dtd">`
  - `<animal>&animal_content;</animal>`
- **Dependencies**: `ibm32v02.dtd` for `animal_content` definition.
- **Integration role**: Exercises parser handling of externally declared entity references in content.
- **Risks**: If external subset loading is disabled, entity may be unresolved/error depending on parser settings.
- **Study notes**: Useful to verify token stream distinctions (`EntityReference` vs expanded text) in Qt XML stream APIs.

### FILE: `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/valid/P32/ibm32v03.dtd`
- **Purpose**: Tests normalization/character-reference handling in a fixed attribute value declared externally.
- **Important symbols/configuration**:
  - `<!ELEMENT animal EMPTY>`
  - `<!ATTLIST animal class CDATA #FIXED "&#41;">` (`&#41;` = `)`)
- **Dependencies**: Referenced by `ibm32v03.xml`.
- **Integration role**: Ensures external attribute defaults requiring normalization are acceptable with standalone `no`.
- **Risks**: Incorrect normalization timing (before/after fixed-value comparison) can cause false validity failures.
- **Study notes**: Check whether parser exposes normalized literal `)` rather than raw character reference text.

### FILE: `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/valid/P32/ibm32v03.xml`
- **Purpose**: XML instance omitting an externally fixed attribute that needs normalization.
- **Important symbols/configuration**:
  - `standalone="no"`
  - External DTD link to `ibm32v03.dtd`
  - `<animal/>` without `class`
- **Dependencies**: `ibm32v03.dtd` for fixed `class` value.
- **Integration role**: Pairs with DTD to validate that normalized external fixed values are permitted in standalone-no documents.
- **Risks**: Parser that skips DTD attribute augmentation may not exercise intended VC path.
- **Study notes**: Compare behavior against similar case `ibm32v01` (plain fixed string vs character reference normalization).

### FILE: `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/valid/P32/ibm32v04.dtd`
- **Purpose**: Defines mixed content plus `xml:space` default to test whitespace handling with standalone `no`.
- **Important symbols/configuration**:
  - `<!ELEMENT animal (#PCDATA|a)* >`
  - `<!ELEMENT a EMPTY>`
  - `<!ATTLIST animal xml:space (default|preserve) 'preserve'>`
- **Dependencies**: Referenced by `ibm32v04.xml`.
- **Integration role**: External declaration influences whitespace semantics (`xml:space='preserve'`) in mixed content.
- **Risks**: Parsers may not apply external default attribute, leading to whitespace treatment differences in downstream logic.
- **Study notes**: Good case for checking how stream reader reports ignorable/significant whitespace in mixed content context.

### FILE: `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/valid/P32/ibm32v04.xml`
- **Purpose**: Valid standalone-no sample with mixed content and embedded empty child plus surrounding whitespace/newlines.
- **Important symbols/configuration**:
  - `standalone="no"`
  - External DTD `ibm32v04.dtd`
  - Content includes line breaks/spaces around `<a/>`
- **Dependencies**: Depends on DTD for mixed-content grammar and default `xml:space`.
- **Integration role**: Exercises whitespace preservation/normalization path under externally supplied `xml:space` default.
- **Risks**: Serialization round-trip tests may be fragile if they assume exact lexical whitespace rather than logical content model behavior.
- **Study notes**: Track whether test expectations are token-based (events) or string-based (exact text), since that changes pass/fail sensitivity.

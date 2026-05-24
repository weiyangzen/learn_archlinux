## `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/valid/P61/ibm61v01.dtd`

- **Purpose:** External DTD fixture for XML 1.0 Production 61 (conditional sections), exercising `INCLUDE`.
- **Important symbols/config:**
- `<![INCLUDE[ ... ]]>` conditional section.
- `<!ELEMENT tiger EMPTY>`
- `<!ELEMENT animal ANY>`
- **Dependencies:** Loaded by `ibm61v01.xml` via `SYSTEM "ibm61v01.dtd"`.
- **Integration role:** Provides element declarations that make the paired instance document structurally valid.
- **Risks/edge cases:** Parsers that mishandle conditional sections may ignore included declarations or reject valid syntax.
- **Study notes:** In P61, `INCLUDE` means declarations inside the section are active and parsed normally.

## `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/valid/P61/ibm61v01.xml`

- **Purpose:** Valid XML instance testing that declarations from an `INCLUDE` conditional section are honored.
- **Important symbols/config:**
- `<!DOCTYPE animal SYSTEM "ibm61v01.dtd">`
- Root `<animal>` containing `<tiger/>`
- **Dependencies:** Requires `ibm61v01.dtd` resolution from same directory.
- **Integration role:** Positive test case in IBM XML conformance set used by Qt `qxmlstream` tests.
- **Risks/edge cases:** Fails if external subset is not read or if `INCLUDE` content is not applied.
- **Study notes:** Validity hinges on DTD declaring both `animal` and `tiger`; this file itself has no internal subset fallback.

## `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/valid/P61/ibm61v02.dtd`

- **Purpose:** External DTD fixture for Production 61, exercising `IGNORE`.
- **Important symbols/config:**
- `<![IGNORE[ ... ]]>` containing `<!ELEMENT animal ANY>`
- **Dependencies:** Loaded by `ibm61v02.xml`.
- **Integration role:** Ensures ignored conditional content does not contribute declarations.
- **Risks/edge cases:** Incorrect parser behavior may wrongly process ignored markup as real declarations.
- **Study notes:** `IGNORE` content is skipped as declarations; this sets up reliance on internal subset in the XML file.

## `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/valid/P61/ibm61v02.xml`

- **Purpose:** Valid XML instance proving that ignored external declarations are not required when internal subset supplies needed declarations.
- **Important symbols/config:**
- `<!DOCTYPE animal SYSTEM "ibm61v02.dtd" [ <!ELEMENT animal EMPTY> ]>`
- Instance `<animal/>`
- **Dependencies:** External DTD `ibm61v02.dtd` plus internal subset declaration.
- **Integration role:** Companion positive test for conditional-section parsing and DTD declaration sourcing.
- **Risks/edge cases:** Parser bugs around external/internal subset handling could misattribute `animal` declaration source.
- **Study notes:** This case isolates `IGNORE` behavior while preserving validity via internal subset `<!ELEMENT animal EMPTY>`.

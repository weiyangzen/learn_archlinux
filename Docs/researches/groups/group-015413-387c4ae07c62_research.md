### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/invalid/P32/ibm32i01.dtd`
- **Purpose**: External DTD fragment used to trigger a standalone-validity failure scenario.
- **Important symbols/configuration**:  
  - `<!ATTLIST animal color CDATA #FIXED "yellow">` defines a fixed default attribute value in *external* markup.
- **Dependencies**: Consumed by `ibm32i01.xml` via `SYSTEM "ibm32i01.dtd"`.
- **Integration role**: Supplies the external defaulted/fixed attribute declaration that is disallowed for `standalone="yes"` docs under this test condition.
- **Risks**: Parser behavior can vary if standalone VC checks are not enforced distinctly from well-formedness checks.
- **Study notes**: Key detail is external attribute defaulting/fixed declaration, not element structure complexity.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/invalid/P32/ibm32i01.xml`
- **Purpose**: Invalid XML test case for XML 1.0 standalone document declaration constraints (IBM P32 case).
- **Important symbols/configuration**:
  - XML declaration: `standalone="yes"`.
  - Internal subset declares `<!ELEMENT animal EMPTY>`.
  - External DTD is referenced and contributes fixed attribute declaration.
  - Instance `<animal/>` omits `color`, forcing reliance on external fixed/default semantics.
- **Dependencies**: Requires `ibm32i01.dtd`; interpreted by Qt XML stream test harness.
- **Integration role**: Negative test input expected to fail standalone validity checks.
- **Risks**: If harness only checks parsing success/failure without classifying validity reason, regressions in standalone handling may go unnoticed.
- **Study notes**: This case isolates the “external attribute default/fixed declaration + standalone yes” rule with minimal content.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/invalid/P32/ibm32i03.dtd`
- **Purpose**: External declaration for attribute normalization-related standalone invalidity.
- **Important symbols/configuration**:
  - `<!ATTLIST animal class NMTOKEN #IMPLIED>`: `NMTOKEN` type implies normalization constraints.
- **Dependencies**: Referenced by `ibm32i03.xml`.
- **Integration role**: External typing declaration makes attribute value normalization depend on external markup, conflicting with `standalone="yes"` test intent.
- **Risks**: Subtle parser differences in whitespace normalization for tokenized attributes can affect expected outcome.
- **Study notes**: Focus is attribute *type* in external DTD, not default value presence.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/invalid/P32/ibm32i03.xml`
- **Purpose**: Invalid standalone case involving external attribute type declaration and whitespace-heavy value.
- **Important symbols/configuration**:
  - `standalone="yes"`.
  - `animal` element declared internally as `EMPTY`.
  - Attribute instance: `class="   NMTOKEN_with_leading_and_trailing_space\t "` with leading/trailing whitespace.
- **Dependencies**: Uses `ibm32i03.dtd` for `NMTOKEN` typing.
- **Integration role**: Tests whether parser correctly rejects/flags standalone conflicts when external declarations affect attribute normalization.
- **Risks**: Tabs/spaces normalization edge cases may produce implementation-dependent diagnostics if not aligned to spec handling.
- **Study notes**: Good specimen for studying normalization pipeline (raw value -> normalized token) under standalone constraints.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/invalid/P32/ibm32i04.dtd`
- **Purpose**: External element-content model declaration used in whitespace/standalone invalidity scenario.
- **Important symbols/configuration**:
  - `<!ELEMENT animal (a,b,c)>` enforces element-only content model.
  - Child declarations: `a ANY`, `b EMPTY`, `c EMPTY`.
- **Dependencies**: Referenced by `ibm32i04.xml`.
- **Integration role**: External content model is essential to classifying certain whitespace as invalid/significant under standalone constraints.
- **Risks**: Mixed interpretation of ignorable whitespace vs character data may differ if parser does not correctly combine content model + standalone rules.
- **Study notes**: Central lever is `animal` element-only model being external, not child element definitions themselves.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/invalid/P32/ibm32i04.xml`
- **Purpose**: Invalid standalone test where external element-only declaration interacts with whitespace in content.
- **Important symbols/configuration**:
  - `standalone='yes'`.
  - Internal subset defines `xml:space` attribute default `'preserve'` for `animal`.
  - Document body includes line breaks/spaces around child elements and text in `<a>`.
- **Dependencies**: Requires `ibm32i04.dtd` for `animal (a,b,c)` model.
- **Integration role**: Exercises parser handling of whitespace when element-only content model comes from external subset in standalone document.
- **Risks**:
  - Confusion between whitespace inside `<a>` text (allowed by `a ANY`) and inter-element whitespace in `animal` (sensitive under element-only model).
  - Potential false pass if parser ignores standalone validity layer.
- **Study notes**: This case is useful for separating well-formed parsing from standalone validity enforcement tied to external declarations.

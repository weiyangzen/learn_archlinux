### [ibm60n01.xml](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P60/ibm60n01.xml)
- Purpose: Negative syntax case for XML Production 60 (`DefaultDecl`) using wrong keyword case.
- Important symbols/config: `<!ATTLIST one chapter CDATA #required>` (`#required` should be uppercase `#REQUIRED`).
- Dependencies: Internal DTD parsing for `ATTLIST` declarations.
- Integration role: Ensures Qt XML test harness rejects case-incorrect DTD default-decl keywords.
- Risks: Parsers with lenient/case-insensitive DTD handling may incorrectly accept this.
- Study notes: XML DTD keywords are case-sensitive; this test isolates only that rule.

### [ibm60n02.xml](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P60/ibm60n02.xml)
- Purpose: Negative syntax case for `#IMPLIED` with incorrect capitalization.
- Important symbols/config: `#Implied` is invalid tokenization for `DefaultDecl`.
- Dependencies: Same DTD attribute-default parser path as other P60 tests.
- Integration role: Guards strict keyword recognition in parser grammar.
- Risks: False pass if tokenizer normalizes case.
- Study notes: Useful pair with `ibm60n01.xml` to verify each default keyword separately.

### [ibm60n03.xml](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P60/ibm60n03.xml)
- Purpose: Negative syntax case using invalid `DefaultDecl` token.
- Important symbols/config: `!IMPLIED` uses `!` instead of required `#`.
- Dependencies: DTD lexical scanning and grammar validation.
- Integration role: Confirms parser rejects malformed declaration prefix characters.
- Risks: Overly permissive scanners may treat this as recoverable noise.
- Study notes: Tests character-level correctness, not semantic attribute behavior.

### [ibm60n04.xml](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P60/ibm60n04.xml)
- Purpose: Negative syntax case for incomplete `#FIXED` default declaration.
- Important symbols/config: `#FIXED` appears without required following default value literal.
- Dependencies: DTD `ATTLIST` grammar requiring `#FIXED S AttValue`.
- Integration role: Verifies strict completeness checks for fixed defaults.
- Risks: Parser may defer/error late instead of failing declaration parse immediately.
- Study notes: Good for pinpointing missing-value diagnostics.

### [ibm60n05.xml](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P60/ibm60n05.xml)
- Purpose: Negative syntax case for spacing requirement in `#FIXED` declarations.
- Important symbols/config: `#FIXED"Introduction"` lacks required whitespace between keyword and value.
- Dependencies: DTD tokenizer handling required `S` separator tokens.
- Integration role: Prevents acceptance of compact but nonconformant DTD syntax.
- Risks: Tokenizers that allow implicit separation may misclassify as valid.
- Study notes: Targets lexical boundary rules rather than keyword identity.

### [ibm60n06.xml](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P60/ibm60n06.xml)
- Purpose: Negative syntax case for wrong `DefaultDecl` ordering.
- Important symbols/config: `"Introduction" #FIXED` is reversed; valid form is `#FIXED "Introduction"`.
- Dependencies: DTD production-order enforcement.
- Integration role: Confirms parser respects formal grammar sequence, not just token presence.
- Risks: Parsers performing loose post-parse normalization could accept incorrect order.
- Study notes: Complements `ibm60n04/05` by testing structural order, not missing pieces.

### [ibm60n07.xml](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P60/ibm60n07.xml)
- Purpose: Negative well-formedness case for attribute value entity replacement text containing `<`.
- Important symbols/config: `<!ENTITY avalue "<Introduction">` then `chapter="&avalue;"`.
- Dependencies: Internal entity declaration/expansion in attribute values plus WFC enforcement.
- Integration role: Tests that parser rejects attribute values whose expanded text includes raw `<`.
- Risks: Incorrect entity-expansion validation can enable malformed attribute content acceptance.
- Study notes: This is a WFC-focused case (comment says WFC), distinct from pure `ATTLIST` syntax checks.

### [ibm60n08.xml](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P60/ibm60n08.xml)
- Purpose: Negative syntax case for multiple default declarations on one attribute.
- Important symbols/config: `#REQUIRED #IMPLIED` illegally combines mutually exclusive `DefaultDecl` forms.
- Dependencies: DTD grammar cardinality checks for single default declaration.
- Integration role: Ensures parser rejects duplicate/conflicting attribute default-type specifiers.
- Risks: If parser only checks first token, trailing invalid default token may be ignored.
- Study notes: Strong regression guard for “accept-first-ignore-rest” parser bugs across DTD parsing.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/invalid/P68/ibm68i01.dtd`
- Purpose: Invalid DTD case for XML VC `Entity Declared` (P68), using an undeclared general entity in an attribute default.
- Important symbols/configuration:
  - `<!ENTITY ge1 "abcdef">` declares `ge1`.
  - `<!ATTLIST a attr1 CDATA "&ge2;">` references `ge2` (never declared).
  - `<!ELEMENT a EMPTY>` defines element used by the instance.
- Dependencies: Loaded as external DTD by `ibm68i01.xml`.
- Integration role: Should force parser error during DTD processing, regardless of runtime attribute value in document instance.
- Risks: Parser might incorrectly treat this as recoverable or delay checking until attribute default expansion use-site.
- Study notes: This is a mismatch/typo-style undeclared entity (`ge2` vs `ge1`), good for validating strict declaration checks.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/invalid/P68/ibm68i01.xml`
- Purpose: Host XML document that triggers invalid external DTD `ibm68i01.dtd`.
- Important symbols/configuration:
  - External subset: `SYSTEM "ibm68i01.dtd"`.
  - Internal subset only defines `root` content model.
  - Instance includes `<a attr1="xyz"/>`, but failure is DTD-level.
- Dependencies: Requires `ibm68i01.dtd`.
- Integration role: End-to-end harness input for qxmlstream/XML conformance invalid-case handling.
- Risks: Test runner could falsely attribute failure to element declaration ordering/content model instead of entity declaration validity.
- Study notes: Invalidity is independent of element usage frequency; undeclared entity in ATTLIST default is enough.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/invalid/P68/ibm68i02.dtd`
- Purpose: Invalid DTD testing forward reference of general entity in attribute default before declaration.
- Important symbols/configuration:
  - `<!ATTLIST a attr1 CDATA "&ge1;">` appears before `<!ENTITY ge1 "abcdef">`.
  - `<!ELEMENT a EMPTY>` present.
- Dependencies: Used by `ibm68i02.xml`.
- Integration role: Verifies parser enforces declaration-before-use constraints for this validity rule in DTD declarations.
- Risks: Some parsers may allow forward declaration behavior incorrectly (non-conformant leniency).
- Study notes: Contrasts with `ibm68i01.dtd`: here entity exists but too late, still invalid per test intent.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/invalid/P68/ibm68i02.xml`
- Purpose: XML instance paired with `ibm68i02.dtd` to exercise invalid forward entity-declaration order.
- Important symbols/configuration:
  - External subset `SYSTEM "ibm68i02.dtd"`.
  - Internal root declaration only.
  - Contains `<a attr1="xyz"/>`.
- Dependencies: Requires `ibm68i02.dtd`.
- Integration role: Invalid conformance fixture for external subset processing path.
- Risks: If harness suppresses external DTD loading, test may pass incorrectly.
- Study notes: Same structure as `ibm68i01.xml`; difference is entirely in DTD semantics.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/invalid/P68/ibm68i03.ent`
- Purpose: Invalid external parameter-entity payload containing undeclared general entity in ATTLIST default.
- Important symbols/configuration:
  - Declares `ge1`, defines `a`, then uses `&ge2;` in `attr1` default.
- Dependencies: Included via `%pe1;` in `ibm68i03.xml`.
- Integration role: Tests same VC but through parameter entity expansion path, not direct external DTD file.
- Risks: Parser may handle PE-expanded markup with different validation rigor than top-level DTD declarations.
- Study notes: Good coverage for entity resolution inside external PE text boundaries.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/invalid/P68/ibm68i03.xml`
- Purpose: XML document using internal subset + external parameter entity to trigger invalid declarations from `ibm68i03.ent`.
- Important symbols/configuration:
  - `standalone='no'` permits external declarations.
  - Declares `%pe1 SYSTEM "ibm68i03.ent"` and expands `%pe1;`.
- Dependencies: Requires `ibm68i03.ent`.
- Integration role: Exercises parser behavior for external PE inclusion in internal subset.
- Risks: Incorrect PE expansion order or external entity loading policy can mask expected invalidity.
- Study notes: Validity failure should occur while reading DTD subset before document content significance.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/invalid/P68/ibm68i04.ent`
- Purpose: Invalid PE-sourced declaration where ATTLIST default references `ge1` before its declaration.
- Important symbols/configuration:
  - `<!ATTLIST a attr1 CDATA "&ge1;">` before `<!ENTITY ge1 "abcdef">`.
- Dependencies: Included by `%pe1;` in `ibm68i04.xml`.
- Integration role: PE-path analog of `ibm68i02.dtd` forward-reference invalidity.
- Risks: Parser might allow forward references within same external PE block, causing false pass.
- Study notes: Completes matrix: undeclared-vs-forward and external-subset-vs-PE inclusion.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/invalid/P68/ibm68i04.xml`
- Purpose: Driver XML for `ibm68i04.ent` invalid forward-declaration case via parameter entity.
- Important symbols/configuration:
  - `standalone='no'`.
  - Internal subset defines `%pe1` system entity and expands it.
- Dependencies: Requires `ibm68i04.ent`.
- Integration role: Confirms qxmlstream invalid handling when problematic declarations arrive through external PE expansion.
- Risks: If external entities are disabled in test configuration, case may not execute intended branch.
- Study notes: Structurally mirrors `ibm68i03.xml`; only `.ent` semantics differ, isolating declaration-order rule behavior.
